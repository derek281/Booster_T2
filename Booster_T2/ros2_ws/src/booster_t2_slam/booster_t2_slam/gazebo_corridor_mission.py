"""Map one corridor circuit, then ask Nav2 for a new route in the SLAM frame."""

from collections import deque
import math

from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import OccupancyGrid
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from std_msgs.msg import Bool
from tf2_msgs.msg import TFMessage
from tf2_ros import Buffer, TransformException, TransformListener

from .gazebo_path_follower import clear_cell, yaw_of


SURVEY_POINTS = ((5.4, 0.0), (5.4, 3.6), (0.0, 3.6), (0.0, 0.0))
SURVEY_TOLERANCE = 0.085


class CorridorMission(Node):
    """Drive the simulated scouting circuit and hand over to map-based navigation."""

    def __init__(self):
        super().__init__("gazebo_corridor_mission")
        self.auto_navigate = self.declare_parameter("auto_navigate", True).value
        self.route = deque(SURVEY_POINTS)
        self.truth = None
        self.grid = None
        self.goal = None
        self.finish_time = None
        self.tf = Buffer(node=self)
        self.listener = TransformListener(self.tf, self)
        self.finished = self.create_publisher(
            Bool, "/booster_rgbd/mapping_complete",
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        self.finished.publish(Bool(data=False))
        self.commands = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)
        self.goals = self.create_publisher(PoseStamped, "/goal_pose", 10)
        self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.on_truth, 10)
        self.create_subscription(OccupancyGrid, "/global_costmap/costmap", self.on_grid, 10)
        self.timer = self.create_timer(0.1, self.step)

    def on_truth(self, message):
        """Keep only the simulated reference pose of the mobile cart."""
        for transform in message.transforms:
            if transform.child_frame_id == "booster_rgbd_rig":
                self.truth = transform
                break

    def on_grid(self, grid):
        """Keep Nav2's latest inflated occupancy grid for the demo goal."""
        self.grid = grid

    def age(self, stamp):
        """Return the age of a stamped input in simulation seconds."""
        stamp = Time.from_msg(stamp, clock_type=self.get_clock().clock_type)
        return (self.get_clock().now() - stamp).nanoseconds / 1e9

    def map_pose(self):
        """Read the independent RGB-D pose for recording a navigation target."""
        try:
            estimate = self.tf.lookup_transform("map", "base_footprint", Time())
        except TransformException:
            return None
        return estimate if 0.0 <= self.age(estimate.header.stamp) <= 1.0 else None

    def step(self):
        """Drive the preselected survey, park, and hand over once the map is ready."""
        if self.finish_time is not None:
            self.send_demo_goal()
            return
        if self.truth is None or not 0.0 <= self.age(self.truth.header.stamp) <= 1.0:
            self.commands.publish(Twist())
            return
        estimate = self.map_pose()
        if len(self.route) == len(SURVEY_POINTS) and estimate is None:
            return

        pose = self.truth.transform
        heading = yaw_of(pose.rotation)
        command = Twist()
        if self.route:
            target = self.route[0]
            dx = target[0] - pose.translation.x
            dy = target[1] - pose.translation.y
            distance = math.hypot(dx, dy)
            if distance <= SURVEY_TOLERANCE:
                self.route.popleft()
                if target == SURVEY_POINTS[1] and estimate is not None:
                    self.goal = PoseStamped()
                    self.goal.header.frame_id = "map"
                    location = self.goal.pose.position
                    location.x = estimate.transform.translation.x
                    location.y = estimate.transform.translation.y
                    self.goal.pose.orientation.w = 1.0
                self.get_logger().info(f"Survey waypoint reached at ({target[0]}, {target[1]}).")
                self.commands.publish(command)
                return
            error = math.remainder(math.atan2(dy, dx) - heading, math.tau)
            command.angular.z = max(-0.53, min(0.53, 1.8 * error))
            if abs(error) < 0.22:
                command.linear.x = min(0.32, max(0.08, distance))
        else:
            error = math.remainder(-heading, math.tau)
            if abs(error) < 0.10:
                self.commands.publish(command)
                self.finish_time = self.get_clock().now()
                self.finished.publish(Bool(data=True))
                self.get_logger().info("Corridor survey complete. Nav2 may take over.")
                return
            command.angular.z = max(-0.47, min(0.47, 1.8 * error))
        self.commands.publish(command)

    def send_demo_goal(self):
        """Submit a measured destination on the Nav2 costmap after the survey."""
        if not self.auto_navigate or self.goal is None:
            if self.auto_navigate:
                self.get_logger().warning(
                    "No SLAM pose was recorded at the far corner. Set a goal in RViz.",
                )
            self.timer.cancel()
            return
        now = self.get_clock().now()
        elapsed = (now - self.finish_time).nanoseconds / 1e9
        location = self.goal.pose.position
        if (
            elapsed >= 2.0 and self.grid is not None and self.grid.header.frame_id == "map"
            and 0.0 <= self.age(self.grid.header.stamp) <= 2.5
            and clear_cell(self.grid, location.x, location.y)
            and self.goals.get_subscription_count() > 0 and self.map_pose() is not None
        ):
            self.goal.header.stamp = now.to_msg()
            self.goals.publish(self.goal)
            self.timer.cancel()
            self.get_logger().info("Requested a Nav2 route to the mapped far corner.")
        elif elapsed >= 15.0:
            self.timer.cancel()
            self.get_logger().warning("No clear automatic destination. Set a goal in RViz.")


def main():
    """Run the initial virtual corridor mission."""
    with rclpy.init():
        node = CorridorMission()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
