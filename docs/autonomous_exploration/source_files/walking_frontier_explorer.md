# Gazebo/MuJoCo running planner

[Booster_T2/tools/t2_frontier_explorer.py](../../../Booster_T2/tools/t2_frontier_explorer.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 30–66

Map and live-obstacle distance handling for simulation.

```python
  30  class WalkingGrid:
  31      def __init__(self, message, live_obstacles, *, clearance=CLEARANCE):
  32          info = message.info
  33          self.origin = np.array([info.origin.position.x, info.origin.position.y])
  34          self.resolution = info.resolution
  35          cells = np.asarray(message.data).reshape(info.height, info.width)
  36          self.shape = cells.shape
  37          solid = cells >= 50
  38          for point in live_obstacles:
  39              cell = self.cell(point)
  40              if self.contains(cell):
  41                  solid[cell] = True
  42          self.clearance = distance_transform_edt(~solid) * self.resolution if solid.any() else np.full(cells.shape, np.inf)
  43          self.free = (cells == 0) & (self.clearance >= clearance)
  44          # A frontier has unexplored space nearby and enough clearance to stop
  45          # on measured floor. The density check rejects tiny holes in the grid.
  46          unknown = cells < 0
  47          window = max(3, round(1.5 / self.resolution))
  48          near_unknown = distance_transform_edt(~unknown) * self.resolution
  49          self.frontier = self.free & (near_unknown <= 0.55) & (
  50              uniform_filter(unknown.astype(np.float32), size=window, mode="nearest") > 0.19
  51          )
  52  
  53      def cell(self, xy):
  54          column, row = np.floor((xy - self.origin) / self.resolution).astype(int)
  55          return row, column
  56  
  57      def world(self, cell):
  58          row, column = cell
  59          return self.origin + (np.array([column, row]) + 0.5) * self.resolution
  60  
  61      def contains(self, cell):
  62          row, column = cell
  63          return 0 <= row < self.shape[0] and 0 <= column < self.shape[1]
  64  
  65      def clear(self, cell):
  66          return self.contains(cell) and self.free[cell]
```

## Lines 200–216

Accept map-frame goal and clear existing planning state.

```python
 200  
 201      def request_goal(self, frame, x, y, *, manual=True, tolerance=GOAL_TOLERANCE, yaw=None):
 202          if not self.goals_enabled:
 203              return
 204          if frame != "map" or not all(map(math.isfinite, (x, y))):
 205              self.node.get_logger().warning("The walking goal must have a finite position in the map frame.")
 206              return
 207          print(f"Received walking goal at ({x:.2f}, {y:.2f}).", flush=True)
 208          if manual and self.on_manual_goal is not None:
 209              self.on_manual_goal()
 210          self.goal_settled_at = None
 211          self.goal_yaw = yaw
 212          self.goal_tolerance = tolerance
 213          self.requested = np.array([x, y])
 214          self.goal_stalled = False
 215          self.clear_path()
 216          self.plan_at = 0.0
```

## Lines 250–299

Obtain fresh camera cloud and pose observations.

```python
 250              self.cloud = message
 251  
 252      def observe(self):
 253          if self.cloud is None or self.map is None or time.monotonic() - self.cloud_received > 0.8:
 254              return None
 255          stamp = Time.from_msg(self.cloud.header.stamp, clock_type=self.node.get_clock().clock_type)
 256          now = self.node.get_clock().now()
 257          if not -0.10 <= (now - stamp).nanoseconds / 1e9 <= 0.6:
 258              return None
 259          try:
 260              estimate = self.tf.lookup_transform("map", "base_footprint", Time())
 261          except TransformException:
 262              return None
 263          pose_stamp = Time.from_msg(estimate.header.stamp, clock_type=now.clock_type)
 264          if not -0.15 <= (now - pose_stamp).nanoseconds / 1e9 <= 0.6:
 265              return None
 266          base = estimate.transform
 267          q = base.rotation
 268          yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y*q.y + q.z*q.z))
 269          position = np.array([base.translation.x, base.translation.y])
 270          if stamp == self.processed_stamp:
 271              return position, yaw, self.blocked
 272          try:
 273              camera = self.tf.lookup_transform("base_footprint", self.cloud.header.frame_id, stamp).transform
 274          except TransformException:
 275              if self.processed_stamp is None or (now - self.processed_stamp).nanoseconds > 350_000_000:
 276                  return None
 277              return position, yaw, self.blocked
 278          points = point_cloud2.read_points_numpy(self.cloud, field_names=("x", "y", "z"), skip_nans=True)
 279          q = camera.rotation
 280          xyz = camera.translation
 281          points = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(points) + [xyz.x, xyz.y, xyz.z]
 282          near = ((points[:, 0] > 0.47) & (points[:, 0] < NEAR_FIELD) & (np.abs(points[:, 1]) < 0.34)
 283                  & (points[:, 2] > 0.20) & (points[:, 2] < 1.50))
 284          obstacles = points[near]
 285          if self.grasp_geometry is not None and len(obstacles):
 286              for center, radius in self.grasp_geometry():
 287                  obstacles = obstacles[np.linalg.norm(obstacles - center, axis=1) > radius]
 288          if len(obstacles) >= 12:
 289              # Use the camera's pose at image time to add observed obstacles in map coordinates.
 290              try:
 291                  captured = self.tf.lookup_transform("map", "base_footprint", stamp).transform
 292              except TransformException:
 293                  return None
 294              q = captured.rotation
 295              xyz = captured.translation
 296              obstacles = Rotation.from_quat([q.x, q.y, q.z, q.w]).apply(obstacles) + [xyz.x, xyz.y, xyz.z]
 297              self.blockers.append((time.monotonic(), np.unique(np.round(obstacles[:, :2] * 10) / 10, axis=0)))
 298          self.processed_stamp = stamp
 299          self.blocked = len(obstacles) >= 12
```

## Lines 301–334

Process command cycle and goal arrival.

```python
 301  
 302      def command(self, data):
 303          if data.time < 2.5:
 304              return STOP_COMMAND
 305          observation = self.observe()
 306          if observation is None:
 307              self.state("Standing: waiting for fresh RGB-D and pose data.")
 308              return STOP_COMMAND
 309          if self.goal_only and self.requested is None:
 310              self.state("Standing: select a walking goal.")
 311              return STOP_COMMAND
 312          position, yaw, blocked = observation
 313          now = time.monotonic()
 314          clearance_radius = CARRY_CLEARANCE if self.grasp_geometry is not None and self.grasp_geometry() else CLEARANCE
 315          if self.requested is not None and math.dist(position, self.requested) <= self.goal_tolerance:
 316              if self.goal_settled_at is None:
 317                  self.goal_settled_at = data.time
 318                  self.clear_path()
 319              if self.goal_yaw is not None:
 320                  error = math.remainder(self.goal_yaw - yaw, math.tau)
 321                  if abs(error) > 0.08:
 322                      self.goal_settled_at = None
 323                      self.state("Aligning with target heading.")
 324                      return 0.0, 0.0, float(np.clip(1.65 * error, -0.30, 0.30))
 325              if data.time - self.goal_settled_at >= 0.35:
 326                  self.state("Walking goal reached. Standing.")
 327                  if self.goal_only:
 328                      self.requested = None
 329              return STOP_COMMAND
 330          self.goal_settled_at = None
 331          if self.goal_stalled:
 332              self.state("Standing: walking stalled. Select a new goal to retry.")
 333              return STOP_COMMAND
 334          if (self.path and (len(self.path) > 1 or self.requested is None)
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
