"""Explore an RGB-D occupancy map with explicit motion authority."""

from collections import deque
import math
import time

from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import OccupancyGrid, Path
import numpy as np
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import Image
from std_msgs.msg import Bool, Float64, String
from std_srvs.srv import Trigger
from tf2_ros import Buffer, TransformException, TransformListener

from .frontier_route import FrontierGrid


PREFIX = "/booster_t2/autonomy"
SDK_VELOCITY = "/booster_t2/teleop/cmd_vel"


class PhysicalFrontier(Node):
    def __init__(self, node_name="physical_frontier", *, exploration=True, **options):
        super().__init__(node_name, **options)
        self.drive = self.declare_parameter("hardware_motion", False).value
        self.base = self.declare_parameter("base_frame", "base_footprint").value
        depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value
        self.clearance = self.declare_parameter("clearance_m", .45).value
        if not math.isfinite(self.clearance) or self.clearance < .35:
            raise ValueError("clearance_m must be at least 0.35 m")
        self.grid = None
        self.map_at = self.depth_at = self.permit_at = float("-inf")
        self.map_stamp = None
        self.depth_stamp = None
        self.route = deque()
        self.visited = deque(maxlen=50)
        self.next_plan = 0.0
        self.progress_at = 0.0
        self.progress_pose = None
        self.last_status = ""
        self.owns_motion = False
        self.exploration_enabled = True
        self.stalled = False
        self.tf = Buffer()
        self.listener = TransformListener(self.tf, self)
        retained = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained)
        self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data)
        self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1)
        self.coverage = self.create_publisher(Float64, f"{PREFIX}/observed_area_m2", retained)
        if exploration:
            self.create_service(Trigger, f"{PREFIX}/start", self.start_exploration)
            self.create_service(Trigger, f"{PREFIX}/cancel", self.cancel_exploration)
        self.path = self.create_publisher(Path, f"{PREFIX}/path", retained)
        self.status = self.create_publisher(String, f"{PREFIX}/status", retained)
        self.preview = self.create_publisher(Twist, f"{PREFIX}/preview_cmd_vel", 1)
        self.motion = self.create_publisher(Twist, SDK_VELOCITY, 1) if self.drive else None
        self.create_timer(.1, self.tick, clock=self.get_clock())

    def start_exploration(self, _, response):
        if not self.exploration_enabled:
            self.visited.clear()
            self.next_plan = 0.0
            self.exploration_enabled = True
        response.success = True
        response.message = "Frontier exploration enabled"
        return response

    def cancel_exploration(self, _, response):
        self.exploration_enabled = False
        self.permit_at = float("-inf")
        self.route.clear()
        self.show_path(())
        self.stop("Exploration cancelled")
        response.success = True
        response.message = "Frontier exploration cancelled"
        return response

    def source_fresh(self, stamp, seconds):
        age = (self.get_clock().now() - Time.from_msg(stamp, clock_type=self.get_clock().clock_type)).nanoseconds / 1e9
        return 0 <= age <= seconds

    def permit_received(self, msg):
        self.permit_at = time.monotonic() if msg.data else float("-inf")
        if not msg.data:
            self.stalled = False
            self.progress_at = time.monotonic()

    def map_received(self, msg):
        info = msg.info
        origin = info.origin
        q = origin.orientation
        resolution = info.resolution
        if (msg.header.frame_id != "map" or not math.isfinite(resolution) or resolution <= 0
                or not math.isfinite(origin.position.x) or not math.isfinite(origin.position.y)
                or max(abs(q.x), abs(q.y), abs(q.z)) > 1e-6 or abs(abs(q.w) - 1) > 1e-6
                or not 0 < info.width * info.height <= 1_000_000
                or not self.source_fresh(msg.header.stamp, 4.0)):
            self.grid = None
            return
        cells = np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width)
        self.grid = FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance)
        self.map_stamp = msg.header.stamp
        self.map_at = time.monotonic()
        self.coverage.publish(Float64(data=float(np.count_nonzero(cells >= 0) * resolution ** 2)))

    def depth_received(self, msg):
        self.depth_at = float("-inf")
        if not self.source_fresh(msg.header.stamp, .5):
            return
        dtype = {"16UC1": "u2", "32FC1": "f4"}.get(msg.encoding)
        if not dtype or min(msg.width, msg.height) < 16:
            return
        dtype = np.dtype((">" if msg.is_bigendian else "<") + dtype)
        try:
            depth = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data,
                               strides=(msg.step, dtype.itemsize))
        except (ValueError, TypeError):
            return
        center = depth[msg.height // 4:msg.height * 3 // 4:4, msg.width // 4:msg.width * 3 // 4:4]
        valid = np.isfinite(center) & (center > 0)
        if np.mean(valid) < .75:
            return
        limit = 650 if msg.encoding == "16UC1" else .65
        if np.any(center[valid] < limit):
            return
        self.depth_stamp = msg.header.stamp
        self.depth_at = time.monotonic()

    def report(self, text):
        if text != self.last_status:
            self.status.publish(String(data=text))
            self.last_status = text

    def send(self, command, allowed=False):
        self.preview.publish(command)
        if self.motion is None:
            return
        competing = self.count_publishers(SDK_VELOCITY) != 1
        if allowed and not competing:
            self.motion.publish(command)
            self.owns_motion = bool(command.linear.x or command.angular.z)
        elif self.owns_motion:
            self.motion.publish(Twist())
            self.owns_motion = False

    def stop(self, reason):
        self.progress_at = time.monotonic()
        self.send(Twist())
        self.report(reason)

    def show_path(self, points):
        path = Path()
        path.header.frame_id = "map"
        path.header.stamp = self.get_clock().now().to_msg()
        for x, y in points:
            pose = PoseStamped(header=path.header)
            pose.pose.position.x, pose.pose.position.y = x, y
            pose.pose.orientation.w = 1.0
            path.poses.append(pose)
        self.path.publish(path)

    def tick(self):
        now = time.monotonic()
        if not self.exploration_enabled:
            return
        if self.grid is None or now - self.map_at > 3 or not self.source_fresh(self.map_stamp, 4.0):
            self.stop("Waiting for fresh occupancy map")
            return
        try:
            base = self.tf.lookup_transform("map", self.base, Time())
        except TransformException:
            self.stop("Waiting for map-to-base TF")
            return
        if not self.source_fresh(base.header.stamp, .6):
            self.stop("Map-to-base TF is stale")
            return
        translation, rotation = base.transform.translation, base.transform.rotation
        position = (translation.x, translation.y)
        yaw = math.atan2(2 * (rotation.w * rotation.z + rotation.x * rotation.y),
                         1 - 2 * (rotation.y ** 2 + rotation.z ** 2))
        if not all(math.isfinite(value) for value in (*position, yaw)):
            self.stop("Invalid base pose")
            return
        if self.route and math.dist(position, self.route[-1]) <= .20:
            self.visited.append(self.route[-1])
            self.route.clear()
            self.show_path(())
        while len(self.route) > 1 and math.dist(position, self.route[0]) < .15:
            self.route.popleft()
        if self.route:
            segments = zip((position, *tuple(self.route)[:-1]), self.route)
            if not all(self.grid.segment_clear(a, b) for a, b in segments):
                self.route.clear()
                self.show_path(())
        if not self.route and now >= self.next_plan:
            self.next_plan = now + 1.
            self.route.extend(self.grid.route(position, self.visited))
            self.show_path((position, *self.route) if self.route else ())
            self.progress_pose, self.progress_at = (*position, yaw), now
        if not self.route:
            self.stop("No reachable frontier with configured clearance")
            return
        target = self.route[0]
        for point in self.route:
            if math.dist(position, point) > .40 or not self.grid.segment_clear(position, point):
                break
            target = point
        heading = math.atan2(target[1] - position[1], target[0] - position[0])
        error = math.remainder(heading - yaw, math.tau)
        command = Twist()
        command.angular.z = max(-.25, min(.25, error))
        if abs(error) < .35:
            command.linear.x = min(.15, math.dist(position, target))
        if not self.drive:
            self.send(command)
            self.report("Previewing frontier route")
            return
        if (now - self.permit_at > .45 or now - self.depth_at > .45
                or not self.source_fresh(self.depth_stamp, .5)
                or self.count_publishers(SDK_VELOCITY) != 1):
            self.progress_pose, self.progress_at = (*position, yaw), now
            self.stop("Waiting for permit, clear live depth, and exclusive command ownership")
            return
        px, py, last_yaw = self.progress_pose
        if math.dist(position, (px, py)) > .08 or abs(math.remainder(yaw - last_yaw, math.tau)) > .12:
            self.progress_pose, self.progress_at = (*position, yaw), now
        if self.stalled or now - self.progress_at > 5:
            self.stalled = True
            self.stop("Motion stalled. Release the permit before retrying.")
            return
        self.send(command, allowed=True)
        self.report("Following frontier route")


def main():
    with rclpy.init():
        node = PhysicalFrontier()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            if rclpy.ok():
                node.send(Twist())
            node.destroy_node()
