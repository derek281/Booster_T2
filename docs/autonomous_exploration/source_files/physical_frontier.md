# Preview and optional gated bridge forwarding

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 27–63

Constructor declares motion false by default, input geometry and ROS entities.

```python
  27  class PhysicalFrontier(Node):
  28      def __init__(self, **options):
  29          super().__init__("physical_frontier", **options)
  30          self.drive = self.declare_parameter("hardware_motion", False).value
  31          self.base = self.declare_parameter("base_frame", "base_footprint").value
  32          depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value
  33          self.clearance = self.declare_parameter("clearance_m", .45).value
  34          if not math.isfinite(self.clearance) or self.clearance < .35:
  35              raise ValueError("clearance_m must be at least 0.35 m")
  36          self.grid = None
  37          self.map_at = self.depth_at = self.permit_at = float("-inf")
  38          self.map_stamp = None
  39          self.depth_stamp = None
  40          self.route = deque()
  41          self.visited = deque(maxlen=50)
  42          self.next_plan = 0.0
  43          self.progress_at = 0.0
  44          self.progress_pose = None
  45          self.last_status = ""
  46          self.owns_motion = False
  47          self.exploration_enabled = True
  48          self.stalled = False
  49          self.tf = Buffer()
  50          self.listener = TransformListener(self.tf, self)
  51          retained = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
  52          self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained)
  53          self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data)
  54          self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1)
  55          self.coverage = self.create_publisher(Float64, f"{PREFIX}/observed_area_m2", retained)
  56          self.create_service(Trigger, f"{PREFIX}/start", self.start_exploration)
  57          self.create_service(Trigger, f"{PREFIX}/cancel", self.cancel_exploration)
  58          self.path = self.create_publisher(Path, f"{PREFIX}/path", retained)
  59          self.status = self.create_publisher(String, f"{PREFIX}/status", retained)
  60          self.preview = self.create_publisher(Twist, f"{PREFIX}/preview_cmd_vel", 1)
  61          self.motion = self.create_publisher(Twist, SDK_VELOCITY, 1) if self.drive else None
  62          self.create_timer(.1, self.tick, clock=self.get_clock())
  63  
```

## Lines 64–91

Start/cancel and short-lived permit state.

```python
  64      def start_exploration(self, _, response):
  65          if not self.exploration_enabled:
  66              self.visited.clear()
  67              self.next_plan = 0.0
  68              self.exploration_enabled = True
  69          response.success = True
  70          response.message = "Frontier exploration enabled"
  71          return response
  72  
  73      def cancel_exploration(self, _, response):
  74          self.exploration_enabled = False
  75          self.permit_at = float("-inf")
  76          self.route.clear()
  77          self.show_path(())
  78          self.stop("Exploration cancelled")
  79          response.success = True
  80          response.message = "Frontier exploration cancelled"
  81          return response
  82  
  83      def source_fresh(self, stamp, seconds):
  84          age = (self.get_clock().now() - Time.from_msg(stamp, clock_type=self.get_clock().clock_type)).nanoseconds / 1e9
  85          return 0 <= age <= seconds
  86  
  87      def permit_received(self, msg):
  88          self.permit_at = time.monotonic() if msg.data else float("-inf")
  89          if not msg.data:
  90              self.stalled = False
  91              self.progress_at = time.monotonic()
```

## Lines 93–133

Map/depth parsing, source stamps, center clear gate.

```python
  93      def map_received(self, msg):
  94          info = msg.info
  95          origin = info.origin
  96          q = origin.orientation
  97          resolution = info.resolution
  98          if (msg.header.frame_id != "map" or not math.isfinite(resolution) or resolution <= 0
  99                  or not math.isfinite(origin.position.x) or not math.isfinite(origin.position.y)
 100                  or max(abs(q.x), abs(q.y), abs(q.z)) > 1e-6 or abs(abs(q.w) - 1) > 1e-6
 101                  or not 0 < info.width * info.height <= 1_000_000
 102                  or not self.source_fresh(msg.header.stamp, 4.0)):
 103              self.grid = None
 104              return
 105          cells = np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width)
 106          self.grid = FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance)
 107          self.map_stamp = msg.header.stamp
 108          self.map_at = time.monotonic()
 109          self.coverage.publish(Float64(data=float(np.count_nonzero(cells >= 0) * resolution ** 2)))
 110  
 111      def depth_received(self, msg):
 112          self.depth_at = float("-inf")
 113          if not self.source_fresh(msg.header.stamp, .5):
 114              return
 115          dtype = {"16UC1": "u2", "32FC1": "f4"}.get(msg.encoding)
 116          if not dtype or min(msg.width, msg.height) < 16:
 117              return
 118          dtype = np.dtype((">" if msg.is_bigendian else "<") + dtype)
 119          try:
 120              depth = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data,
 121                                 strides=(msg.step, dtype.itemsize))
 122          except (ValueError, TypeError):
 123              return
 124          center = depth[msg.height // 4:msg.height * 3 // 4:4, msg.width // 4:msg.width * 3 // 4:4]
 125          valid = np.isfinite(center) & (center > 0)
 126          if np.mean(valid) < .75:
 127              return
 128          limit = 650 if msg.encoding == "16UC1" else .65
 129          if np.any(center[valid] < limit):
 130              return
 131          self.depth_stamp = msg.header.stamp
 132          self.depth_at = time.monotonic()
 133  
```

## Lines 134–165

Report state, publish preview, selectively relinquish physical output.

```python
 134      def report(self, text):
 135          if text != self.last_status:
 136              self.status.publish(String(data=text))
 137              self.last_status = text
 138  
 139      def send(self, command, allowed=False):
 140          self.preview.publish(command)
 141          if self.motion is None:
 142              return
 143          competing = self.count_publishers(SDK_VELOCITY) != 1
 144          if allowed and not competing:
 145              self.motion.publish(command)
 146              self.owns_motion = bool(command.linear.x or command.angular.z)
 147          elif self.owns_motion:
 148              self.motion.publish(Twist())
 149              self.owns_motion = False
 150  
 151      def stop(self, reason):
 152          self.progress_at = time.monotonic()
 153          self.send(Twist())
 154          self.report(reason)
 155  
 156      def show_path(self, points):
 157          path = Path()
 158          path.header.frame_id = "map"
 159          path.header.stamp = self.get_clock().now().to_msg()
 160          for x, y in points:
 161              pose = PoseStamped(header=path.header)
 162              pose.pose.position.x, pose.pose.position.y = x, y
 163              pose.pose.orientation.w = 1.0
 164              path.poses.append(pose)
 165          self.path.publish(path)
```

## Lines 167–238

Timer resolves pose, updates route and applies drive checks.

```python
 167      def tick(self):
 168          now = time.monotonic()
 169          if not self.exploration_enabled:
 170              return
 171          if self.grid is None or now - self.map_at > 3 or not self.source_fresh(self.map_stamp, 4.0):
 172              self.stop("Waiting for fresh occupancy map")
 173              return
 174          try:
 175              base = self.tf.lookup_transform("map", self.base, Time())
 176          except TransformException:
 177              self.stop("Waiting for map-to-base TF")
 178              return
 179          if not self.source_fresh(base.header.stamp, .6):
 180              self.stop("Map-to-base TF is stale")
 181              return
 182          translation, rotation = base.transform.translation, base.transform.rotation
 183          position = (translation.x, translation.y)
 184          yaw = math.atan2(2 * (rotation.w * rotation.z + rotation.x * rotation.y),
 185                           1 - 2 * (rotation.y ** 2 + rotation.z ** 2))
 186          if not all(math.isfinite(value) for value in (*position, yaw)):
 187              self.stop("Invalid base pose")
 188              return
 189          if self.route and math.dist(position, self.route[-1]) <= .20:
 190              self.visited.append(self.route[-1])
 191              self.route.clear()
 192              self.show_path(())
 193          while len(self.route) > 1 and math.dist(position, self.route[0]) < .15:
 194              self.route.popleft()
 195          if self.route:
 196              segments = zip((position, *tuple(self.route)[:-1]), self.route)
 197              if not all(self.grid.segment_clear(a, b) for a, b in segments):
 198                  self.route.clear()
 199                  self.show_path(())
 200          if not self.route and now >= self.next_plan:
 201              self.next_plan = now + 1.
 202              self.route.extend(self.grid.route(position, self.visited))
 203              self.show_path((position, *self.route) if self.route else ())
 204              self.progress_pose, self.progress_at = (*position, yaw), now
 205          if not self.route:
 206              self.stop("No reachable frontier with configured clearance")
 207              return
 208          target = self.route[0]
 209          for point in self.route:
 210              if math.dist(position, point) > .40 or not self.grid.segment_clear(position, point):
 211                  break
 212              target = point
 213          heading = math.atan2(target[1] - position[1], target[0] - position[0])
 214          error = math.remainder(heading - yaw, math.tau)
 215          command = Twist()
 216          command.angular.z = max(-.25, min(.25, error))
 217          if abs(error) < .35:
 218              command.linear.x = min(.15, math.dist(position, target))
 219          if not self.drive:
 220              self.send(command)
 221              self.report("Previewing frontier route")
 222              return
 223          if (now - self.permit_at > .45 or now - self.depth_at > .45
 224                  or not self.source_fresh(self.depth_stamp, .5)
 225                  or self.count_publishers(SDK_VELOCITY) != 1):
 226              self.progress_pose, self.progress_at = (*position, yaw), now
 227              self.stop("Waiting for permit, clear live depth, and exclusive command ownership")
 228              return
 229          px, py, last_yaw = self.progress_pose
 230          if math.dist(position, (px, py)) > .08 or abs(math.remainder(yaw - last_yaw, math.tau)) > .12:
 231              self.progress_pose, self.progress_at = (*position, yaw), now
 232          if self.stalled or now - self.progress_at > 5:
 233              self.stalled = True
 234              self.stop("Motion stalled. Release the permit before retrying.")
 235              return
 236          self.send(command, allowed=True)
 237          self.report("Following frontier route")
 238  
```

## Lines 240–250

ROS spin and cleanup.

```python
 240  def main():
 241      with rclpy.init():
 242          node = PhysicalFrontier()
 243          try:
 244              rclpy.spin(node)
 245          except (KeyboardInterrupt, ExternalShutdownException):
 246              pass
 247          finally:
 248              if rclpy.ok():
 249                  node.send(Twist())
 250              node.destroy_node()
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
