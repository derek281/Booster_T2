"""Connect the Gazebo SLAM cart to the dashboard's virtual robot controls."""

from contextlib import contextmanager
import json
import math
from pathlib import Path
import socket
import sys
import time
from uuid import uuid4

from geometry_msgs.msg import Twist
from nav_msgs.msg import OccupancyGrid
import numpy as np

from dashboard_navigation_state import NavigationMotion
import rclpy
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from scipy.ndimage import binary_closing
from tf2_ros import Buffer, TransformException, TransformListener

from dashboard_walk_control import dashboard_walk_control
from t2_frontier_explorer import WalkingGrid


@contextmanager
def navigation_receiver(directory):
    path = directory / "tasks.sock"
    path.unlink(missing_ok=True)
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as receiver:
        receiver.bind(str(path))
        receiver.setblocking(False)
        try:
            yield receiver
        finally:
            path.unlink(missing_ok=True)


class DashboardCart(Node):
    def __init__(self, directory, control, receiver):
        super().__init__("dashboard_cart")
        self.directory = directory
        self.control = control
        self.control.automatic = False
        self.receiver = receiver
        self.session = uuid4().hex
        self.grid = self.grid_info = self.goal = self.request_id = self.error = None
        self.route = []
        self.state = "Ready"
        self.seq = 0
        self.motion_state = NavigationMotion()
        self.pose_stamp = None
        self.next_snapshot = 0.0
        self.next_plan = 0.0
        self.velocity = self.create_publisher(Twist, "/slam_validation/cart/cmd_vel", 10)
        qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.create_subscription(OccupancyGrid, "/rtabmap/map", self.receive_map, qos)
        self.tf = Buffer(node=self)
        self.listener = TransformListener(self.tf, self)
        self.create_timer(0.1, self.step)

    def write(self, name, data):
        target = self.directory / name
        temporary = target.with_suffix(".cart.tmp")
        temporary.write_bytes(data)
        temporary.replace(target)

    def receive_map(self, message):
        info = message.info
        if (message.header.frame_id != "map" or info.resolution <= 0
                or not 0 < info.width * info.height <= 4_000_000
                or len(message.data) != info.width * info.height):
            return
        self.grid = WalkingGrid(message, (), clearance=0.32)
        self.seq += 1
        cells = np.asarray(message.data, dtype=np.int8)
        # Fill short gaps bounded by measured floor along rows or columns.
        # Keep unknown regions beyond those bounds and all inflated obstacles.
        gap_cells = max(1, math.ceil(0.35 / info.resolution))
        footprint = 2 * (gap_cells // 2) + 1
        horizontal = binary_closing(self.grid.free, structure=np.ones((1, footprint), dtype=bool))
        vertical = binary_closing(self.grid.free, structure=np.ones((footprint, 1), dtype=bool))
        self.grid.free |= (horizontal | vertical) & (self.grid.clearance >= 0.32)
        self.grid_info = {
            "seq": self.seq, "width": info.width, "height": info.height,
            "resolution_m": info.resolution, "origin_x": info.origin.position.x,
            "origin_y": info.origin.position.y,
            "url": f"/api/simulation/navigation/grid?session={self.session}&seq={self.seq}",
            "age_s": 0, "free_m2": float(np.count_nonzero(cells == 0) * info.resolution ** 2),
            "occupied_m2": float(np.count_nonzero(cells >= 50) * info.resolution ** 2),
        }
        self.write("navigation.grid", f"{self.session}:{self.seq}\n".encode() + cells.tobytes())

    def pose(self):
        try:
            transform = self.tf.lookup_transform("map", "base_footprint", Time())
        except TransformException:
            return None
        stamp = Time.from_msg(transform.header.stamp, clock_type=self.get_clock().clock_type)
        if not -0.15 <= (self.get_clock().now() - stamp).nanoseconds / 1e9 <= 0.7:
            return None
        self.pose_stamp = stamp.nanoseconds / 1e9
        t, q = transform.transform.translation, transform.transform.rotation
        yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y ** 2 + q.z ** 2))
        return {"frame": "map", "x": t.x, "y": t.y, "z": t.z, "yaw": yaw}

    def receive_commands(self, ready):
        for _ in range(16):
            try:
                message = json.loads(self.receiver.recv(1024))
            except BlockingIOError:
                return
            except (ValueError, UnicodeError):
                continue
            if not isinstance(message, dict) or message.get("session") != self.session:
                continue
            self.request_id = message.get("request_id")
            self.error = None
            action = message.get("action")
            if action == "start" and ready:
                target = [message.get(axis) for axis in ("x", "y", "yaw")]
                if not all(isinstance(value, (int, float)) and math.isfinite(value) for value in target):
                    continue
                self.goal = dict(zip(("x", "y", "yaw"), target))
                self.control.automatic = True
                self.state = "Navigating"
                self.route = []
                self.next_plan = 0.0
            elif action == "cancel":
                self.state, self.goal, self.route = "Ready", None, []
            elif action == "pause":
                self.state, self.route = "Paused", []
            else:
                self.error = "Waiting for the map and cart localization."

    def can_drive_segment(self, position, end, yaw):
        if self.grid.visible(position, end):
            return True
        # Only cross the RGB-D blind strip directly ahead into observed
        # space. The remainder of the route must stay in the mapped grid.
        delta = end - position
        distance = np.linalg.norm(delta)
        if distance > 0.72 or not self.grid.clear(self.grid.cell(end)):
            return False
        heading = math.atan2(delta[1], delta[0])
        if abs(math.remainder(heading - yaw, math.tau)) > 0.35:
            return False
        steps = max(1, math.ceil(distance / (self.grid.resolution * 0.45)))
        for point in np.linspace(position, end, steps + 1):
            cell = self.grid.cell(point)
            if not self.grid.contains(cell) or self.grid.clearance[cell] < 0.32:
                return False
        return True

    def plan(self, position, target, yaw):
        if self.can_drive_segment(position, target, yaw):
            return [target]
        start, end = self.grid.cell(position), self.grid.cell(target)
        if self.grid.clear(start):
            route = self.grid.route(start, end)
            if route:
                route[-1] = target
            return route
        for distance in np.arange(self.grid.resolution, 0.72, self.grid.resolution):
            anchor = position + distance * np.array([math.cos(yaw), math.sin(yaw)])
            if self.can_drive_segment(position, anchor, yaw):
                route = self.grid.route(self.grid.cell(anchor), end)
                if route:
                    route[-1] = target
                    return [anchor, *route]
        return []

    def navigate(self, pose, now):
        if self.state != "Navigating" or pose is None:
            return 0.0, 0.0
        position = np.array([pose["x"], pose["y"]])
        target = np.array([self.goal["x"], self.goal["y"]])
        distance = float(np.linalg.norm(target - position))
        if now >= self.next_plan:
            self.next_plan = now + 0.6
            self.route = self.plan(position, target, pose["yaw"])
            if not self.route:
                self.state, self.error = "Blocked", "No route with sufficient clearance to that point."
        if self.route and not self.can_drive_segment(position, self.route[0], pose["yaw"]):
            self.next_plan = 0.0
            return 0.0, 0.0
        if not self.route:
            return 0.0, 0.0
        final = distance <= 0.10
        while len(self.route) > 1 and np.linalg.norm(self.route[0] - position) < 0.12:
            if not self.grid.visible(position, self.route[1]):
                break
            self.route.pop(0)
        delta = self.route[0] - position
        heading = self.goal["yaw"] if final else math.atan2(delta[1], delta[0])
        error = math.remainder(heading - pose["yaw"], math.tau)
        if final and abs(error) < 0.09:
            self.state, self.route = "Reached", []
            return 0.0, 0.0
        speed = 0.0 if final or abs(error) > 0.24 else min(0.26, max(0.06, distance * 0.65))
        return speed, max(-0.55, min(0.55, error * 1.8))

    def step(self):
        now = time.monotonic()
        pose = self.pose()
        ready = self.grid is not None and pose is not None
        if self.control.poll() and not self.control.automatic:
            if self.state == "Navigating":
                self.state, self.route = "Paused", []
        self.receive_commands(ready)
        if self.control.automatic:
            speed, turn = self.navigate(pose, now)
        else:
            speed, _, turn = self.control.command()
        command = Twist()
        command.linear.x, command.angular.z = speed, turn
        self.velocity.publish(command)
        if now < self.next_snapshot:
            return
        self.next_snapshot = now + 0.25
        self.write("navigation.json", json.dumps({
            **self.motion_state.update(pose, self.pose_stamp),
            "vehicle": "cart", "session": self.session, "grid": self.grid_info,
            "pose": pose, "goal": self.goal, "ready": ready, "state": self.state,
            "move_command": {
                "vx": command.linear.x, "vy": command.linear.y, "vyaw": command.angular.z,
            },
            "path": [point.tolist() for point in self.route], "request_id": self.request_id,
            "error": self.error, "detail": "Click a free cell to drive there.",
        }).encode())
        self.write("robot.json", json.dumps({
            "activity": self.state, "automatic": self.control.automatic,
            "position": [pose[axis] for axis in ("x", "y", "z")] if pose else None,
            "heading_deg": math.degrees(pose["yaw"]) if pose else None,
            "speed_mps": self.motion_state.velocity["linear_mps"] if self.motion_state.velocity else None, "sim_seconds": self.get_clock().now().nanoseconds / 1e9,
        }).encode())


def main():
    directory = Path(sys.argv[1])
    rclpy.init(args=sys.argv[2:])
    try:
        with dashboard_walk_control(directory) as control, navigation_receiver(directory) as receiver:
            node = DashboardCart(directory, control, receiver)
            try:
                rclpy.spin(node)
            finally:
                node.destroy_node()
    except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
        pass
    finally:
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
