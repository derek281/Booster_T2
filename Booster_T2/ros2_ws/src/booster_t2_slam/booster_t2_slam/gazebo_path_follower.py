"""Follow a Nav2 path with the Gazebo camera rig using the SLAM estimate."""

from collections import deque
import math
import time

from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import OccupancyGrid, Path
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from ros_gz_interfaces.srv import SetEntityPose
from std_msgs.msg import Bool, Empty
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer, TransformException, TransformListener

from .gazebo_camera_route import CAMERA_HEIGHT, camera_orientation, camera_pose_request


STEP_SECONDS = 0.1
LINEAR_STEP = 0.12 * STEP_SECONDS
ANGULAR_STEP = 0.45 * STEP_SECONDS
POSITION_TOLERANCE = 0.04
MAX_POSE_AGE = 1.0
MAX_COSTMAP_AGE = 2.5
INPUT_RECOVERY_SECONDS = 8.0
MAX_OBSTACLE_REPLANS = 2
POSE_REQUEST_TIMEOUT = 2.0


def yaw_of(rotation):
    return math.atan2(
        2.0 * (rotation.w * rotation.z + rotation.x * rotation.y),
        1.0 - 2.0 * (rotation.y ** 2 + rotation.z ** 2),
    )


def clear_cell(grid, x, y):
    info = grid.info
    if info.resolution <= 0.0:
        return False
    origin = info.origin.position
    column = math.floor((x - origin.x) / info.resolution)
    row = math.floor((y - origin.y) / info.resolution)
    if not (0 <= column < info.width and 0 <= row < info.height):
        return False
    index = row * info.width + column
    return index < len(grid.data) and 0 <= grid.data[index] < 99


class GazeboPathFollower(Node):
    def __init__(self):
        super().__init__("gazebo_path_follower")
        self.route_ready = not self.declare_parameter("wait_for_mapping_route", True).value
        self.wheel_control = self.declare_parameter("wheel_control", False).value
        self.waypoints = deque()
        self.grid = None
        self.truth = None
        self.pending = None
        self.request_deadline = 0.0
        self.paused_since = None
        self.goal = None
        self.obstacle_replans = 0

        self.tf = Buffer(node=self)
        self.listener = TransformListener(self.tf, self)
        self.client = None
        self.velocity = None
        self.replan = None
        if self.wheel_control:
            self.velocity = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)
            self.replan = self.create_publisher(PoseStamped, "/goal_pose", 10)
        else:
            self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")
            self.create_subscription(
                TFMessage, "/booster_rgbd/ground_truth", self.receive_truth, 10,
            )
        self.create_subscription(Path, "/rgbd_navigation/path", self.receive_path, 10)
        self.create_subscription(Empty, "/rgbd_navigation/cancel", self.cancel, 10)
        self.create_subscription(
            OccupancyGrid, "/global_costmap/costmap", self.receive_grid, 10,
        )
        self.create_subscription(
            Bool, "/booster_rgbd/mapping_complete", self.mapping_state,
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        self.create_timer(STEP_SECONDS, self.step)

    def mapping_state(self, message):
        if not message.data and self.waypoints:
            self.stop("Navigation paused for the mapping circuit.")
        if not message.data:
            self.goal = None
        self.route_ready = message.data

    def receive_grid(self, message):
        self.grid = message

    def receive_truth(self, message):
        for transform in message.transforms:
            if transform.child_frame_id == "booster_rgbd_rig":
                self.truth = transform
                break

    def receive_path(self, message):
        if self.waypoints:
            self.stop("Waiting for the new route.")
        self.waypoints.clear()
        if not message.poses:
            return
        if not self.route_ready:
            self.get_logger().warning(
                "Wait for the mapping circuit to finish, then resend the goal.",
            )
            return
        points = [(pose.pose.position.x, pose.pose.position.y) for pose in message.poses]
        if message.header.frame_id != "map" or not all(
            math.isfinite(value) for point in points for value in point
        ):
            self.get_logger().warning("Path must contain finite positions in the map frame.")
            return
        target = message.poses[-1].pose.position
        if self.goal is None or math.hypot(
            self.goal.pose.position.x - target.x, self.goal.pose.position.y - target.y,
        ) > 0.2:
            self.obstacle_replans = 0
        self.goal = message.poses[-1]
        self.waypoints.extend(points)
        self.get_logger().info("Following the planned route in Gazebo.")

    def cancel(self, _message):
        self.goal = None
        self.stop("Route cancelled.")

    def stop(self, reason):
        self.waypoints.clear()
        self.paused_since = None
        if self.velocity is not None and self.route_ready:
            self.velocity.publish(Twist())
        self.get_logger().info(reason)

    def wait_for_inputs(self, reason):
        if not self.wheel_control:
            self.stop(reason)
            return
        self.velocity.publish(Twist())
        now = self.get_clock().now()
        if self.paused_since is None:
            self.paused_since = now
            self.get_logger().warning(f"Route paused. {reason}")
        elif (now - self.paused_since).nanoseconds / 1e9 >= INPUT_RECOVERY_SECONDS:
            self.stop(f"Route stopped. {reason}")

    def blocked_step(self):
        self.stop("Route stopped because the inflated costmap blocks the next step.")
        if (
            self.replan is None or self.goal is None or not self.replan.get_subscription_count()
            or self.obstacle_replans >= MAX_OBSTACLE_REPLANS
        ):
            return
        self.obstacle_replans += 1
        goal = PoseStamped(pose=self.goal.pose)
        goal.header.frame_id = "map"
        goal.header.stamp = self.get_clock().now().to_msg()
        self.replan.publish(goal)
        self.get_logger().info("Requested a new Nav2 route around the obstruction.")

    def fresh(self, header, max_age):
        stamp = Time.from_msg(header.stamp, clock_type=self.get_clock().clock_type)
        age = (self.get_clock().now() - stamp).nanoseconds / 1e9
        # Sensor frames and /clock can arrive in either order within a Gazebo tick.
        future_tolerance = 0.02 if self.wheel_control else 0.0
        return -future_tolerance <= age <= max_age

    def step(self):
        if self.pending is not None:
            if time.monotonic() >= self.request_deadline:
                pending, self.pending = self.pending, None
                pending.cancel()
                self.stop("Route stopped because the Gazebo pose update timed out.")
            return
        if not self.waypoints:
            return
        try:
            estimate = self.tf.lookup_transform("map", "base_footprint", Time())
        except TransformException:
            self.wait_for_inputs("The SLAM pose is unavailable.")
            return
        if (
            not self.fresh(estimate.header, MAX_POSE_AGE)
            or self.grid is None or self.grid.header.frame_id != "map"
            or not self.fresh(self.grid.header, MAX_COSTMAP_AGE)
            or (not self.wheel_control and (
                self.truth is None or not self.fresh(self.truth.header, MAX_POSE_AGE)
                or not self.client.service_is_ready()
            ))
        ):
            self.wait_for_inputs("Pose, costmap, or Gazebo input is unavailable.")
            return
        if self.paused_since is not None:
            self.paused_since = None
            self.get_logger().info("Route resumed with fresh inputs.")

        current = estimate.transform.translation
        tolerance = 0.13 if self.wheel_control else POSITION_TOLERANCE
        while self.waypoints and math.dist(
            self.waypoints[0], (current.x, current.y),
        ) <= tolerance:
            self.waypoints.popleft()
        if not self.waypoints:
            self.goal = None
            self.stop("Gazebo goal reached.")
            return

        target_x, target_y = self.waypoints[0]
        dx, dy = target_x - current.x, target_y - current.y
        heading = yaw_of(estimate.transform.rotation)
        angle = math.remainder(math.atan2(dy, dx) - heading, math.tau)
        if self.wheel_control:
            command = Twist()
            command.angular.z = max(-0.5, min(0.5, 2.0 * angle))
            command.linear.x = min(0.24, 1.3 * math.hypot(dx, dy)) if abs(angle) < 0.3 else 0.0
            horizon = 0.4
            turn, distance = command.angular.z * horizon, command.linear.x * horizon
        else:
            turn = max(-ANGULAR_STEP, min(ANGULAR_STEP, angle))
            distance = min(LINEAR_STEP, math.hypot(dx, dy)) if abs(angle) < 0.2 else 0.0
        next_x = current.x + distance * math.cos(heading + turn)
        next_y = current.y + distance * math.sin(heading + turn)
        swept_cells = (
            (current.x, current.y), (current.x, next_y),
            (next_x, current.y), (next_x, next_y),
        )
        if not all(clear_cell(self.grid, x, y) for x, y in swept_cells):
            self.blocked_step()
            return
        if self.velocity is not None:
            self.velocity.publish(command)
            return

        # Gazebo pose is used to apply a relative step. SLAM supplies the navigation pose.
        truth = self.truth.transform
        world_heading = yaw_of(truth.rotation) + turn
        position = (
            truth.translation.x + distance * math.cos(world_heading),
            truth.translation.y + distance * math.sin(world_heading),
            CAMERA_HEIGHT,
        )
        request = camera_pose_request(position, camera_orientation(world_heading))
        self.pending = self.client.call_async(request)
        self.request_deadline = time.monotonic() + POSE_REQUEST_TIMEOUT
        self.pending.add_done_callback(self.pose_set)

    def pose_set(self, future):
        if future is not self.pending:
            return
        self.pending = None
        try:
            if future.result().success:
                return
            self.stop("Route stopped because Gazebo rejected a pose update.")
        except Exception as error:
            self.stop(f"Route stopped because the Gazebo pose update failed: {error}")


def main():
    with rclpy.init():
        node = GazeboPathFollower()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
