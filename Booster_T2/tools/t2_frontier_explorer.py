"""Choose walking routes using the RGB-D occupancy grid and the current map pose."""

import heapq
from itertools import pairwise
import math
import time

from geometry_msgs.msg import PointStamped, PoseStamped
from nav_msgs.msg import Path
import numpy as np
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from scipy.ndimage import distance_transform_edt, label, uniform_filter
from sensor_msgs_py import point_cloud2
from scipy.spatial.transform import Rotation
from tf2_ros import Buffer, TransformException, TransformListener

from run_t2_walk import STOP_COMMAND


CLEARANCE = 0.38
CARRY_CLEARANCE = 0.33
NEAR_FIELD = 0.86
PLAN_INTERVAL = 0.7
GOAL_TOLERANCE = 0.10
NEIGHBORS = ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1))
EIGHT_CONNECTED = np.ones((3, 3), dtype=bool)


class WalkingGrid:
    def __init__(self, message, live_obstacles, *, clearance=CLEARANCE):
        info = message.info
        self.origin = np.array([info.origin.position.x, info.origin.position.y])
        self.resolution = info.resolution
        cells = np.asarray(message.data).reshape(info.height, info.width)
        self.shape = cells.shape
        solid = cells >= 50
        for point in live_obstacles:
            cell = self.cell(point)
            if self.contains(cell):
                solid[cell] = True
        self.clearance = distance_transform_edt(~solid) * self.resolution if solid.any() else np.full(cells.shape, np.inf)
        self.free = (cells == 0) & (self.clearance >= clearance)
        # A frontier has unexplored space nearby and enough clearance to stop
        # on measured floor. The density check rejects tiny holes in the grid.
        unknown = cells < 0
        window = max(3, round(1.5 / self.resolution))
        near_unknown = distance_transform_edt(~unknown) * self.resolution
        self.frontier = self.free & (near_unknown <= 0.55) & (
            uniform_filter(unknown.astype(np.float32), size=window, mode="nearest") > 0.19
        )

    def cell(self, xy):
        column, row = np.floor((xy - self.origin) / self.resolution).astype(int)
        return row, column

    def world(self, cell):
        row, column = cell
        return self.origin + (np.array([column, row]) + 0.5) * self.resolution

    def contains(self, cell):
        row, column = cell
        return 0 <= row < self.shape[0] and 0 <= column < self.shape[1]

    def clear(self, cell):
        return self.contains(cell) and self.free[cell]

    def visible(self, first, last):
        # Oversample to keep shortcuts inside the inflated, observed area.
        steps = max(1, math.ceil(math.dist(first, last) / (self.resolution * 0.45)))
        return all(self.clear(self.cell(point)) for point in np.linspace(first, last, steps + 1))

    def frontier_goal(self, start, position, yaw, visited):
        regions, _ = label(self.free)
        region = regions[start]
        candidates = np.argwhere(self.frontier & (regions == region))
        if len(candidates) == 0:
            return None
        coordinates = self.origin + (candidates[:, ::-1] + 0.5) * self.resolution
        offsets = coordinates - position
        distances = np.linalg.norm(offsets, axis=1)
        # Narrow corridors can reveal less than a meter of new walkable
        # floor at a turn. Keep those frontiers eligible.
        usable = distances > 0.45
        for point in visited:
            usable &= np.linalg.norm(coordinates - point, axis=1) > 0.50
        if not usable.any():
            return None
        turns = np.abs(np.arctan2(np.sin(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw),
                                 np.cos(np.arctan2(offsets[:, 1], offsets[:, 0]) - yaw)))
        # Prefer looking farther into the same corridor without making a
        # turn toward a new branch prohibitively expensive.
        score = (-0.60 * np.minimum(distances, 3.5) + 0.40 * turns
                 - 0.60 * np.minimum(0.8, self.clearance[tuple(candidates.T)]))
        return tuple(candidates[np.argmin(np.where(usable, score, np.inf))])

    def approach_goal(self, position, landmark, *, min_range=0.70, max_range=1.25):
        start = self.cell(position)
        if not self.clear(start):
            return None
        regions, _ = label(self.free)
        cells = np.argwhere(regions == regions[start])
        points = self.origin + (cells[:, ::-1] + 0.5) * self.resolution
        distance = np.linalg.norm(points - landmark, axis=1)
        candidates = (distance >= min_range) & (distance <= max_range)
        if not candidates.any():
            return None
        score = np.abs(distance - min(min_range + 0.20, (min_range + max_range) / 2)) + 0.1 * np.linalg.norm(points - position, axis=1)
        return points[np.argmin(np.where(candidates, score, np.inf))]

    def route(self, start, goal):
        if not self.clear(start) or not self.clear(goal):
            return []
        cost = {start: 0.0}
        parent = {}
        queue = [(math.dist(start, goal), 0.0, start)]
        while queue:
            _, distance, current = heapq.heappop(queue)
            if distance != cost[current]:
                continue
            if current == goal:
                cells = [current]
                while current != start:
                    current = parent[current]
                    cells.append(current)
                points = [self.world(cell) for cell in reversed(cells)]
                return self.shortcuts(points)
            row, column = current
            for dr, dc in NEIGHBORS:
                neighbor = row + dr, column + dc
                if not self.clear(neighbor):
                    continue
                if dr and dc and not (self.clear((row + dr, column)) and self.clear((row, column + dc))):
                    continue
                penalty = max(0.0, 0.72 - self.clearance[neighbor])
                candidate = distance + math.hypot(dr, dc) * (1.0 + 3.0 * penalty)
                if candidate < cost.get(neighbor, math.inf):
                    parent[neighbor] = current
                    cost[neighbor] = candidate
                    heapq.heappush(queue, (candidate + math.dist(neighbor, goal), candidate, neighbor))
        return []

    def shortcuts(self, points):
        route = []
        index = 0
        while index < len(points) - 1:
            end = index + 1
            while (end + 1 < len(points) and math.dist(points[index], points[end + 1]) < 1.0
                   and self.visible(points[index], points[end + 1])):
                end += 1
            route.append(points[end])
            index = end
        return route


class FrontierExplorer:
    def __init__(self, node, *, goal_only=False):
        self.node = node
        self.goal_only = goal_only
        self.goals_enabled = not goal_only
        self.tf = Buffer(node=node)
        self.listener = TransformListener(self.tf, node)
        self.map = None
        self.grid = None
        self.cloud = None
        self.cloud_received = -math.inf
        self.processed_stamp = None
        self.blocked = False
        self.grasp_geometry = None
        self.path = []
        self.target = None
        self.requested = None
        self.visited = []
        self.deferred = []
        self.blockers = []
        self.plan_at = 0.0
        self.scan_remaining = math.tau
        self.scan_yaw = None
        self.scan_frontier = False
        self.progress_at = 0.0
        self.best_distance = math.inf
        self.goal_stalled = False
        self.goal_settled_at = None
        self.goal_yaw = None
        self.goal_tolerance = GOAL_TOLERANCE
        self.on_manual_goal = None
        self.last_state = None
        self.path_pub = node.create_publisher(
            Path, "/booster_t2/explore/path", QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        node.create_subscription(PoseStamped, "/booster_t2/explore/goal", self.goal, 1)
        node.create_subscription(PointStamped, "/booster_t2/explore/clicked_point", self.clicked_point, 1)

    def goal(self, message):
        position = message.pose.position
        self.request_goal(message.header.frame_id, position.x, position.y)

    def clicked_point(self, message):
        self.request_goal(message.header.frame_id, message.point.x, message.point.y)

    def request_goal(self, frame, x, y, *, manual=True, tolerance=GOAL_TOLERANCE, yaw=None):
        if not self.goals_enabled:
            return
        if frame != "map" or not all(map(math.isfinite, (x, y))):
            self.node.get_logger().warning("The walking goal must have a finite position in the map frame.")
            return
        print(f"Received walking goal at ({x:.2f}, {y:.2f}).", flush=True)
        if manual and self.on_manual_goal is not None:
            self.on_manual_goal()
        self.goal_settled_at = None
        self.goal_yaw = yaw
        self.goal_tolerance = tolerance
        self.requested = np.array([x, y])
        self.goal_stalled = False
        self.clear_path()
        self.plan_at = 0.0

    def state(self, message):
        if message != self.last_state:
            print(message, flush=True)
            self.last_state = message

    def publish_path(self, points):
        path = Path()
        path.header.frame_id = "map"
        path.header.stamp = self.node.get_clock().now().to_msg()
        for x, y in points:
            pose = PoseStamped(header=path.header)
            pose.pose.position.x = float(x)
            pose.pose.position.y = float(y)
            pose.pose.orientation.w = 1.0
            path.poses.append(pose)
        self.path_pub.publish(path)

    def clear_path(self):
        if self.path:
            self.publish_path([])
        self.path.clear()
        self.target = None

    def replan(self, message, now):
        self.state(message)
        if self.requested is None and self.target is not None:
            self.deferred.append((now + 20.0, self.target))
        self.clear_path()

    def receive_cloud(self, message):
        if self.cloud is None or self.cloud.header.stamp != message.header.stamp:
            self.cloud_received = time.monotonic()
            self.cloud = message

    def observe(self):
        if self.cloud is None or self.map is None or time.monotonic() - self.cloud_received > 0.8:
            return None
        stamp = Time.from_msg(self.cloud.header.stamp, clock_type=self.node.get_clock().clock_type)
        now = self.node.get_clock().now()
        if not -0.10 <= (now - stamp).nanoseconds / 1e9 <= 0.6:
            return None
        try:
            estimate = self.tf.lookup_transform("map", "base_footprint", Time())
        except TransformException:
            return None
        pose_stamp = Time.from_msg(estimate.header.stamp, clock_type=now.clock_type)
        if not -0.15 <= (now - pose_stamp).nanoseconds / 1e9 <= 0.6:
            return None
        base = estimate.transform
        q = base.rotation
        yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y*q.y + q.z*q.z))
        position = np.array([base.translation.x, base.translation.y])
        if stamp == self.processed_stamp:
            return position, yaw, self.blocked
        try:
            camera = self.tf.lookup_transform("base_footprint", self.cloud.header.frame_id, stamp).transform
        except TransformException:
            if self.processed_stamp is None or (now - self.processed_stamp).nanoseconds > 350_000_000:
                return None
            return position, yaw, self.blocked
        points = point_cloud2.read_points_numpy(self.cloud, field_names=("x", "y", "z"), skip_nans=True)
        q = camera.rotation
        xyz = camera.translation
        points = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(points) + [xyz.x, xyz.y, xyz.z]
        near = ((points[:, 0] > 0.47) & (points[:, 0] < NEAR_FIELD) & (np.abs(points[:, 1]) < 0.34)
                & (points[:, 2] > 0.20) & (points[:, 2] < 1.50))
        obstacles = points[near]
        if self.grasp_geometry is not None and len(obstacles):
            for center, radius in self.grasp_geometry():
                obstacles = obstacles[np.linalg.norm(obstacles - center, axis=1) > radius]
        if len(obstacles) >= 12:
            # Use the camera's pose at image time to add observed obstacles in map coordinates.
            try:
                captured = self.tf.lookup_transform("map", "base_footprint", stamp).transform
            except TransformException:
                return None
            q = captured.rotation
            xyz = captured.translation
            obstacles = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(obstacles) + [xyz.x, xyz.y, xyz.z]
            self.blockers.append((time.monotonic(), np.unique(np.round(obstacles[:, :2] * 10) / 10, axis=0)))
        self.processed_stamp = stamp
        self.blocked = len(obstacles) >= 12
        return position, yaw, self.blocked

    def command(self, data):
        if data.time < 2.5:
            return STOP_COMMAND
        observation = self.observe()
        if observation is None:
            self.state("Standing: waiting for fresh RGB-D and pose data.")
            return STOP_COMMAND
        if self.goal_only and self.requested is None:
            self.state("Standing: select a walking goal.")
            return STOP_COMMAND
        position, yaw, blocked = observation
        now = time.monotonic()
        clearance_radius = CARRY_CLEARANCE if self.grasp_geometry is not None and self.grasp_geometry() else CLEARANCE
        if self.requested is not None and math.dist(position, self.requested) <= self.goal_tolerance:
            if self.goal_settled_at is None:
                self.goal_settled_at = data.time
                self.clear_path()
            if self.goal_yaw is not None:
                error = math.remainder(self.goal_yaw - yaw, math.tau)
                if abs(error) > 0.08:
                    self.goal_settled_at = None
                    self.state("Aligning with target heading.")
                    return 0.0, 0.0, float(np.clip(1.65 * error, -0.30, 0.30))
            if data.time - self.goal_settled_at >= 0.35:
                self.state("Walking goal reached. Standing.")
                if self.goal_only:
                    self.requested = None
            return STOP_COMMAND
        self.goal_settled_at = None
        if self.goal_stalled:
            self.state("Standing: walking stalled. Select a new goal to retry.")
            return STOP_COMMAND
        if (self.path and (len(self.path) > 1 or self.requested is None)
                and math.dist(position, self.path[0]) <= 0.20
                and (len(self.path) == 1 or self.grid.visible(position, self.path[1]))):
            self.path.pop(0)
            self.best_distance = math.inf
            if not self.path:
                self.publish_path([])
                self.visited.append(self.target)
                self.target = None
                self.scan_remaining = math.tau
                self.scan_yaw = None
                self.scan_frontier = True
                self.plan_at = 0.0

        if now >= self.plan_at:
            self.plan_at = now + PLAN_INTERVAL
            self.blockers = [(stamp, points) for stamp, points in self.blockers if now - stamp < 12.0]
            self.deferred = [(until, point) for until, point in self.deferred if now < until]
            self.grid = grid = WalkingGrid(
                self.map, (point for _, points in self.blockers for point in points), clearance=clearance_radius,
            )
            if any(not grid.visible(a, b) for a, b in pairwise([position, *self.path])):
                self.replan("The observed free path changed. Replanning.", now)
            scanning_frontier = self.requested is None and self.scan_frontier and self.scan_remaining > 0
            if not self.path and not scanning_frontier and grid.clear(grid.cell(position)):
                start = grid.cell(position)
                explored = [*self.visited, *(point for _, point in self.deferred)]
                goal = (grid.cell(self.requested) if self.requested is not None
                        else grid.frontier_goal(start, position, yaw, explored))
                if goal is not None:
                    self.path = grid.route(start, goal)
                    if self.requested is not None and grid.clear(goal):
                        if start == goal and grid.visible(position, self.requested):
                            self.path = [self.requested]
                        elif self.path:
                            previous = self.path[-2] if len(self.path) > 1 else position
                            if grid.visible(previous, self.requested):
                                self.path[-1] = self.requested
                            elif grid.visible(self.path[-1], self.requested):
                                self.path.append(self.requested)
                    if self.path:
                        self.target = self.path[-1]
                        name = "Walking goal" if self.requested is not None else "Exploring frontier"
                        self.state(f"{name} at ({self.target[0]:.2f}, {self.target[1]:.2f}) via {len(self.path)} points.")
                        self.publish_path([position, *self.path])
                        self.scan_remaining = math.tau
                        self.scan_yaw = None
                        self.scan_frontier = False
                        self.best_distance = math.inf

        if self.path:
            delta = self.path[0] - position
            distance = float(np.linalg.norm(delta))
            error = math.remainder(math.atan2(delta[1], delta[0]) - yaw, math.tau)
            if blocked and self.blockers and abs(error) < 0.24:
                # A surface beyond a reachable stopping point must not prevent arrival.
                # Compare the newest depth obstacles with the segment the robot will walk.
                offsets = self.blockers[-1][1] - position
                along = np.clip((offsets @ delta) / max(distance**2, 1e-9), 0., 1.)
                clearance = np.linalg.norm(offsets - along[:, None] * delta, axis=1)
                if np.any(clearance < clearance_radius):
                    self.replan("Obstacle detected on the walking segment. Replanning.", now)
                    self.plan_at = 0.0
                    return STOP_COMMAND
            if distance < self.best_distance - 0.07:
                self.best_distance = distance
                self.progress_at = now
            elif now - self.progress_at > 12.0:
                self.state("Walking progress stalled. Stopping.")
                if self.requested is None:
                    # A transient obstacle or missing support in the current
                    # map can stall a route without observing its frontier.
                    self.deferred.append((now + 20.0, self.target))
                else:
                    self.goal_stalled = True
                self.clear_path()
                return STOP_COMMAND
            final = len(self.path) == 1 and self.requested is not None
            speed = (min(0.23, max(0.07, 0.72 * distance)) if final
                     else min(0.30, max(0.13, 0.65 * (distance - 0.08))))
            ahead = position + min(distance, 0.25) * np.array([math.cos(yaw), math.sin(yaw)])
            forward = speed if abs(error) < 0.24 and self.grid.visible(position, ahead) else 0.0
            return forward, 0.0, float(np.clip(1.65 * error, -0.48, 0.48))

        if self.requested is not None:
            if math.dist(position, self.requested) > 0.19:
                self.state("Standing: no observed walkable route to the requested goal.")
            return STOP_COMMAND
        if self.scan_yaw is not None:
            self.scan_remaining -= max(0.0, math.remainder(yaw - self.scan_yaw, math.tau))
        self.scan_yaw = yaw
        if self.scan_remaining > 0.0:
            self.state("Scanning for reachable unexplored space.")
            return 0.0, 0.0, 0.42
        if self.deferred:
            self.state("Standing: waiting to retry blocked frontiers.")
        else:
            self.state("Standing: no reachable frontier in the observed map.")
        return STOP_COMMAND
