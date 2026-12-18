"""Plan explicit map goals and arbitrate dashboard requests to the SDK guard."""

import json
import math
import time

from geometry_msgs.msg import PointStamped, Twist
from nav_msgs.msg import OccupancyGrid
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from std_msgs.msg import Bool, String
from tf2_ros import TransformException

from .physical_frontier import PhysicalFrontier


PREFIX = "/booster_t2/dashboard_navigation"
TELEOP = "/booster_t2/teleop"
OUTPUT = "/booster_t2/dashboard_sdk"
LEASE = .45


class PhysicalDashboard(PhysicalFrontier):
    def __init__(self):
        super().__init__("physical_dashboard", exploration=False)
        self.goal = None
        self.reached = False
        self.armed = self.declare_parameter("enable_motion", False).value
        self.sdk_active = False
        self.manual_held = self.manual_execute = False
        self.manual_at = self.velocity_at = self.navigation_at = -math.inf
        self.manual_twist = Twist()
        self.last_progress = None
        self.console_origin = None
        self.console_sample = None
        self.console_velocity = None
        self.pose_stamp = None
        self.stalled = False
        self.create_subscription(PointStamped, PREFIX + "/goal", self.set_goal, 1)
        self.create_subscription(Bool, PREFIX + "/permit", self.authorize, 1)
        self.create_subscription(Bool, TELEOP + "/deadman", self.manual_deadman, 1)
        self.create_subscription(Bool, TELEOP + "/execute_enable", self.manual_execution, 1)
        self.create_subscription(Twist, TELEOP + "/cmd_vel", self.manual_command, 1)
        self.sdk_deadman = self.create_publisher(Bool, OUTPUT + "/deadman", 1)
        self.sdk_execute = self.create_publisher(Bool, OUTPUT + "/execute_enable", 1)
        self.sdk_velocity = self.create_publisher(Twist, OUTPUT + "/cmd_vel", 1)
        retained = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.dashboard_map = self.create_publisher(OccupancyGrid, "/booster_t2/mapping/map", retained)
        self.dashboard_state = self.create_publisher(String, PREFIX + "/state", 1)

    def map_received(self, msg):
        super().map_received(msg)
        if self.grid is not None:
            self.dashboard_map.publish(msg)

    def set_goal(self, msg):
        goal = (msg.point.x, msg.point.y)
        if msg.header.frame_id == "map" and all(map(math.isfinite, goal)):
            self.goal = goal
            self.reached = self.stalled = False
            self.last_progress = None
            self.next_plan = 0.0
            self.route.clear()
            self.navigation_at = -math.inf

    def authorize(self, msg):
        self.navigation_at = time.monotonic() if msg.data else -math.inf
        if not msg.data:
            self.last_progress = None

    def manual_deadman(self, msg):
        self.manual_held = msg.data
        self.manual_at = time.monotonic()
        self.navigation_at = -math.inf
        if not msg.data:
            self.velocity_at = -math.inf

    def manual_execution(self, msg):
        self.manual_execute = msg.data
        if not msg.data:
            self.navigation_at = -math.inf
            self.velocity_at = -math.inf
            self.goal = None
            self.route.clear()

    def manual_command(self, msg):
        values = (msg.linear.x, msg.linear.y, msg.angular.z)
        if not all(map(math.isfinite, values)):
            self.velocity_at = -math.inf
            return
        self.manual_twist.linear.x = max(-.15, min(.15, msg.linear.x))
        self.manual_twist.linear.y = max(-.10, min(.10, msg.linear.y))
        self.manual_twist.angular.z = max(-.25, min(.25, msg.angular.z))
        self.velocity_at = time.monotonic()
        self.navigation_at = -math.inf

    def command_sdk(self, command, enabled):
        forwarded = None
        if enabled or self.sdk_active:
            forwarded = command if enabled else Twist()
            self.sdk_deadman.publish(Bool(data=enabled))
            self.sdk_execute.publish(Bool(data=enabled))
            self.sdk_velocity.publish(forwarded)
        self.sdk_active = enabled
        return forwarded

    def pose(self):
        try:
            transform = self.tf.lookup_transform("map", self.base, Time())
        except TransformException:
            return None
        if not self.source_fresh(transform.header.stamp, .6):
            return None
        self.pose_stamp = Time.from_msg(transform.header.stamp).nanoseconds / 1e9
        t, q = transform.transform.translation, transform.transform.rotation
        yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y ** 2 + q.z ** 2))
        return (t.x, t.y, yaw) if all(map(math.isfinite, (t.x, t.y, yaw))) else None

    def follow(self, pose, now):
        zero = Twist()
        if self.goal is None:
            return zero, "Click mapped floor to set a goal"
        if self.reached:
            return zero, "Goal reached"
        if pose is None or self.grid is None or now - self.map_at > 3 or not self.source_fresh(self.map_stamp, 4.):
            self.route.clear()
            return zero, "Waiting for a fresh map and robot pose"
        position = pose[:2]
        if math.dist(position, self.goal) <= .20:
            self.reached = True
            self.route.clear()
            return zero, "Goal reached"
        while len(self.route) > 1 and self.grid.segment_clear(position, self.route[1]) and math.dist(position, self.route[1]) < .45:
            self.route.popleft()
        if not all(self.grid.segment_clear(a, b) for a, b in zip((position, *self.route), self.route)):
            self.route.clear()
        if not self.route and now >= self.next_plan:
            self.next_plan = now + 1.
            self.route.extend(self.grid.route(position, (), goal=self.goal))
        if not self.route:
            return zero, "No route through observed free floor with sufficient clearance"
        if not self.armed:
            return zero, "Route preview. Hardware motion is disabled"
        if now - self.navigation_at > LEASE or self.manual_held:
            self.last_progress = None
            return zero, "Hold Walk to target to follow the route"
        if now - self.depth_at > LEASE or not self.source_fresh(self.depth_stamp, .5):
            self.last_progress = None
            return zero, "Waiting for clear, fresh head depth"
        if self.last_progress is None or math.dist(position, self.last_progress[0][:2]) > .05 or abs(math.remainder(pose[2] - self.last_progress[0][2], math.tau)) > .10:
            self.last_progress = (pose, now)
        if self.stalled or now - self.last_progress[1] > 5:
            self.stalled = True
            return zero, "Motion stalled. Select a new target to retry"
        target = self.route[0]
        error = math.remainder(math.atan2(target[1] - position[1], target[0] - position[0]) - pose[2], math.tau)
        command = Twist()
        command.angular.z = max(-.25, min(.25, error))
        if abs(error) < .25:
            command.linear.x = min(.12, math.dist(position, target))
        return command, "Walking to target"

    def update_console(self, pose):
        if pose is None:
            self.console_sample = self.console_velocity = None
            return
        x, y, yaw = pose
        if self.console_origin is None:
            self.console_origin = {"x": x, "y": y}
        stamp = self.pose_stamp
        if self.console_sample is not None:
            px, py, pyaw, then = self.console_sample
            elapsed = stamp - then
            if elapsed == 0.0:
                return
            self.console_velocity = {
                "linear_mps": math.hypot(x - px, y - py) / elapsed,
                "angular_radps": math.remainder(yaw - pyaw, math.tau) / elapsed,
            } if 0 < elapsed <= 1.0 else None
        self.console_sample = (x, y, yaw, stamp)

    def tick(self):
        now = time.monotonic()
        pose = self.pose()
        self.update_console(pose)
        command, detail = self.follow(pose, now)
        manual = self.manual_held and self.manual_execute and max(now - self.manual_at, now - self.velocity_at) < LEASE
        if manual:
            command, detail = self.manual_twist, "Manual control active"
        active = self.armed and (manual or detail == "Walking to target")
        forwarded = self.command_sdk(command, active)
        self.dashboard_state.publish(String(data=json.dumps({
            "origin": self.console_origin, "velocity": self.console_velocity,
            "goal": self.goal, "pose": pose, "path": list(self.route), "detail": detail,
            "armed": self.armed, "route_ready": bool(self.route),
            "move_command": {
                "vx": forwarded.linear.x, "vy": forwarded.linear.y, "vyaw": forwarded.angular.z,
            } if forwarded is not None else None,
        }, allow_nan=False)))


def main():
    with rclpy.init():
        node = PhysicalDashboard()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            if rclpy.ok():
                node.command_sdk(Twist(), False)
            node.destroy_node()
