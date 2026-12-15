# Source atlas · Part 15

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_014.md) · [Next part](part_016.md)

<a id="f-d0a844374c91f7"></a>

#### 10.148 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/corridor_apriltags.py

- Package and format booster_t2_slam · python · mode depends on caller. 67 lines.
- Role Report the simulated corridor's tag36h11 landmarks seen by the RGB camera..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions CorridorAprilTags L15, main L58, __init__ L18, on_image L37.

**Original source with line numbers**

```python
    1  """Report the simulated corridor's tag36h11 landmarks seen by the RGB camera."""
    2  
    3  import json
    4  
    5  import cv2
    6  from cv_bridge import CvBridge, CvBridgeError
    7  import rclpy
    8  from rclpy.executors import ExternalShutdownException
    9  from rclpy.node import Node
   10  from rclpy.qos import qos_profile_sensor_data
   11  from sensor_msgs.msg import Image
   12  from std_msgs.msg import String
   13  
   14  
   15  class CorridorAprilTags(Node):
   16      """Detect AprilTag IDs and publish their pixel corners with the image stamp."""
   17  
   18      def __init__(self):
   19          super().__init__("corridor_apriltags")
   20          dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
   21          if hasattr(cv2.aruco, "ArucoDetector"):
   22              parameters = cv2.aruco.DetectorParameters()
   23              parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG
   24              self.detect = cv2.aruco.ArucoDetector(dictionary, parameters).detectMarkers
   25          else:
   26              parameters = cv2.aruco.DetectorParameters_create()
   27              parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG
   28              self.detect = lambda image: cv2.aruco.detectMarkers(
   29                  image, dictionary, parameters=parameters,
   30              )
   31          self.bridge = CvBridge()
   32          self.tags = self.create_publisher(String, "/booster_corridor/apriltags", 10)
   33          self.create_subscription(
   34              Image, "/boostercamera/head/rgb", self.on_image, qos_profile_sensor_data,
   35          )
   36  
   37      def on_image(self, message):
   38          """Detect tag36h11 IDs without using the Gazebo model coordinates."""
   39          try:
   40              gray = self.bridge.imgmsg_to_cv2(message, desired_encoding="mono8")
   41              corners, ids, _ = self.detect(gray)
   42          except (CvBridgeError, cv2.error) as error:
   43              self.get_logger().warning(f"AprilTag detection failed: {error}",
   44                                        throttle_duration_sec=5.0)
   45              return
   46          stamp = message.header.stamp
   47          self.tags.publish(String(data=json.dumps({
   48              "frame_id": message.header.frame_id,
   49              "stamp": {"sec": stamp.sec, "nanosec": stamp.nanosec},
   50              "family": "tag36h11",
   51              "tags": [
   52                  {"id": int(tag), "corners_px": quad.reshape(4, 2).tolist()}
   53                  for tag, quad in zip(ids.ravel() if ids is not None else (), corners)
   54              ],
   55          })))
   56  
   57  
   58  def main():
   59      """Run the optional AprilTag observer."""
   60      with rclpy.init():
   61          node = CorridorAprilTags()
   62          try:
   63              rclpy.spin(node)
   64          except (KeyboardInterrupt, ExternalShutdownException):
   65              pass
   66          finally:
   67              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Report the simulated corridor's tag36h11 landmarks seen by the RGB camera.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from cv_bridge import CvBridge, CvBridgeError | Python import | from cv_bridge import CvBridge, CvBridgeError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | class CorridorAprilTags(Node): | Class definition | Binds CorridorAprilTags with bases Node. | Class body is evaluated when the definition is reached. | CorridorAprilTags |
| 16 | """Detect AprilTag IDs and publish their pixel corners with the image stamp.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 19 | super().__init__("corridor_apriltags") | Function or method call | Applies super().__init__ to 'corridor_apriltags'. | Runs when CorridorAprilTags.__init__ reaches the expression. | super().__init__ |
| 20 | dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11) | Assignment / annotation | Updates dictionary from cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11). | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | dictionary |
| 21 | if hasattr(cv2.aruco, "ArucoDetector"): | Conditional | Checks hasattr(cv2.aruco, 'ArucoDetector'). | Only the matching branch executes in CorridorAprilTags.__init__. | Branch body |
| 22 | parameters = cv2.aruco.DetectorParameters() | Assignment / annotation | Updates parameters from cv2.aruco.DetectorParameters(). | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | parameters |
| 23 | parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG | Assignment / annotation | Updates parameters.cornerRefinementMethod from cv2.aruco.CORNER_REFINE_APRILTAG. | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | parameters.cornerRefinementMethod |
| 24 | self.detect = cv2.aruco.ArucoDetector(dictionary, parameters).detectMarkers | Assignment / annotation | Updates self.detect from cv2.aruco.ArucoDetector(dictionary, parameters).detectMarkers. | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | self.detect |
| 25 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.__init__; effects depend on adjacent lines. | Enclosing construct |
| 26 | parameters = cv2.aruco.DetectorParameters_create() | Assignment / annotation | Updates parameters from cv2.aruco.DetectorParameters_create(). | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | parameters |
| 27 | parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_APRILTAG | Assignment / annotation | Updates parameters.cornerRefinementMethod from cv2.aruco.CORNER_REFINE_APRILTAG. | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | parameters.cornerRefinementMethod |
| 28 | self.detect = lambda image: cv2.aruco.detectMarkers( | Assignment / annotation | Updates self.detect from lambda image: cv2.aruco.detectMarkers(image, dictionary, parameters=parameters). | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | self.detect |
| 29 | image, dictionary, parameters=parameters, | Statement / continuation | Contributes image, dictionary, parameters=parameters, to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in CorridorAprilTags.__init__; state changes may affect later calls. | self.bridge |
| 32 | self.tags = self.create_publisher(String, "/booster_corridor/apriltags", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, '/booster_corridor/apriltags', 10. Runs in CorridorAprilTags.__init__. | self.create_publisher |
| 33 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/boostercamera/head/rgb', self.on_image, qos_profile_sensor_data. Runs in CorridorAprilTags.__init__. | self.create_subscription |
| 34 | Image, "/boostercamera/head/rgb", self.on_image, qos_profile_sensor_data, | Statement / continuation | Contributes Image, "/boostercamera/head/rgb", self.on_image, qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def on_image(self, message): | Function definition | Binds on_image with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | on_image |
| 38 | """Detect tag36h11 IDs without using the Gazebo model coordinates.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 39 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 40 | gray = self.bridge.imgmsg_to_cv2(message, desired_encoding="mono8") | Assignment / annotation | Updates gray from self.bridge.imgmsg_to_cv2(message, desired_encoding='mono8'). | Evaluated in CorridorAprilTags.on_image; state changes may affect later calls. | gray |
| 41 | corners, ids, _ = self.detect(gray) | Assignment / annotation | Updates (corners, ids, _) from self.detect(gray). | Evaluated in CorridorAprilTags.on_image; state changes may affect later calls. | (corners, ids, _) |
| 42 | except (CvBridgeError, cv2.error) as error: | Statement / continuation | Contributes except (CvBridgeError, cv2.error) as error: to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 43 | self.get_logger().warning(f"AprilTag detection failed: {error}", | Function or method call | Applies self.get_logger().warning to f'AprilTag detection failed: {error}'. | Runs when CorridorAprilTags.on_image reaches the expression. | self.get_logger().warning |
| 44 | throttle_duration_sec=5.0) | Statement / continuation | Contributes throttle_duration_sec=5.0) to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 45 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 46 | stamp = message.header.stamp | Assignment / annotation | Updates stamp from message.header.stamp. | Evaluated in CorridorAprilTags.on_image; state changes may affect later calls. | stamp |
| 47 | self.tags.publish(String(data=json.dumps({ | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=json.dumps({'frame_id': message.header.frame_id, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, 'family': 'tag36h11', 'tags': [{'id': int(tag), 'corners_p…. Runs in CorridorAprilTags.on_image. | self.tags.publish |
| 48 | "frame_id": message.header.frame_id, | Statement / continuation | Contributes "frame_id": message.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 49 | "stamp": {"sec": stamp.sec, "nanosec": stamp.nanosec}, | Statement / continuation | Contributes "stamp": {"sec": stamp.sec, "nanosec": stamp.nanosec}, to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 50 | "family": "tag36h11", | Statement / continuation | Contributes "family": "tag36h11", to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 51 | "tags": [ | Statement / continuation | Contributes "tags": [ to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 52 | {"id": int(tag), "corners_px": quad.reshape(4, 2).tolist()} | Function or method call | Applies int to tag. | Runs when CorridorAprilTags.on_image reaches the expression. | int |
| 53 | for tag, quad in zip(ids.ravel() if ids is not None else (), corners) | Function or method call | Applies zip to ids.ravel() if ids is not None else (), corners. | Runs when CorridorAprilTags.on_image reaches the expression. | zip |
| 54 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | }))) | Statement / continuation | Contributes }))) to the surrounding expression, declaration or configuration. | Interpreted in CorridorAprilTags.on_image; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 59 | """Run the optional AprilTag observer.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 60 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 61 | node = CorridorAprilTags() | Assignment / annotation | Updates node from CorridorAprilTags(). | Evaluated in main; state changes may affect later calls. | node |
| 62 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 63 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 64 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 65 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 67 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-183ef85cb124c2"></a>

#### 10.149 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py

- Package and format booster_t2_slam · python · mode depends on caller. 57 lines.
- Role Select a reachable approach to unknown space through cleared map cells..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py](#f-6e6237778ccd4d).
- Definitions FrontierGrid L10, __init__ L11, cell L22, point L25, clear L28, segment_clear L32, route L37.

**Original source with line numbers**

```python
    1  """Select a reachable approach to unknown space through cleared map cells."""
    2  
    3  from collections import deque
    4  from math import floor, hypot
    5  
    6  import numpy as np
    7  from scipy.ndimage import distance_transform_edt
    8  
    9  
   10  class FrontierGrid:
   11      def __init__(self, cells, resolution, origin, clearance):
   12          self.resolution = resolution
   13          self.origin = origin
   14          free = cells == 0
   15          padded = np.pad(free, 1)
   16          distance = distance_transform_edt(padded)[1:-1, 1:-1] * resolution
   17          self.safe = distance > clearance
   18          unknown_distance = distance_transform_edt(cells >= 0) * resolution if np.any(cells < 0) else None
   19          self.frontiers = (self.safe & (unknown_distance <= clearance + max(.25, 2 * resolution))
   20                            if unknown_distance is not None else np.zeros_like(free))
   21  
   22      def cell(self, point):
   23          return tuple(floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin))
   24  
   25      def point(self, cell):
   26          return tuple(offset + (value + .5) * self.resolution for value, offset in zip(cell, self.origin))
   27  
   28      def clear(self, cell):
   29          x, y = cell
   30          return 0 <= y < self.safe.shape[0] and 0 <= x < self.safe.shape[1] and bool(self.safe[y, x])
   31  
   32      def segment_clear(self, start, end):
   33          steps = max(1, int(hypot(end[0] - start[0], end[1] - start[1]) / (self.resolution * .25)) + 1)
   34          return all(self.clear(self.cell(tuple(a + (b - a) * i / steps for a, b in zip(start, end))))
   35                     for i in range(steps + 1))
   36  
   37      def route(self, position, visited):
   38          start = self.cell(position)
   39          if not self.clear(start):
   40              return []
   41          parents = {start: None}
   42          queue = deque([start])
   43          while queue:
   44              x, y = cell = queue.popleft()
   45              point = self.point(cell)
   46              if (self.frontiers[y, x] and hypot(point[0] - position[0], point[1] - position[1]) >= .45
   47                      and all(hypot(point[0] - a, point[1] - b) >= .40 for a, b in visited)):
   48                  path = []
   49                  while cell != start:
   50                      path.append(self.point(cell))
   51                      cell = parents[cell]
   52                  return path[::-1]
   53              for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
   54                  if neighbor not in parents and self.clear(neighbor):
   55                      parents[neighbor] = cell
   56                      queue.append(neighbor)
   57          return []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Select a reachable approach to unknown space through cleared map cells.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from math import floor, hypot | Python import | from math import floor, hypot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from scipy.ndimage import distance_transform_edt | Python import | from scipy.ndimage import distance_transform_edt | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class FrontierGrid: | Class definition | Binds FrontierGrid with bases object. | Class body is evaluated when the definition is reached. | FrontierGrid |
| 11 | def __init__(self, cells, resolution, origin, clearance): | Function definition | Binds __init__ with arguments self, cells, resolution, origin, clearance . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 12 | self.resolution = resolution | Assignment / annotation | Updates self.resolution from resolution. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | self.resolution |
| 13 | self.origin = origin | Assignment / annotation | Updates self.origin from origin. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | self.origin |
| 14 | free = cells == 0 | Assignment / annotation | Updates free from cells == 0. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | free |
| 15 | padded = np.pad(free, 1) | Assignment / annotation | Updates padded from np.pad(free, 1). | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | padded |
| 16 | distance = distance_transform_edt(padded)[1:-1, 1:-1] * resolution | Assignment / annotation | Updates distance from distance_transform_edt(padded)[1:-1, 1:-1] * resolution. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | distance |
| 17 | self.safe = distance &gt; clearance | Assignment / annotation | Updates self.safe from distance &gt; clearance. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | self.safe |
| 18 | unknown_distance = distance_transform_edt(cells &gt;= 0) * resolution if np.any(cells &lt; 0) else None | Assignment / annotation | Updates unknown_distance from distance_transform_edt(cells &gt;= 0) * resolution if np.any(cells &lt; 0) else None. | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | unknown_distance |
| 19 | self.frontiers = (self.safe & (unknown_distance &lt;= clearance + max(.25, 2 * resolution)) | Assignment / annotation | Updates self.frontiers from self.safe & (unknown_distance &lt;= clearance + max(0.25, 2 * resolution)) if unknown_distance is not None else np.zeros_like(free). | Evaluated in FrontierGrid.__init__; state changes may affect later calls. | self.frontiers |
| 20 | if unknown_distance is not None else np.zeros_like(free)) | Function or method call | Applies np.zeros_like to free. | Runs when FrontierGrid.__init__ reaches the expression. | np.zeros_like |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def cell(self, point): | Function definition | Binds cell with arguments self, point . | Defines the callable during module or class initialization; body runs on invocation. | cell |
| 23 | return tuple(floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin)) | Return | Exits with tuple((floor((value - offset) / self.resolution) for value, offset in zip(point, self.origin))). | Control and any result return to the caller. | Caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def point(self, cell): | Function definition | Binds point with arguments self, cell . | Defines the callable during module or class initialization; body runs on invocation. | point |
| 26 | return tuple(offset + (value + .5) * self.resolution for value, offset in zip(cell, self.origin)) | Return | Exits with tuple((offset + (value + 0.5) * self.resolution for value, offset in zip(cell, self.origin))). | Control and any result return to the caller. | Caller |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def clear(self, cell): | Function definition | Binds clear with arguments self, cell . | Defines the callable during module or class initialization; body runs on invocation. | clear |
| 29 | x, y = cell | Assignment / annotation | Updates (x, y) from cell. | Evaluated in FrontierGrid.clear; state changes may affect later calls. | (x, y) |
| 30 | return 0 &lt;= y &lt; self.safe.shape[0] and 0 &lt;= x &lt; self.safe.shape[1] and bool(self.safe[y, x]) | Return | Exits with 0 &lt;= y &lt; self.safe.shape[0] and 0 &lt;= x &lt; self.safe.shape[1] and bool(self.safe[y, x]). | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def segment_clear(self, start, end): | Function definition | Binds segment_clear with arguments self, start, end . | Defines the callable during module or class initialization; body runs on invocation. | segment_clear |
| 33 | steps = max(1, int(hypot(end[0] - start[0], end[1] - start[1]) / (self.resolution * .25)) + 1) | Assignment / annotation | Updates steps from max(1, int(hypot(end[0] - start[0], end[1] - start[1]) / (self.resolution * 0.25)) + 1). | Evaluated in FrontierGrid.segment_clear; state changes may affect later calls. | steps |
| 34 | return all(self.clear(self.cell(tuple(a + (b - a) * i / steps for a, b in zip(start, end)))) | Return | Exits with all((self.clear(self.cell(tuple((a + (b - a) * i / steps for a, b in zip(start, end))))) for i in range(steps + 1))). | Control and any result return to the caller. | Caller |
| 35 | for i in range(steps + 1)) | Function or method call | Applies range to steps + 1. | Runs when FrontierGrid.segment_clear reaches the expression. | range |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def route(self, position, visited): | Function definition | Binds route with arguments self, position, visited . | Defines the callable during module or class initialization; body runs on invocation. | route |
| 38 | start = self.cell(position) | Assignment / annotation | Updates start from self.cell(position). | Evaluated in FrontierGrid.route; state changes may affect later calls. | start |
| 39 | if not self.clear(start): | Conditional | Checks not self.clear(start). | Only the matching branch executes in FrontierGrid.route. | Branch body |
| 40 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 41 | parents = {start: None} | Assignment / annotation | Updates parents from {start: None}. | Evaluated in FrontierGrid.route; state changes may affect later calls. | parents |
| 42 | queue = deque([start]) | Assignment / annotation | Updates queue from deque([start]). | Evaluated in FrontierGrid.route; state changes may affect later calls. | queue |
| 43 | while queue: | Conditional loop | Repeats while queue is true. | Runs until the guard changes or control exits. | Loop body |
| 44 | x, y = cell = queue.popleft() | Assignment / annotation | Updates (x, y), cell from queue.popleft(). | Evaluated in FrontierGrid.route; state changes may affect later calls. | (x, y), cell |
| 45 | point = self.point(cell) | Assignment / annotation | Updates point from self.point(cell). | Evaluated in FrontierGrid.route; state changes may affect later calls. | point |
| 46 | if (self.frontiers[y, x] and hypot(point[0] - position[0], point[1] - position[1]) &gt;= .45 | Conditional | Checks self.frontiers[y, x] and hypot(point[0] - position[0], point[1] - position[1]) &gt;= 0.45 and all((hypot(point[0] - a, point[1] - b) &gt;= 0.4 for a, b in visited)). | Only the matching branch executes in FrontierGrid.route. | Branch body |
| 47 | and all(hypot(point[0] - a, point[1] - b) &gt;= .40 for a, b in visited)): | Function or method call | Applies all to (hypot(point[0] - a, point[1] - b) &gt;= 0.4 for a, b in visited). | Runs when FrontierGrid.route reaches the expression. | all |
| 48 | path = [] | Assignment / annotation | Updates path from []. | Evaluated in FrontierGrid.route; state changes may affect later calls. | path |
| 49 | while cell != start: | Conditional loop | Repeats while cell != start is true. | Runs until the guard changes or control exits. | Loop body |
| 50 | path.append(self.point(cell)) | Function or method call | Applies path.append to self.point(cell). | Runs when FrontierGrid.route reaches the expression. | path.append |
| 51 | cell = parents[cell] | Assignment / annotation | Updates cell from parents[cell]. | Evaluated in FrontierGrid.route; state changes may affect later calls. | cell |
| 52 | return path[::-1] | Return | Exits with path[::-1]. | Control and any result return to the caller. | Caller |
| 53 | for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)): | Iteration | Binds neighbor for members of ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)). | Repeats the enclosed operations in FrontierGrid.route. | Loop body |
| 54 | if neighbor not in parents and self.clear(neighbor): | Conditional | Checks neighbor not in parents and self.clear(neighbor). | Only the matching branch executes in FrontierGrid.route. | Branch body |
| 55 | parents[neighbor] = cell | Assignment / annotation | Updates parents[neighbor] from cell. | Evaluated in FrontierGrid.route; state changes may affect later calls. | parents[neighbor] |
| 56 | queue.append(neighbor) | Function or method call | Applies queue.append to neighbor. | Runs when FrontierGrid.route reaches the expression. | queue.append |
| 57 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |

<a id="f-6a25057841481c"></a>

#### 10.150 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py

- Package and format booster_t2_slam · python · simulation. 112 lines.
- Role Drive a simulated camera around a closed path using Gazebo's pose service..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py](#f-cf898b0002684e).
- Definitions camera_pose L20, camera_orientation L34, camera_pose_request L47, GazeboCameraRoute L57, main L104, __init__ L58, step L71, pose_set L90.

**Original source with line numbers**

```python
    1  """Drive a simulated camera around a closed path using Gazebo's pose service."""
    2  
    3  import math
    4  
    5  import rclpy
    6  from rclpy.node import Node
    7  from ros_gz_interfaces.msg import Entity
    8  from ros_gz_interfaces.srv import SetEntityPose
    9  from rclpy.qos import DurabilityPolicy, QoSProfile
   10  from std_msgs.msg import Bool
   11  
   12  
   13  CAMERA_HEIGHT = 1.362322
   14  ROUTE_RADIUS = 1.25
   15  CAMERA_PITCH = 0.6084217732
   16  ROUTE_PERIOD = 48.0
   17  START_DELAY = 8.0
   18  
   19  
   20  def camera_pose(elapsed, *, six_dof=False):
   21      """Return the camera position and orientation for one circuit."""
   22      angle = math.tau * min(max(elapsed, 0.0), ROUTE_PERIOD) / ROUTE_PERIOD
   23      x = ROUTE_RADIUS * math.sin(angle)
   24      y = ROUTE_RADIUS * (1 - math.cos(angle))
   25  
   26      height, roll, pitch = CAMERA_HEIGHT, 0.0, CAMERA_PITCH
   27      if six_dof:
   28          height += 0.12 * math.sin(2 * angle)
   29          roll = math.radians(7) * math.sin(angle)
   30          pitch += math.radians(8) * math.sin(2 * angle)
   31      return (x, y, height), camera_orientation(angle, roll=roll, pitch=pitch)
   32  
   33  
   34  def camera_orientation(yaw, *, roll=0.0, pitch=CAMERA_PITCH):
   35      # Gazebo cameras face +X. Positive pitch rotates that direction downward.
   36      sin_roll, cos_roll = math.sin(roll / 2), math.cos(roll / 2)
   37      sin_pitch, cos_pitch = math.sin(pitch / 2), math.cos(pitch / 2)
   38      sin_yaw, cos_yaw = math.sin(yaw / 2), math.cos(yaw / 2)
   39      return (
   40          cos_yaw * cos_pitch * sin_roll - sin_yaw * sin_pitch * cos_roll,
   41          cos_yaw * sin_pitch * cos_roll + sin_yaw * cos_pitch * sin_roll,
   42          sin_yaw * cos_pitch * cos_roll - cos_yaw * sin_pitch * sin_roll,
   43          cos_yaw * cos_pitch * cos_roll + sin_yaw * sin_pitch * sin_roll,
   44      )
   45  
   46  
   47  def camera_pose_request(position, orientation):
   48      request = SetEntityPose.Request()
   49      request.entity.name = "booster_rgbd_rig"
   50      request.entity.type = Entity.MODEL
   51      request.pose.position.x, request.pose.position.y, request.pose.position.z = position
   52      pose = request.pose.orientation
   53      pose.x, pose.y, pose.z, pose.w = orientation
   54      return request
   55  
   56  
   57  class GazeboCameraRoute(Node):
   58      def __init__(self):
   59          super().__init__("gazebo_camera_route")
   60          self.six_dof = self.declare_parameter("six_dof", False).value
   61          self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")
   62          self.finished = self.create_publisher(
   63              Bool, "/booster_rgbd/mapping_complete",
   64              QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
   65          )
   66          self.finished.publish(Bool(data=False))
   67          self.started_at = None
   68          self.pending = None
   69          self.timer = self.create_timer(0.05, self.step)
   70  
   71      def step(self):
   72          if self.pending is not None or not self.client.service_is_ready():
   73              return
   74  
   75          now = self.get_clock().now()
   76          if self.started_at is None:
   77              self.started_at = now
   78  
   79          elapsed = (now - self.started_at).nanoseconds / 1e9 - START_DELAY
   80          if elapsed < 0:
   81              return
   82  
   83          position, orientation = camera_pose(elapsed, six_dof=self.six_dof)
   84          request = camera_pose_request(position, orientation)
   85          self.pending = self.client.call_async(request)
   86          self.pending.add_done_callback(self.pose_set)
   87          if elapsed >= ROUTE_PERIOD:
   88              self.timer.cancel()
   89  
   90      def pose_set(self, future):
   91          self.pending = None
   92          try:
   93              if future.result().success:
   94                  if self.timer.is_canceled():
   95                      self.finished.publish(Bool(data=True))
   96                      self.get_logger().info("Camera circuit complete.")
   97                  return
   98              self.get_logger().error("Gazebo rejected the camera pose.")
   99          except Exception as error:
  100              self.get_logger().error(f"Gazebo pose service failed: {error}")
  101          self.timer.cancel()
  102  
  103  
  104  def main():
  105      with rclpy.init():
  106          node = GazeboCameraRoute()
  107          try:
  108              rclpy.spin(node)
  109          except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  110              pass
  111          finally:
  112              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Drive a simulated camera around a closed path using Gazebo's pose service.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from ros_gz_interfaces.msg import Entity | Python import | from ros_gz_interfaces.msg import Entity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from ros_gz_interfaces.srv import SetEntityPose | Python import | from ros_gz_interfaces.srv import SetEntityPose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.qos import DurabilityPolicy, QoSProfile | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from std_msgs.msg import Bool | Python import | from std_msgs.msg import Bool | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | CAMERA_HEIGHT = 1.362322 | Assignment / annotation | Updates CAMERA_HEIGHT from 1.362322. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_HEIGHT |
| 14 | ROUTE_RADIUS = 1.25 | Assignment / annotation | Updates ROUTE_RADIUS from 1.25. | Evaluated in module / file scope; state changes may affect later calls. | ROUTE_RADIUS |
| 15 | CAMERA_PITCH = 0.6084217732 | Assignment / annotation | Updates CAMERA_PITCH from 0.6084217732. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_PITCH |
| 16 | ROUTE_PERIOD = 48.0 | Assignment / annotation | Updates ROUTE_PERIOD from 48.0. | Evaluated in module / file scope; state changes may affect later calls. | ROUTE_PERIOD |
| 17 | START_DELAY = 8.0 | Assignment / annotation | Updates START_DELAY from 8.0. | Evaluated in module / file scope; state changes may affect later calls. | START_DELAY |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def camera_pose(elapsed, *, six_dof=False): | Function definition | Binds camera_pose with arguments elapsed, *, six_dof=False . | Defines the callable during module or class initialization; body runs on invocation. | camera_pose |
| 21 | """Return the camera position and orientation for one circuit.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 22 | angle = math.tau * min(max(elapsed, 0.0), ROUTE_PERIOD) / ROUTE_PERIOD | Assignment / annotation | Updates angle from math.tau * min(max(elapsed, 0.0), ROUTE_PERIOD) / ROUTE_PERIOD. | Evaluated in camera_pose; state changes may affect later calls. | angle |
| 23 | x = ROUTE_RADIUS * math.sin(angle) | Assignment / annotation | Updates x from ROUTE_RADIUS * math.sin(angle). | Evaluated in camera_pose; state changes may affect later calls. | x |
| 24 | y = ROUTE_RADIUS * (1 - math.cos(angle)) | Assignment / annotation | Updates y from ROUTE_RADIUS * (1 - math.cos(angle)). | Evaluated in camera_pose; state changes may affect later calls. | y |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | height, roll, pitch = CAMERA_HEIGHT, 0.0, CAMERA_PITCH | Assignment / annotation | Updates (height, roll, pitch) from (CAMERA_HEIGHT, 0.0, CAMERA_PITCH). | Evaluated in camera_pose; state changes may affect later calls. | (height, roll, pitch) |
| 27 | if six_dof: | Conditional | Checks six_dof. | Only the matching branch executes in camera_pose. | Branch body |
| 28 | height += 0.12 * math.sin(2 * angle) | Assignment / annotation | Updates height from 0.12 * math.sin(2 * angle). | Evaluated in camera_pose; state changes may affect later calls. | height |
| 29 | roll = math.radians(7) * math.sin(angle) | Assignment / annotation | Updates roll from math.radians(7) * math.sin(angle). | Evaluated in camera_pose; state changes may affect later calls. | roll |
| 30 | pitch += math.radians(8) * math.sin(2 * angle) | Assignment / annotation | Updates pitch from math.radians(8) * math.sin(2 * angle). | Evaluated in camera_pose; state changes may affect later calls. | pitch |
| 31 | return (x, y, height), camera_orientation(angle, roll=roll, pitch=pitch) | Return | Exits with ((x, y, height), camera_orientation(angle, roll=roll, pitch=pitch)). | Control and any result return to the caller. | Caller |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def camera_orientation(yaw, *, roll=0.0, pitch=CAMERA_PITCH): | Function definition | Binds camera_orientation with arguments yaw, *, roll=0.0, pitch=CAMERA_PITCH . | Defines the callable during module or class initialization; body runs on invocation. | camera_orientation |
| 35 | # Gazebo cameras face +X. Positive pitch rotates that direction downward. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | sin_roll, cos_roll = math.sin(roll / 2), math.cos(roll / 2) | Assignment / annotation | Updates (sin_roll, cos_roll) from (math.sin(roll / 2), math.cos(roll / 2)). | Evaluated in camera_orientation; state changes may affect later calls. | (sin_roll, cos_roll) |
| 37 | sin_pitch, cos_pitch = math.sin(pitch / 2), math.cos(pitch / 2) | Assignment / annotation | Updates (sin_pitch, cos_pitch) from (math.sin(pitch / 2), math.cos(pitch / 2)). | Evaluated in camera_orientation; state changes may affect later calls. | (sin_pitch, cos_pitch) |
| 38 | sin_yaw, cos_yaw = math.sin(yaw / 2), math.cos(yaw / 2) | Assignment / annotation | Updates (sin_yaw, cos_yaw) from (math.sin(yaw / 2), math.cos(yaw / 2)). | Evaluated in camera_orientation; state changes may affect later calls. | (sin_yaw, cos_yaw) |
| 39 | return ( | Return | Exits with (cos_yaw * cos_pitch * sin_roll - sin_yaw * sin_pitch * cos_roll, cos_yaw * sin_pitch * cos_roll + sin_yaw * cos_pitch * sin_roll, sin_yaw * cos…. | Control and any result return to the caller. | Caller |
| 40 | cos_yaw * cos_pitch * sin_roll - sin_yaw * sin_pitch * cos_roll, | Statement / continuation | Contributes cos_yaw * cos_pitch * sin_roll - sin_yaw * sin_pitch * cos_roll, to the surrounding expression, declaration or configuration. | Interpreted in camera_orientation; effects depend on adjacent lines. | Enclosing construct |
| 41 | cos_yaw * sin_pitch * cos_roll + sin_yaw * cos_pitch * sin_roll, | Statement / continuation | Contributes cos_yaw * sin_pitch * cos_roll + sin_yaw * cos_pitch * sin_roll, to the surrounding expression, declaration or configuration. | Interpreted in camera_orientation; effects depend on adjacent lines. | Enclosing construct |
| 42 | sin_yaw * cos_pitch * cos_roll - cos_yaw * sin_pitch * sin_roll, | Statement / continuation | Contributes sin_yaw * cos_pitch * cos_roll - cos_yaw * sin_pitch * sin_roll, to the surrounding expression, declaration or configuration. | Interpreted in camera_orientation; effects depend on adjacent lines. | Enclosing construct |
| 43 | cos_yaw * cos_pitch * cos_roll + sin_yaw * sin_pitch * sin_roll, | Statement / continuation | Contributes cos_yaw * cos_pitch * cos_roll + sin_yaw * sin_pitch * sin_roll, to the surrounding expression, declaration or configuration. | Interpreted in camera_orientation; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def camera_pose_request(position, orientation): | Function definition | Binds camera_pose_request with arguments position, orientation . | Defines the callable during module or class initialization; body runs on invocation. | camera_pose_request |
| 48 | request = SetEntityPose.Request() | Assignment / annotation | Updates request from SetEntityPose.Request(). | Evaluated in camera_pose_request; state changes may affect later calls. | request |
| 49 | request.entity.name = "booster_rgbd_rig" | Assignment / annotation | Updates request.entity.name from 'booster_rgbd_rig'. | Evaluated in camera_pose_request; state changes may affect later calls. | request.entity.name |
| 50 | request.entity.type = Entity.MODEL | Assignment / annotation | Updates request.entity.type from Entity.MODEL. | Evaluated in camera_pose_request; state changes may affect later calls. | request.entity.type |
| 51 | request.pose.position.x, request.pose.position.y, request.pose.position.z = position | Assignment / annotation | Updates (request.pose.position.x, request.pose.position.y, request.pose.position.z) from position. | Evaluated in camera_pose_request; state changes may affect later calls. | (request.pose.position.x, request.pose.position.y, request.pose.position.z) |
| 52 | pose = request.pose.orientation | Assignment / annotation | Updates pose from request.pose.orientation. | Evaluated in camera_pose_request; state changes may affect later calls. | pose |
| 53 | pose.x, pose.y, pose.z, pose.w = orientation | Assignment / annotation | Updates (pose.x, pose.y, pose.z, pose.w) from orientation. | Evaluated in camera_pose_request; state changes may affect later calls. | (pose.x, pose.y, pose.z, pose.w) |
| 54 | return request | Return | Exits with request. | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | class GazeboCameraRoute(Node): | Class definition | Binds GazeboCameraRoute with bases Node. | Class body is evaluated when the definition is reached. | GazeboCameraRoute |
| 58 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 59 | super().__init__("gazebo_camera_route") | Function or method call | Applies super().__init__ to 'gazebo_camera_route'. | Runs when GazeboCameraRoute.__init__ reaches the expression. | super().__init__ |
| 60 | self.six_dof = self.declare_parameter("six_dof", False).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'six_dof', False. Runs in GazeboCameraRoute.__init__. | self.declare_parameter |
| 61 | self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose") | Service client creation | Configures a typed request endpoint; a later call sends traffic. | SetEntityPose, '/world/booster_rgbd/set_pose'. Runs in GazeboCameraRoute.__init__. | self.create_client |
| 62 | self.finished = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Bool, '/booster_rgbd/mapping_complete', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in GazeboCameraRoute.__init__. | self.create_publisher |
| 63 | Bool, "/booster_rgbd/mapping_complete", | Statement / continuation | Contributes Bool, "/booster_rgbd/mapping_complete", to the surrounding expression, declaration or configuration. | Interpreted in GazeboCameraRoute.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when GazeboCameraRoute.__init__ reaches the expression. | QoSProfile |
| 65 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | self.finished.publish(Bool(data=False)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Bool(data=False). Runs in GazeboCameraRoute.__init__. | self.finished.publish |
| 67 | self.started_at = None | Assignment / annotation | Updates self.started_at from None. | Evaluated in GazeboCameraRoute.__init__; state changes may affect later calls. | self.started_at |
| 68 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in GazeboCameraRoute.__init__; state changes may affect later calls. | self.pending |
| 69 | self.timer = self.create_timer(0.05, self.step) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.05, self.step. Runs in GazeboCameraRoute.__init__. | self.create_timer |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def step(self): | Function definition | Binds step with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 72 | if self.pending is not None or not self.client.service_is_ready(): | Conditional | Checks self.pending is not None or not self.client.service_is_ready(). | Only the matching branch executes in GazeboCameraRoute.step. | Branch body |
| 73 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | now = self.get_clock().now() | Assignment / annotation | Updates now from self.get_clock().now(). | Evaluated in GazeboCameraRoute.step; state changes may affect later calls. | now |
| 76 | if self.started_at is None: | Conditional | Checks self.started_at is None. | Only the matching branch executes in GazeboCameraRoute.step. | Branch body |
| 77 | self.started_at = now | Assignment / annotation | Updates self.started_at from now. | Evaluated in GazeboCameraRoute.step; state changes may affect later calls. | self.started_at |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | elapsed = (now - self.started_at).nanoseconds / 1e9 - START_DELAY | Assignment / annotation | Updates elapsed from (now - self.started_at).nanoseconds / 1000000000.0 - START_DELAY. | Evaluated in GazeboCameraRoute.step; state changes may affect later calls. | elapsed |
| 80 | if elapsed &lt; 0: | Conditional | Checks elapsed &lt; 0. | Only the matching branch executes in GazeboCameraRoute.step. | Branch body |
| 81 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | position, orientation = camera_pose(elapsed, six_dof=self.six_dof) | Assignment / annotation | Updates (position, orientation) from camera_pose(elapsed, six_dof=self.six_dof). | Evaluated in GazeboCameraRoute.step; state changes may affect later calls. | (position, orientation) |
| 84 | request = camera_pose_request(position, orientation) | Assignment / annotation | Updates request from camera_pose_request(position, orientation). | Evaluated in GazeboCameraRoute.step; state changes may affect later calls. | request |
| 85 | self.pending = self.client.call_async(request) | API call | Invokes self.client.call_async with the resolved arguments. | request. Runs in GazeboCameraRoute.step. | self.client.call_async |
| 86 | self.pending.add_done_callback(self.pose_set) | Future callback registration | Schedules the handler when the asynchronous operation finishes. | self.pose_set. Runs in GazeboCameraRoute.step. | self.pending.add_done_callback |
| 87 | if elapsed &gt;= ROUTE_PERIOD: | Conditional | Checks elapsed &gt;= ROUTE_PERIOD. | Only the matching branch executes in GazeboCameraRoute.step. | Branch body |
| 88 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when GazeboCameraRoute.step reaches the expression. | self.timer.cancel |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def pose_set(self, future): | Function definition | Binds pose_set with arguments self, future . | Defines the callable during module or class initialization; body runs on invocation. | pose_set |
| 91 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in GazeboCameraRoute.pose_set; state changes may affect later calls. | self.pending |
| 92 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in GazeboCameraRoute.pose_set; effects depend on adjacent lines. | Enclosing construct |
| 93 | if future.result().success: | Conditional | Checks future.result().success. | Only the matching branch executes in GazeboCameraRoute.pose_set. | Branch body |
| 94 | if self.timer.is_canceled(): | Conditional | Checks self.timer.is_canceled(). | Only the matching branch executes in GazeboCameraRoute.pose_set. | Branch body |
| 95 | self.finished.publish(Bool(data=True)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Bool(data=True). Runs in GazeboCameraRoute.pose_set. | self.finished.publish |
| 96 | self.get_logger().info("Camera circuit complete.") | Function or method call | Applies self.get_logger().info to 'Camera circuit complete.'. | Runs when GazeboCameraRoute.pose_set reaches the expression. | self.get_logger().info |
| 97 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 98 | self.get_logger().error("Gazebo rejected the camera pose.") | Function or method call | Applies self.get_logger().error to 'Gazebo rejected the camera pose.'. | Runs when GazeboCameraRoute.pose_set reaches the expression. | self.get_logger().error |
| 99 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in GazeboCameraRoute.pose_set; effects depend on adjacent lines. | Enclosing construct |
| 100 | self.get_logger().error(f"Gazebo pose service failed: {error}") | Function or method call | Applies self.get_logger().error to f'Gazebo pose service failed: {error}'. | Runs when GazeboCameraRoute.pose_set reaches the expression. | self.get_logger().error |
| 101 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when GazeboCameraRoute.pose_set reaches the expression. | self.timer.cancel |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 105 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 106 | node = GazeboCameraRoute() | Assignment / annotation | Updates node from GazeboCameraRoute(). | Evaluated in main; state changes may affect later calls. | node |
| 107 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 108 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 109 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 110 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 112 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-198131fb9bc71d"></a>

#### 10.151 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py

- Package and format booster_t2_slam · python · simulation. 182 lines.
- Role Map one corridor circuit, then ask Nav2 for a new route in the SLAM frame..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py](#f-cf898b0002684e).
- Referenced by No incoming static filename match.
- Definitions CorridorMission L27, main L173, __init__ L30, on_truth L66, on_grid L73, age L77, map_pose L82, step L90, send_demo_goal L146.

**Original source with line numbers**

```python
    1  """Map one corridor circuit, then ask Nav2 for a new route in the SLAM frame."""
    2  
    3  from collections import deque
    4  import math
    5  
    6  from geometry_msgs.msg import PoseStamped, Twist
    7  from nav_msgs.msg import OccupancyGrid
    8  import rclpy
    9  from rclpy.executors import ExternalShutdownException
   10  from rclpy.node import Node
   11  from rclpy.parameter import Parameter
   12  from rclpy.qos import DurabilityPolicy, QoSProfile
   13  from rclpy.time import Time
   14  from std_msgs.msg import Bool
   15  from tf2_msgs.msg import TFMessage
   16  from tf2_ros import Buffer, TransformException, TransformListener
   17  
   18  from .gazebo_path_follower import clear_cell, yaw_of
   19  
   20  
   21  SURVEY_TOLERANCE = 0.085
   22  INSPECTION_SECONDS = 2.0
   23  SURVEY_SPEED = 0.65
   24  SURVEY_TURN_SPEED = 0.82
   25  
   26  
   27  class CorridorMission(Node):
   28      """Drive the simulated scouting circuit and hand over to map-based navigation."""
   29  
   30      def __init__(self):
   31          super().__init__("gazebo_corridor_mission")
   32          self.auto_navigate = self.declare_parameter("auto_navigate", True).value
   33          coordinates = self.declare_parameter(
   34              "survey_waypoints", Parameter.Type.DOUBLE_ARRAY,
   35          ).value
   36          stations = self.declare_parameter("inspection_indices", Parameter.Type.INTEGER_ARRAY).value
   37          names = self.declare_parameter("inspection_names", Parameter.Type.STRING_ARRAY).value
   38          self.goal_index = self.declare_parameter("navigation_goal_index", -1).value
   39          if not coordinates or len(coordinates) % 2:
   40              raise ValueError("Survey waypoints must contain x/y pairs.")
   41          waypoint_count = len(coordinates) // 2
   42          if len(names) != len(stations) or any(
   43              not 0 <= index < waypoint_count for index in (*stations, self.goal_index)
   44          ):
   45              raise ValueError("Survey inspection and navigation indices must reference waypoints.")
   46          self.route = deque(enumerate(zip(coordinates[::2], coordinates[1::2], strict=True)))
   47          self.inspections = dict(zip(stations, names, strict=True))
   48          self.inspection_until = None
   49          self.truth = None
   50          self.grid = None
   51          self.goal = None
   52          self.finish_time = None
   53          self.tf = Buffer(node=self)
   54          self.listener = TransformListener(self.tf, self)
   55          self.finished = self.create_publisher(
   56              Bool, "/booster_rgbd/mapping_complete",
   57              QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
   58          )
   59          self.finished.publish(Bool(data=False))
   60          self.commands = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)
   61          self.goals = self.create_publisher(PoseStamped, "/goal_pose", 10)
   62          self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.on_truth, 10)
   63          self.create_subscription(OccupancyGrid, "/global_costmap/costmap", self.on_grid, 10)
   64          self.timer = self.create_timer(0.1, self.step)
   65  
   66      def on_truth(self, message):
   67          """Keep only the simulated reference pose of the mobile cart."""
   68          for transform in message.transforms:
   69              if transform.child_frame_id == "booster_rgbd_rig":
   70                  self.truth = transform
   71                  break
   72  
   73      def on_grid(self, grid):
   74          """Keep Nav2's latest inflated occupancy grid for the demo goal."""
   75          self.grid = grid
   76  
   77      def age(self, stamp):
   78          """Return the age of a stamped input in simulation seconds."""
   79          stamp = Time.from_msg(stamp, clock_type=self.get_clock().clock_type)
   80          return (self.get_clock().now() - stamp).nanoseconds / 1e9
   81  
   82      def map_pose(self):
   83          """Read the independent RGB-D pose for recording a navigation target."""
   84          try:
   85              estimate = self.tf.lookup_transform("map", "base_footprint", Time())
   86          except TransformException:
   87              return None
   88          return estimate if 0.0 <= self.age(estimate.header.stamp) <= 1.0 else None
   89  
   90      def step(self):
   91          """Drive the preselected survey, park, and hand over once the map is ready."""
   92          if self.finish_time is not None:
   93              self.send_demo_goal()
   94              return
   95          if self.inspection_until is not None:
   96              if self.get_clock().now().nanoseconds < self.inspection_until:
   97                  self.commands.publish(Twist())
   98                  return
   99              self.inspection_until = None
  100          if self.truth is None or not 0.0 <= self.age(self.truth.header.stamp) <= 1.0:
  101              self.commands.publish(Twist())
  102              return
  103          estimate = self.map_pose()
  104          if self.route and self.route[0][0] == 0 and estimate is None:
  105              return
  106  
  107          pose = self.truth.transform
  108          heading = yaw_of(pose.rotation)
  109          command = Twist()
  110          if self.route:
  111              index, target = self.route[0]
  112              dx = target[0] - pose.translation.x
  113              dy = target[1] - pose.translation.y
  114              distance = math.hypot(dx, dy)
  115              if distance <= SURVEY_TOLERANCE:
  116                  self.route.popleft()
  117                  if index == self.goal_index and estimate is not None:
  118                      self.goal = PoseStamped()
  119                      self.goal.header.frame_id = "map"
  120                      location = self.goal.pose.position
  121                      location.x = estimate.transform.translation.x
  122                      location.y = estimate.transform.translation.y
  123                      self.goal.pose.orientation.w = 1.0
  124                  self.get_logger().info(f"Survey waypoint reached at ({target[0]}, {target[1]}).")
  125                  if index in self.inspections:
  126                      now = self.get_clock().now().nanoseconds
  127                      self.inspection_until = now + int(INSPECTION_SECONDS * 1e9)
  128                      self.get_logger().info(f"Inspecting survey station: {self.inspections[index]}.")
  129                  self.commands.publish(command)
  130                  return
  131              error = math.remainder(math.atan2(dy, dx) - heading, math.tau)
  132              command.angular.z = max(-SURVEY_TURN_SPEED, min(SURVEY_TURN_SPEED, 1.8 * error))
  133              if abs(error) < 0.22:
  134                  command.linear.x = min(SURVEY_SPEED, max(0.08, distance))
  135          else:
  136              error = math.remainder(-heading, math.tau)
  137              if abs(error) < 0.10:
  138                  self.commands.publish(command)
  139                  self.finish_time = self.get_clock().now()
  140                  self.finished.publish(Bool(data=True))
  141                  self.get_logger().info("Corridor survey complete. Nav2 may take over.")
  142                  return
  143              command.angular.z = max(-0.47, min(0.47, 1.8 * error))
  144          self.commands.publish(command)
  145  
  146      def send_demo_goal(self):
  147          """Submit a measured destination on the Nav2 costmap after the survey."""
  148          if not self.auto_navigate or self.goal is None:
  149              if self.auto_navigate:
  150                  self.get_logger().warning(
  151                      "No SLAM pose was recorded at the far corner. Set a goal in RViz.",
  152                  )
  153              self.timer.cancel()
  154              return
  155          now = self.get_clock().now()
  156          elapsed = (now - self.finish_time).nanoseconds / 1e9
  157          location = self.goal.pose.position
  158          if (
  159              elapsed >= 2.0 and self.grid is not None and self.grid.header.frame_id == "map"
  160              and 0.0 <= self.age(self.grid.header.stamp) <= 2.5
  161              and clear_cell(self.grid, location.x, location.y)
  162              and self.goals.get_subscription_count() > 0 and self.map_pose() is not None
  163          ):
  164              self.goal.header.stamp = now.to_msg()
  165              self.goals.publish(self.goal)
  166              self.timer.cancel()
  167              self.get_logger().info("Requested a Nav2 route to the mapped far corner.")
  168          elif elapsed >= 15.0:
  169              self.timer.cancel()
  170              self.get_logger().warning("No clear automatic destination. Set a goal in RViz.")
  171  
  172  
  173  def main():
  174      """Run the initial virtual corridor mission."""
  175      with rclpy.init():
  176          node = CorridorMission()
  177          try:
  178              rclpy.spin(node)
  179          except (KeyboardInterrupt, ExternalShutdownException):
  180              pass
  181          finally:
  182              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Map one corridor circuit, then ask Nav2 for a new route in the SLAM frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from geometry_msgs.msg import PoseStamped, Twist | Python import | from geometry_msgs.msg import PoseStamped, Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from nav_msgs.msg import OccupancyGrid | Python import | from nav_msgs.msg import OccupancyGrid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.parameter import Parameter | Python import | from rclpy.parameter import Parameter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.qos import DurabilityPolicy, QoSProfile | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from std_msgs.msg import Bool | Python import | from std_msgs.msg import Bool | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from .gazebo_path_follower import clear_cell, yaw_of | Python import | from .gazebo_path_follower import clear_cell, yaw_of | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | SURVEY_TOLERANCE = 0.085 | Assignment / annotation | Updates SURVEY_TOLERANCE from 0.085. | Evaluated in module / file scope; state changes may affect later calls. | SURVEY_TOLERANCE |
| 22 | INSPECTION_SECONDS = 2.0 | Assignment / annotation | Updates INSPECTION_SECONDS from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | INSPECTION_SECONDS |
| 23 | SURVEY_SPEED = 0.65 | Assignment / annotation | Updates SURVEY_SPEED from 0.65. | Evaluated in module / file scope; state changes may affect later calls. | SURVEY_SPEED |
| 24 | SURVEY_TURN_SPEED = 0.82 | Assignment / annotation | Updates SURVEY_TURN_SPEED from 0.82. | Evaluated in module / file scope; state changes may affect later calls. | SURVEY_TURN_SPEED |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | class CorridorMission(Node): | Class definition | Binds CorridorMission with bases Node. | Class body is evaluated when the definition is reached. | CorridorMission |
| 28 | """Drive the simulated scouting circuit and hand over to map-based navigation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 31 | super().__init__("gazebo_corridor_mission") | Function or method call | Applies super().__init__ to 'gazebo_corridor_mission'. | Runs when CorridorMission.__init__ reaches the expression. | super().__init__ |
| 32 | self.auto_navigate = self.declare_parameter("auto_navigate", True).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'auto_navigate', True. Runs in CorridorMission.__init__. | self.declare_parameter |
| 33 | coordinates = self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'survey_waypoints', Parameter.Type.DOUBLE_ARRAY. Runs in CorridorMission.__init__. | self.declare_parameter |
| 34 | "survey_waypoints", Parameter.Type.DOUBLE_ARRAY, | Statement / continuation | Contributes "survey_waypoints", Parameter.Type.DOUBLE_ARRAY, to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.__init__; effects depend on adjacent lines. | Enclosing construct |
| 36 | stations = self.declare_parameter("inspection_indices", Parameter.Type.INTEGER_ARRAY).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'inspection_indices', Parameter.Type.INTEGER_ARRAY. Runs in CorridorMission.__init__. | self.declare_parameter |
| 37 | names = self.declare_parameter("inspection_names", Parameter.Type.STRING_ARRAY).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'inspection_names', Parameter.Type.STRING_ARRAY. Runs in CorridorMission.__init__. | self.declare_parameter |
| 38 | self.goal_index = self.declare_parameter("navigation_goal_index", -1).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'navigation_goal_index', -1. Runs in CorridorMission.__init__. | self.declare_parameter |
| 39 | if not coordinates or len(coordinates) % 2: | Conditional | Checks not coordinates or len(coordinates) % 2. | Only the matching branch executes in CorridorMission.__init__. | Branch body |
| 40 | raise ValueError("Survey waypoints must contain x/y pairs.") | Exception | Raises ValueError('Survey waypoints must contain x/y pairs.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 41 | waypoint_count = len(coordinates) // 2 | Assignment / annotation | Updates waypoint_count from len(coordinates) // 2. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | waypoint_count |
| 42 | if len(names) != len(stations) or any( | Conditional | Checks len(names) != len(stations) or any((not 0 &lt;= index &lt; waypoint_count for index in (*stations, self.goal_index))). | Only the matching branch executes in CorridorMission.__init__. | Branch body |
| 43 | not 0 &lt;= index &lt; waypoint_count for index in (*stations, self.goal_index) | Statement / continuation | Contributes not 0 &lt;= index &lt; waypoint_count for index in (*stations, self.goal_index) to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.__init__; effects depend on adjacent lines. | Enclosing construct |
| 44 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.__init__; effects depend on adjacent lines. | Enclosing construct |
| 45 | raise ValueError("Survey inspection and navigation indices must reference waypoints.") | Exception | Raises ValueError('Survey inspection and navigation indices must reference waypoints.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 46 | self.route = deque(enumerate(zip(coordinates[::2], coordinates[1::2], strict=True))) | Assignment / annotation | Updates self.route from deque(enumerate(zip(coordinates[::2], coordinates[1::2], strict=True))). | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.route |
| 47 | self.inspections = dict(zip(stations, names, strict=True)) | Assignment / annotation | Updates self.inspections from dict(zip(stations, names, strict=True)). | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.inspections |
| 48 | self.inspection_until = None | Assignment / annotation | Updates self.inspection_until from None. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.inspection_until |
| 49 | self.truth = None | Assignment / annotation | Updates self.truth from None. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.truth |
| 50 | self.grid = None | Assignment / annotation | Updates self.grid from None. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.grid |
| 51 | self.goal = None | Assignment / annotation | Updates self.goal from None. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.goal |
| 52 | self.finish_time = None | Assignment / annotation | Updates self.finish_time from None. | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.finish_time |
| 53 | self.tf = Buffer(node=self) | Assignment / annotation | Updates self.tf from Buffer(node=self). | Evaluated in CorridorMission.__init__; state changes may affect later calls. | self.tf |
| 54 | self.listener = TransformListener(self.tf, self) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.tf, self. Runs in CorridorMission.__init__. | TransformListener |
| 55 | self.finished = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Bool, '/booster_rgbd/mapping_complete', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in CorridorMission.__init__. | self.create_publisher |
| 56 | Bool, "/booster_rgbd/mapping_complete", | Statement / continuation | Contributes Bool, "/booster_rgbd/mapping_complete", to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when CorridorMission.__init__ reaches the expression. | QoSProfile |
| 58 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | self.finished.publish(Bool(data=False)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Bool(data=False). Runs in CorridorMission.__init__. | self.finished.publish |
| 60 | self.commands = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, '/booster_corridor/cmd_vel', 10. Runs in CorridorMission.__init__. | self.create_publisher |
| 61 | self.goals = self.create_publisher(PoseStamped, "/goal_pose", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | PoseStamped, '/goal_pose', 10. Runs in CorridorMission.__init__. | self.create_publisher |
| 62 | self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.on_truth, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/booster_rgbd/ground_truth', self.on_truth, 10. Runs in CorridorMission.__init__. | self.create_subscription |
| 63 | self.create_subscription(OccupancyGrid, "/global_costmap/costmap", self.on_grid, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OccupancyGrid, '/global_costmap/costmap', self.on_grid, 10. Runs in CorridorMission.__init__. | self.create_subscription |
| 64 | self.timer = self.create_timer(0.1, self.step) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.1, self.step. Runs in CorridorMission.__init__. | self.create_timer |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def on_truth(self, message): | Function definition | Binds on_truth with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | on_truth |
| 67 | """Keep only the simulated reference pose of the mobile cart.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 | for transform in message.transforms: | Iteration | Binds transform for members of message.transforms. | Repeats the enclosed operations in CorridorMission.on_truth. | Loop body |
| 69 | if transform.child_frame_id == "booster_rgbd_rig": | Conditional | Checks transform.child_frame_id == 'booster_rgbd_rig'. | Only the matching branch executes in CorridorMission.on_truth. | Branch body |
| 70 | self.truth = transform | Assignment / annotation | Updates self.truth from transform. | Evaluated in CorridorMission.on_truth; state changes may affect later calls. | self.truth |
| 71 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.on_truth; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def on_grid(self, grid): | Function definition | Binds on_grid with arguments self, grid . | Defines the callable during module or class initialization; body runs on invocation. | on_grid |
| 74 | """Keep Nav2's latest inflated occupancy grid for the demo goal.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 75 | self.grid = grid | Assignment / annotation | Updates self.grid from grid. | Evaluated in CorridorMission.on_grid; state changes may affect later calls. | self.grid |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def age(self, stamp): | Function definition | Binds age with arguments self, stamp . | Defines the callable during module or class initialization; body runs on invocation. | age |
| 78 | """Return the age of a stamped input in simulation seconds.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 79 | stamp = Time.from_msg(stamp, clock_type=self.get_clock().clock_type) | Assignment / annotation | Updates stamp from Time.from_msg(stamp, clock_type=self.get_clock().clock_type). | Evaluated in CorridorMission.age; state changes may affect later calls. | stamp |
| 80 | return (self.get_clock().now() - stamp).nanoseconds / 1e9 | Return | Exits with (self.get_clock().now() - stamp).nanoseconds / 1000000000.0. | Control and any result return to the caller. | Caller |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | def map_pose(self): | Function definition | Binds map_pose with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | map_pose |
| 83 | """Read the independent RGB-D pose for recording a navigation target.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 84 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.map_pose; effects depend on adjacent lines. | Enclosing construct |
| 85 | estimate = self.tf.lookup_transform("map", "base_footprint", Time()) | Assignment / annotation | Updates estimate from self.tf.lookup_transform('map', 'base_footprint', Time()). | Evaluated in CorridorMission.map_pose; state changes may affect later calls. | estimate |
| 86 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.map_pose; effects depend on adjacent lines. | Enclosing construct |
| 87 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 88 | return estimate if 0.0 &lt;= self.age(estimate.header.stamp) &lt;= 1.0 else None | Return | Exits with estimate if 0.0 &lt;= self.age(estimate.header.stamp) &lt;= 1.0 else None. | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def step(self): | Function definition | Binds step with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 91 | """Drive the preselected survey, park, and hand over once the map is ready.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 | if self.finish_time is not None: | Conditional | Checks self.finish_time is not None. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 93 | self.send_demo_goal() | Function or method call | Applies self.send_demo_goal to the configured arguments. | Runs when CorridorMission.step reaches the expression. | self.send_demo_goal |
| 94 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 95 | if self.inspection_until is not None: | Conditional | Checks self.inspection_until is not None. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 96 | if self.get_clock().now().nanoseconds &lt; self.inspection_until: | Conditional | Checks self.get_clock().now().nanoseconds &lt; self.inspection_until. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 97 | self.commands.publish(Twist()) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Twist(). Runs in CorridorMission.step. | self.commands.publish |
| 98 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 99 | self.inspection_until = None | Assignment / annotation | Updates self.inspection_until from None. | Evaluated in CorridorMission.step; state changes may affect later calls. | self.inspection_until |
| 100 | if self.truth is None or not 0.0 &lt;= self.age(self.truth.header.stamp) &lt;= 1.0: | Conditional | Checks self.truth is None or not 0.0 &lt;= self.age(self.truth.header.stamp) &lt;= 1.0. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 101 | self.commands.publish(Twist()) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Twist(). Runs in CorridorMission.step. | self.commands.publish |
| 102 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 103 | estimate = self.map_pose() | Assignment / annotation | Updates estimate from self.map_pose(). | Evaluated in CorridorMission.step; state changes may affect later calls. | estimate |
| 104 | if self.route and self.route[0][0] == 0 and estimate is None: | Conditional | Checks self.route and self.route[0][0] == 0 and (estimate is None). | Only the matching branch executes in CorridorMission.step. | Branch body |
| 105 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | pose = self.truth.transform | Assignment / annotation | Updates pose from self.truth.transform. | Evaluated in CorridorMission.step; state changes may affect later calls. | pose |
| 108 | heading = yaw_of(pose.rotation) | Assignment / annotation | Updates heading from yaw_of(pose.rotation). | Evaluated in CorridorMission.step; state changes may affect later calls. | heading |
| 109 | command = Twist() | Assignment / annotation | Updates command from Twist(). | Evaluated in CorridorMission.step; state changes may affect later calls. | command |
| 110 | if self.route: | Conditional | Checks self.route. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 111 | index, target = self.route[0] | Assignment / annotation | Updates (index, target) from self.route[0]. | Evaluated in CorridorMission.step; state changes may affect later calls. | (index, target) |
| 112 | dx = target[0] - pose.translation.x | Assignment / annotation | Updates dx from target[0] - pose.translation.x. | Evaluated in CorridorMission.step; state changes may affect later calls. | dx |
| 113 | dy = target[1] - pose.translation.y | Assignment / annotation | Updates dy from target[1] - pose.translation.y. | Evaluated in CorridorMission.step; state changes may affect later calls. | dy |
| 114 | distance = math.hypot(dx, dy) | Assignment / annotation | Updates distance from math.hypot(dx, dy). | Evaluated in CorridorMission.step; state changes may affect later calls. | distance |
| 115 | if distance &lt;= SURVEY_TOLERANCE: | Conditional | Checks distance &lt;= SURVEY_TOLERANCE. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 116 | self.route.popleft() | Function or method call | Applies self.route.popleft to the configured arguments. | Runs when CorridorMission.step reaches the expression. | self.route.popleft |
| 117 | if index == self.goal_index and estimate is not None: | Conditional | Checks index == self.goal_index and estimate is not None. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 118 | self.goal = PoseStamped() | Assignment / annotation | Updates self.goal from PoseStamped(). | Evaluated in CorridorMission.step; state changes may affect later calls. | self.goal |
| 119 | self.goal.header.frame_id = "map" | Assignment / annotation | Updates self.goal.header.frame_id from 'map'. | Evaluated in CorridorMission.step; state changes may affect later calls. | self.goal.header.frame_id |
| 120 | location = self.goal.pose.position | Assignment / annotation | Updates location from self.goal.pose.position. | Evaluated in CorridorMission.step; state changes may affect later calls. | location |
| 121 | location.x = estimate.transform.translation.x | Assignment / annotation | Updates location.x from estimate.transform.translation.x. | Evaluated in CorridorMission.step; state changes may affect later calls. | location.x |
| 122 | location.y = estimate.transform.translation.y | Assignment / annotation | Updates location.y from estimate.transform.translation.y. | Evaluated in CorridorMission.step; state changes may affect later calls. | location.y |
| 123 | self.goal.pose.orientation.w = 1.0 | Assignment / annotation | Updates self.goal.pose.orientation.w from 1.0. | Evaluated in CorridorMission.step; state changes may affect later calls. | self.goal.pose.orientation.w |
| 124 | self.get_logger().info(f"Survey waypoint reached at ({target[0]}, {target[1]}).") | Function or method call | Applies self.get_logger().info to f'Survey waypoint reached at ({target[0]}, {target[1]}).'. | Runs when CorridorMission.step reaches the expression. | self.get_logger().info |
| 125 | if index in self.inspections: | Conditional | Checks index in self.inspections. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 126 | now = self.get_clock().now().nanoseconds | Assignment / annotation | Updates now from self.get_clock().now().nanoseconds. | Evaluated in CorridorMission.step; state changes may affect later calls. | now |
| 127 | self.inspection_until = now + int(INSPECTION_SECONDS * 1e9) | Assignment / annotation | Updates self.inspection_until from now + int(INSPECTION_SECONDS * 1000000000.0). | Evaluated in CorridorMission.step; state changes may affect later calls. | self.inspection_until |
| 128 | self.get_logger().info(f"Inspecting survey station: {self.inspections[index]}.") | Function or method call | Applies self.get_logger().info to f'Inspecting survey station: {self.inspections[index]}.'. | Runs when CorridorMission.step reaches the expression. | self.get_logger().info |
| 129 | self.commands.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in CorridorMission.step. | self.commands.publish |
| 130 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 131 | error = math.remainder(math.atan2(dy, dx) - heading, math.tau) | Assignment / annotation | Updates error from math.remainder(math.atan2(dy, dx) - heading, math.tau). | Evaluated in CorridorMission.step; state changes may affect later calls. | error |
| 132 | command.angular.z = max(-SURVEY_TURN_SPEED, min(SURVEY_TURN_SPEED, 1.8 * error)) | Assignment / annotation | Updates command.angular.z from max(-SURVEY_TURN_SPEED, min(SURVEY_TURN_SPEED, 1.8 * error)). | Evaluated in CorridorMission.step; state changes may affect later calls. | command.angular.z |
| 133 | if abs(error) &lt; 0.22: | Conditional | Checks abs(error) &lt; 0.22. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 134 | command.linear.x = min(SURVEY_SPEED, max(0.08, distance)) | Assignment / annotation | Updates command.linear.x from min(SURVEY_SPEED, max(0.08, distance)). | Evaluated in CorridorMission.step; state changes may affect later calls. | command.linear.x |
| 135 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.step; effects depend on adjacent lines. | Enclosing construct |
| 136 | error = math.remainder(-heading, math.tau) | Assignment / annotation | Updates error from math.remainder(-heading, math.tau). | Evaluated in CorridorMission.step; state changes may affect later calls. | error |
| 137 | if abs(error) &lt; 0.10: | Conditional | Checks abs(error) &lt; 0.1. | Only the matching branch executes in CorridorMission.step. | Branch body |
| 138 | self.commands.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in CorridorMission.step. | self.commands.publish |
| 139 | self.finish_time = self.get_clock().now() | Assignment / annotation | Updates self.finish_time from self.get_clock().now(). | Evaluated in CorridorMission.step; state changes may affect later calls. | self.finish_time |
| 140 | self.finished.publish(Bool(data=True)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Bool(data=True). Runs in CorridorMission.step. | self.finished.publish |
| 141 | self.get_logger().info("Corridor survey complete. Nav2 may take over.") | Function or method call | Applies self.get_logger().info to 'Corridor survey complete. Nav2 may take over.'. | Runs when CorridorMission.step reaches the expression. | self.get_logger().info |
| 142 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 143 | command.angular.z = max(-0.47, min(0.47, 1.8 * error)) | Assignment / annotation | Updates command.angular.z from max(-0.47, min(0.47, 1.8 * error)). | Evaluated in CorridorMission.step; state changes may affect later calls. | command.angular.z |
| 144 | self.commands.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in CorridorMission.step. | self.commands.publish |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def send_demo_goal(self): | Function definition | Binds send_demo_goal with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | send_demo_goal |
| 147 | """Submit a measured destination on the Nav2 costmap after the survey.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 148 | if not self.auto_navigate or self.goal is None: | Conditional | Checks not self.auto_navigate or self.goal is None. | Only the matching branch executes in CorridorMission.send_demo_goal. | Branch body |
| 149 | if self.auto_navigate: | Conditional | Checks self.auto_navigate. | Only the matching branch executes in CorridorMission.send_demo_goal. | Branch body |
| 150 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'No SLAM pose was recorded at the far corner. Set a goal in RViz.'. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.get_logger().warning |
| 151 | "No SLAM pose was recorded at the far corner. Set a goal in RViz.", | Statement / continuation | Contributes "No SLAM pose was recorded at the far corner. Set a goal in RViz.", to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.send_demo_goal; effects depend on adjacent lines. | Enclosing construct |
| 152 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.timer.cancel |
| 154 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 155 | now = self.get_clock().now() | Assignment / annotation | Updates now from self.get_clock().now(). | Evaluated in CorridorMission.send_demo_goal; state changes may affect later calls. | now |
| 156 | elapsed = (now - self.finish_time).nanoseconds / 1e9 | Assignment / annotation | Updates elapsed from (now - self.finish_time).nanoseconds / 1000000000.0. | Evaluated in CorridorMission.send_demo_goal; state changes may affect later calls. | elapsed |
| 157 | location = self.goal.pose.position | Assignment / annotation | Updates location from self.goal.pose.position. | Evaluated in CorridorMission.send_demo_goal; state changes may affect later calls. | location |
| 158 | if ( | Conditional | Checks elapsed &gt;= 2.0 and self.grid is not None and (self.grid.header.frame_id == 'map') and (0.0 &lt;= self.age(self.grid.header.stamp) &lt;= 2.5) and clear_cell(self.grid…. | Only the matching branch executes in CorridorMission.send_demo_goal. | Branch body |
| 159 | elapsed &gt;= 2.0 and self.grid is not None and self.grid.header.frame_id == "map" | Statement / continuation | Contributes elapsed &gt;= 2.0 and self.grid is not None and self.grid.header.frame_id == "map" to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.send_demo_goal; effects depend on adjacent lines. | Enclosing construct |
| 160 | and 0.0 &lt;= self.age(self.grid.header.stamp) &lt;= 2.5 | Function or method call | Applies self.age to self.grid.header.stamp. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.age |
| 161 | and clear_cell(self.grid, location.x, location.y) | Function or method call | Applies clear_cell to self.grid, location.x, location.y. | Runs when CorridorMission.send_demo_goal reaches the expression. | clear_cell |
| 162 | and self.goals.get_subscription_count() &gt; 0 and self.map_pose() is not None | Function or method call | Applies self.goals.get_subscription_count to the configured arguments. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.goals.get_subscription_count |
| 163 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in CorridorMission.send_demo_goal; effects depend on adjacent lines. | Enclosing construct |
| 164 | self.goal.header.stamp = now.to_msg() | Assignment / annotation | Updates self.goal.header.stamp from now.to_msg(). | Evaluated in CorridorMission.send_demo_goal; state changes may affect later calls. | self.goal.header.stamp |
| 165 | self.goals.publish(self.goal) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self.goal. Runs in CorridorMission.send_demo_goal. | self.goals.publish |
| 166 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.timer.cancel |
| 167 | self.get_logger().info("Requested a Nav2 route to the mapped far corner.") | Function or method call | Applies self.get_logger().info to 'Requested a Nav2 route to the mapped far corner.'. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.get_logger().info |
| 168 | elif elapsed &gt;= 15.0: | Conditional | Checks elapsed &gt;= 15.0. | Only the matching branch executes in CorridorMission.send_demo_goal. | Branch body |
| 169 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.timer.cancel |
| 170 | self.get_logger().warning("No clear automatic destination. Set a goal in RViz.") | Function or method call | Applies self.get_logger().warning to 'No clear automatic destination. Set a goal in RViz.'. | Runs when CorridorMission.send_demo_goal reaches the expression. | self.get_logger().warning |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 174 | """Run the initial virtual corridor mission.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 176 | node = CorridorMission() | Assignment / annotation | Updates node from CorridorMission(). | Evaluated in main; state changes may affect later calls. | node |
| 177 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 178 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 179 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 180 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 182 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-df76447330a697"></a>

#### 10.152 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py

- Package and format booster_t2_slam · python · simulation. 108 lines.
- Role Combine the cart's wheel travel with simulated IMU orientation..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py](#f-cf898b0002684e).
- Referenced by No incoming static filename match.
- Definitions CorridorOdometry L18, main L100, __init__ L21, on_imu L35, on_wheels L44.

**Original source with line numbers**

```python
    1  """Combine the cart's wheel travel with simulated IMU orientation."""
    2  
    3  from math import asin, cos, isfinite, remainder, sin, tau
    4  
    5  from geometry_msgs.msg import TransformStamped
    6  from nav_msgs.msg import Odometry
    7  import rclpy
    8  from rclpy.executors import ExternalShutdownException
    9  from rclpy.node import Node
   10  from rclpy.qos import qos_profile_sensor_data
   11  from rclpy.time import Time
   12  from sensor_msgs.msg import Imu
   13  from tf2_ros import TransformBroadcaster
   14  
   15  from .gazebo_path_follower import yaw_of
   16  
   17  
   18  class CorridorOdometry(Node):
   19      """Integrate wheel travel using the IMU attitude."""
   20  
   21      def __init__(self):
   22          super().__init__("gazebo_corridor_odometry")
   23          self.six_dof = self.declare_parameter("six_dof", False).value
   24          self.imu = None
   25          self.previous = None
   26          self.reference_heading = 0.0
   27          self.position = (0.0, 0.0, 0.0)
   28          self.odom = self.create_publisher(Odometry, "/booster_corridor/odom", 10)
   29          self.tf = TransformBroadcaster(self)
   30          self.create_subscription(Imu, "/booster_corridor/imu", self.on_imu, qos_profile_sensor_data)
   31          self.create_subscription(
   32              Odometry, "/booster_corridor/wheel_odom", self.on_wheels, qos_profile_sensor_data,
   33          )
   34  
   35      def on_imu(self, msg):
   36          rotation = msg.orientation
   37          if msg.orientation_covariance[0] != -1.0 and any(
   38              (rotation.x, rotation.y, rotation.z, rotation.w)
   39          ):
   40              heading = yaw_of(rotation)
   41              if isfinite(heading):
   42                  self.imu = Time.from_msg(msg.header.stamp).nanoseconds, heading, rotation
   43  
   44      def on_wheels(self, msg):
   45          stamp = Time.from_msg(msg.header.stamp).nanoseconds
   46          if self.imu is None or abs(stamp - self.imu[0]) > 120_000_000:
   47              return
   48  
   49          raw_pose = msg.pose.pose
   50          raw_x, raw_y = raw_pose.position.x, raw_pose.position.y
   51          raw_yaw = yaw_of(raw_pose.orientation)
   52          _, sensor_heading, orientation = self.imu
   53          pitch = 0.0
   54          if self.six_dof:
   55              sine = 2 * (orientation.w * orientation.y - orientation.z * orientation.x)
   56              pitch = asin(max(-1.0, min(1.0, sine)))
   57          if self.previous is None or stamp < self.previous[0]:
   58              self.reference_heading = sensor_heading
   59              self.previous = None
   60              self.position = (0.0, 0.0, 0.0)
   61          heading = remainder(sensor_heading - self.reference_heading, tau)
   62          x, y, z = self.position
   63          if self.previous is not None:
   64              _, prev_x, prev_y, prev_raw_yaw, prev_heading, prev_pitch = self.previous
   65              raw_mid = prev_raw_yaw + remainder(raw_yaw - prev_raw_yaw, tau) / 2
   66              travel = (raw_x - prev_x) * cos(raw_mid) + (raw_y - prev_y) * sin(raw_mid)
   67              mid = prev_heading + remainder(heading - prev_heading, tau) / 2
   68              mid_pitch = (prev_pitch + pitch) / 2
   69              x += travel * cos(mid_pitch) * cos(mid)
   70              y += travel * cos(mid_pitch) * sin(mid)
   71              z -= travel * sin(mid_pitch)
   72          self.position = x, y, z
   73          self.previous = stamp, raw_x, raw_y, raw_yaw, heading, pitch
   74  
   75          msg.header.frame_id = "wheel_odom"
   76          msg.child_frame_id = "base_footprint"
   77          raw_pose.position.x, raw_pose.position.y, raw_pose.position.z = x, y, z
   78          rotation = raw_pose.orientation
   79          if self.six_dof:
   80              # Remove the initial yaw while keeping the gravity-aligned roll and pitch.
   81              half_yaw = -self.reference_heading / 2
   82              c, s = cos(half_yaw), sin(half_yaw)
   83              rotation.x = c * orientation.x - s * orientation.y
   84              rotation.y = c * orientation.y + s * orientation.x
   85              rotation.z = c * orientation.z + s * orientation.w
   86              rotation.w = c * orientation.w - s * orientation.z
   87          else:
   88              rotation.x = rotation.y = 0.0
   89              rotation.z, rotation.w = sin(heading / 2), cos(heading / 2)
   90  
   91          transform = TransformStamped(header=msg.header, child_frame_id=msg.child_frame_id)
   92          transform.transform.translation.x = x
   93          transform.transform.translation.y = y
   94          transform.transform.translation.z = z
   95          transform.transform.rotation = rotation
   96          self.tf.sendTransform(transform)
   97          self.odom.publish(msg)
   98  
   99  
  100  def main():
  101      with rclpy.init():
  102          node = CorridorOdometry()
  103          try:
  104              rclpy.spin(node)
  105          except (KeyboardInterrupt, ExternalShutdownException):
  106              pass
  107          finally:
  108              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Combine the cart's wheel travel with simulated IMU orientation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from math import asin, cos, isfinite, remainder, sin, tau | Python import | from math import asin, cos, isfinite, remainder, sin, tau | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from geometry_msgs.msg import TransformStamped | Python import | from geometry_msgs.msg import TransformStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from nav_msgs.msg import Odometry | Python import | from nav_msgs.msg import Odometry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from sensor_msgs.msg import Imu | Python import | from sensor_msgs.msg import Imu | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from tf2_ros import TransformBroadcaster | Python import | from tf2_ros import TransformBroadcaster | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from .gazebo_path_follower import yaw_of | Python import | from .gazebo_path_follower import yaw_of | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class CorridorOdometry(Node): | Class definition | Binds CorridorOdometry with bases Node. | Class body is evaluated when the definition is reached. | CorridorOdometry |
| 19 | """Integrate wheel travel using the IMU attitude.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 22 | super().__init__("gazebo_corridor_odometry") | Function or method call | Applies super().__init__ to 'gazebo_corridor_odometry'. | Runs when CorridorOdometry.__init__ reaches the expression. | super().__init__ |
| 23 | self.six_dof = self.declare_parameter("six_dof", False).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'six_dof', False. Runs in CorridorOdometry.__init__. | self.declare_parameter |
| 24 | self.imu = None | Assignment / annotation | Updates self.imu from None. | Evaluated in CorridorOdometry.__init__; state changes may affect later calls. | self.imu |
| 25 | self.previous = None | Assignment / annotation | Updates self.previous from None. | Evaluated in CorridorOdometry.__init__; state changes may affect later calls. | self.previous |
| 26 | self.reference_heading = 0.0 | Assignment / annotation | Updates self.reference_heading from 0.0. | Evaluated in CorridorOdometry.__init__; state changes may affect later calls. | self.reference_heading |
| 27 | self.position = (0.0, 0.0, 0.0) | Assignment / annotation | Updates self.position from (0.0, 0.0, 0.0). | Evaluated in CorridorOdometry.__init__; state changes may affect later calls. | self.position |
| 28 | self.odom = self.create_publisher(Odometry, "/booster_corridor/odom", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Odometry, '/booster_corridor/odom', 10. Runs in CorridorOdometry.__init__. | self.create_publisher |
| 29 | self.tf = TransformBroadcaster(self) | Dynamic TF setup | Creates a TF broadcaster. A separate send call transmits transforms. | self. Runs in CorridorOdometry.__init__. | TransformBroadcaster |
| 30 | self.create_subscription(Imu, "/booster_corridor/imu", self.on_imu, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Imu, '/booster_corridor/imu', self.on_imu, qos_profile_sensor_data. Runs in CorridorOdometry.__init__. | self.create_subscription |
| 31 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Odometry, '/booster_corridor/wheel_odom', self.on_wheels, qos_profile_sensor_data. Runs in CorridorOdometry.__init__. | self.create_subscription |
| 32 | Odometry, "/booster_corridor/wheel_odom", self.on_wheels, qos_profile_sensor_data, | Statement / continuation | Contributes Odometry, "/booster_corridor/wheel_odom", self.on_wheels, qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in CorridorOdometry.__init__; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def on_imu(self, msg): | Function definition | Binds on_imu with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | on_imu |
| 36 | rotation = msg.orientation | Assignment / annotation | Updates rotation from msg.orientation. | Evaluated in CorridorOdometry.on_imu; state changes may affect later calls. | rotation |
| 37 | if msg.orientation_covariance[0] != -1.0 and any( | Conditional | Checks msg.orientation_covariance[0] != -1.0 and any((rotation.x, rotation.y, rotation.z, rotation.w)). | Only the matching branch executes in CorridorOdometry.on_imu. | Branch body |
| 38 | (rotation.x, rotation.y, rotation.z, rotation.w) | Statement / continuation | Contributes (rotation.x, rotation.y, rotation.z, rotation.w) to the surrounding expression, declaration or configuration. | Interpreted in CorridorOdometry.on_imu; effects depend on adjacent lines. | Enclosing construct |
| 39 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in CorridorOdometry.on_imu; effects depend on adjacent lines. | Enclosing construct |
| 40 | heading = yaw_of(rotation) | Assignment / annotation | Updates heading from yaw_of(rotation). | Evaluated in CorridorOdometry.on_imu; state changes may affect later calls. | heading |
| 41 | if isfinite(heading): | Conditional | Checks isfinite(heading). | Only the matching branch executes in CorridorOdometry.on_imu. | Branch body |
| 42 | self.imu = Time.from_msg(msg.header.stamp).nanoseconds, heading, rotation | Assignment / annotation | Updates self.imu from (Time.from_msg(msg.header.stamp).nanoseconds, heading, rotation). | Evaluated in CorridorOdometry.on_imu; state changes may affect later calls. | self.imu |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def on_wheels(self, msg): | Function definition | Binds on_wheels with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | on_wheels |
| 45 | stamp = Time.from_msg(msg.header.stamp).nanoseconds | Assignment / annotation | Updates stamp from Time.from_msg(msg.header.stamp).nanoseconds. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | stamp |
| 46 | if self.imu is None or abs(stamp - self.imu[0]) &gt; 120_000_000: | Conditional | Checks self.imu is None or abs(stamp - self.imu[0]) &gt; 120000000. | Only the matching branch executes in CorridorOdometry.on_wheels. | Branch body |
| 47 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | raw_pose = msg.pose.pose | Assignment / annotation | Updates raw_pose from msg.pose.pose. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | raw_pose |
| 50 | raw_x, raw_y = raw_pose.position.x, raw_pose.position.y | Assignment / annotation | Updates (raw_x, raw_y) from (raw_pose.position.x, raw_pose.position.y). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (raw_x, raw_y) |
| 51 | raw_yaw = yaw_of(raw_pose.orientation) | Assignment / annotation | Updates raw_yaw from yaw_of(raw_pose.orientation). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | raw_yaw |
| 52 | _, sensor_heading, orientation = self.imu | Assignment / annotation | Updates (_, sensor_heading, orientation) from self.imu. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (_, sensor_heading, orientation) |
| 53 | pitch = 0.0 | Assignment / annotation | Updates pitch from 0.0. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | pitch |
| 54 | if self.six_dof: | Conditional | Checks self.six_dof. | Only the matching branch executes in CorridorOdometry.on_wheels. | Branch body |
| 55 | sine = 2 * (orientation.w * orientation.y - orientation.z * orientation.x) | Assignment / annotation | Updates sine from 2 * (orientation.w * orientation.y - orientation.z * orientation.x). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | sine |
| 56 | pitch = asin(max(-1.0, min(1.0, sine))) | Assignment / annotation | Updates pitch from asin(max(-1.0, min(1.0, sine))). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | pitch |
| 57 | if self.previous is None or stamp &lt; self.previous[0]: | Conditional | Checks self.previous is None or stamp &lt; self.previous[0]. | Only the matching branch executes in CorridorOdometry.on_wheels. | Branch body |
| 58 | self.reference_heading = sensor_heading | Assignment / annotation | Updates self.reference_heading from sensor_heading. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | self.reference_heading |
| 59 | self.previous = None | Assignment / annotation | Updates self.previous from None. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | self.previous |
| 60 | self.position = (0.0, 0.0, 0.0) | Assignment / annotation | Updates self.position from (0.0, 0.0, 0.0). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | self.position |
| 61 | heading = remainder(sensor_heading - self.reference_heading, tau) | Assignment / annotation | Updates heading from remainder(sensor_heading - self.reference_heading, tau). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | heading |
| 62 | x, y, z = self.position | Assignment / annotation | Updates (x, y, z) from self.position. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (x, y, z) |
| 63 | if self.previous is not None: | Conditional | Checks self.previous is not None. | Only the matching branch executes in CorridorOdometry.on_wheels. | Branch body |
| 64 | _, prev_x, prev_y, prev_raw_yaw, prev_heading, prev_pitch = self.previous | Assignment / annotation | Updates (_, prev_x, prev_y, prev_raw_yaw, prev_heading, prev_pitch) from self.previous. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (_, prev_x, prev_y, prev_raw_yaw, prev_heading, prev_pitch) |
| 65 | raw_mid = prev_raw_yaw + remainder(raw_yaw - prev_raw_yaw, tau) / 2 | Assignment / annotation | Updates raw_mid from prev_raw_yaw + remainder(raw_yaw - prev_raw_yaw, tau) / 2. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | raw_mid |
| 66 | travel = (raw_x - prev_x) * cos(raw_mid) + (raw_y - prev_y) * sin(raw_mid) | Assignment / annotation | Updates travel from (raw_x - prev_x) * cos(raw_mid) + (raw_y - prev_y) * sin(raw_mid). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | travel |
| 67 | mid = prev_heading + remainder(heading - prev_heading, tau) / 2 | Assignment / annotation | Updates mid from prev_heading + remainder(heading - prev_heading, tau) / 2. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | mid |
| 68 | mid_pitch = (prev_pitch + pitch) / 2 | Assignment / annotation | Updates mid_pitch from (prev_pitch + pitch) / 2. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | mid_pitch |
| 69 | x += travel * cos(mid_pitch) * cos(mid) | Assignment / annotation | Updates x from travel * cos(mid_pitch) * cos(mid). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | x |
| 70 | y += travel * cos(mid_pitch) * sin(mid) | Assignment / annotation | Updates y from travel * cos(mid_pitch) * sin(mid). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | y |
| 71 | z -= travel * sin(mid_pitch) | Assignment / annotation | Updates z from travel * sin(mid_pitch). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | z |
| 72 | self.position = x, y, z | Assignment / annotation | Updates self.position from (x, y, z). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | self.position |
| 73 | self.previous = stamp, raw_x, raw_y, raw_yaw, heading, pitch | Assignment / annotation | Updates self.previous from (stamp, raw_x, raw_y, raw_yaw, heading, pitch). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | self.previous |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | msg.header.frame_id = "wheel_odom" | Assignment / annotation | Updates msg.header.frame_id from 'wheel_odom'. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | msg.header.frame_id |
| 76 | msg.child_frame_id = "base_footprint" | Assignment / annotation | Updates msg.child_frame_id from 'base_footprint'. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | msg.child_frame_id |
| 77 | raw_pose.position.x, raw_pose.position.y, raw_pose.position.z = x, y, z | Assignment / annotation | Updates (raw_pose.position.x, raw_pose.position.y, raw_pose.position.z) from (x, y, z). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (raw_pose.position.x, raw_pose.position.y, raw_pose.position.z) |
| 78 | rotation = raw_pose.orientation | Assignment / annotation | Updates rotation from raw_pose.orientation. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation |
| 79 | if self.six_dof: | Conditional | Checks self.six_dof. | Only the matching branch executes in CorridorOdometry.on_wheels. | Branch body |
| 80 | # Remove the initial yaw while keeping the gravity-aligned roll and pitch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | half_yaw = -self.reference_heading / 2 | Assignment / annotation | Updates half_yaw from -self.reference_heading / 2. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | half_yaw |
| 82 | c, s = cos(half_yaw), sin(half_yaw) | Assignment / annotation | Updates (c, s) from (cos(half_yaw), sin(half_yaw)). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (c, s) |
| 83 | rotation.x = c * orientation.x - s * orientation.y | Assignment / annotation | Updates rotation.x from c * orientation.x - s * orientation.y. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation.x |
| 84 | rotation.y = c * orientation.y + s * orientation.x | Assignment / annotation | Updates rotation.y from c * orientation.y + s * orientation.x. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation.y |
| 85 | rotation.z = c * orientation.z + s * orientation.w | Assignment / annotation | Updates rotation.z from c * orientation.z + s * orientation.w. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation.z |
| 86 | rotation.w = c * orientation.w - s * orientation.z | Assignment / annotation | Updates rotation.w from c * orientation.w - s * orientation.z. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation.w |
| 87 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CorridorOdometry.on_wheels; effects depend on adjacent lines. | Enclosing construct |
| 88 | rotation.x = rotation.y = 0.0 | Assignment / annotation | Updates rotation.x, rotation.y from 0.0. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | rotation.x, rotation.y |
| 89 | rotation.z, rotation.w = sin(heading / 2), cos(heading / 2) | Assignment / annotation | Updates (rotation.z, rotation.w) from (sin(heading / 2), cos(heading / 2)). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | (rotation.z, rotation.w) |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | transform = TransformStamped(header=msg.header, child_frame_id=msg.child_frame_id) | Assignment / annotation | Updates transform from TransformStamped(header=msg.header, child_frame_id=msg.child_frame_id). | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | transform |
| 92 | transform.transform.translation.x = x | Assignment / annotation | Updates transform.transform.translation.x from x. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | transform.transform.translation.x |
| 93 | transform.transform.translation.y = y | Assignment / annotation | Updates transform.transform.translation.y from y. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | transform.transform.translation.y |
| 94 | transform.transform.translation.z = z | Assignment / annotation | Updates transform.transform.translation.z from z. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | transform.transform.translation.z |
| 95 | transform.transform.rotation = rotation | Assignment / annotation | Updates transform.transform.rotation from rotation. | Evaluated in CorridorOdometry.on_wheels; state changes may affect later calls. | transform.transform.rotation |
| 96 | self.tf.sendTransform(transform) | Function or method call | Applies self.tf.sendTransform to transform. | Runs when CorridorOdometry.on_wheels reaches the expression. | self.tf.sendTransform |
| 97 | self.odom.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in CorridorOdometry.on_wheels. | self.odom.publish |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 101 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 102 | node = CorridorOdometry() | Assignment / annotation | Updates node from CorridorOdometry(). | Evaluated in main; state changes may affect later calls. | node |
| 103 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 104 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 105 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 106 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 108 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-cf898b0002684e"></a>

#### 10.153 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py

- Package and format booster_t2_slam · python · simulation. 276 lines.
- Role Follow a Nav2 path with the Gazebo camera rig using the SLAM estimate..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_camera_route.py](#f-6a25057841481c).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_mission.py](#f-198131fb9bc71d), [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_corridor_odometry.py](#f-df76447330a697).
- Definitions yaw_of L33, clear_cell L40, GazeboPathFollower L53, main L268, __init__ L54, mapping_state L91, receive_grid L98, receive_truth L101, receive_path L107, cancel L133, stop L137, wait_for_inputs L144, blocked_step L156, fresh L170, step L177, pose_set L256.

**Original source with line numbers**

```python
    1  """Follow a Nav2 path with the Gazebo camera rig using the SLAM estimate."""
    2  
    3  from collections import deque
    4  import math
    5  import time
    6  
    7  from geometry_msgs.msg import PoseStamped, Twist
    8  from nav_msgs.msg import OccupancyGrid, Path
    9  import rclpy
   10  from rclpy.executors import ExternalShutdownException
   11  from rclpy.node import Node
   12  from rclpy.qos import DurabilityPolicy, QoSProfile
   13  from rclpy.time import Time
   14  from ros_gz_interfaces.srv import SetEntityPose
   15  from std_msgs.msg import Bool, Empty
   16  from tf2_msgs.msg import TFMessage
   17  from tf2_ros import Buffer, TransformException, TransformListener
   18  
   19  from .gazebo_camera_route import CAMERA_HEIGHT, camera_orientation, camera_pose_request
   20  
   21  
   22  STEP_SECONDS = 0.1
   23  LINEAR_STEP = 0.12 * STEP_SECONDS
   24  ANGULAR_STEP = 0.45 * STEP_SECONDS
   25  POSITION_TOLERANCE = 0.04
   26  MAX_POSE_AGE = 1.0
   27  MAX_COSTMAP_AGE = 2.5
   28  INPUT_RECOVERY_SECONDS = 8.0
   29  MAX_OBSTACLE_REPLANS = 2
   30  POSE_REQUEST_TIMEOUT = 2.0
   31  
   32  
   33  def yaw_of(rotation):
   34      return math.atan2(
   35          2.0 * (rotation.w * rotation.z + rotation.x * rotation.y),
   36          1.0 - 2.0 * (rotation.y ** 2 + rotation.z ** 2),
   37      )
   38  
   39  
   40  def clear_cell(grid, x, y):
   41      info = grid.info
   42      if info.resolution <= 0.0:
   43          return False
   44      origin = info.origin.position
   45      column = math.floor((x - origin.x) / info.resolution)
   46      row = math.floor((y - origin.y) / info.resolution)
   47      if not (0 <= column < info.width and 0 <= row < info.height):
   48          return False
   49      index = row * info.width + column
   50      return index < len(grid.data) and 0 <= grid.data[index] < 99
   51  
   52  
   53  class GazeboPathFollower(Node):
   54      def __init__(self):
   55          super().__init__("gazebo_path_follower")
   56          self.route_ready = not self.declare_parameter("wait_for_mapping_route", True).value
   57          self.wheel_control = self.declare_parameter("wheel_control", False).value
   58          self.waypoints = deque()
   59          self.grid = None
   60          self.truth = None
   61          self.pending = None
   62          self.request_deadline = 0.0
   63          self.paused_since = None
   64          self.goal = None
   65          self.obstacle_replans = 0
   66  
   67          self.tf = Buffer(node=self)
   68          self.listener = TransformListener(self.tf, self)
   69          self.client = None
   70          self.velocity = None
   71          self.replan = None
   72          if self.wheel_control:
   73              self.velocity = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10)
   74              self.replan = self.create_publisher(PoseStamped, "/goal_pose", 10)
   75          else:
   76              self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose")
   77              self.create_subscription(
   78                  TFMessage, "/booster_rgbd/ground_truth", self.receive_truth, 10,
   79              )
   80          self.create_subscription(Path, "/rgbd_navigation/path", self.receive_path, 10)
   81          self.create_subscription(Empty, "/rgbd_navigation/cancel", self.cancel, 10)
   82          self.create_subscription(
   83              OccupancyGrid, "/global_costmap/costmap", self.receive_grid, 10,
   84          )
   85          self.create_subscription(
   86              Bool, "/booster_rgbd/mapping_complete", self.mapping_state,
   87              QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
   88          )
   89          self.create_timer(STEP_SECONDS, self.step)
   90  
   91      def mapping_state(self, message):
   92          if not message.data and self.waypoints:
   93              self.stop("Navigation paused for the mapping circuit.")
   94          if not message.data:
   95              self.goal = None
   96          self.route_ready = message.data
   97  
   98      def receive_grid(self, message):
   99          self.grid = message
  100  
  101      def receive_truth(self, message):
  102          for transform in message.transforms:
  103              if transform.child_frame_id == "booster_rgbd_rig":
  104                  self.truth = transform
  105                  break
  106  
  107      def receive_path(self, message):
  108          if self.waypoints:
  109              self.stop("Waiting for the new route.")
  110          self.waypoints.clear()
  111          if not message.poses:
  112              return
  113          if not self.route_ready:
  114              self.get_logger().warning(
  115                  "Wait for the mapping circuit to finish, then resend the goal.",
  116              )
  117              return
  118          points = [(pose.pose.position.x, pose.pose.position.y) for pose in message.poses]
  119          if message.header.frame_id != "map" or not all(
  120              math.isfinite(value) for point in points for value in point
  121          ):
  122              self.get_logger().warning("Path must contain finite positions in the map frame.")
  123              return
  124          target = message.poses[-1].pose.position
  125          if self.goal is None or math.hypot(
  126              self.goal.pose.position.x - target.x, self.goal.pose.position.y - target.y,
  127          ) > 0.2:
  128              self.obstacle_replans = 0
  129          self.goal = message.poses[-1]
  130          self.waypoints.extend(points)
  131          self.get_logger().info("Following the planned route in Gazebo.")
  132  
  133      def cancel(self, _message):
  134          self.goal = None
  135          self.stop("Route cancelled.")
  136  
  137      def stop(self, reason):
  138          self.waypoints.clear()
  139          self.paused_since = None
  140          if self.velocity is not None and self.route_ready:
  141              self.velocity.publish(Twist())
  142          self.get_logger().info(reason)
  143  
  144      def wait_for_inputs(self, reason):
  145          if not self.wheel_control:
  146              self.stop(reason)
  147              return
  148          self.velocity.publish(Twist())
  149          now = self.get_clock().now()
  150          if self.paused_since is None:
  151              self.paused_since = now
  152              self.get_logger().warning(f"Route paused. {reason}")
  153          elif (now - self.paused_since).nanoseconds / 1e9 >= INPUT_RECOVERY_SECONDS:
  154              self.stop(f"Route stopped. {reason}")
  155  
  156      def blocked_step(self):
  157          self.stop("Route stopped because the inflated costmap blocks the next step.")
  158          if (
  159              self.replan is None or self.goal is None or not self.replan.get_subscription_count()
  160              or self.obstacle_replans >= MAX_OBSTACLE_REPLANS
  161          ):
  162              return
  163          self.obstacle_replans += 1
  164          goal = PoseStamped(pose=self.goal.pose)
  165          goal.header.frame_id = "map"
  166          goal.header.stamp = self.get_clock().now().to_msg()
  167          self.replan.publish(goal)
  168          self.get_logger().info("Requested a new Nav2 route around the obstruction.")
  169  
  170      def fresh(self, header, max_age):
  171          stamp = Time.from_msg(header.stamp, clock_type=self.get_clock().clock_type)
  172          age = (self.get_clock().now() - stamp).nanoseconds / 1e9
  173          # Sensor frames and /clock can arrive in either order within a Gazebo tick.
  174          future_tolerance = 0.02 if self.wheel_control else 0.0
  175          return -future_tolerance <= age <= max_age
  176  
  177      def step(self):
  178          if self.pending is not None:
  179              if time.monotonic() >= self.request_deadline:
  180                  pending, self.pending = self.pending, None
  181                  pending.cancel()
  182                  self.stop("Route stopped because the Gazebo pose update timed out.")
  183              return
  184          if not self.waypoints:
  185              return
  186          try:
  187              estimate = self.tf.lookup_transform("map", "base_footprint", Time())
  188          except TransformException:
  189              self.wait_for_inputs("The SLAM pose is unavailable.")
  190              return
  191          if (
  192              not self.fresh(estimate.header, MAX_POSE_AGE)
  193              or self.grid is None or self.grid.header.frame_id != "map"
  194              or not self.fresh(self.grid.header, MAX_COSTMAP_AGE)
  195              or (not self.wheel_control and (
  196                  self.truth is None or not self.fresh(self.truth.header, MAX_POSE_AGE)
  197                  or not self.client.service_is_ready()
  198              ))
  199          ):
  200              self.wait_for_inputs("Pose, costmap, or Gazebo input is unavailable.")
  201              return
  202          if self.paused_since is not None:
  203              self.paused_since = None
  204              self.get_logger().info("Route resumed with fresh inputs.")
  205  
  206          current = estimate.transform.translation
  207          tolerance = 0.13 if self.wheel_control else POSITION_TOLERANCE
  208          while self.waypoints and math.dist(
  209              self.waypoints[0], (current.x, current.y),
  210          ) <= tolerance:
  211              self.waypoints.popleft()
  212          if not self.waypoints:
  213              self.goal = None
  214              self.stop("Gazebo goal reached.")
  215              return
  216  
  217          target_x, target_y = self.waypoints[0]
  218          dx, dy = target_x - current.x, target_y - current.y
  219          heading = yaw_of(estimate.transform.rotation)
  220          angle = math.remainder(math.atan2(dy, dx) - heading, math.tau)
  221          if self.wheel_control:
  222              command = Twist()
  223              command.angular.z = max(-0.5, min(0.5, 2.0 * angle))
  224              command.linear.x = min(0.24, 1.3 * math.hypot(dx, dy)) if abs(angle) < 0.3 else 0.0
  225              horizon = 0.4
  226              turn, distance = command.angular.z * horizon, command.linear.x * horizon
  227          else:
  228              turn = max(-ANGULAR_STEP, min(ANGULAR_STEP, angle))
  229              distance = min(LINEAR_STEP, math.hypot(dx, dy)) if abs(angle) < 0.2 else 0.0
  230          next_x = current.x + distance * math.cos(heading + turn)
  231          next_y = current.y + distance * math.sin(heading + turn)
  232          swept_cells = (
  233              (current.x, current.y), (current.x, next_y),
  234              (next_x, current.y), (next_x, next_y),
  235          )
  236          if not all(clear_cell(self.grid, x, y) for x, y in swept_cells):
  237              self.blocked_step()
  238              return
  239          if self.velocity is not None:
  240              self.velocity.publish(command)
  241              return
  242  
  243          # Gazebo pose is used to apply a relative step. SLAM supplies the navigation pose.
  244          truth = self.truth.transform
  245          world_heading = yaw_of(truth.rotation) + turn
  246          position = (
  247              truth.translation.x + distance * math.cos(world_heading),
  248              truth.translation.y + distance * math.sin(world_heading),
  249              CAMERA_HEIGHT,
  250          )
  251          request = camera_pose_request(position, camera_orientation(world_heading))
  252          self.pending = self.client.call_async(request)
  253          self.request_deadline = time.monotonic() + POSE_REQUEST_TIMEOUT
  254          self.pending.add_done_callback(self.pose_set)
  255  
  256      def pose_set(self, future):
  257          if future is not self.pending:
  258              return
  259          self.pending = None
  260          try:
  261              if future.result().success:
  262                  return
  263              self.stop("Route stopped because Gazebo rejected a pose update.")
  264          except Exception as error:
  265              self.stop(f"Route stopped because the Gazebo pose update failed: {error}")
  266  
  267  
  268  def main():
  269      with rclpy.init():
  270          node = GazeboPathFollower()
  271          try:
  272              rclpy.spin(node)
  273          except (KeyboardInterrupt, ExternalShutdownException):
  274              pass
  275          finally:
  276              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Follow a Nav2 path with the Gazebo camera rig using the SLAM estimate.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from geometry_msgs.msg import PoseStamped, Twist | Python import | from geometry_msgs.msg import PoseStamped, Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from nav_msgs.msg import OccupancyGrid, Path | Python import | from nav_msgs.msg import OccupancyGrid, Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.qos import DurabilityPolicy, QoSProfile | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from ros_gz_interfaces.srv import SetEntityPose | Python import | from ros_gz_interfaces.srv import SetEntityPose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from std_msgs.msg import Bool, Empty | Python import | from std_msgs.msg import Bool, Empty | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from .gazebo_camera_route import CAMERA_HEIGHT, camera_orientation, camera_pose_request | Python import | from .gazebo_camera_route import CAMERA_HEIGHT, camera_orientation, camera_pose_request | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | STEP_SECONDS = 0.1 | Assignment / annotation | Updates STEP_SECONDS from 0.1. | Evaluated in module / file scope; state changes may affect later calls. | STEP_SECONDS |
| 23 | LINEAR_STEP = 0.12 * STEP_SECONDS | Assignment / annotation | Updates LINEAR_STEP from 0.12 * STEP_SECONDS. | Evaluated in module / file scope; state changes may affect later calls. | LINEAR_STEP |
| 24 | ANGULAR_STEP = 0.45 * STEP_SECONDS | Assignment / annotation | Updates ANGULAR_STEP from 0.45 * STEP_SECONDS. | Evaluated in module / file scope; state changes may affect later calls. | ANGULAR_STEP |
| 25 | POSITION_TOLERANCE = 0.04 | Assignment / annotation | Updates POSITION_TOLERANCE from 0.04. | Evaluated in module / file scope; state changes may affect later calls. | POSITION_TOLERANCE |
| 26 | MAX_POSE_AGE = 1.0 | Assignment / annotation | Updates MAX_POSE_AGE from 1.0. | Evaluated in module / file scope; state changes may affect later calls. | MAX_POSE_AGE |
| 27 | MAX_COSTMAP_AGE = 2.5 | Assignment / annotation | Updates MAX_COSTMAP_AGE from 2.5. | Evaluated in module / file scope; state changes may affect later calls. | MAX_COSTMAP_AGE |
| 28 | INPUT_RECOVERY_SECONDS = 8.0 | Assignment / annotation | Updates INPUT_RECOVERY_SECONDS from 8.0. | Evaluated in module / file scope; state changes may affect later calls. | INPUT_RECOVERY_SECONDS |
| 29 | MAX_OBSTACLE_REPLANS = 2 | Assignment / annotation | Updates MAX_OBSTACLE_REPLANS from 2. | Evaluated in module / file scope; state changes may affect later calls. | MAX_OBSTACLE_REPLANS |
| 30 | POSE_REQUEST_TIMEOUT = 2.0 | Assignment / annotation | Updates POSE_REQUEST_TIMEOUT from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | POSE_REQUEST_TIMEOUT |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def yaw_of(rotation): | Function definition | Binds yaw_of with arguments rotation . | Defines the callable during module or class initialization; body runs on invocation. | yaw_of |
| 34 | return math.atan2( | Return | Exits with math.atan2(2.0 * (rotation.w * rotation.z + rotation.x * rotation.y), 1.0 - 2.0 * (rotation.y ** 2 + rotation.z ** 2)). | Control and any result return to the caller. | Caller |
| 35 | 2.0 * (rotation.w * rotation.z + rotation.x * rotation.y), | Statement / continuation | Contributes 2.0 * (rotation.w * rotation.z + rotation.x * rotation.y), to the surrounding expression, declaration or configuration. | Interpreted in yaw_of; effects depend on adjacent lines. | Enclosing construct |
| 36 | 1.0 - 2.0 * (rotation.y ** 2 + rotation.z ** 2), | Statement / continuation | Contributes 1.0 - 2.0 * (rotation.y ** 2 + rotation.z ** 2), to the surrounding expression, declaration or configuration. | Interpreted in yaw_of; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def clear_cell(grid, x, y): | Function definition | Binds clear_cell with arguments grid, x, y . | Defines the callable during module or class initialization; body runs on invocation. | clear_cell |
| 41 | info = grid.info | Assignment / annotation | Updates info from grid.info. | Evaluated in clear_cell; state changes may affect later calls. | info |
| 42 | if info.resolution &lt;= 0.0: | Conditional | Checks info.resolution &lt;= 0.0. | Only the matching branch executes in clear_cell. | Branch body |
| 43 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 44 | origin = info.origin.position | Assignment / annotation | Updates origin from info.origin.position. | Evaluated in clear_cell; state changes may affect later calls. | origin |
| 45 | column = math.floor((x - origin.x) / info.resolution) | Assignment / annotation | Updates column from math.floor((x - origin.x) / info.resolution). | Evaluated in clear_cell; state changes may affect later calls. | column |
| 46 | row = math.floor((y - origin.y) / info.resolution) | Assignment / annotation | Updates row from math.floor((y - origin.y) / info.resolution). | Evaluated in clear_cell; state changes may affect later calls. | row |
| 47 | if not (0 &lt;= column &lt; info.width and 0 &lt;= row &lt; info.height): | Conditional | Checks not (0 &lt;= column &lt; info.width and 0 &lt;= row &lt; info.height). | Only the matching branch executes in clear_cell. | Branch body |
| 48 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 49 | index = row * info.width + column | Assignment / annotation | Updates index from row * info.width + column. | Evaluated in clear_cell; state changes may affect later calls. | index |
| 50 | return index &lt; len(grid.data) and 0 &lt;= grid.data[index] &lt; 99 | Return | Exits with index &lt; len(grid.data) and 0 &lt;= grid.data[index] &lt; 99. | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | class GazeboPathFollower(Node): | Class definition | Binds GazeboPathFollower with bases Node. | Class body is evaluated when the definition is reached. | GazeboPathFollower |
| 54 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 55 | super().__init__("gazebo_path_follower") | Function or method call | Applies super().__init__ to 'gazebo_path_follower'. | Runs when GazeboPathFollower.__init__ reaches the expression. | super().__init__ |
| 56 | self.route_ready = not self.declare_parameter("wait_for_mapping_route", True).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'wait_for_mapping_route', True. Runs in GazeboPathFollower.__init__. | self.declare_parameter |
| 57 | self.wheel_control = self.declare_parameter("wheel_control", False).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'wheel_control', False. Runs in GazeboPathFollower.__init__. | self.declare_parameter |
| 58 | self.waypoints = deque() | Assignment / annotation | Updates self.waypoints from deque(). | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.waypoints |
| 59 | self.grid = None | Assignment / annotation | Updates self.grid from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.grid |
| 60 | self.truth = None | Assignment / annotation | Updates self.truth from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.truth |
| 61 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.pending |
| 62 | self.request_deadline = 0.0 | Assignment / annotation | Updates self.request_deadline from 0.0. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.request_deadline |
| 63 | self.paused_since = None | Assignment / annotation | Updates self.paused_since from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.paused_since |
| 64 | self.goal = None | Assignment / annotation | Updates self.goal from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.goal |
| 65 | self.obstacle_replans = 0 | Assignment / annotation | Updates self.obstacle_replans from 0. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.obstacle_replans |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | self.tf = Buffer(node=self) | Assignment / annotation | Updates self.tf from Buffer(node=self). | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.tf |
| 68 | self.listener = TransformListener(self.tf, self) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.tf, self. Runs in GazeboPathFollower.__init__. | TransformListener |
| 69 | self.client = None | Assignment / annotation | Updates self.client from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.client |
| 70 | self.velocity = None | Assignment / annotation | Updates self.velocity from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.velocity |
| 71 | self.replan = None | Assignment / annotation | Updates self.replan from None. | Evaluated in GazeboPathFollower.__init__; state changes may affect later calls. | self.replan |
| 72 | if self.wheel_control: | Conditional | Checks self.wheel_control. | Only the matching branch executes in GazeboPathFollower.__init__. | Branch body |
| 73 | self.velocity = self.create_publisher(Twist, "/booster_corridor/cmd_vel", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, '/booster_corridor/cmd_vel', 10. Runs in GazeboPathFollower.__init__. | self.create_publisher |
| 74 | self.replan = self.create_publisher(PoseStamped, "/goal_pose", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | PoseStamped, '/goal_pose', 10. Runs in GazeboPathFollower.__init__. | self.create_publisher |
| 75 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.__init__; effects depend on adjacent lines. | Enclosing construct |
| 76 | self.client = self.create_client(SetEntityPose, "/world/booster_rgbd/set_pose") | Service client creation | Configures a typed request endpoint; a later call sends traffic. | SetEntityPose, '/world/booster_rgbd/set_pose'. Runs in GazeboPathFollower.__init__. | self.create_client |
| 77 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/booster_rgbd/ground_truth', self.receive_truth, 10. Runs in GazeboPathFollower.__init__. | self.create_subscription |
| 78 | TFMessage, "/booster_rgbd/ground_truth", self.receive_truth, 10, | Statement / continuation | Contributes TFMessage, "/booster_rgbd/ground_truth", self.receive_truth, 10, to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | self.create_subscription(Path, "/rgbd_navigation/path", self.receive_path, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Path, '/rgbd_navigation/path', self.receive_path, 10. Runs in GazeboPathFollower.__init__. | self.create_subscription |
| 81 | self.create_subscription(Empty, "/rgbd_navigation/cancel", self.cancel, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Empty, '/rgbd_navigation/cancel', self.cancel, 10. Runs in GazeboPathFollower.__init__. | self.create_subscription |
| 82 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OccupancyGrid, '/global_costmap/costmap', self.receive_grid, 10. Runs in GazeboPathFollower.__init__. | self.create_subscription |
| 83 | OccupancyGrid, "/global_costmap/costmap", self.receive_grid, 10, | Statement / continuation | Contributes OccupancyGrid, "/global_costmap/costmap", self.receive_grid, 10, to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Bool, '/booster_rgbd/mapping_complete', self.mapping_state, QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in GazeboPathFollower.__init__. | self.create_subscription |
| 86 | Bool, "/booster_rgbd/mapping_complete", self.mapping_state, | Statement / continuation | Contributes Bool, "/booster_rgbd/mapping_complete", self.mapping_state, to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.__init__; effects depend on adjacent lines. | Enclosing construct |
| 87 | QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when GazeboPathFollower.__init__ reaches the expression. | QoSProfile |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | self.create_timer(STEP_SECONDS, self.step) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | STEP_SECONDS, self.step. Runs in GazeboPathFollower.__init__. | self.create_timer |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def mapping_state(self, message): | Function definition | Binds mapping_state with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | mapping_state |
| 92 | if not message.data and self.waypoints: | Conditional | Checks not message.data and self.waypoints. | Only the matching branch executes in GazeboPathFollower.mapping_state. | Branch body |
| 93 | self.stop("Navigation paused for the mapping circuit.") | Function or method call | Applies self.stop to 'Navigation paused for the mapping circuit.'. | Runs when GazeboPathFollower.mapping_state reaches the expression. | self.stop |
| 94 | if not message.data: | Conditional | Checks not message.data. | Only the matching branch executes in GazeboPathFollower.mapping_state. | Branch body |
| 95 | self.goal = None | Assignment / annotation | Updates self.goal from None. | Evaluated in GazeboPathFollower.mapping_state; state changes may affect later calls. | self.goal |
| 96 | self.route_ready = message.data | Assignment / annotation | Updates self.route_ready from message.data. | Evaluated in GazeboPathFollower.mapping_state; state changes may affect later calls. | self.route_ready |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def receive_grid(self, message): | Function definition | Binds receive_grid with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | receive_grid |
| 99 | self.grid = message | Assignment / annotation | Updates self.grid from message. | Evaluated in GazeboPathFollower.receive_grid; state changes may affect later calls. | self.grid |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def receive_truth(self, message): | Function definition | Binds receive_truth with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | receive_truth |
| 102 | for transform in message.transforms: | Iteration | Binds transform for members of message.transforms. | Repeats the enclosed operations in GazeboPathFollower.receive_truth. | Loop body |
| 103 | if transform.child_frame_id == "booster_rgbd_rig": | Conditional | Checks transform.child_frame_id == 'booster_rgbd_rig'. | Only the matching branch executes in GazeboPathFollower.receive_truth. | Branch body |
| 104 | self.truth = transform | Assignment / annotation | Updates self.truth from transform. | Evaluated in GazeboPathFollower.receive_truth; state changes may affect later calls. | self.truth |
| 105 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.receive_truth; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def receive_path(self, message): | Function definition | Binds receive_path with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | receive_path |
| 108 | if self.waypoints: | Conditional | Checks self.waypoints. | Only the matching branch executes in GazeboPathFollower.receive_path. | Branch body |
| 109 | self.stop("Waiting for the new route.") | Function or method call | Applies self.stop to 'Waiting for the new route.'. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.stop |
| 110 | self.waypoints.clear() | Function or method call | Applies self.waypoints.clear to the configured arguments. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.waypoints.clear |
| 111 | if not message.poses: | Conditional | Checks not message.poses. | Only the matching branch executes in GazeboPathFollower.receive_path. | Branch body |
| 112 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 113 | if not self.route_ready: | Conditional | Checks not self.route_ready. | Only the matching branch executes in GazeboPathFollower.receive_path. | Branch body |
| 114 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Wait for the mapping circuit to finish, then resend the goal.'. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.get_logger().warning |
| 115 | "Wait for the mapping circuit to finish, then resend the goal.", | Statement / continuation | Contributes "Wait for the mapping circuit to finish, then resend the goal.", to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.receive_path; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 118 | points = [(pose.pose.position.x, pose.pose.position.y) for pose in message.poses] | Assignment / annotation | Updates points from [(pose.pose.position.x, pose.pose.position.y) for pose in message.poses]. | Evaluated in GazeboPathFollower.receive_path; state changes may affect later calls. | points |
| 119 | if message.header.frame_id != "map" or not all( | Conditional | Checks message.header.frame_id != 'map' or not all((math.isfinite(value) for point in points for value in point)). | Only the matching branch executes in GazeboPathFollower.receive_path. | Branch body |
| 120 | math.isfinite(value) for point in points for value in point | Function or method call | Applies math.isfinite to value. | Runs when GazeboPathFollower.receive_path reaches the expression. | math.isfinite |
| 121 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.receive_path; effects depend on adjacent lines. | Enclosing construct |
| 122 | self.get_logger().warning("Path must contain finite positions in the map frame.") | Function or method call | Applies self.get_logger().warning to 'Path must contain finite positions in the map frame.'. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.get_logger().warning |
| 123 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 124 | target = message.poses[-1].pose.position | Assignment / annotation | Updates target from message.poses[-1].pose.position. | Evaluated in GazeboPathFollower.receive_path; state changes may affect later calls. | target |
| 125 | if self.goal is None or math.hypot( | Conditional | Checks self.goal is None or math.hypot(self.goal.pose.position.x - target.x, self.goal.pose.position.y - target.y) &gt; 0.2. | Only the matching branch executes in GazeboPathFollower.receive_path. | Branch body |
| 126 | self.goal.pose.position.x - target.x, self.goal.pose.position.y - target.y, | Statement / continuation | Contributes self.goal.pose.position.x - target.x, self.goal.pose.position.y - target.y, to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.receive_path; effects depend on adjacent lines. | Enclosing construct |
| 127 | ) &gt; 0.2: | Statement / continuation | Contributes ) &gt; 0.2: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.receive_path; effects depend on adjacent lines. | Enclosing construct |
| 128 | self.obstacle_replans = 0 | Assignment / annotation | Updates self.obstacle_replans from 0. | Evaluated in GazeboPathFollower.receive_path; state changes may affect later calls. | self.obstacle_replans |
| 129 | self.goal = message.poses[-1] | Assignment / annotation | Updates self.goal from message.poses[-1]. | Evaluated in GazeboPathFollower.receive_path; state changes may affect later calls. | self.goal |
| 130 | self.waypoints.extend(points) | Function or method call | Applies self.waypoints.extend to points. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.waypoints.extend |
| 131 | self.get_logger().info("Following the planned route in Gazebo.") | Function or method call | Applies self.get_logger().info to 'Following the planned route in Gazebo.'. | Runs when GazeboPathFollower.receive_path reaches the expression. | self.get_logger().info |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def cancel(self, _message): | Function definition | Binds cancel with arguments self, _message . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 134 | self.goal = None | Assignment / annotation | Updates self.goal from None. | Evaluated in GazeboPathFollower.cancel; state changes may affect later calls. | self.goal |
| 135 | self.stop("Route cancelled.") | Function or method call | Applies self.stop to 'Route cancelled.'. | Runs when GazeboPathFollower.cancel reaches the expression. | self.stop |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def stop(self, reason): | Function definition | Binds stop with arguments self, reason . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 138 | self.waypoints.clear() | Function or method call | Applies self.waypoints.clear to the configured arguments. | Runs when GazeboPathFollower.stop reaches the expression. | self.waypoints.clear |
| 139 | self.paused_since = None | Assignment / annotation | Updates self.paused_since from None. | Evaluated in GazeboPathFollower.stop; state changes may affect later calls. | self.paused_since |
| 140 | if self.velocity is not None and self.route_ready: | Conditional | Checks self.velocity is not None and self.route_ready. | Only the matching branch executes in GazeboPathFollower.stop. | Branch body |
| 141 | self.velocity.publish(Twist()) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Twist(). Runs in GazeboPathFollower.stop. | self.velocity.publish |
| 142 | self.get_logger().info(reason) | Function or method call | Applies self.get_logger().info to reason. | Runs when GazeboPathFollower.stop reaches the expression. | self.get_logger().info |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def wait_for_inputs(self, reason): | Function definition | Binds wait_for_inputs with arguments self, reason . | Defines the callable during module or class initialization; body runs on invocation. | wait_for_inputs |
| 145 | if not self.wheel_control: | Conditional | Checks not self.wheel_control. | Only the matching branch executes in GazeboPathFollower.wait_for_inputs. | Branch body |
| 146 | self.stop(reason) | Function or method call | Applies self.stop to reason. | Runs when GazeboPathFollower.wait_for_inputs reaches the expression. | self.stop |
| 147 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 148 | self.velocity.publish(Twist()) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Twist(). Runs in GazeboPathFollower.wait_for_inputs. | self.velocity.publish |
| 149 | now = self.get_clock().now() | Assignment / annotation | Updates now from self.get_clock().now(). | Evaluated in GazeboPathFollower.wait_for_inputs; state changes may affect later calls. | now |
| 150 | if self.paused_since is None: | Conditional | Checks self.paused_since is None. | Only the matching branch executes in GazeboPathFollower.wait_for_inputs. | Branch body |
| 151 | self.paused_since = now | Assignment / annotation | Updates self.paused_since from now. | Evaluated in GazeboPathFollower.wait_for_inputs; state changes may affect later calls. | self.paused_since |
| 152 | self.get_logger().warning(f"Route paused. {reason}") | Function or method call | Applies self.get_logger().warning to f'Route paused. {reason}'. | Runs when GazeboPathFollower.wait_for_inputs reaches the expression. | self.get_logger().warning |
| 153 | elif (now - self.paused_since).nanoseconds / 1e9 &gt;= INPUT_RECOVERY_SECONDS: | Conditional | Checks (now - self.paused_since).nanoseconds / 1000000000.0 &gt;= INPUT_RECOVERY_SECONDS. | Only the matching branch executes in GazeboPathFollower.wait_for_inputs. | Branch body |
| 154 | self.stop(f"Route stopped. {reason}") | Function or method call | Applies self.stop to f'Route stopped. {reason}'. | Runs when GazeboPathFollower.wait_for_inputs reaches the expression. | self.stop |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | def blocked_step(self): | Function definition | Binds blocked_step with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | blocked_step |
| 157 | self.stop("Route stopped because the inflated costmap blocks the next step.") | Function or method call | Applies self.stop to 'Route stopped because the inflated costmap blocks the next step.'. | Runs when GazeboPathFollower.blocked_step reaches the expression. | self.stop |
| 158 | if ( | Conditional | Checks self.replan is None or self.goal is None or (not self.replan.get_subscription_count()) or (self.obstacle_replans &gt;= MAX_OBSTACLE_REPLANS). | Only the matching branch executes in GazeboPathFollower.blocked_step. | Branch body |
| 159 | self.replan is None or self.goal is None or not self.replan.get_subscription_count() | Function or method call | Applies self.replan.get_subscription_count to the configured arguments. | Runs when GazeboPathFollower.blocked_step reaches the expression. | self.replan.get_subscription_count |
| 160 | or self.obstacle_replans &gt;= MAX_OBSTACLE_REPLANS | Statement / continuation | Contributes or self.obstacle_replans &gt;= MAX_OBSTACLE_REPLANS to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.blocked_step; effects depend on adjacent lines. | Enclosing construct |
| 161 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.blocked_step; effects depend on adjacent lines. | Enclosing construct |
| 162 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 163 | self.obstacle_replans += 1 | Assignment / annotation | Updates self.obstacle_replans from 1. | Evaluated in GazeboPathFollower.blocked_step; state changes may affect later calls. | self.obstacle_replans |
| 164 | goal = PoseStamped(pose=self.goal.pose) | Assignment / annotation | Updates goal from PoseStamped(pose=self.goal.pose). | Evaluated in GazeboPathFollower.blocked_step; state changes may affect later calls. | goal |
| 165 | goal.header.frame_id = "map" | Assignment / annotation | Updates goal.header.frame_id from 'map'. | Evaluated in GazeboPathFollower.blocked_step; state changes may affect later calls. | goal.header.frame_id |
| 166 | goal.header.stamp = self.get_clock().now().to_msg() | Assignment / annotation | Updates goal.header.stamp from self.get_clock().now().to_msg(). | Evaluated in GazeboPathFollower.blocked_step; state changes may affect later calls. | goal.header.stamp |
| 167 | self.replan.publish(goal) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | goal. Runs in GazeboPathFollower.blocked_step. | self.replan.publish |
| 168 | self.get_logger().info("Requested a new Nav2 route around the obstruction.") | Function or method call | Applies self.get_logger().info to 'Requested a new Nav2 route around the obstruction.'. | Runs when GazeboPathFollower.blocked_step reaches the expression. | self.get_logger().info |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | def fresh(self, header, max_age): | Function definition | Binds fresh with arguments self, header, max_age . | Defines the callable during module or class initialization; body runs on invocation. | fresh |
| 171 | stamp = Time.from_msg(header.stamp, clock_type=self.get_clock().clock_type) | Assignment / annotation | Updates stamp from Time.from_msg(header.stamp, clock_type=self.get_clock().clock_type). | Evaluated in GazeboPathFollower.fresh; state changes may affect later calls. | stamp |
| 172 | age = (self.get_clock().now() - stamp).nanoseconds / 1e9 | Assignment / annotation | Updates age from (self.get_clock().now() - stamp).nanoseconds / 1000000000.0. | Evaluated in GazeboPathFollower.fresh; state changes may affect later calls. | age |
| 173 | # Sensor frames and /clock can arrive in either order within a Gazebo tick. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | future_tolerance = 0.02 if self.wheel_control else 0.0 | Assignment / annotation | Updates future_tolerance from 0.02 if self.wheel_control else 0.0. | Evaluated in GazeboPathFollower.fresh; state changes may affect later calls. | future_tolerance |
| 175 | return -future_tolerance &lt;= age &lt;= max_age | Return | Exits with -future_tolerance &lt;= age &lt;= max_age. | Control and any result return to the caller. | Caller |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def step(self): | Function definition | Binds step with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 178 | if self.pending is not None: | Conditional | Checks self.pending is not None. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 179 | if time.monotonic() &gt;= self.request_deadline: | Conditional | Checks time.monotonic() &gt;= self.request_deadline. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 180 | pending, self.pending = self.pending, None | Assignment / annotation | Updates (pending, self.pending) from (self.pending, None). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | (pending, self.pending) |
| 181 | pending.cancel() | Function or method call | Applies pending.cancel to the configured arguments. | Runs when GazeboPathFollower.step reaches the expression. | pending.cancel |
| 182 | self.stop("Route stopped because the Gazebo pose update timed out.") | Function or method call | Applies self.stop to 'Route stopped because the Gazebo pose update timed out.'. | Runs when GazeboPathFollower.step reaches the expression. | self.stop |
| 183 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 184 | if not self.waypoints: | Conditional | Checks not self.waypoints. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 185 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 186 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 187 | estimate = self.tf.lookup_transform("map", "base_footprint", Time()) | Assignment / annotation | Updates estimate from self.tf.lookup_transform('map', 'base_footprint', Time()). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | estimate |
| 188 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 189 | self.wait_for_inputs("The SLAM pose is unavailable.") | Function or method call | Applies self.wait_for_inputs to 'The SLAM pose is unavailable.'. | Runs when GazeboPathFollower.step reaches the expression. | self.wait_for_inputs |
| 190 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 191 | if ( | Conditional | Checks not self.fresh(estimate.header, MAX_POSE_AGE) or self.grid is None or self.grid.header.frame_id != 'map' or (not self.fresh(self.grid.header, MAX_COSTMAP_AGE))…. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 192 | not self.fresh(estimate.header, MAX_POSE_AGE) | Function or method call | Applies self.fresh to estimate.header, MAX_POSE_AGE. | Runs when GazeboPathFollower.step reaches the expression. | self.fresh |
| 193 | or self.grid is None or self.grid.header.frame_id != "map" | Statement / continuation | Contributes or self.grid is None or self.grid.header.frame_id != "map" to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 194 | or not self.fresh(self.grid.header, MAX_COSTMAP_AGE) | Function or method call | Applies self.fresh to self.grid.header, MAX_COSTMAP_AGE. | Runs when GazeboPathFollower.step reaches the expression. | self.fresh |
| 195 | or (not self.wheel_control and ( | Statement / continuation | Contributes or (not self.wheel_control and ( to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 196 | self.truth is None or not self.fresh(self.truth.header, MAX_POSE_AGE) | Function or method call | Applies self.fresh to self.truth.header, MAX_POSE_AGE. | Runs when GazeboPathFollower.step reaches the expression. | self.fresh |
| 197 | or not self.client.service_is_ready() | Function or method call | Applies self.client.service_is_ready to the configured arguments. | Runs when GazeboPathFollower.step reaches the expression. | self.client.service_is_ready |
| 198 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 199 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 200 | self.wait_for_inputs("Pose, costmap, or Gazebo input is unavailable.") | Function or method call | Applies self.wait_for_inputs to 'Pose, costmap, or Gazebo input is unavailable.'. | Runs when GazeboPathFollower.step reaches the expression. | self.wait_for_inputs |
| 201 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 202 | if self.paused_since is not None: | Conditional | Checks self.paused_since is not None. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 203 | self.paused_since = None | Assignment / annotation | Updates self.paused_since from None. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | self.paused_since |
| 204 | self.get_logger().info("Route resumed with fresh inputs.") | Function or method call | Applies self.get_logger().info to 'Route resumed with fresh inputs.'. | Runs when GazeboPathFollower.step reaches the expression. | self.get_logger().info |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | current = estimate.transform.translation | Assignment / annotation | Updates current from estimate.transform.translation. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | current |
| 207 | tolerance = 0.13 if self.wheel_control else POSITION_TOLERANCE | Assignment / annotation | Updates tolerance from 0.13 if self.wheel_control else POSITION_TOLERANCE. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | tolerance |
| 208 | while self.waypoints and math.dist( | Conditional loop | Repeats while self.waypoints and math.dist(self.waypoints[0], (current.x, current.y)) &lt;= tolerance is true. | Runs until the guard changes or control exits. | Loop body |
| 209 | self.waypoints[0], (current.x, current.y), | Statement / continuation | Contributes self.waypoints[0], (current.x, current.y), to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) &lt;= tolerance: | Statement / continuation | Contributes ) &lt;= tolerance: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 211 | self.waypoints.popleft() | Function or method call | Applies self.waypoints.popleft to the configured arguments. | Runs when GazeboPathFollower.step reaches the expression. | self.waypoints.popleft |
| 212 | if not self.waypoints: | Conditional | Checks not self.waypoints. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 213 | self.goal = None | Assignment / annotation | Updates self.goal from None. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | self.goal |
| 214 | self.stop("Gazebo goal reached.") | Function or method call | Applies self.stop to 'Gazebo goal reached.'. | Runs when GazeboPathFollower.step reaches the expression. | self.stop |
| 215 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | target_x, target_y = self.waypoints[0] | Assignment / annotation | Updates (target_x, target_y) from self.waypoints[0]. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | (target_x, target_y) |
| 218 | dx, dy = target_x - current.x, target_y - current.y | Assignment / annotation | Updates (dx, dy) from (target_x - current.x, target_y - current.y). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | (dx, dy) |
| 219 | heading = yaw_of(estimate.transform.rotation) | Assignment / annotation | Updates heading from yaw_of(estimate.transform.rotation). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | heading |
| 220 | angle = math.remainder(math.atan2(dy, dx) - heading, math.tau) | Assignment / annotation | Updates angle from math.remainder(math.atan2(dy, dx) - heading, math.tau). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | angle |
| 221 | if self.wheel_control: | Conditional | Checks self.wheel_control. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 222 | command = Twist() | Assignment / annotation | Updates command from Twist(). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | command |
| 223 | command.angular.z = max(-0.5, min(0.5, 2.0 * angle)) | Assignment / annotation | Updates command.angular.z from max(-0.5, min(0.5, 2.0 * angle)). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | command.angular.z |
| 224 | command.linear.x = min(0.24, 1.3 * math.hypot(dx, dy)) if abs(angle) &lt; 0.3 else 0.0 | Assignment / annotation | Updates command.linear.x from min(0.24, 1.3 * math.hypot(dx, dy)) if abs(angle) &lt; 0.3 else 0.0. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | command.linear.x |
| 225 | horizon = 0.4 | Assignment / annotation | Updates horizon from 0.4. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | horizon |
| 226 | turn, distance = command.angular.z * horizon, command.linear.x * horizon | Assignment / annotation | Updates (turn, distance) from (command.angular.z * horizon, command.linear.x * horizon). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | (turn, distance) |
| 227 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 228 | turn = max(-ANGULAR_STEP, min(ANGULAR_STEP, angle)) | Assignment / annotation | Updates turn from max(-ANGULAR_STEP, min(ANGULAR_STEP, angle)). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | turn |
| 229 | distance = min(LINEAR_STEP, math.hypot(dx, dy)) if abs(angle) &lt; 0.2 else 0.0 | Assignment / annotation | Updates distance from min(LINEAR_STEP, math.hypot(dx, dy)) if abs(angle) &lt; 0.2 else 0.0. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | distance |
| 230 | next_x = current.x + distance * math.cos(heading + turn) | Assignment / annotation | Updates next_x from current.x + distance * math.cos(heading + turn). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | next_x |
| 231 | next_y = current.y + distance * math.sin(heading + turn) | Assignment / annotation | Updates next_y from current.y + distance * math.sin(heading + turn). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | next_y |
| 232 | swept_cells = ( | Assignment / annotation | Updates swept_cells from ((current.x, current.y), (current.x, next_y), (next_x, current.y), (next_x, next_y)). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | swept_cells |
| 233 | (current.x, current.y), (current.x, next_y), | Statement / continuation | Contributes (current.x, current.y), (current.x, next_y), to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 234 | (next_x, current.y), (next_x, next_y), | Statement / continuation | Contributes (next_x, current.y), (next_x, next_y), to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 235 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | if not all(clear_cell(self.grid, x, y) for x, y in swept_cells): | Conditional | Checks not all((clear_cell(self.grid, x, y) for x, y in swept_cells)). | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 237 | self.blocked_step() | Function or method call | Applies self.blocked_step to the configured arguments. | Runs when GazeboPathFollower.step reaches the expression. | self.blocked_step |
| 238 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 239 | if self.velocity is not None: | Conditional | Checks self.velocity is not None. | Only the matching branch executes in GazeboPathFollower.step. | Branch body |
| 240 | self.velocity.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in GazeboPathFollower.step. | self.velocity.publish |
| 241 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | # Gazebo pose is used to apply a relative step. SLAM supplies the navigation pose. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 | truth = self.truth.transform | Assignment / annotation | Updates truth from self.truth.transform. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | truth |
| 245 | world_heading = yaw_of(truth.rotation) + turn | Assignment / annotation | Updates world_heading from yaw_of(truth.rotation) + turn. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | world_heading |
| 246 | position = ( | Assignment / annotation | Updates position from (truth.translation.x + distance * math.cos(world_heading), truth.translation.y + distance * math.sin(world_heading), CAMERA_HEIGHT). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | position |
| 247 | truth.translation.x + distance * math.cos(world_heading), | Function or method call | Applies math.cos to world_heading. | Runs when GazeboPathFollower.step reaches the expression. | math.cos |
| 248 | truth.translation.y + distance * math.sin(world_heading), | Function or method call | Applies math.sin to world_heading. | Runs when GazeboPathFollower.step reaches the expression. | math.sin |
| 249 | CAMERA_HEIGHT, | Statement / continuation | Contributes CAMERA_HEIGHT, to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.step; effects depend on adjacent lines. | Enclosing construct |
| 250 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | request = camera_pose_request(position, camera_orientation(world_heading)) | Assignment / annotation | Updates request from camera_pose_request(position, camera_orientation(world_heading)). | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | request |
| 252 | self.pending = self.client.call_async(request) | API call | Invokes self.client.call_async with the resolved arguments. | request. Runs in GazeboPathFollower.step. | self.client.call_async |
| 253 | self.request_deadline = time.monotonic() + POSE_REQUEST_TIMEOUT | Assignment / annotation | Updates self.request_deadline from time.monotonic() + POSE_REQUEST_TIMEOUT. | Evaluated in GazeboPathFollower.step; state changes may affect later calls. | self.request_deadline |
| 254 | self.pending.add_done_callback(self.pose_set) | Future callback registration | Schedules the handler when the asynchronous operation finishes. | self.pose_set. Runs in GazeboPathFollower.step. | self.pending.add_done_callback |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | def pose_set(self, future): | Function definition | Binds pose_set with arguments self, future . | Defines the callable during module or class initialization; body runs on invocation. | pose_set |
| 257 | if future is not self.pending: | Conditional | Checks future is not self.pending. | Only the matching branch executes in GazeboPathFollower.pose_set. | Branch body |
| 258 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 259 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in GazeboPathFollower.pose_set; state changes may affect later calls. | self.pending |
| 260 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.pose_set; effects depend on adjacent lines. | Enclosing construct |
| 261 | if future.result().success: | Conditional | Checks future.result().success. | Only the matching branch executes in GazeboPathFollower.pose_set. | Branch body |
| 262 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 263 | self.stop("Route stopped because Gazebo rejected a pose update.") | Function or method call | Applies self.stop to 'Route stopped because Gazebo rejected a pose update.'. | Runs when GazeboPathFollower.pose_set reaches the expression. | self.stop |
| 264 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in GazeboPathFollower.pose_set; effects depend on adjacent lines. | Enclosing construct |
| 265 | self.stop(f"Route stopped because the Gazebo pose update failed: {error}") | Function or method call | Applies self.stop to f'Route stopped because the Gazebo pose update failed: {error}'. | Runs when GazeboPathFollower.pose_set reaches the expression. | self.stop |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 269 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 270 | node = GazeboPathFollower() | Assignment / annotation | Updates node from GazeboPathFollower(). | Evaluated in main; state changes may affect later calls. | node |
| 271 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 272 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 273 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 274 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 276 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-6e6237778ccd4d"></a>

#### 10.154 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py

- Package and format booster_t2_slam · python · hardware-facing or SDK; inspect gates. 250 lines.
- Role Explore an RGB-D occupancy map with explicit motion authority..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py](#f-183ef85cb124c2).
- Referenced by No incoming static filename match.
- Definitions PhysicalFrontier L27, main L240, __init__ L28, start_exploration L64, cancel_exploration L73, source_fresh L83, permit_received L87, map_received L93, depth_received L111, report L134, send L139, stop L151, show_path L156, tick L167.

**Original source with line numbers**

```python
    1  """Explore an RGB-D occupancy map with explicit motion authority."""
    2  
    3  from collections import deque
    4  import math
    5  import time
    6  
    7  from geometry_msgs.msg import PoseStamped, Twist
    8  from nav_msgs.msg import OccupancyGrid, Path
    9  import numpy as np
   10  import rclpy
   11  from rclpy.executors import ExternalShutdownException
   12  from rclpy.node import Node
   13  from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
   14  from rclpy.time import Time
   15  from sensor_msgs.msg import Image
   16  from std_msgs.msg import Bool, Float64, String
   17  from std_srvs.srv import Trigger
   18  from tf2_ros import Buffer, TransformException, TransformListener
   19  
   20  from .frontier_route import FrontierGrid
   21  
   22  
   23  PREFIX = "/booster_t2/autonomy"
   24  SDK_VELOCITY = "/booster_t2/teleop/cmd_vel"
   25  
   26  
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
   92  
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
  166  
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
  239  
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

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Explore an RGB-D occupancy map with explicit motion authority.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from geometry_msgs.msg import PoseStamped, Twist | Python import | from geometry_msgs.msg import PoseStamped, Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from nav_msgs.msg import OccupancyGrid, Path | Python import | from nav_msgs.msg import OccupancyGrid, Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from std_msgs.msg import Bool, Float64, String | Python import | from std_msgs.msg import Bool, Float64, String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from std_srvs.srv import Trigger | Python import | from std_srvs.srv import Trigger | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from .frontier_route import FrontierGrid | Python import | from .frontier_route import FrontierGrid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | PREFIX = "/booster_t2/autonomy" | Assignment / annotation | Updates PREFIX from '/booster_t2/autonomy'. | Evaluated in module / file scope; state changes may affect later calls. | PREFIX |
| 24 | SDK_VELOCITY = "/booster_t2/teleop/cmd_vel" | Assignment / annotation | Updates SDK_VELOCITY from '/booster_t2/teleop/cmd_vel'. | Evaluated in module / file scope; state changes may affect later calls. | SDK_VELOCITY |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | class PhysicalFrontier(Node): | Class definition | Binds PhysicalFrontier with bases Node. | Class body is evaluated when the definition is reached. | PhysicalFrontier |
| 28 | def __init__(self, **options): | Function definition | Binds __init__ with arguments self, **options . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 29 | super().__init__("physical_frontier", **options) | Function or method call | Applies super().__init__ to 'physical_frontier'. | Runs when PhysicalFrontier.__init__ reaches the expression. | super().__init__ |
| 30 | self.drive = self.declare_parameter("hardware_motion", False).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'hardware_motion', False. Runs in PhysicalFrontier.__init__. | self.declare_parameter |
| 31 | self.base = self.declare_parameter("base_frame", "base_footprint").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'base_frame', 'base_footprint'. Runs in PhysicalFrontier.__init__. | self.declare_parameter |
| 32 | depth = self.declare_parameter("depth_topic", "/boostercamera/head/depth").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'depth_topic', '/boostercamera/head/depth'. Runs in PhysicalFrontier.__init__. | self.declare_parameter |
| 33 | self.clearance = self.declare_parameter("clearance_m", .45).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'clearance_m', 0.45. Runs in PhysicalFrontier.__init__. | self.declare_parameter |
| 34 | if not math.isfinite(self.clearance) or self.clearance &lt; .35: | Conditional | Checks not math.isfinite(self.clearance) or self.clearance &lt; 0.35. | Only the matching branch executes in PhysicalFrontier.__init__. | Branch body |
| 35 | raise ValueError("clearance_m must be at least 0.35 m") | Exception | Raises ValueError('clearance_m must be at least 0.35 m'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 36 | self.grid = None | Assignment / annotation | Updates self.grid from None. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.grid |
| 37 | self.map_at = self.depth_at = self.permit_at = float("-inf") | Assignment / annotation | Updates self.map_at, self.depth_at, self.permit_at from float('-inf'). | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.map_at, self.depth_at, self.permit_at |
| 38 | self.map_stamp = None | Assignment / annotation | Updates self.map_stamp from None. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.map_stamp |
| 39 | self.depth_stamp = None | Assignment / annotation | Updates self.depth_stamp from None. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.depth_stamp |
| 40 | self.route = deque() | Assignment / annotation | Updates self.route from deque(). | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.route |
| 41 | self.visited = deque(maxlen=50) | Assignment / annotation | Updates self.visited from deque(maxlen=50). | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.visited |
| 42 | self.next_plan = 0.0 | Assignment / annotation | Updates self.next_plan from 0.0. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.next_plan |
| 43 | self.progress_at = 0.0 | Assignment / annotation | Updates self.progress_at from 0.0. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.progress_at |
| 44 | self.progress_pose = None | Assignment / annotation | Updates self.progress_pose from None. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.progress_pose |
| 45 | self.last_status = "" | Assignment / annotation | Updates self.last_status from ''. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.last_status |
| 46 | self.owns_motion = False | Assignment / annotation | Updates self.owns_motion from False. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.owns_motion |
| 47 | self.exploration_enabled = True | Assignment / annotation | Updates self.exploration_enabled from True. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.exploration_enabled |
| 48 | self.stalled = False | Assignment / annotation | Updates self.stalled from False. | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.stalled |
| 49 | self.tf = Buffer() | Assignment / annotation | Updates self.tf from Buffer(). | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | self.tf |
| 50 | self.listener = TransformListener(self.tf, self) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.tf, self. Runs in PhysicalFrontier.__init__. | TransformListener |
| 51 | retained = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL) | Assignment / annotation | Updates retained from QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). | Evaluated in PhysicalFrontier.__init__; state changes may affect later calls. | retained |
| 52 | self.create_subscription(OccupancyGrid, "/rtabmap/map", self.map_received, retained) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OccupancyGrid, '/rtabmap/map', self.map_received, retained. Runs in PhysicalFrontier.__init__. | self.create_subscription |
| 53 | self.create_subscription(Image, depth, self.depth_received, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, depth, self.depth_received, qos_profile_sensor_data. Runs in PhysicalFrontier.__init__. | self.create_subscription |
| 54 | self.create_subscription(Bool, f"{PREFIX}/permit", self.permit_received, 1) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Bool, f'{PREFIX}/permit', self.permit_received, 1. Runs in PhysicalFrontier.__init__. | self.create_subscription |
| 55 | self.coverage = self.create_publisher(Float64, f"{PREFIX}/observed_area_m2", retained) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Float64, f'{PREFIX}/observed_area_m2', retained. Runs in PhysicalFrontier.__init__. | self.create_publisher |
| 56 | self.create_service(Trigger, f"{PREFIX}/start", self.start_exploration) | Service server registration | Registers a request handler returning a typed response. | Trigger, f'{PREFIX}/start', self.start_exploration. Runs in PhysicalFrontier.__init__. | self.create_service |
| 57 | self.create_service(Trigger, f"{PREFIX}/cancel", self.cancel_exploration) | Service server registration | Registers a request handler returning a typed response. | Trigger, f'{PREFIX}/cancel', self.cancel_exploration. Runs in PhysicalFrontier.__init__. | self.create_service |
| 58 | self.path = self.create_publisher(Path, f"{PREFIX}/path", retained) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Path, f'{PREFIX}/path', retained. Runs in PhysicalFrontier.__init__. | self.create_publisher |
| 59 | self.status = self.create_publisher(String, f"{PREFIX}/status", retained) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, f'{PREFIX}/status', retained. Runs in PhysicalFrontier.__init__. | self.create_publisher |
| 60 | self.preview = self.create_publisher(Twist, f"{PREFIX}/preview_cmd_vel", 1) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, f'{PREFIX}/preview_cmd_vel', 1. Runs in PhysicalFrontier.__init__. | self.create_publisher |
| 61 | self.motion = self.create_publisher(Twist, SDK_VELOCITY, 1) if self.drive else None | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, SDK_VELOCITY, 1. Runs in PhysicalFrontier.__init__. | self.create_publisher |
| 62 | self.create_timer(.1, self.tick, clock=self.get_clock()) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.1, self.tick, clock=self.get_clock(). Runs in PhysicalFrontier.__init__. | self.create_timer |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def start_exploration(self, _, response): | Function definition | Binds start_exploration with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | start_exploration |
| 65 | if not self.exploration_enabled: | Conditional | Checks not self.exploration_enabled. | Only the matching branch executes in PhysicalFrontier.start_exploration. | Branch body |
| 66 | self.visited.clear() | Function or method call | Applies self.visited.clear to the configured arguments. | Runs when PhysicalFrontier.start_exploration reaches the expression. | self.visited.clear |
| 67 | self.next_plan = 0.0 | Assignment / annotation | Updates self.next_plan from 0.0. | Evaluated in PhysicalFrontier.start_exploration; state changes may affect later calls. | self.next_plan |
| 68 | self.exploration_enabled = True | Assignment / annotation | Updates self.exploration_enabled from True. | Evaluated in PhysicalFrontier.start_exploration; state changes may affect later calls. | self.exploration_enabled |
| 69 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in PhysicalFrontier.start_exploration; state changes may affect later calls. | response.success |
| 70 | response.message = "Frontier exploration enabled" | Assignment / annotation | Updates response.message from 'Frontier exploration enabled'. | Evaluated in PhysicalFrontier.start_exploration; state changes may affect later calls. | response.message |
| 71 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def cancel_exploration(self, _, response): | Function definition | Binds cancel_exploration with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | cancel_exploration |
| 74 | self.exploration_enabled = False | Assignment / annotation | Updates self.exploration_enabled from False. | Evaluated in PhysicalFrontier.cancel_exploration; state changes may affect later calls. | self.exploration_enabled |
| 75 | self.permit_at = float("-inf") | Assignment / annotation | Updates self.permit_at from float('-inf'). | Evaluated in PhysicalFrontier.cancel_exploration; state changes may affect later calls. | self.permit_at |
| 76 | self.route.clear() | Function or method call | Applies self.route.clear to the configured arguments. | Runs when PhysicalFrontier.cancel_exploration reaches the expression. | self.route.clear |
| 77 | self.show_path(()) | Function or method call | Applies self.show_path to (). | Runs when PhysicalFrontier.cancel_exploration reaches the expression. | self.show_path |
| 78 | self.stop("Exploration cancelled") | Function or method call | Applies self.stop to 'Exploration cancelled'. | Runs when PhysicalFrontier.cancel_exploration reaches the expression. | self.stop |
| 79 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in PhysicalFrontier.cancel_exploration; state changes may affect later calls. | response.success |
| 80 | response.message = "Frontier exploration cancelled" | Assignment / annotation | Updates response.message from 'Frontier exploration cancelled'. | Evaluated in PhysicalFrontier.cancel_exploration; state changes may affect later calls. | response.message |
| 81 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def source_fresh(self, stamp, seconds): | Function definition | Binds source_fresh with arguments self, stamp, seconds . | Defines the callable during module or class initialization; body runs on invocation. | source_fresh |
| 84 | age = (self.get_clock().now() - Time.from_msg(stamp, clock_type=self.get_clock().clock_type)).nanoseconds / 1e9 | Assignment / annotation | Updates age from (self.get_clock().now() - Time.from_msg(stamp, clock_type=self.get_clock().clock_type)).nanoseconds / 1000000000.0. | Evaluated in PhysicalFrontier.source_fresh; state changes may affect later calls. | age |
| 85 | return 0 &lt;= age &lt;= seconds | Return | Exits with 0 &lt;= age &lt;= seconds. | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def permit_received(self, msg): | Function definition | Binds permit_received with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | permit_received |
| 88 | self.permit_at = time.monotonic() if msg.data else float("-inf") | Assignment / annotation | Updates self.permit_at from time.monotonic() if msg.data else float('-inf'). | Evaluated in PhysicalFrontier.permit_received; state changes may affect later calls. | self.permit_at |
| 89 | if not msg.data: | Conditional | Checks not msg.data. | Only the matching branch executes in PhysicalFrontier.permit_received. | Branch body |
| 90 | self.stalled = False | Assignment / annotation | Updates self.stalled from False. | Evaluated in PhysicalFrontier.permit_received; state changes may affect later calls. | self.stalled |
| 91 | self.progress_at = time.monotonic() | Assignment / annotation | Updates self.progress_at from time.monotonic(). | Evaluated in PhysicalFrontier.permit_received; state changes may affect later calls. | self.progress_at |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def map_received(self, msg): | Function definition | Binds map_received with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | map_received |
| 94 | info = msg.info | Assignment / annotation | Updates info from msg.info. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | info |
| 95 | origin = info.origin | Assignment / annotation | Updates origin from info.origin. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | origin |
| 96 | q = origin.orientation | Assignment / annotation | Updates q from origin.orientation. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | q |
| 97 | resolution = info.resolution | Assignment / annotation | Updates resolution from info.resolution. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | resolution |
| 98 | if (msg.header.frame_id != "map" or not math.isfinite(resolution) or resolution &lt;= 0 | Conditional | Checks msg.header.frame_id != 'map' or not math.isfinite(resolution) or resolution &lt;= 0 or (not math.isfinite(origin.position.x)) or (not math.isfinite(origin.positio…. | Only the matching branch executes in PhysicalFrontier.map_received. | Branch body |
| 99 | or not math.isfinite(origin.position.x) or not math.isfinite(origin.position.y) | Function or method call | Applies math.isfinite to origin.position.x. | Runs when PhysicalFrontier.map_received reaches the expression. | math.isfinite |
| 100 | or max(abs(q.x), abs(q.y), abs(q.z)) &gt; 1e-6 or abs(abs(q.w) - 1) &gt; 1e-6 | Function or method call | Applies max to abs(q.x), abs(q.y), abs(q.z). | Runs when PhysicalFrontier.map_received reaches the expression. | max |
| 101 | or not 0 &lt; info.width * info.height &lt;= 1_000_000 | Statement / continuation | Contributes or not 0 &lt; info.width * info.height &lt;= 1_000_000 to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.map_received; effects depend on adjacent lines. | Enclosing construct |
| 102 | or not self.source_fresh(msg.header.stamp, 4.0)): | Function or method call | Applies self.source_fresh to msg.header.stamp, 4.0. | Runs when PhysicalFrontier.map_received reaches the expression. | self.source_fresh |
| 103 | self.grid = None | Assignment / annotation | Updates self.grid from None. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | self.grid |
| 104 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 105 | cells = np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width) | Assignment / annotation | Updates cells from np.asarray(msg.data, dtype=np.int8).reshape(info.height, info.width). | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | cells |
| 106 | self.grid = FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance) | Assignment / annotation | Updates self.grid from FrontierGrid(cells, resolution, (origin.position.x, origin.position.y), self.clearance). | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | self.grid |
| 107 | self.map_stamp = msg.header.stamp | Assignment / annotation | Updates self.map_stamp from msg.header.stamp. | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | self.map_stamp |
| 108 | self.map_at = time.monotonic() | Assignment / annotation | Updates self.map_at from time.monotonic(). | Evaluated in PhysicalFrontier.map_received; state changes may affect later calls. | self.map_at |
| 109 | self.coverage.publish(Float64(data=float(np.count_nonzero(cells &gt;= 0) * resolution ** 2))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Float64(data=float(np.count_nonzero(cells &gt;= 0) * resolution ** 2)). Runs in PhysicalFrontier.map_received. | self.coverage.publish |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def depth_received(self, msg): | Function definition | Binds depth_received with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | depth_received |
| 112 | self.depth_at = float("-inf") | Assignment / annotation | Updates self.depth_at from float('-inf'). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | self.depth_at |
| 113 | if not self.source_fresh(msg.header.stamp, .5): | Conditional | Checks not self.source_fresh(msg.header.stamp, 0.5). | Only the matching branch executes in PhysicalFrontier.depth_received. | Branch body |
| 114 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 115 | dtype = {"16UC1": "u2", "32FC1": "f4"}.get(msg.encoding) | Assignment / annotation | Updates dtype from {'16UC1': 'u2', '32FC1': 'f4'}.get(msg.encoding). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | dtype |
| 116 | if not dtype or min(msg.width, msg.height) &lt; 16: | Conditional | Checks not dtype or min(msg.width, msg.height) &lt; 16. | Only the matching branch executes in PhysicalFrontier.depth_received. | Branch body |
| 117 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 118 | dtype = np.dtype(("&gt;" if msg.is_bigendian else "&lt;") + dtype) | Assignment / annotation | Updates dtype from np.dtype(('&gt;' if msg.is_bigendian else '&lt;') + dtype). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | dtype |
| 119 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.depth_received; effects depend on adjacent lines. | Enclosing construct |
| 120 | depth = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data, | Assignment / annotation | Updates depth from np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data, strides=(msg.step, dtype.itemsize)). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | depth |
| 121 | strides=(msg.step, dtype.itemsize)) | Statement / continuation | Contributes strides=(msg.step, dtype.itemsize)) to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.depth_received; effects depend on adjacent lines. | Enclosing construct |
| 122 | except (ValueError, TypeError): | Statement / continuation | Contributes except (ValueError, TypeError): to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.depth_received; effects depend on adjacent lines. | Enclosing construct |
| 123 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 124 | center = depth[msg.height // 4:msg.height * 3 // 4:4, msg.width // 4:msg.width * 3 // 4:4] | Assignment / annotation | Updates center from depth[msg.height // 4:msg.height * 3 // 4:4, msg.width // 4:msg.width * 3 // 4:4]. | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | center |
| 125 | valid = np.isfinite(center) & (center &gt; 0) | Assignment / annotation | Updates valid from np.isfinite(center) & (center &gt; 0). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | valid |
| 126 | if np.mean(valid) &lt; .75: | Conditional | Checks np.mean(valid) &lt; 0.75. | Only the matching branch executes in PhysicalFrontier.depth_received. | Branch body |
| 127 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 128 | limit = 650 if msg.encoding == "16UC1" else .65 | Assignment / annotation | Updates limit from 650 if msg.encoding == '16UC1' else 0.65. | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | limit |
| 129 | if np.any(center[valid] &lt; limit): | Conditional | Checks np.any(center[valid] &lt; limit). | Only the matching branch executes in PhysicalFrontier.depth_received. | Branch body |
| 130 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 131 | self.depth_stamp = msg.header.stamp | Assignment / annotation | Updates self.depth_stamp from msg.header.stamp. | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | self.depth_stamp |
| 132 | self.depth_at = time.monotonic() | Assignment / annotation | Updates self.depth_at from time.monotonic(). | Evaluated in PhysicalFrontier.depth_received; state changes may affect later calls. | self.depth_at |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def report(self, text): | Function definition | Binds report with arguments self, text . | Defines the callable during module or class initialization; body runs on invocation. | report |
| 135 | if text != self.last_status: | Conditional | Checks text != self.last_status. | Only the matching branch executes in PhysicalFrontier.report. | Branch body |
| 136 | self.status.publish(String(data=text)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=text). Runs in PhysicalFrontier.report. | self.status.publish |
| 137 | self.last_status = text | Assignment / annotation | Updates self.last_status from text. | Evaluated in PhysicalFrontier.report; state changes may affect later calls. | self.last_status |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | def send(self, command, allowed=False): | Function definition | Binds send with arguments self, command, allowed=False . | Defines the callable during module or class initialization; body runs on invocation. | send |
| 140 | self.preview.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in PhysicalFrontier.send. | self.preview.publish |
| 141 | if self.motion is None: | Conditional | Checks self.motion is None. | Only the matching branch executes in PhysicalFrontier.send. | Branch body |
| 142 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 143 | competing = self.count_publishers(SDK_VELOCITY) != 1 | Assignment / annotation | Updates competing from self.count_publishers(SDK_VELOCITY) != 1. | Evaluated in PhysicalFrontier.send; state changes may affect later calls. | competing |
| 144 | if allowed and not competing: | Conditional | Checks allowed and (not competing). | Only the matching branch executes in PhysicalFrontier.send. | Branch body |
| 145 | self.motion.publish(command) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | command. Runs in PhysicalFrontier.send. | self.motion.publish |
| 146 | self.owns_motion = bool(command.linear.x or command.angular.z) | Assignment / annotation | Updates self.owns_motion from bool(command.linear.x or command.angular.z). | Evaluated in PhysicalFrontier.send; state changes may affect later calls. | self.owns_motion |
| 147 | elif self.owns_motion: | Conditional | Checks self.owns_motion. | Only the matching branch executes in PhysicalFrontier.send. | Branch body |
| 148 | self.motion.publish(Twist()) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Twist(). Runs in PhysicalFrontier.send. | self.motion.publish |
| 149 | self.owns_motion = False | Assignment / annotation | Updates self.owns_motion from False. | Evaluated in PhysicalFrontier.send; state changes may affect later calls. | self.owns_motion |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | def stop(self, reason): | Function definition | Binds stop with arguments self, reason . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 152 | self.progress_at = time.monotonic() | Assignment / annotation | Updates self.progress_at from time.monotonic(). | Evaluated in PhysicalFrontier.stop; state changes may affect later calls. | self.progress_at |
| 153 | self.send(Twist()) | Function or method call | Applies self.send to Twist(). | Runs when PhysicalFrontier.stop reaches the expression. | self.send |
| 154 | self.report(reason) | Function or method call | Applies self.report to reason. | Runs when PhysicalFrontier.stop reaches the expression. | self.report |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | def show_path(self, points): | Function definition | Binds show_path with arguments self, points . | Defines the callable during module or class initialization; body runs on invocation. | show_path |
| 157 | path = Path() | Assignment / annotation | Updates path from Path(). | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | path |
| 158 | path.header.frame_id = "map" | Assignment / annotation | Updates path.header.frame_id from 'map'. | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | path.header.frame_id |
| 159 | path.header.stamp = self.get_clock().now().to_msg() | Assignment / annotation | Updates path.header.stamp from self.get_clock().now().to_msg(). | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | path.header.stamp |
| 160 | for x, y in points: | Iteration | Binds (x, y) for members of points. | Repeats the enclosed operations in PhysicalFrontier.show_path. | Loop body |
| 161 | pose = PoseStamped(header=path.header) | Assignment / annotation | Updates pose from PoseStamped(header=path.header). | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | pose |
| 162 | pose.pose.position.x, pose.pose.position.y = x, y | Assignment / annotation | Updates (pose.pose.position.x, pose.pose.position.y) from (x, y). | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | (pose.pose.position.x, pose.pose.position.y) |
| 163 | pose.pose.orientation.w = 1.0 | Assignment / annotation | Updates pose.pose.orientation.w from 1.0. | Evaluated in PhysicalFrontier.show_path; state changes may affect later calls. | pose.pose.orientation.w |
| 164 | path.poses.append(pose) | Function or method call | Applies path.poses.append to pose. | Runs when PhysicalFrontier.show_path reaches the expression. | path.poses.append |
| 165 | self.path.publish(path) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | path. Runs in PhysicalFrontier.show_path. | self.path.publish |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def tick(self): | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 168 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | now |
| 169 | if not self.exploration_enabled: | Conditional | Checks not self.exploration_enabled. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 170 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 171 | if self.grid is None or now - self.map_at &gt; 3 or not self.source_fresh(self.map_stamp, 4.0): | Conditional | Checks self.grid is None or now - self.map_at &gt; 3 or (not self.source_fresh(self.map_stamp, 4.0)). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 172 | self.stop("Waiting for fresh occupancy map") | Function or method call | Applies self.stop to 'Waiting for fresh occupancy map'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 173 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 174 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.tick; effects depend on adjacent lines. | Enclosing construct |
| 175 | base = self.tf.lookup_transform("map", self.base, Time()) | Assignment / annotation | Updates base from self.tf.lookup_transform('map', self.base, Time()). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | base |
| 176 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.tick; effects depend on adjacent lines. | Enclosing construct |
| 177 | self.stop("Waiting for map-to-base TF") | Function or method call | Applies self.stop to 'Waiting for map-to-base TF'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 178 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 179 | if not self.source_fresh(base.header.stamp, .6): | Conditional | Checks not self.source_fresh(base.header.stamp, 0.6). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 180 | self.stop("Map-to-base TF is stale") | Function or method call | Applies self.stop to 'Map-to-base TF is stale'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 181 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 182 | translation, rotation = base.transform.translation, base.transform.rotation | Assignment / annotation | Updates (translation, rotation) from (base.transform.translation, base.transform.rotation). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | (translation, rotation) |
| 183 | position = (translation.x, translation.y) | Assignment / annotation | Updates position from (translation.x, translation.y). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | position |
| 184 | yaw = math.atan2(2 * (rotation.w * rotation.z + rotation.x * rotation.y), | Assignment / annotation | Updates yaw from math.atan2(2 * (rotation.w * rotation.z + rotation.x * rotation.y), 1 - 2 * (rotation.y ** 2 + rotation.z ** 2)). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | yaw |
| 185 | 1 - 2 * (rotation.y ** 2 + rotation.z ** 2)) | Statement / continuation | Contributes 1 - 2 * (rotation.y ** 2 + rotation.z ** 2)) to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.tick; effects depend on adjacent lines. | Enclosing construct |
| 186 | if not all(math.isfinite(value) for value in (*position, yaw)): | Conditional | Checks not all((math.isfinite(value) for value in (*position, yaw))). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 187 | self.stop("Invalid base pose") | Function or method call | Applies self.stop to 'Invalid base pose'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 188 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 189 | if self.route and math.dist(position, self.route[-1]) &lt;= .20: | Conditional | Checks self.route and math.dist(position, self.route[-1]) &lt;= 0.2. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 190 | self.visited.append(self.route[-1]) | Function or method call | Applies self.visited.append to self.route[-1]. | Runs when PhysicalFrontier.tick reaches the expression. | self.visited.append |
| 191 | self.route.clear() | Function or method call | Applies self.route.clear to the configured arguments. | Runs when PhysicalFrontier.tick reaches the expression. | self.route.clear |
| 192 | self.show_path(()) | Function or method call | Applies self.show_path to (). | Runs when PhysicalFrontier.tick reaches the expression. | self.show_path |
| 193 | while len(self.route) &gt; 1 and math.dist(position, self.route[0]) &lt; .15: | Conditional loop | Repeats while len(self.route) &gt; 1 and math.dist(position, self.route[0]) &lt; 0.15 is true. | Runs until the guard changes or control exits. | Loop body |
| 194 | self.route.popleft() | Function or method call | Applies self.route.popleft to the configured arguments. | Runs when PhysicalFrontier.tick reaches the expression. | self.route.popleft |
| 195 | if self.route: | Conditional | Checks self.route. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 196 | segments = zip((position, *tuple(self.route)[:-1]), self.route) | Assignment / annotation | Updates segments from zip((position, *tuple(self.route)[:-1]), self.route). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | segments |
| 197 | if not all(self.grid.segment_clear(a, b) for a, b in segments): | Conditional | Checks not all((self.grid.segment_clear(a, b) for a, b in segments)). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 198 | self.route.clear() | Function or method call | Applies self.route.clear to the configured arguments. | Runs when PhysicalFrontier.tick reaches the expression. | self.route.clear |
| 199 | self.show_path(()) | Function or method call | Applies self.show_path to (). | Runs when PhysicalFrontier.tick reaches the expression. | self.show_path |
| 200 | if not self.route and now &gt;= self.next_plan: | Conditional | Checks not self.route and now &gt;= self.next_plan. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 201 | self.next_plan = now + 1. | Assignment / annotation | Updates self.next_plan from now + 1.0. | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | self.next_plan |
| 202 | self.route.extend(self.grid.route(position, self.visited)) | Function or method call | Applies self.route.extend to self.grid.route(position, self.visited). | Runs when PhysicalFrontier.tick reaches the expression. | self.route.extend |
| 203 | self.show_path((position, *self.route) if self.route else ()) | Function or method call | Applies self.show_path to (position, *self.route) if self.route else (). | Runs when PhysicalFrontier.tick reaches the expression. | self.show_path |
| 204 | self.progress_pose, self.progress_at = (*position, yaw), now | Assignment / annotation | Updates (self.progress_pose, self.progress_at) from ((*position, yaw), now). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | (self.progress_pose, self.progress_at) |
| 205 | if not self.route: | Conditional | Checks not self.route. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 206 | self.stop("No reachable frontier with configured clearance") | Function or method call | Applies self.stop to 'No reachable frontier with configured clearance'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 207 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 208 | target = self.route[0] | Assignment / annotation | Updates target from self.route[0]. | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | target |
| 209 | for point in self.route: | Iteration | Binds point for members of self.route. | Repeats the enclosed operations in PhysicalFrontier.tick. | Loop body |
| 210 | if math.dist(position, point) &gt; .40 or not self.grid.segment_clear(position, point): | Conditional | Checks math.dist(position, point) &gt; 0.4 or not self.grid.segment_clear(position, point). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 211 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in PhysicalFrontier.tick; effects depend on adjacent lines. | Enclosing construct |
| 212 | target = point | Assignment / annotation | Updates target from point. | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | target |
| 213 | heading = math.atan2(target[1] - position[1], target[0] - position[0]) | Assignment / annotation | Updates heading from math.atan2(target[1] - position[1], target[0] - position[0]). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | heading |
| 214 | error = math.remainder(heading - yaw, math.tau) | Assignment / annotation | Updates error from math.remainder(heading - yaw, math.tau). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | error |
| 215 | command = Twist() | Assignment / annotation | Updates command from Twist(). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | command |
| 216 | command.angular.z = max(-.25, min(.25, error)) | Assignment / annotation | Updates command.angular.z from max(-0.25, min(0.25, error)). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | command.angular.z |
| 217 | if abs(error) &lt; .35: | Conditional | Checks abs(error) &lt; 0.35. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 218 | command.linear.x = min(.15, math.dist(position, target)) | Assignment / annotation | Updates command.linear.x from min(0.15, math.dist(position, target)). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | command.linear.x |
| 219 | if not self.drive: | Conditional | Checks not self.drive. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 220 | self.send(command) | Function or method call | Applies self.send to command. | Runs when PhysicalFrontier.tick reaches the expression. | self.send |
| 221 | self.report("Previewing frontier route") | Function or method call | Applies self.report to 'Previewing frontier route'. | Runs when PhysicalFrontier.tick reaches the expression. | self.report |
| 222 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 223 | if (now - self.permit_at &gt; .45 or now - self.depth_at &gt; .45 | Conditional | Checks now - self.permit_at &gt; 0.45 or now - self.depth_at &gt; 0.45 or (not self.source_fresh(self.depth_stamp, 0.5)) or (self.count_publishers(SDK_VELOCITY) != 1). | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 224 | or not self.source_fresh(self.depth_stamp, .5) | Function or method call | Applies self.source_fresh to self.depth_stamp, 0.5. | Runs when PhysicalFrontier.tick reaches the expression. | self.source_fresh |
| 225 | or self.count_publishers(SDK_VELOCITY) != 1): | Function or method call | Applies self.count_publishers to SDK_VELOCITY. | Runs when PhysicalFrontier.tick reaches the expression. | self.count_publishers |
| 226 | self.progress_pose, self.progress_at = (*position, yaw), now | Assignment / annotation | Updates (self.progress_pose, self.progress_at) from ((*position, yaw), now). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | (self.progress_pose, self.progress_at) |
| 227 | self.stop("Waiting for permit, clear live depth, and exclusive command ownership") | Function or method call | Applies self.stop to 'Waiting for permit, clear live depth, and exclusive command ownership'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 228 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 229 | px, py, last_yaw = self.progress_pose | Assignment / annotation | Updates (px, py, last_yaw) from self.progress_pose. | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | (px, py, last_yaw) |
| 230 | if math.dist(position, (px, py)) &gt; .08 or abs(math.remainder(yaw - last_yaw, math.tau)) &gt; .12: | Conditional | Checks math.dist(position, (px, py)) &gt; 0.08 or abs(math.remainder(yaw - last_yaw, math.tau)) &gt; 0.12. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 231 | self.progress_pose, self.progress_at = (*position, yaw), now | Assignment / annotation | Updates (self.progress_pose, self.progress_at) from ((*position, yaw), now). | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | (self.progress_pose, self.progress_at) |
| 232 | if self.stalled or now - self.progress_at &gt; 5: | Conditional | Checks self.stalled or now - self.progress_at &gt; 5. | Only the matching branch executes in PhysicalFrontier.tick. | Branch body |
| 233 | self.stalled = True | Assignment / annotation | Updates self.stalled from True. | Evaluated in PhysicalFrontier.tick; state changes may affect later calls. | self.stalled |
| 234 | self.stop("Motion stalled. Release the permit before retrying.") | Function or method call | Applies self.stop to 'Motion stalled. Release the permit before retrying.'. | Runs when PhysicalFrontier.tick reaches the expression. | self.stop |
| 235 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 236 | self.send(command, allowed=True) | Function or method call | Applies self.send to command. | Runs when PhysicalFrontier.tick reaches the expression. | self.send |
| 237 | self.report("Following frontier route") | Function or method call | Applies self.report to 'Following frontier route'. | Runs when PhysicalFrontier.tick reaches the expression. | self.report |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 241 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 242 | node = PhysicalFrontier() | Assignment / annotation | Updates node from PhysicalFrontier(). | Evaluated in main; state changes may affect later calls. | node |
| 243 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 244 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 245 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 246 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 248 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 249 | node.send(Twist()) | Function or method call | Applies node.send to Twist(). | Runs when main reaches the expression. | node.send |
| 250 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-de33c51e650fc2"></a>

#### 10.155 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py

- Package and format booster_t2_slam · python · mode depends on caller. 76 lines.
- Role Send RViz goals to Nav2 and publish the resulting path for inspection..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions RgbdNavigationGoal L14, main L68, __init__ L15, plan L25, goal_response L41, show_path L53.

**Original source with line numbers**

```python
    1  """Send RViz goals to Nav2 and publish the resulting path for inspection."""
    2  
    3  import rclpy
    4  from action_msgs.msg import GoalStatus
    5  from geometry_msgs.msg import PoseStamped
    6  from nav2_msgs.action import ComputePathToPose
    7  from nav_msgs.msg import Path
    8  from rclpy.action import ActionClient
    9  from rclpy.executors import ExternalShutdownException
   10  from rclpy.node import Node
   11  from rclpy.qos import DurabilityPolicy, QoSProfile
   12  
   13  
   14  class RgbdNavigationGoal(Node):
   15      def __init__(self):
   16          super().__init__("rgbd_navigation_goal")
   17          self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose")
   18          self.path_pub = self.create_publisher(
   19              Path, "/rgbd_navigation/path",
   20              QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
   21          )
   22          self.goal_sub = self.create_subscription(PoseStamped, "/goal_pose", self.plan, 10)
   23          self.pending = None
   24  
   25      def plan(self, pose):
   26          if self.pending is not None:
   27              self.get_logger().warning("Wait for the current plan before sending another goal.")
   28              return
   29  
   30          empty_path = Path()
   31          empty_path.header = pose.header
   32          self.path_pub.publish(empty_path)
   33          if pose.header.frame_id != "map" or not self.planner.server_is_ready():
   34              self.get_logger().warning("Use a goal in the map frame once the planner is ready.")
   35              return
   36  
   37          goal = ComputePathToPose.Goal(goal=pose, planner_id="GridBased")
   38          self.pending = self.planner.send_goal_async(goal)
   39          self.pending.add_done_callback(self.goal_response)
   40  
   41      def goal_response(self, future):
   42          self.pending = None
   43          try:
   44              handle = future.result()
   45              if not handle.accepted:
   46                  self.get_logger().warning("Nav2 rejected the planning goal.")
   47                  return
   48              self.pending = handle.get_result_async()
   49              self.pending.add_done_callback(self.show_path)
   50          except Exception as error:
   51              self.get_logger().error(f"Could not send the planning goal: {error}")
   52  
   53      def show_path(self, future):
   54          self.pending = None
   55          try:
   56              response = future.result()
   57              if response.status != GoalStatus.STATUS_SUCCEEDED:
   58                  self.get_logger().warning(
   59                      f"No path ({response.result.error_code}): {response.result.error_msg}"
   60                  )
   61                  return
   62              self.path_pub.publish(response.result.path)
   63              self.get_logger().info(f"Path planned with {len(response.result.path.poses)} poses.")
   64          except Exception as error:
   65              self.get_logger().error(f"Could not read the planning result: {error}")
   66  
   67  
   68  def main():
   69      with rclpy.init():
   70          node = RgbdNavigationGoal()
   71          try:
   72              rclpy.spin(node)
   73          except (KeyboardInterrupt, ExternalShutdownException):
   74              pass
   75          finally:
   76              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Send RViz goals to Nav2 and publish the resulting path for inspection.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from action_msgs.msg import GoalStatus | Python import | from action_msgs.msg import GoalStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from geometry_msgs.msg import PoseStamped | Python import | from geometry_msgs.msg import PoseStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from nav2_msgs.action import ComputePathToPose | Python import | from nav2_msgs.action import ComputePathToPose | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from nav_msgs.msg import Path | Python import | from nav_msgs.msg import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.action import ActionClient | Python import | from rclpy.action import ActionClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.qos import DurabilityPolicy, QoSProfile | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | class RgbdNavigationGoal(Node): | Class definition | Binds RgbdNavigationGoal with bases Node. | Class body is evaluated when the definition is reached. | RgbdNavigationGoal |
| 15 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 16 | super().__init__("rgbd_navigation_goal") | Function or method call | Applies super().__init__ to 'rgbd_navigation_goal'. | Runs when RgbdNavigationGoal.__init__ reaches the expression. | super().__init__ |
| 17 | self.planner = ActionClient(self, ComputePathToPose, "/compute_path_to_pose") | Action client | Prepares the typed action endpoint for asynchronous goals, results and cancellation. | self, ComputePathToPose, '/compute_path_to_pose'. Runs in RgbdNavigationGoal.__init__. | ActionClient |
| 18 | self.path_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Path, '/rgbd_navigation/path', QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). Runs in RgbdNavigationGoal.__init__. | self.create_publisher |
| 19 | Path, "/rgbd_navigation/path", | Statement / continuation | Contributes Path, "/rgbd_navigation/path", to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 | QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL), | Function or method call | Applies QoSProfile to the configured arguments. | Runs when RgbdNavigationGoal.__init__ reaches the expression. | QoSProfile |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | self.goal_sub = self.create_subscription(PoseStamped, "/goal_pose", self.plan, 10) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | PoseStamped, '/goal_pose', self.plan, 10. Runs in RgbdNavigationGoal.__init__. | self.create_subscription |
| 23 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in RgbdNavigationGoal.__init__; state changes may affect later calls. | self.pending |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def plan(self, pose): | Function definition | Binds plan with arguments self, pose . | Defines the callable during module or class initialization; body runs on invocation. | plan |
| 26 | if self.pending is not None: | Conditional | Checks self.pending is not None. | Only the matching branch executes in RgbdNavigationGoal.plan. | Branch body |
| 27 | self.get_logger().warning("Wait for the current plan before sending another goal.") | Function or method call | Applies self.get_logger().warning to 'Wait for the current plan before sending another goal.'. | Runs when RgbdNavigationGoal.plan reaches the expression. | self.get_logger().warning |
| 28 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | empty_path = Path() | Assignment / annotation | Updates empty_path from Path(). | Evaluated in RgbdNavigationGoal.plan; state changes may affect later calls. | empty_path |
| 31 | empty_path.header = pose.header | Assignment / annotation | Updates empty_path.header from pose.header. | Evaluated in RgbdNavigationGoal.plan; state changes may affect later calls. | empty_path.header |
| 32 | self.path_pub.publish(empty_path) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | empty_path. Runs in RgbdNavigationGoal.plan. | self.path_pub.publish |
| 33 | if pose.header.frame_id != "map" or not self.planner.server_is_ready(): | Conditional | Checks pose.header.frame_id != 'map' or not self.planner.server_is_ready(). | Only the matching branch executes in RgbdNavigationGoal.plan. | Branch body |
| 34 | self.get_logger().warning("Use a goal in the map frame once the planner is ready.") | Function or method call | Applies self.get_logger().warning to 'Use a goal in the map frame once the planner is ready.'. | Runs when RgbdNavigationGoal.plan reaches the expression. | self.get_logger().warning |
| 35 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | goal = ComputePathToPose.Goal(goal=pose, planner_id="GridBased") | Assignment / annotation | Updates goal from ComputePathToPose.Goal(goal=pose, planner_id='GridBased'). | Evaluated in RgbdNavigationGoal.plan; state changes may affect later calls. | goal |
| 38 | self.pending = self.planner.send_goal_async(goal) | API call | Invokes self.planner.send_goal_async with the resolved arguments. | goal. Runs in RgbdNavigationGoal.plan. | self.planner.send_goal_async |
| 39 | self.pending.add_done_callback(self.goal_response) | Future callback registration | Schedules the handler when the asynchronous operation finishes. | self.goal_response. Runs in RgbdNavigationGoal.plan. | self.pending.add_done_callback |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def goal_response(self, future): | Function definition | Binds goal_response with arguments self, future . | Defines the callable during module or class initialization; body runs on invocation. | goal_response |
| 42 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in RgbdNavigationGoal.goal_response; state changes may affect later calls. | self.pending |
| 43 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.goal_response; effects depend on adjacent lines. | Enclosing construct |
| 44 | handle = future.result() | Assignment / annotation | Updates handle from future.result(). | Evaluated in RgbdNavigationGoal.goal_response; state changes may affect later calls. | handle |
| 45 | if not handle.accepted: | Conditional | Checks not handle.accepted. | Only the matching branch executes in RgbdNavigationGoal.goal_response. | Branch body |
| 46 | self.get_logger().warning("Nav2 rejected the planning goal.") | Function or method call | Applies self.get_logger().warning to 'Nav2 rejected the planning goal.'. | Runs when RgbdNavigationGoal.goal_response reaches the expression. | self.get_logger().warning |
| 47 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 48 | self.pending = handle.get_result_async() | API call | Invokes handle.get_result_async with the resolved arguments. | handle.get_result_async. Runs in RgbdNavigationGoal.goal_response. | handle.get_result_async |
| 49 | self.pending.add_done_callback(self.show_path) | Future callback registration | Schedules the handler when the asynchronous operation finishes. | self.show_path. Runs in RgbdNavigationGoal.goal_response. | self.pending.add_done_callback |
| 50 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.goal_response; effects depend on adjacent lines. | Enclosing construct |
| 51 | self.get_logger().error(f"Could not send the planning goal: {error}") | Function or method call | Applies self.get_logger().error to f'Could not send the planning goal: {error}'. | Runs when RgbdNavigationGoal.goal_response reaches the expression. | self.get_logger().error |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def show_path(self, future): | Function definition | Binds show_path with arguments self, future . | Defines the callable during module or class initialization; body runs on invocation. | show_path |
| 54 | self.pending = None | Assignment / annotation | Updates self.pending from None. | Evaluated in RgbdNavigationGoal.show_path; state changes may affect later calls. | self.pending |
| 55 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.show_path; effects depend on adjacent lines. | Enclosing construct |
| 56 | response = future.result() | Assignment / annotation | Updates response from future.result(). | Evaluated in RgbdNavigationGoal.show_path; state changes may affect later calls. | response |
| 57 | if response.status != GoalStatus.STATUS_SUCCEEDED: | Conditional | Checks response.status != GoalStatus.STATUS_SUCCEEDED. | Only the matching branch executes in RgbdNavigationGoal.show_path. | Branch body |
| 58 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to f'No path ({response.result.error_code}): {response.result.error_msg}'. | Runs when RgbdNavigationGoal.show_path reaches the expression. | self.get_logger().warning |
| 59 | f"No path ({response.result.error_code}): {response.result.error_msg}" | Statement / continuation | Contributes f"No path ({response.result.error_code}): {response.result.error_msg}" to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.show_path; effects depend on adjacent lines. | Enclosing construct |
| 60 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 62 | self.path_pub.publish(response.result.path) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | response.result.path. Runs in RgbdNavigationGoal.show_path. | self.path_pub.publish |
| 63 | self.get_logger().info(f"Path planned with {len(response.result.path.poses)} poses.") | Function or method call | Applies self.get_logger().info to f'Path planned with {len(response.result.path.poses)} poses.'. | Runs when RgbdNavigationGoal.show_path reaches the expression. | self.get_logger().info |
| 64 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in RgbdNavigationGoal.show_path; effects depend on adjacent lines. | Enclosing construct |
| 65 | self.get_logger().error(f"Could not read the planning result: {error}") | Function or method call | Applies self.get_logger().error to f'Could not read the planning result: {error}'. | Runs when RgbdNavigationGoal.show_path reaches the expression. | self.get_logger().error |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 69 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 70 | node = RgbdNavigationGoal() | Assignment / annotation | Updates node from RgbdNavigationGoal(). | Evaluated in main; state changes may affect later calls. | node |
| 71 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 72 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 73 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 74 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 76 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-4a405db628f2f7"></a>

#### 10.156 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py

- Package and format booster_t2_slam · python · mode depends on caller. 349 lines.
- Role Offline RGB-D playback for Booster T2 Visual SLAM..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py](#f-1b0b5bae5f4cee).
- Referenced by No incoming static filename match.
- Definitions RGBDPlaybackNode L22, main L322, __init__ L24, param L175, create_camera_info L178, playback_callback L231.

**Original source with line numbers**

```python
    1  """Offline RGB-D playback for Booster T2 Visual SLAM."""
    2  
    3  import math
    4  import time
    5  from pathlib import Path
    6  
    7  import rclpy
    8  
    9  from rclpy.node import Node
   10  from rclpy.qos import qos_profile_sensor_data
   11  from rclpy.executors import ExternalShutdownException
   12  
   13  from sensor_msgs.msg import Image
   14  from sensor_msgs.msg import CameraInfo
   15  
   16  from cv_bridge import CvBridge
   17  
   18  from booster_t2_slam.tum_dataset import load_dataset
   19  from booster_t2_slam.tum_dataset import load_pair
   20  
   21  
   22  class RGBDPlaybackNode(Node):
   23  
   24      def __init__(self):
   25          super().__init__("rgbd_playback_node")
   26  
   27          default_dataset = str(
   28              Path.home()
   29              / "booster_t2_sim"
   30              / "02_offline"
   31              / "datasets"
   32              / "rgbd_dataset_freiburg1_desk"
   33          )
   34  
   35          self.declare_parameter(
   36              "dataset_root", default_dataset
   37          )
   38  
   39          self.declare_parameter(
   40              "playback_rate", 1.0
   41          )
   42  
   43          self.declare_parameter(
   44              "max_difference", 0.020
   45          )
   46  
   47          self.declare_parameter(
   48              "start_delay", 5.0
   49          )
   50  
   51          self.declare_parameter(
   52              "loop", False
   53          )
   54  
   55          self.declare_parameter(
   56              "frame_id", "camera_optical_frame"
   57          )
   58  
   59          self.declare_parameter(
   60              "rgb_topic",
   61              "/boostercamera/head/rgb",
   62          )
   63  
   64          self.declare_parameter(
   65              "depth_topic",
   66              "/boostercamera/head/depth",
   67          )
   68  
   69          self.declare_parameter(
   70              "camera_info_topic",
   71              "/boostercamera/head/rgb/camera_info",
   72          )
   73  
   74          self.declare_parameter("fx", 525.0)
   75          self.declare_parameter("fy", 525.0)
   76          self.declare_parameter("cx", 319.5)
   77          self.declare_parameter("cy", 239.5)
   78  
   79          self.dataset_root = self.param(
   80              "dataset_root"
   81          )
   82  
   83          self.playback_rate = self.param(
   84              "playback_rate"
   85          )
   86  
   87          self.max_difference = self.param(
   88              "max_difference"
   89          )
   90  
   91          self.start_delay = self.param(
   92              "start_delay"
   93          )
   94  
   95          self.loop = self.param("loop")
   96  
   97          self.frame_id = self.param("frame_id")
   98  
   99          if (
  100              not math.isfinite(self.playback_rate)
  101              or self.playback_rate <= 0
  102          ):
  103              raise ValueError(
  104                  "playback_rate must be finite and positive"
  105              )
  106  
  107          if (
  108              not math.isfinite(self.start_delay)
  109              or self.start_delay < 0
  110          ):
  111              raise ValueError(
  112                  "start_delay must be finite and nonnegative"
  113              )
  114  
  115          self.bridge = CvBridge()
  116  
  117          self.rgb_publisher = self.create_publisher(
  118              Image,
  119              self.param("rgb_topic"),
  120              qos_profile_sensor_data,
  121          )
  122  
  123          self.depth_publisher = self.create_publisher(
  124              Image,
  125              self.param("depth_topic"),
  126              qos_profile_sensor_data,
  127          )
  128  
  129          self.info_publisher = self.create_publisher(
  130              CameraInfo,
  131              self.param("camera_info_topic"),
  132              qos_profile_sensor_data,
  133          )
  134  
  135          _, _, self.pairs = load_dataset(
  136              self.dataset_root,
  137              self.max_difference,
  138          )
  139  
  140          self.camera_info = self.create_camera_info()
  141  
  142          self.index = 0
  143          self.published_count = 0
  144          self.finished = False
  145  
  146          self.recording_start = (
  147              self.pairs[0].rgb.timestamp
  148          )
  149  
  150          self.playback_start = (
  151              time.monotonic() + self.start_delay
  152          )
  153  
  154          self.timer = self.create_timer(
  155              0.005,
  156              self.playback_callback,
  157          )
  158  
  159          self.get_logger().info(
  160              f"Dataset: {self.dataset_root}"
  161          )
  162  
  163          self.get_logger().info(
  164              f"Associated pairs: {len(self.pairs)}"
  165          )
  166  
  167          self.get_logger().info(
  168              f"Playback rate: {self.playback_rate}x"
  169          )
  170  
  171          self.get_logger().info(
  172              f"Starting in {self.start_delay:.1f} seconds"
  173          )
  174  
  175      def param(self, name):
  176          return self.get_parameter(name).value
  177  
  178      def create_camera_info(self):
  179  
  180          fx = self.param("fx")
  181          fy = self.param("fy")
  182          cx = self.param("cx")
  183          cy = self.param("cy")
  184  
  185          if not all(
  186              math.isfinite(v)
  187              for v in (fx, fy, cx, cy)
  188          ):
  189              raise ValueError(
  190                  "Camera intrinsics must be finite"
  191              )
  192  
  193          if fx <= 0 or fy <= 0:
  194              raise ValueError(
  195                  "Focal lengths must be positive"
  196              )
  197  
  198          info = CameraInfo()
  199  
  200          info.header.frame_id = self.frame_id
  201  
  202          info.width = 640
  203          info.height = 480
  204  
  205          info.distortion_model = "plumb_bob"
  206  
  207          info.d = [
  208              0.0, 0.0, 0.0, 0.0, 0.0
  209          ]
  210  
  211          info.k = [
  212              fx, 0.0, cx,
  213              0.0, fy, cy,
  214              0.0, 0.0, 1.0,
  215          ]
  216  
  217          info.r = [
  218              1.0, 0.0, 0.0,
  219              0.0, 1.0, 0.0,
  220              0.0, 0.0, 1.0,
  221          ]
  222  
  223          info.p = [
  224              fx, 0.0, cx, 0.0,
  225              0.0, fy, cy, 0.0,
  226              0.0, 0.0, 1.0, 0.0,
  227          ]
  228  
  229          return info
  230  
  231      def playback_callback(self):
  232  
  233          if self.finished:
  234              return
  235  
  236          pair = self.pairs[self.index]
  237  
  238          recording_elapsed = (
  239              pair.rgb.timestamp
  240              - self.recording_start
  241          )
  242  
  243          scheduled_time = (
  244              self.playback_start
  245              + recording_elapsed / self.playback_rate
  246          )
  247  
  248          if time.monotonic() < scheduled_time:
  249              return
  250  
  251          rgb, depth = load_pair(pair)
  252  
  253          stamp = self.get_clock().now().to_msg()
  254  
  255          rgb_msg = self.bridge.cv2_to_imgmsg(
  256              rgb,
  257              encoding="bgr8",
  258          )
  259  
  260          depth_msg = self.bridge.cv2_to_imgmsg(
  261              depth,
  262              encoding="16UC1",
  263          )
  264  
  265          rgb_msg.header.stamp = stamp
  266          rgb_msg.header.frame_id = self.frame_id
  267  
  268          depth_msg.header.stamp = stamp
  269          depth_msg.header.frame_id = self.frame_id
  270  
  271          self.camera_info.header.stamp = stamp
  272  
  273          self.info_publisher.publish(
  274              self.camera_info
  275          )
  276  
  277          self.rgb_publisher.publish(rgb_msg)
  278  
  279          self.depth_publisher.publish(depth_msg)
  280  
  281          self.index += 1
  282          self.published_count += 1
  283  
  284          if self.published_count % 100 == 0:
  285  
  286              self.get_logger().info(
  287                  f"Published pairs: "
  288                  f"{self.published_count}"
  289              )
  290  
  291          if self.index >= len(self.pairs):
  292  
  293              self.get_logger().info(
  294                  f"Dataset playback completed: "
  295                  f"{self.published_count} pairs published"
  296              )
  297  
  298              if self.loop:
  299  
  300                  self.index = 0
  301  
  302                  self.playback_start = (
  303                      time.monotonic() + 0.1
  304                  )
  305  
  306                  self.get_logger().warning(
  307                      "Restarting dataset playback"
  308                  )
  309  
  310              else:
  311  
  312                  self.finished = True
  313  
  314                  self.timer.cancel()
  315  
  316                  self.get_logger().info(
  317                      "Playback finished. "
  318                      "Press Ctrl+C to exit."
  319                  )
  320  
  321  
  322  def main(args=None):
  323  
  324      rclpy.init(args=args)
  325  
  326      node = None
  327  
  328      try:
  329  
  330          node = RGBDPlaybackNode()
  331  
  332          rclpy.spin(node)
  333  
  334      except (
  335          KeyboardInterrupt,
  336          ExternalShutdownException,
  337      ):
  338          pass
  339  
  340      finally:
  341  
  342          if node is not None:
  343              node.destroy_node()
  344  
  345          rclpy.try_shutdown()
  346  
  347  
  348  if __name__ == "__main__":
  349      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Offline RGB-D playback for Booster T2 Visual SLAM.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from sensor_msgs.msg import CameraInfo | Python import | from sensor_msgs.msg import CameraInfo | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from booster_t2_slam.tum_dataset import load_dataset | Python import | from booster_t2_slam.tum_dataset import load_dataset | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from booster_t2_slam.tum_dataset import load_pair | Python import | from booster_t2_slam.tum_dataset import load_pair | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class RGBDPlaybackNode(Node): | Class definition | Binds RGBDPlaybackNode with bases Node. | Class body is evaluated when the definition is reached. | RGBDPlaybackNode |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 25 | super().__init__("rgbd_playback_node") | Function or method call | Applies super().__init__ to 'rgbd_playback_node'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | super().__init__ |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | default_dataset = str( | Assignment / annotation | Updates default_dataset from str(Path.home() / 'booster_t2_sim' / '02_offline' / 'datasets' / 'rgbd_dataset_freiburg1_desk'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | default_dataset |
| 28 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | Path.home |
| 29 | / "booster_t2_sim" | Statement / continuation | Contributes / "booster_t2_sim" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | / "02_offline" | Statement / continuation | Contributes / "02_offline" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 31 | / "datasets" | Statement / continuation | Contributes / "datasets" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 32 | / "rgbd_dataset_freiburg1_desk" | Statement / continuation | Contributes / "rgbd_dataset_freiburg1_desk" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'dataset_root', default_dataset. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 36 | "dataset_root", default_dataset | Statement / continuation | Contributes "dataset_root", default_dataset to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'playback_rate', 1.0. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 40 | "playback_rate", 1.0 | Statement / continuation | Contributes "playback_rate", 1.0 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'max_difference', 0.02. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 44 | "max_difference", 0.020 | Statement / continuation | Contributes "max_difference", 0.020 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 45 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'start_delay', 5.0. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 48 | "start_delay", 5.0 | Statement / continuation | Contributes "start_delay", 5.0 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'loop', False. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 52 | "loop", False | Statement / continuation | Contributes "loop", False to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'frame_id', 'camera_optical_frame'. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 56 | "frame_id", "camera_optical_frame" | Statement / continuation | Contributes "frame_id", "camera_optical_frame" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'rgb_topic', '/boostercamera/head/rgb'. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 60 | "rgb_topic", | Statement / continuation | Contributes "rgb_topic", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 61 | "/boostercamera/head/rgb", | Statement / continuation | Contributes "/boostercamera/head/rgb", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'depth_topic', '/boostercamera/head/depth'. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 65 | "depth_topic", | Statement / continuation | Contributes "depth_topic", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 66 | "/boostercamera/head/depth", | Statement / continuation | Contributes "/boostercamera/head/depth", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 67 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'camera_info_topic', '/boostercamera/head/rgb/camera_info'. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 70 | "camera_info_topic", | Statement / continuation | Contributes "camera_info_topic", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 71 | "/boostercamera/head/rgb/camera_info", | Statement / continuation | Contributes "/boostercamera/head/rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 72 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | self.declare_parameter("fx", 525.0) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fx', 525.0. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 75 | self.declare_parameter("fy", 525.0) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fy', 525.0. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 76 | self.declare_parameter("cx", 319.5) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'cx', 319.5. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 77 | self.declare_parameter("cy", 239.5) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'cy', 239.5. Runs in RGBDPlaybackNode.__init__. | self.declare_parameter |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | self.dataset_root = self.param( | Assignment / annotation | Updates self.dataset_root from self.param('dataset_root'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.dataset_root |
| 80 | "dataset_root" | Statement / continuation | Contributes "dataset_root" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 81 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | self.playback_rate = self.param( | Assignment / annotation | Updates self.playback_rate from self.param('playback_rate'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.playback_rate |
| 84 | "playback_rate" | Statement / continuation | Contributes "playback_rate" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | self.max_difference = self.param( | Assignment / annotation | Updates self.max_difference from self.param('max_difference'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.max_difference |
| 88 | "max_difference" | Statement / continuation | Contributes "max_difference" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.start_delay = self.param( | Assignment / annotation | Updates self.start_delay from self.param('start_delay'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.start_delay |
| 92 | "start_delay" | Statement / continuation | Contributes "start_delay" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | self.loop = self.param("loop") | Assignment / annotation | Updates self.loop from self.param('loop'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.loop |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | self.frame_id = self.param("frame_id") | Assignment / annotation | Updates self.frame_id from self.param('frame_id'). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.frame_id |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | if ( | Conditional | Checks not math.isfinite(self.playback_rate) or self.playback_rate &lt;= 0. | Only the matching branch executes in RGBDPlaybackNode.__init__. | Branch body |
| 100 | not math.isfinite(self.playback_rate) | Function or method call | Applies math.isfinite to self.playback_rate. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | math.isfinite |
| 101 | or self.playback_rate &lt;= 0 | Statement / continuation | Contributes or self.playback_rate &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 102 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 103 | raise ValueError( | Exception | Raises ValueError('playback_rate must be finite and positive'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 104 | "playback_rate must be finite and positive" | Statement / continuation | Contributes "playback_rate must be finite and positive" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 105 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | if ( | Conditional | Checks not math.isfinite(self.start_delay) or self.start_delay &lt; 0. | Only the matching branch executes in RGBDPlaybackNode.__init__. | Branch body |
| 108 | not math.isfinite(self.start_delay) | Function or method call | Applies math.isfinite to self.start_delay. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | math.isfinite |
| 109 | or self.start_delay &lt; 0 | Statement / continuation | Contributes or self.start_delay &lt; 0 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 110 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 111 | raise ValueError( | Exception | Raises ValueError('start_delay must be finite and nonnegative'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 112 | "start_delay must be finite and nonnegative" | Statement / continuation | Contributes "start_delay must be finite and nonnegative" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.bridge |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | self.rgb_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.param('rgb_topic'), qos_profile_sensor_data. Runs in RGBDPlaybackNode.__init__. | self.create_publisher |
| 118 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | self.param("rgb_topic"), | Function or method call | Applies self.param to 'rgb_topic'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.param |
| 120 | qos_profile_sensor_data, | Statement / continuation | Contributes qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | self.depth_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.param('depth_topic'), qos_profile_sensor_data. Runs in RGBDPlaybackNode.__init__. | self.create_publisher |
| 124 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 125 | self.param("depth_topic"), | Function or method call | Applies self.param to 'depth_topic'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.param |
| 126 | qos_profile_sensor_data, | Statement / continuation | Contributes qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 127 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | self.info_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | CameraInfo, self.param('camera_info_topic'), qos_profile_sensor_data. Runs in RGBDPlaybackNode.__init__. | self.create_publisher |
| 130 | CameraInfo, | Statement / continuation | Contributes CameraInfo, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 131 | self.param("camera_info_topic"), | Function or method call | Applies self.param to 'camera_info_topic'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.param |
| 132 | qos_profile_sensor_data, | Statement / continuation | Contributes qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 133 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | _, _, self.pairs = load_dataset( | Assignment / annotation | Updates (_, _, self.pairs) from load_dataset(self.dataset_root, self.max_difference). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | (_, _, self.pairs) |
| 136 | self.dataset_root, | Statement / continuation | Contributes self.dataset_root, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 137 | self.max_difference, | Statement / continuation | Contributes self.max_difference, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | self.camera_info = self.create_camera_info() | Assignment / annotation | Updates self.camera_info from self.create_camera_info(). | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.camera_info |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | self.index = 0 | Assignment / annotation | Updates self.index from 0. | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.index |
| 143 | self.published_count = 0 | Assignment / annotation | Updates self.published_count from 0. | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.published_count |
| 144 | self.finished = False | Assignment / annotation | Updates self.finished from False. | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.finished |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | self.recording_start = ( | Assignment / annotation | Updates self.recording_start from self.pairs[0].rgb.timestamp. | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.recording_start |
| 147 | self.pairs[0].rgb.timestamp | Statement / continuation | Contributes self.pairs[0].rgb.timestamp to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 148 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | self.playback_start = ( | Assignment / annotation | Updates self.playback_start from time.monotonic() + self.start_delay. | Evaluated in RGBDPlaybackNode.__init__; state changes may affect later calls. | self.playback_start |
| 151 | time.monotonic() + self.start_delay | Function or method call | Applies time.monotonic to the configured arguments. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | time.monotonic |
| 152 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | self.timer = self.create_timer( | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.005, self.playback_callback. Runs in RGBDPlaybackNode.__init__. | self.create_timer |
| 155 | 0.005, | Statement / continuation | Contributes 0.005, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 156 | self.playback_callback, | Statement / continuation | Contributes self.playback_callback, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 157 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Dataset: {self.dataset_root}'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.get_logger().info |
| 160 | f"Dataset: {self.dataset_root}" | Statement / continuation | Contributes f"Dataset: {self.dataset_root}" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 161 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Associated pairs: {len(self.pairs)}'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.get_logger().info |
| 164 | f"Associated pairs: {len(self.pairs)}" | Function or method call | Applies len to self.pairs. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | len |
| 165 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Playback rate: {self.playback_rate}x'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.get_logger().info |
| 168 | f"Playback rate: {self.playback_rate}x" | Statement / continuation | Contributes f"Playback rate: {self.playback_rate}x" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 169 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Starting in {self.start_delay:.1f} seconds'. | Runs when RGBDPlaybackNode.__init__ reaches the expression. | self.get_logger().info |
| 172 | f"Starting in {self.start_delay:.1f} seconds" | Statement / continuation | Contributes f"Starting in {self.start_delay:.1f} seconds" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 173 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def param(self, name): | Function definition | Binds param with arguments self, name . | Defines the callable during module or class initialization; body runs on invocation. | param |
| 176 | return self.get_parameter(name).value | ROS parameter lookup | Reads the current configured value. | name. Runs in RGBDPlaybackNode.param. | self.get_parameter |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def create_camera_info(self): | Function definition | Binds create_camera_info with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | create_camera_info |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | fx = self.param("fx") | Assignment / annotation | Updates fx from self.param('fx'). | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | fx |
| 181 | fy = self.param("fy") | Assignment / annotation | Updates fy from self.param('fy'). | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | fy |
| 182 | cx = self.param("cx") | Assignment / annotation | Updates cx from self.param('cx'). | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | cx |
| 183 | cy = self.param("cy") | Assignment / annotation | Updates cy from self.param('cy'). | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | cy |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if not all( | Conditional | Checks not all((math.isfinite(v) for v in (fx, fy, cx, cy))). | Only the matching branch executes in RGBDPlaybackNode.create_camera_info. | Branch body |
| 186 | math.isfinite(v) | Function or method call | Applies math.isfinite to v. | Runs when RGBDPlaybackNode.create_camera_info reaches the expression. | math.isfinite |
| 187 | for v in (fx, fy, cx, cy) | Statement / continuation | Contributes for v in (fx, fy, cx, cy) to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 188 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 189 | raise ValueError( | Exception | Raises ValueError('Camera intrinsics must be finite'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 190 | "Camera intrinsics must be finite" | Statement / continuation | Contributes "Camera intrinsics must be finite" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 191 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | if fx &lt;= 0 or fy &lt;= 0: | Conditional | Checks fx &lt;= 0 or fy &lt;= 0. | Only the matching branch executes in RGBDPlaybackNode.create_camera_info. | Branch body |
| 194 | raise ValueError( | Exception | Raises ValueError('Focal lengths must be positive'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 195 | "Focal lengths must be positive" | Statement / continuation | Contributes "Focal lengths must be positive" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 196 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | info = CameraInfo() | Assignment / annotation | Updates info from CameraInfo(). | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | info.header.frame_id = self.frame_id | Assignment / annotation | Updates info.header.frame_id from self.frame_id. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.header.frame_id |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | info.width = 640 | Assignment / annotation | Updates info.width from 640. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.width |
| 203 | info.height = 480 | Assignment / annotation | Updates info.height from 480. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.height |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | info.distortion_model = "plumb_bob" | Assignment / annotation | Updates info.distortion_model from 'plumb_bob'. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.distortion_model |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | info.d = [ | Assignment / annotation | Updates info.d from [0.0, 0.0, 0.0, 0.0, 0.0]. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.d |
| 208 | 0.0, 0.0, 0.0, 0.0, 0.0 | Statement / continuation | Contributes 0.0, 0.0, 0.0, 0.0, 0.0 to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 209 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | info.k = [ | Assignment / annotation | Updates info.k from [fx, 0.0, cx, 0.0, fy, cy, 0.0, 0.0, 1.0]. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.k |
| 212 | fx, 0.0, cx, | Statement / continuation | Contributes fx, 0.0, cx, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 213 | 0.0, fy, cy, | Statement / continuation | Contributes 0.0, fy, cy, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 214 | 0.0, 0.0, 1.0, | Statement / continuation | Contributes 0.0, 0.0, 1.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 215 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | info.r = [ | Assignment / annotation | Updates info.r from [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.r |
| 218 | 1.0, 0.0, 0.0, | Statement / continuation | Contributes 1.0, 0.0, 0.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 219 | 0.0, 1.0, 0.0, | Statement / continuation | Contributes 0.0, 1.0, 0.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 220 | 0.0, 0.0, 1.0, | Statement / continuation | Contributes 0.0, 0.0, 1.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 221 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | info.p = [ | Assignment / annotation | Updates info.p from [fx, 0.0, cx, 0.0, 0.0, fy, cy, 0.0, 0.0, 0.0, 1.0, 0.0]. | Evaluated in RGBDPlaybackNode.create_camera_info; state changes may affect later calls. | info.p |
| 224 | fx, 0.0, cx, 0.0, | Statement / continuation | Contributes fx, 0.0, cx, 0.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 225 | 0.0, fy, cy, 0.0, | Statement / continuation | Contributes 0.0, fy, cy, 0.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 226 | 0.0, 0.0, 1.0, 0.0, | Statement / continuation | Contributes 0.0, 0.0, 1.0, 0.0, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.create_camera_info; effects depend on adjacent lines. | Enclosing construct |
| 227 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | return info | Return | Exits with info. | Control and any result return to the caller. | Caller |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | def playback_callback(self): | Function definition | Binds playback_callback with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | playback_callback |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | if self.finished: | Conditional | Checks self.finished. | Only the matching branch executes in RGBDPlaybackNode.playback_callback. | Branch body |
| 234 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | pair = self.pairs[self.index] | Assignment / annotation | Updates pair from self.pairs[self.index]. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | pair |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | recording_elapsed = ( | Assignment / annotation | Updates recording_elapsed from pair.rgb.timestamp - self.recording_start. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | recording_elapsed |
| 239 | pair.rgb.timestamp | Statement / continuation | Contributes pair.rgb.timestamp to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 240 | - self.recording_start | Statement / continuation | Contributes - self.recording_start to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 241 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | scheduled_time = ( | Assignment / annotation | Updates scheduled_time from self.playback_start + recording_elapsed / self.playback_rate. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | scheduled_time |
| 244 | self.playback_start | Statement / continuation | Contributes self.playback_start to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 245 | + recording_elapsed / self.playback_rate | Statement / continuation | Contributes + recording_elapsed / self.playback_rate to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 246 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | if time.monotonic() &lt; scheduled_time: | Conditional | Checks time.monotonic() &lt; scheduled_time. | Only the matching branch executes in RGBDPlaybackNode.playback_callback. | Branch body |
| 249 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | rgb, depth = load_pair(pair) | Assignment / annotation | Updates (rgb, depth) from load_pair(pair). | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | (rgb, depth) |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | stamp = self.get_clock().now().to_msg() | Assignment / annotation | Updates stamp from self.get_clock().now().to_msg(). | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | stamp |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | rgb_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates rgb_msg from self.bridge.cv2_to_imgmsg(rgb, encoding='bgr8'). | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | rgb_msg |
| 256 | rgb, | Statement / continuation | Contributes rgb, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 257 | encoding="bgr8", | Statement / continuation | Contributes encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 258 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | depth_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates depth_msg from self.bridge.cv2_to_imgmsg(depth, encoding='16UC1'). | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | depth_msg |
| 261 | depth, | Statement / continuation | Contributes depth, to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 262 | encoding="16UC1", | Statement / continuation | Contributes encoding="16UC1", to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 263 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | rgb_msg.header.stamp = stamp | Assignment / annotation | Updates rgb_msg.header.stamp from stamp. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | rgb_msg.header.stamp |
| 266 | rgb_msg.header.frame_id = self.frame_id | Assignment / annotation | Updates rgb_msg.header.frame_id from self.frame_id. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | rgb_msg.header.frame_id |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | depth_msg.header.stamp = stamp | Assignment / annotation | Updates depth_msg.header.stamp from stamp. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | depth_msg.header.stamp |
| 269 | depth_msg.header.frame_id = self.frame_id | Assignment / annotation | Updates depth_msg.header.frame_id from self.frame_id. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | depth_msg.header.frame_id |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | self.camera_info.header.stamp = stamp | Assignment / annotation | Updates self.camera_info.header.stamp from stamp. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.camera_info.header.stamp |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | self.info_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self.camera_info. Runs in RGBDPlaybackNode.playback_callback. | self.info_publisher.publish |
| 274 | self.camera_info | Statement / continuation | Contributes self.camera_info to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 275 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | self.rgb_publisher.publish(rgb_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | rgb_msg. Runs in RGBDPlaybackNode.playback_callback. | self.rgb_publisher.publish |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | self.depth_publisher.publish(depth_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | depth_msg. Runs in RGBDPlaybackNode.playback_callback. | self.depth_publisher.publish |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | self.index += 1 | Assignment / annotation | Updates self.index from 1. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.index |
| 282 | self.published_count += 1 | Assignment / annotation | Updates self.published_count from 1. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.published_count |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | if self.published_count % 100 == 0: | Conditional | Checks self.published_count % 100 == 0. | Only the matching branch executes in RGBDPlaybackNode.playback_callback. | Branch body |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Published pairs: {self.published_count}'. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | self.get_logger().info |
| 287 | f"Published pairs: " | Statement / continuation | Contributes f"Published pairs: " to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 288 | f"{self.published_count}" | Statement / continuation | Contributes f"{self.published_count}" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | if self.index &gt;= len(self.pairs): | Conditional | Checks self.index &gt;= len(self.pairs). | Only the matching branch executes in RGBDPlaybackNode.playback_callback. | Branch body |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Dataset playback completed: {self.published_count} pairs published'. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | self.get_logger().info |
| 294 | f"Dataset playback completed: " | Statement / continuation | Contributes f"Dataset playback completed: " to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 295 | f"{self.published_count} pairs published" | Statement / continuation | Contributes f"{self.published_count} pairs published" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 296 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | if self.loop: | Conditional | Checks self.loop. | Only the matching branch executes in RGBDPlaybackNode.playback_callback. | Branch body |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | self.index = 0 | Assignment / annotation | Updates self.index from 0. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.index |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | self.playback_start = ( | Assignment / annotation | Updates self.playback_start from time.monotonic() + 0.1. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.playback_start |
| 303 | time.monotonic() + 0.1 | Function or method call | Applies time.monotonic to the configured arguments. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | time.monotonic |
| 304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Restarting dataset playback'. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | self.get_logger().warning |
| 307 | "Restarting dataset playback" | Statement / continuation | Contributes "Restarting dataset playback" to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 308 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | self.finished = True | Assignment / annotation | Updates self.finished from True. | Evaluated in RGBDPlaybackNode.playback_callback; state changes may affect later calls. | self.finished |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | self.timer.cancel() | Function or method call | Applies self.timer.cancel to the configured arguments. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | self.timer.cancel |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Playback finished. Press Ctrl+C to exit.'. | Runs when RGBDPlaybackNode.playback_callback reaches the expression. | self.get_logger().info |
| 317 | "Playback finished. " | Statement / continuation | Contributes "Playback finished. " to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 318 | "Press Ctrl+C to exit." | Statement / continuation | Contributes "Press Ctrl+C to exit." to the surrounding expression, declaration or configuration. | Interpreted in RGBDPlaybackNode.playback_callback; effects depend on adjacent lines. | Enclosing construct |
| 319 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | node = None | Assignment / annotation | Updates node from None. | Evaluated in main; state changes may affect later calls. | node |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | node = RGBDPlaybackNode() | Assignment / annotation | Updates node from RGBDPlaybackNode(). | Evaluated in main; state changes may affect later calls. | node |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | except ( | Statement / continuation | Contributes except ( to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 335 | KeyboardInterrupt, | Statement / continuation | Contributes KeyboardInterrupt, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 336 | ExternalShutdownException, | Statement / continuation | Contributes ExternalShutdownException, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 337 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 338 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | if node is not None: | Conditional | Checks node is not None. | Only the matching branch executes in main. | Branch body |
| 343 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | rclpy.try_shutdown() | Function or method call | Applies rclpy.try_shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.try_shutdown |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 349 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-23acaa763ccef6"></a>

#### 10.157 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_cart_pose.py

- Package and format booster_t2_slam · python · mode depends on caller. 47 lines.
- Role Use Gazebo's stamped rigid-body pose to place the cart's RGB-D frames..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions SimCartPose L14, main L39, __init__ L15, receive_pose L21.

**Original source with line numbers**

```python
    1  """Use Gazebo's stamped rigid-body pose to place the cart's RGB-D frames."""
    2  
    3  from math import isfinite
    4  
    5  from geometry_msgs.msg import TransformStamped
    6  import rclpy
    7  from rclpy.executors import ExternalShutdownException
    8  from rclpy.node import Node
    9  from rclpy.qos import qos_profile_sensor_data
   10  from tf2_msgs.msg import TFMessage
   11  from tf2_ros import TransformBroadcaster
   12  
   13  
   14  class SimCartPose(Node):
   15      def __init__(self):
   16          super().__init__("slam_cart_pose")
   17          self.broadcaster = TransformBroadcaster(self)
   18          self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose,
   19                                   qos_profile_sensor_data)
   20  
   21      def receive_pose(self, message):
   22          for pose in message.transforms:
   23              translation, rotation = pose.transform.translation, pose.transform.rotation
   24              if not all(isfinite(v) for v in (
   25                  translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w,
   26              )):
   27                  continue
   28              if not any((rotation.x, rotation.y, rotation.z, rotation.w)):
   29                  continue
   30              # The rig's PosePublisher publishes only its model frame. Preserve
   31              # the Gazebo timestamp and full attitude during starts and turns.
   32              transform = TransformStamped(header=pose.header, child_frame_id="base_footprint",
   33                                           transform=pose.transform)
   34              transform.header.frame_id = "gazebo_cart_odom"
   35              self.broadcaster.sendTransform(transform)
   36              break
   37  
   38  
   39  def main():
   40      with rclpy.init():
   41          node = SimCartPose()
   42          try:
   43              rclpy.spin(node)
   44          except (KeyboardInterrupt, ExternalShutdownException):
   45              pass
   46          finally:
   47              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Use Gazebo's stamped rigid-body pose to place the cart's RGB-D frames.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from math import isfinite | Python import | from math import isfinite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from geometry_msgs.msg import TransformStamped | Python import | from geometry_msgs.msg import TransformStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from tf2_ros import TransformBroadcaster | Python import | from tf2_ros import TransformBroadcaster | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | class SimCartPose(Node): | Class definition | Binds SimCartPose with bases Node. | Class body is evaluated when the definition is reached. | SimCartPose |
| 15 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 16 | super().__init__("slam_cart_pose") | Function or method call | Applies super().__init__ to 'slam_cart_pose'. | Runs when SimCartPose.__init__ reaches the expression. | super().__init__ |
| 17 | self.broadcaster = TransformBroadcaster(self) | Dynamic TF setup | Creates a TF broadcaster. A separate send call transmits transforms. | self. Runs in SimCartPose.__init__. | TransformBroadcaster |
| 18 | self.create_subscription(TFMessage, "/booster_rgbd/ground_truth", self.receive_pose, | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/booster_rgbd/ground_truth', self.receive_pose, qos_profile_sensor_data. Runs in SimCartPose.__init__. | self.create_subscription |
| 19 | qos_profile_sensor_data) | Statement / continuation | Contributes qos_profile_sensor_data) to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def receive_pose(self, message): | Function definition | Binds receive_pose with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | receive_pose |
| 22 | for pose in message.transforms: | Iteration | Binds pose for members of message.transforms. | Repeats the enclosed operations in SimCartPose.receive_pose. | Loop body |
| 23 | translation, rotation = pose.transform.translation, pose.transform.rotation | Assignment / annotation | Updates (translation, rotation) from (pose.transform.translation, pose.transform.rotation). | Evaluated in SimCartPose.receive_pose; state changes may affect later calls. | (translation, rotation) |
| 24 | if not all(isfinite(v) for v in ( | Conditional | Checks not all((isfinite(v) for v in (translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w))). | Only the matching branch executes in SimCartPose.receive_pose. | Branch body |
| 25 | translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w, | Statement / continuation | Contributes translation.x, translation.y, translation.z, rotation.x, rotation.y, rotation.z, rotation.w, to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 26 | )): | Statement / continuation | Contributes )): to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 27 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 28 | if not any((rotation.x, rotation.y, rotation.z, rotation.w)): | Conditional | Checks not any((rotation.x, rotation.y, rotation.z, rotation.w)). | Only the matching branch executes in SimCartPose.receive_pose. | Branch body |
| 29 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 30 | # The rig's PosePublisher publishes only its model frame. Preserve | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | # the Gazebo timestamp and full attitude during starts and turns. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | transform = TransformStamped(header=pose.header, child_frame_id="base_footprint", | Assignment / annotation | Updates transform from TransformStamped(header=pose.header, child_frame_id='base_footprint', transform=pose.transform). | Evaluated in SimCartPose.receive_pose; state changes may affect later calls. | transform |
| 33 | transform=pose.transform) | Statement / continuation | Contributes transform=pose.transform) to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 34 | transform.header.frame_id = "gazebo_cart_odom" | Assignment / annotation | Updates transform.header.frame_id from 'gazebo_cart_odom'. | Evaluated in SimCartPose.receive_pose; state changes may affect later calls. | transform.header.frame_id |
| 35 | self.broadcaster.sendTransform(transform) | Function or method call | Applies self.broadcaster.sendTransform to transform. | Runs when SimCartPose.receive_pose reaches the expression. | self.broadcaster.sendTransform |
| 36 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in SimCartPose.receive_pose; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 40 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 41 | node = SimCartPose() | Assignment / annotation | Updates node from SimCartPose(). | Evaluated in main; state changes may affect later calls. | node |
| 42 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 43 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 44 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 45 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 47 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-b0820324b33b17"></a>

#### 10.158 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py

- Package and format booster_t2_slam · python · simulation. 86 lines.
- Role Derive a Gazebo-only, articulated sensor carrier from the legacy cart..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](part_016.md#f-5953dae5c4a8a2).
- Definitions field L11, plugin L15, create_world L20.

**Original source with line numbers**

```python
    1  """Derive a Gazebo-only, articulated sensor carrier from the legacy cart."""
    2  
    3  from copy import deepcopy
    4  from xml.etree import ElementTree as ET
    5  
    6  
    7  CAMERA_FRAME = "head_booster_stereo_rgb_link"
    8  HEAD_COMMAND_PREFIX = "/slam_validation/head"
    9  
   10  
   11  def field(parent, tag, text):
   12      ET.SubElement(parent, tag).text = str(text)
   13  
   14  
   15  def plugin(model, name, class_name):
   16      return ET.SubElement(model, "plugin", filename=f"gz-sim-{name}-system",
   17                           name=f"gz::sim::systems::{class_name}")
   18  
   19  
   20  def create_world(share, destination, rate):
   21      world_tree = ET.parse(share / "worlds/booster_rgbd_corridor.sdf")
   22      world = world_tree.find("world")
   23      existing = world.find("include")
   24      world.remove(existing)
   25      model = ET.parse(share / "models/corridor_cart/model.sdf").find("model")
   26      pose = existing.find("pose")
   27      if pose is not None:
   28          model.append(deepcopy(pose))
   29      world.append(model)
   30  
   31      base = model.find("link[@name='base_link']")
   32      sensor = base.find("sensor[@name='head_rgbd']")
   33      base.remove(sensor)
   34      urdf = ET.parse(share / "config/gazebo_head.urdf")
   35      joints = urdf.findall("joint[@type='revolute']")
   36      for joint in joints:
   37          name = joint.get("name")
   38          parent = joint.find("parent").get("link")
   39          child = joint.find("child").get("link")
   40          xyz = joint.find("origin").get("xyz")
   41          if parent == "trunk":
   42              parent = "base_link"
   43              x, y, z = map(float, xyz.split())
   44              trunk_z = float(urdf.find("joint[@name='sim_trunk_mount']/origin").get("xyz").split()[2])
   45              xyz = f"{x} {y} {z + trunk_z}"
   46          link = ET.SubElement(model, "link", name=child)
   47          relative_pose = ET.SubElement(link, "pose", relative_to=parent)
   48          relative_pose.text = f"{xyz} 0 0 0"
   49          inertial = ET.SubElement(link, "inertial")
   50          field(inertial, "mass", 0.15)
   51          inertia = ET.SubElement(inertial, "inertia")
   52          for tag in ("ixx", "iyy", "izz"):
   53              field(inertia, tag, 0.0005)
   54          sdf_joint = ET.SubElement(model, "joint", name=name, type="revolute")
   55          field(sdf_joint, "parent", parent)
   56          field(sdf_joint, "child", child)
   57          axis = ET.SubElement(sdf_joint, "axis")
   58          field(axis, "xyz", joint.find("axis").get("xyz"))
   59          limit = ET.SubElement(axis, "limit")
   60          for key, value in joint.find("limit").attrib.items():
   61              field(limit, key, value)
   62  
   63          control = plugin(model, "joint-position-controller", "JointPositionController")
   64          field(control, "joint_name", name)
   65          field(control, "topic", f"{HEAD_COMMAND_PREFIX}/{name}")
   66          field(control, "use_velocity_commands", "true")
   67          field(control, "cmd_max", 1.2)
   68  
   69      camera_joint = urdf.find("joint[@name='head_booster_stereo_rgb_joint']/origin")
   70      model.find("link[@name='head_pitch_link']").append(sensor)
   71      # Gazebo's camera uses X-forward. The URDF includes the optical rotation.
   72      sensor.find("pose").text = f"{camera_joint.get('xyz')} 0 0.6084217732 0"
   73      sensor.find("frame_id").text = CAMERA_FRAME
   74      sensor.find("update_rate").text = str(rate)
   75      sensor.find("camera/horizontal_fov").text = "1.553343"
   76      sensor.find("camera/image/width").text = "544"
   77      sensor.find("camera/image/height").text = "448"
   78      sensor.find("camera/clip/far").text = "6.0"
   79      # Match the camera TF sample rate to motion instead of the 20 Hz wheel
   80      # stream so RGB-D callbacks can interpolate accurately through turns.
   81      model.find("plugin[@name='gz::sim::systems::PosePublisher']/update_frequency").text = "60"
   82      states = plugin(model, "joint-state-publisher", "JointStatePublisher")
   83      field(states, "topic", "/slam_validation/joints")
   84      for joint in joints:
   85          field(states, "joint_name", joint.get("name"))
   86      world_tree.write(destination, encoding="utf-8", xml_declaration=True)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Derive a Gazebo-only, articulated sensor carrier from the legacy cart.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from copy import deepcopy | Python import | from copy import deepcopy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | CAMERA_FRAME = "head_booster_stereo_rgb_link" | Assignment / annotation | Updates CAMERA_FRAME from 'head_booster_stereo_rgb_link'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_FRAME |
| 8 | HEAD_COMMAND_PREFIX = "/slam_validation/head" | Assignment / annotation | Updates HEAD_COMMAND_PREFIX from '/slam_validation/head'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_COMMAND_PREFIX |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | def field(parent, tag, text): | Function definition | Binds field with arguments parent, tag, text . | Defines the callable during module or class initialization; body runs on invocation. | field |
| 12 | ET.SubElement(parent, tag).text = str(text) | Assignment / annotation | Updates ET.SubElement(parent, tag).text from str(text). | Evaluated in field; state changes may affect later calls. | ET.SubElement(parent, tag).text |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def plugin(model, name, class_name): | Function definition | Binds plugin with arguments model, name, class_name . | Defines the callable during module or class initialization; body runs on invocation. | plugin |
| 16 | return ET.SubElement(model, "plugin", filename=f"gz-sim-{name}-system", | Return | Exits with ET.SubElement(model, 'plugin', filename=f'gz-sim-{name}-system', name=f'gz::sim::systems::{class_name}'). | Control and any result return to the caller. | Caller |
| 17 | name=f"gz::sim::systems::{class_name}") | Statement / continuation | Contributes name=f"gz::sim::systems::{class_name}") to the surrounding expression, declaration or configuration. | Interpreted in plugin; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def create_world(share, destination, rate): | Function definition | Binds create_world with arguments share, destination, rate . | Defines the callable during module or class initialization; body runs on invocation. | create_world |
| 21 | world_tree = ET.parse(share / "worlds/booster_rgbd_corridor.sdf") | Assignment / annotation | Updates world_tree from ET.parse(share / 'worlds/booster_rgbd_corridor.sdf'). | Evaluated in create_world; state changes may affect later calls. | world_tree |
| 22 | world = world_tree.find("world") | Assignment / annotation | Updates world from world_tree.find('world'). | Evaluated in create_world; state changes may affect later calls. | world |
| 23 | existing = world.find("include") | Assignment / annotation | Updates existing from world.find('include'). | Evaluated in create_world; state changes may affect later calls. | existing |
| 24 | world.remove(existing) | Function or method call | Applies world.remove to existing. | Runs when create_world reaches the expression. | world.remove |
| 25 | model = ET.parse(share / "models/corridor_cart/model.sdf").find("model") | Assignment / annotation | Updates model from ET.parse(share / 'models/corridor_cart/model.sdf').find('model'). | Evaluated in create_world; state changes may affect later calls. | model |
| 26 | pose = existing.find("pose") | Assignment / annotation | Updates pose from existing.find('pose'). | Evaluated in create_world; state changes may affect later calls. | pose |
| 27 | if pose is not None: | Conditional | Checks pose is not None. | Only the matching branch executes in create_world. | Branch body |
| 28 | model.append(deepcopy(pose)) | Function or method call | Applies model.append to deepcopy(pose). | Runs when create_world reaches the expression. | model.append |
| 29 | world.append(model) | Function or method call | Applies world.append to model. | Runs when create_world reaches the expression. | world.append |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | base = model.find("link[@name='base_link']") | Assignment / annotation | Updates base from model.find("link[@name='base_link']"). | Evaluated in create_world; state changes may affect later calls. | base |
| 32 | sensor = base.find("sensor[@name='head_rgbd']") | Assignment / annotation | Updates sensor from base.find("sensor[@name='head_rgbd']"). | Evaluated in create_world; state changes may affect later calls. | sensor |
| 33 | base.remove(sensor) | Function or method call | Applies base.remove to sensor. | Runs when create_world reaches the expression. | base.remove |
| 34 | urdf = ET.parse(share / "config/gazebo_head.urdf") | Assignment / annotation | Updates urdf from ET.parse(share / 'config/gazebo_head.urdf'). | Evaluated in create_world; state changes may affect later calls. | urdf |
| 35 | joints = urdf.findall("joint[@type='revolute']") | Assignment / annotation | Updates joints from urdf.findall("joint[@type='revolute']"). | Evaluated in create_world; state changes may affect later calls. | joints |
| 36 | for joint in joints: | Iteration | Binds joint for members of joints. | Repeats the enclosed operations in create_world. | Loop body |
| 37 | name = joint.get("name") | Assignment / annotation | Updates name from joint.get('name'). | Evaluated in create_world; state changes may affect later calls. | name |
| 38 | parent = joint.find("parent").get("link") | Assignment / annotation | Updates parent from joint.find('parent').get('link'). | Evaluated in create_world; state changes may affect later calls. | parent |
| 39 | child = joint.find("child").get("link") | Assignment / annotation | Updates child from joint.find('child').get('link'). | Evaluated in create_world; state changes may affect later calls. | child |
| 40 | xyz = joint.find("origin").get("xyz") | Assignment / annotation | Updates xyz from joint.find('origin').get('xyz'). | Evaluated in create_world; state changes may affect later calls. | xyz |
| 41 | if parent == "trunk": | Conditional | Checks parent == 'trunk'. | Only the matching branch executes in create_world. | Branch body |
| 42 | parent = "base_link" | Assignment / annotation | Updates parent from 'base_link'. | Evaluated in create_world; state changes may affect later calls. | parent |
| 43 | x, y, z = map(float, xyz.split()) | Assignment / annotation | Updates (x, y, z) from map(float, xyz.split()). | Evaluated in create_world; state changes may affect later calls. | (x, y, z) |
| 44 | trunk_z = float(urdf.find("joint[@name='sim_trunk_mount']/origin").get("xyz").split()[2]) | Assignment / annotation | Updates trunk_z from float(urdf.find("joint[@name='sim_trunk_mount']/origin").get('xyz').split()[2]). | Evaluated in create_world; state changes may affect later calls. | trunk_z |
| 45 | xyz = f"{x} {y} {z + trunk_z}" | Assignment / annotation | Updates xyz from f'{x} {y} {z + trunk_z}'. | Evaluated in create_world; state changes may affect later calls. | xyz |
| 46 | link = ET.SubElement(model, "link", name=child) | Assignment / annotation | Updates link from ET.SubElement(model, 'link', name=child). | Evaluated in create_world; state changes may affect later calls. | link |
| 47 | relative_pose = ET.SubElement(link, "pose", relative_to=parent) | Assignment / annotation | Updates relative_pose from ET.SubElement(link, 'pose', relative_to=parent). | Evaluated in create_world; state changes may affect later calls. | relative_pose |
| 48 | relative_pose.text = f"{xyz} 0 0 0" | Assignment / annotation | Updates relative_pose.text from f'{xyz} 0 0 0'. | Evaluated in create_world; state changes may affect later calls. | relative_pose.text |
| 49 | inertial = ET.SubElement(link, "inertial") | Assignment / annotation | Updates inertial from ET.SubElement(link, 'inertial'). | Evaluated in create_world; state changes may affect later calls. | inertial |
| 50 | field(inertial, "mass", 0.15) | Function or method call | Applies field to inertial, 'mass', 0.15. | Runs when create_world reaches the expression. | field |
| 51 | inertia = ET.SubElement(inertial, "inertia") | Assignment / annotation | Updates inertia from ET.SubElement(inertial, 'inertia'). | Evaluated in create_world; state changes may affect later calls. | inertia |
| 52 | for tag in ("ixx", "iyy", "izz"): | Iteration | Binds tag for members of ('ixx', 'iyy', 'izz'). | Repeats the enclosed operations in create_world. | Loop body |
| 53 | field(inertia, tag, 0.0005) | Function or method call | Applies field to inertia, tag, 0.0005. | Runs when create_world reaches the expression. | field |
| 54 | sdf_joint = ET.SubElement(model, "joint", name=name, type="revolute") | Assignment / annotation | Updates sdf_joint from ET.SubElement(model, 'joint', name=name, type='revolute'). | Evaluated in create_world; state changes may affect later calls. | sdf_joint |
| 55 | field(sdf_joint, "parent", parent) | Function or method call | Applies field to sdf_joint, 'parent', parent. | Runs when create_world reaches the expression. | field |
| 56 | field(sdf_joint, "child", child) | Function or method call | Applies field to sdf_joint, 'child', child. | Runs when create_world reaches the expression. | field |
| 57 | axis = ET.SubElement(sdf_joint, "axis") | Assignment / annotation | Updates axis from ET.SubElement(sdf_joint, 'axis'). | Evaluated in create_world; state changes may affect later calls. | axis |
| 58 | field(axis, "xyz", joint.find("axis").get("xyz")) | Function or method call | Applies field to axis, 'xyz', joint.find('axis').get('xyz'). | Runs when create_world reaches the expression. | field |
| 59 | limit = ET.SubElement(axis, "limit") | Assignment / annotation | Updates limit from ET.SubElement(axis, 'limit'). | Evaluated in create_world; state changes may affect later calls. | limit |
| 60 | for key, value in joint.find("limit").attrib.items(): | Iteration | Binds (key, value) for members of joint.find('limit').attrib.items(). | Repeats the enclosed operations in create_world. | Loop body |
| 61 | field(limit, key, value) | Function or method call | Applies field to limit, key, value. | Runs when create_world reaches the expression. | field |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | control = plugin(model, "joint-position-controller", "JointPositionController") | Assignment / annotation | Updates control from plugin(model, 'joint-position-controller', 'JointPositionController'). | Evaluated in create_world; state changes may affect later calls. | control |
| 64 | field(control, "joint_name", name) | Function or method call | Applies field to control, 'joint_name', name. | Runs when create_world reaches the expression. | field |
| 65 | field(control, "topic", f"{HEAD_COMMAND_PREFIX}/{name}") | Function or method call | Applies field to control, 'topic', f'{HEAD_COMMAND_PREFIX}/{name}'. | Runs when create_world reaches the expression. | field |
| 66 | field(control, "use_velocity_commands", "true") | Function or method call | Applies field to control, 'use_velocity_commands', 'true'. | Runs when create_world reaches the expression. | field |
| 67 | field(control, "cmd_max", 1.2) | Function or method call | Applies field to control, 'cmd_max', 1.2. | Runs when create_world reaches the expression. | field |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | camera_joint = urdf.find("joint[@name='head_booster_stereo_rgb_joint']/origin") | Assignment / annotation | Updates camera_joint from urdf.find("joint[@name='head_booster_stereo_rgb_joint']/origin"). | Evaluated in create_world; state changes may affect later calls. | camera_joint |
| 70 | model.find("link[@name='head_pitch_link']").append(sensor) | Function or method call | Applies model.find("link[@name='head_pitch_link']").append to sensor. | Runs when create_world reaches the expression. | model.find("link[@name='head_pitch_link']").append |
| 71 | # Gazebo's camera uses X-forward. The URDF includes the optical rotation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | sensor.find("pose").text = f"{camera_joint.get('xyz')} 0 0.6084217732 0" | Assignment / annotation | Updates sensor.find('pose').text from f'{camera_joint.get('xyz')} 0 0.6084217732 0'. | Evaluated in create_world; state changes may affect later calls. | sensor.find('pose').text |
| 73 | sensor.find("frame_id").text = CAMERA_FRAME | Assignment / annotation | Updates sensor.find('frame_id').text from CAMERA_FRAME. | Evaluated in create_world; state changes may affect later calls. | sensor.find('frame_id').text |
| 74 | sensor.find("update_rate").text = str(rate) | Assignment / annotation | Updates sensor.find('update_rate').text from str(rate). | Evaluated in create_world; state changes may affect later calls. | sensor.find('update_rate').text |
| 75 | sensor.find("camera/horizontal_fov").text = "1.553343" | Assignment / annotation | Updates sensor.find('camera/horizontal_fov').text from '1.553343'. | Evaluated in create_world; state changes may affect later calls. | sensor.find('camera/horizontal_fov').text |
| 76 | sensor.find("camera/image/width").text = "544" | Assignment / annotation | Updates sensor.find('camera/image/width').text from '544'. | Evaluated in create_world; state changes may affect later calls. | sensor.find('camera/image/width').text |
| 77 | sensor.find("camera/image/height").text = "448" | Assignment / annotation | Updates sensor.find('camera/image/height').text from '448'. | Evaluated in create_world; state changes may affect later calls. | sensor.find('camera/image/height').text |
| 78 | sensor.find("camera/clip/far").text = "6.0" | Assignment / annotation | Updates sensor.find('camera/clip/far').text from '6.0'. | Evaluated in create_world; state changes may affect later calls. | sensor.find('camera/clip/far').text |
| 79 | # Match the camera TF sample rate to motion instead of the 20 Hz wheel | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | # stream so RGB-D callbacks can interpolate accurately through turns. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | model.find("plugin[@name='gz::sim::systems::PosePublisher']/update_frequency").text = "60" | Assignment / annotation | Updates model.find("plugin[@name='gz::sim::systems::PosePublisher']/update_frequency").text from '60'. | Evaluated in create_world; state changes may affect later calls. | model.find("plugin[@name='gz::sim::systems::PosePublisher']/update_frequency").text |
| 82 | states = plugin(model, "joint-state-publisher", "JointStatePublisher") | Assignment / annotation | Updates states from plugin(model, 'joint-state-publisher', 'JointStatePublisher'). | Evaluated in create_world; state changes may affect later calls. | states |
| 83 | field(states, "topic", "/slam_validation/joints") | Function or method call | Applies field to states, 'topic', '/slam_validation/joints'. | Runs when create_world reaches the expression. | field |
| 84 | for joint in joints: | Iteration | Binds joint for members of joints. | Repeats the enclosed operations in create_world. | Loop body |
| 85 | field(states, "joint_name", joint.get("name")) | Function or method call | Applies field to states, 'joint_name', joint.get('name'). | Runs when create_world reaches the expression. | field |
| 86 | world_tree.write(destination, encoding="utf-8", xml_declaration=True) | Function or method call | Applies world_tree.write to destination. | Runs when create_world reaches the expression. | world_tree.write |

<a id="f-1b0b5bae5f4cee"></a>

#### 10.159 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/tum_dataset.py

- Package and format booster_t2_slam · python · mode depends on caller. 305 lines.
- Role Offline TUM RGB-D dataset loading and association..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_playback_node.py](#f-4a405db628f2f7).
- Definitions Frame L13, RGBDPair L19, read_index L30, associate_frames L73, load_pair L140, load_dataset L188, main L209, difference_seconds L24.

**Original source with line numbers**

```python
    1  """Offline TUM RGB-D dataset loading and association."""
    2  
    3  from dataclasses import dataclass
    4  from pathlib import Path
    5  import argparse
    6  import math
    7  
    8  import cv2
    9  import numpy as np
   10  
   11  
   12  @dataclass(frozen=True)
   13  class Frame:
   14      timestamp: float
   15      path: Path
   16  
   17  
   18  @dataclass(frozen=True)
   19  class RGBDPair:
   20      rgb: Frame
   21      depth: Frame
   22  
   23      @property
   24      def difference_seconds(self):
   25          return abs(
   26              self.rgb.timestamp - self.depth.timestamp
   27          )
   28  
   29  
   30  def read_index(dataset_root, filename):
   31      root = Path(dataset_root).resolve()
   32      frames = []
   33  
   34      with (root / filename).open(
   35          "r", encoding="utf-8"
   36      ) as stream:
   37  
   38          for line in stream:
   39              line = line.strip()
   40  
   41              if not line or line.startswith("#"):
   42                  continue
   43  
   44              timestamp, relative_path = line.split()
   45  
   46              timestamp = float(timestamp)
   47  
   48              if not math.isfinite(timestamp):
   49                  raise ValueError("Invalid timestamp")
   50  
   51              path = (root / relative_path).resolve()
   52  
   53              if not path.is_relative_to(root):
   54                  raise ValueError(
   55                      f"Path outside dataset: {path}"
   56                  )
   57  
   58              if not path.is_file():
   59                  raise FileNotFoundError(path)
   60  
   61              frames.append(Frame(timestamp, path))
   62  
   63      frames.sort(key=lambda frame: frame.timestamp)
   64  
   65      if not frames:
   66          raise RuntimeError(
   67              f"No frames found in {filename}"
   68          )
   69  
   70      return frames
   71  
   72  
   73  def associate_frames(
   74      rgb_frames,
   75      depth_frames,
   76      max_difference=0.020,
   77  ):
   78      if not math.isfinite(max_difference):
   79          raise ValueError("Invalid association tolerance")
   80  
   81      if max_difference <= 0:
   82          raise ValueError(
   83              "Association tolerance must be positive"
   84          )
   85  
   86      candidates = []
   87  
   88      for rgb_index, rgb in enumerate(rgb_frames):
   89          for depth_index, depth in enumerate(depth_frames):
   90  
   91              difference = abs(
   92                  rgb.timestamp - depth.timestamp
   93              )
   94  
   95              if difference <= max_difference:
   96                  candidates.append(
   97                      (
   98                          difference,
   99                          rgb_index,
  100                          depth_index,
  101                      )
  102                  )
  103  
  104      candidates.sort()
  105  
  106      used_rgb = set()
  107      used_depth = set()
  108      pairs = []
  109  
  110      for _, rgb_index, depth_index in candidates:
  111  
  112          if rgb_index in used_rgb:
  113              continue
  114  
  115          if depth_index in used_depth:
  116              continue
  117  
  118          pairs.append(
  119              RGBDPair(
  120                  rgb_frames[rgb_index],
  121                  depth_frames[depth_index],
  122              )
  123          )
  124  
  125          used_rgb.add(rgb_index)
  126          used_depth.add(depth_index)
  127  
  128      pairs.sort(
  129          key=lambda pair: pair.rgb.timestamp
  130      )
  131  
  132      if not pairs:
  133          raise RuntimeError(
  134              "No synchronized RGB-D pairs found"
  135          )
  136  
  137      return pairs
  138  
  139  
  140  def load_pair(pair):
  141      rgb = cv2.imread(
  142          str(pair.rgb.path),
  143          cv2.IMREAD_COLOR,
  144      )
  145  
  146      raw_depth = cv2.imread(
  147          str(pair.depth.path),
  148          cv2.IMREAD_UNCHANGED,
  149      )
  150  
  151      if rgb is None:
  152          raise RuntimeError(
  153              f"Cannot load RGB: {pair.rgb.path}"
  154          )
  155  
  156      if raw_depth is None:
  157          raise RuntimeError(
  158              f"Cannot load depth: {pair.depth.path}"
  159          )
  160  
  161      if rgb.shape != (480, 640, 3):
  162          raise ValueError(
  163              f"Unexpected RGB shape: {rgb.shape}"
  164          )
  165  
  166      if raw_depth.shape != (480, 640):
  167          raise ValueError(
  168              f"Unexpected depth shape: {raw_depth.shape}"
  169          )
  170  
  171      if raw_depth.dtype != np.uint16:
  172          raise ValueError(
  173              f"Unexpected depth type: {raw_depth.dtype}"
  174          )
  175  
  176      depth_mm = (
  177          (raw_depth.astype(np.uint32) + 2) // 5
  178      ).astype(np.uint16)
  179  
  180      # Preserve zero as invalid depth.
  181      depth_mm[
  182          (raw_depth > 0) & (depth_mm == 0)
  183      ] = 1
  184  
  185      return rgb, depth_mm
  186  
  187  
  188  def load_dataset(
  189      dataset_root,
  190      max_difference=0.020,
  191  ):
  192      rgb_frames = read_index(
  193          dataset_root, "rgb.txt"
  194      )
  195  
  196      depth_frames = read_index(
  197          dataset_root, "depth.txt"
  198      )
  199  
  200      pairs = associate_frames(
  201          rgb_frames,
  202          depth_frames,
  203          max_difference,
  204      )
  205  
  206      return rgb_frames, depth_frames, pairs
  207  
  208  
  209  def main():
  210      parser = argparse.ArgumentParser()
  211  
  212      parser.add_argument("dataset_root")
  213  
  214      parser.add_argument(
  215          "--max-difference",
  216          type=float,
  217          default=0.020,
  218      )
  219  
  220      args = parser.parse_args()
  221  
  222      rgb_frames, depth_frames, pairs = load_dataset(
  223          args.dataset_root,
  224          args.max_difference,
  225      )
  226  
  227      differences_ms = np.array([
  228          pair.difference_seconds * 1000.0
  229          for pair in pairs
  230      ])
  231  
  232      duration = (
  233          pairs[-1].rgb.timestamp
  234          - pairs[0].rgb.timestamp
  235      )
  236  
  237      print(f"RGB frames: {len(rgb_frames)}")
  238      print(f"Depth frames: {len(depth_frames)}")
  239      print(f"Associated pairs: {len(pairs)}")
  240  
  241      print(
  242          f"Unmatched RGB: "
  243          f"{len(rgb_frames) - len(pairs)}"
  244      )
  245  
  246      print(
  247          f"Unmatched depth: "
  248          f"{len(depth_frames) - len(pairs)}"
  249      )
  250  
  251      print(f"Duration: {duration:.3f} s")
  252  
  253      if duration > 0:
  254          print(
  255              f"Average paired FPS: "
  256              f"{(len(pairs) - 1) / duration:.2f}"
  257          )
  258  
  259      print(
  260          f"Mean timestamp difference: "
  261          f"{differences_ms.mean():.3f} ms"
  262      )
  263  
  264      print(
  265          f"Maximum timestamp difference: "
  266          f"{differences_ms.max():.3f} ms"
  267      )
  268  
  269      print(
  270          f"95th percentile difference: "
  271          f"{np.percentile(differences_ms, 95):.3f} ms"
  272      )
  273  
  274      rgb, depth = load_pair(pairs[0])
  275  
  276      valid_depth = depth[depth > 0]
  277  
  278      if valid_depth.size == 0:
  279          raise RuntimeError("No valid depth pixels")
  280  
  281      print(f"RGB shape: {rgb.shape}")
  282      print(f"RGB dtype: {rgb.dtype}")
  283      print(f"Depth shape: {depth.shape}")
  284      print(f"Depth dtype: {depth.dtype}")
  285  
  286      print(
  287          f"Minimum valid depth: "
  288          f"{valid_depth.min()} mm"
  289      )
  290  
  291      print(
  292          f"Maximum valid depth: "
  293          f"{valid_depth.max()} mm"
  294      )
  295  
  296      print(
  297          f"Valid depth pixels: "
  298          f"{100.0 * valid_depth.size / depth.size:.2f}%"
  299      )
  300  
  301      print("[PASS] TUM RGB-D DATASET ASSOCIATION")
  302  
  303  
  304  if __name__ == "__main__":
  305      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Offline TUM RGB-D dataset loading and association.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 13 | class Frame: | Class definition | Binds Frame with bases object. | Class body is evaluated when the definition is reached. | Frame |
| 14 | timestamp: float | Assignment / annotation | Updates timestamp from (annotation only). | Evaluated in Frame; state changes may affect later calls. | timestamp |
| 15 | path: Path | Assignment / annotation | Updates path from (annotation only). | Evaluated in Frame; state changes may affect later calls. | path |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 19 | class RGBDPair: | Class definition | Binds RGBDPair with bases object. | Class body is evaluated when the definition is reached. | RGBDPair |
| 20 | rgb: Frame | Assignment / annotation | Updates rgb from (annotation only). | Evaluated in RGBDPair; state changes may affect later calls. | rgb |
| 21 | depth: Frame | Assignment / annotation | Updates depth from (annotation only). | Evaluated in RGBDPair; state changes may affect later calls. | depth |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RGBDPair; effects depend on adjacent lines. | Enclosing construct |
| 24 | def difference_seconds(self): | Function definition | Binds difference_seconds with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | difference_seconds |
| 25 | return abs( | Return | Exits with abs(self.rgb.timestamp - self.depth.timestamp). | Control and any result return to the caller. | Caller |
| 26 | self.rgb.timestamp - self.depth.timestamp | Statement / continuation | Contributes self.rgb.timestamp - self.depth.timestamp to the surrounding expression, declaration or configuration. | Interpreted in RGBDPair.difference_seconds; effects depend on adjacent lines. | Enclosing construct |
| 27 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def read_index(dataset_root, filename): | Function definition | Binds read_index with arguments dataset_root, filename . | Defines the callable during module or class initialization; body runs on invocation. | read_index |
| 31 | root = Path(dataset_root).resolve() | Assignment / annotation | Updates root from Path(dataset_root).resolve(). | Evaluated in read_index; state changes may affect later calls. | root |
| 32 | frames = [] | Assignment / annotation | Updates frames from []. | Evaluated in read_index; state changes may affect later calls. | frames |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | with (root / filename).open( | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 35 | "r", encoding="utf-8" | Statement / continuation | Contributes "r", encoding="utf-8" to the surrounding expression, declaration or configuration. | Interpreted in read_index; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) as stream: | Statement / continuation | Contributes ) as stream: to the surrounding expression, declaration or configuration. | Interpreted in read_index; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | for line in stream: | Iteration | Binds line for members of stream. | Repeats the enclosed operations in read_index. | Loop body |
| 39 | line = line.strip() | Assignment / annotation | Updates line from line.strip(). | Evaluated in read_index; state changes may affect later calls. | line |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if not line or line.startswith("#"): | Conditional | Checks not line or line.startswith('#'). | Only the matching branch executes in read_index. | Branch body |
| 42 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in read_index; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | timestamp, relative_path = line.split() | Assignment / annotation | Updates (timestamp, relative_path) from line.split(). | Evaluated in read_index; state changes may affect later calls. | (timestamp, relative_path) |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | timestamp = float(timestamp) | Assignment / annotation | Updates timestamp from float(timestamp). | Evaluated in read_index; state changes may affect later calls. | timestamp |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if not math.isfinite(timestamp): | Conditional | Checks not math.isfinite(timestamp). | Only the matching branch executes in read_index. | Branch body |
| 49 | raise ValueError("Invalid timestamp") | Exception | Raises ValueError('Invalid timestamp'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | path = (root / relative_path).resolve() | Assignment / annotation | Updates path from (root / relative_path).resolve(). | Evaluated in read_index; state changes may affect later calls. | path |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | if not path.is_relative_to(root): | Conditional | Checks not path.is_relative_to(root). | Only the matching branch executes in read_index. | Branch body |
| 54 | raise ValueError( | Exception | Raises ValueError(f'Path outside dataset: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 55 | f"Path outside dataset: {path}" | Statement / continuation | Contributes f"Path outside dataset: {path}" to the surrounding expression, declaration or configuration. | Interpreted in read_index; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in read_index. | Branch body |
| 59 | raise FileNotFoundError(path) | Exception | Raises FileNotFoundError(path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | frames.append(Frame(timestamp, path)) | Function or method call | Applies frames.append to Frame(timestamp, path). | Runs when read_index reaches the expression. | frames.append |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | frames.sort(key=lambda frame: frame.timestamp) | Function or method call | Applies frames.sort to the configured arguments. | Runs when read_index reaches the expression. | frames.sort |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | if not frames: | Conditional | Checks not frames. | Only the matching branch executes in read_index. | Branch body |
| 66 | raise RuntimeError( | Exception | Raises RuntimeError(f'No frames found in {filename}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 67 | f"No frames found in {filename}" | Statement / continuation | Contributes f"No frames found in {filename}" to the surrounding expression, declaration or configuration. | Interpreted in read_index; effects depend on adjacent lines. | Enclosing construct |
| 68 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return frames | Return | Exits with frames. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def associate_frames( | Function definition | Binds associate_frames with arguments rgb_frames, depth_frames, max_difference=0.02 . | Defines the callable during module or class initialization; body runs on invocation. | associate_frames |
| 74 | rgb_frames, | Statement / continuation | Contributes rgb_frames, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 75 | depth_frames, | Statement / continuation | Contributes depth_frames, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 76 | max_difference=0.020, | Statement / continuation | Contributes max_difference=0.020, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 77 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 78 | if not math.isfinite(max_difference): | Conditional | Checks not math.isfinite(max_difference). | Only the matching branch executes in associate_frames. | Branch body |
| 79 | raise ValueError("Invalid association tolerance") | Exception | Raises ValueError('Invalid association tolerance'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | if max_difference &lt;= 0: | Conditional | Checks max_difference &lt;= 0. | Only the matching branch executes in associate_frames. | Branch body |
| 82 | raise ValueError( | Exception | Raises ValueError('Association tolerance must be positive'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | "Association tolerance must be positive" | Statement / continuation | Contributes "Association tolerance must be positive" to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | candidates = [] | Assignment / annotation | Updates candidates from []. | Evaluated in associate_frames; state changes may affect later calls. | candidates |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | for rgb_index, rgb in enumerate(rgb_frames): | Iteration | Binds (rgb_index, rgb) for members of enumerate(rgb_frames). | Repeats the enclosed operations in associate_frames. | Loop body |
| 89 | for depth_index, depth in enumerate(depth_frames): | Iteration | Binds (depth_index, depth) for members of enumerate(depth_frames). | Repeats the enclosed operations in associate_frames. | Loop body |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | difference = abs( | Assignment / annotation | Updates difference from abs(rgb.timestamp - depth.timestamp). | Evaluated in associate_frames; state changes may affect later calls. | difference |
| 92 | rgb.timestamp - depth.timestamp | Statement / continuation | Contributes rgb.timestamp - depth.timestamp to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | if difference &lt;= max_difference: | Conditional | Checks difference &lt;= max_difference. | Only the matching branch executes in associate_frames. | Branch body |
| 96 | candidates.append( | Function or method call | Applies candidates.append to (difference, rgb_index, depth_index). | Runs when associate_frames reaches the expression. | candidates.append |
| 97 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | difference, | Statement / continuation | Contributes difference, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 99 | rgb_index, | Statement / continuation | Contributes rgb_index, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 100 | depth_index, | Statement / continuation | Contributes depth_index, to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | candidates.sort() | Function or method call | Applies candidates.sort to the configured arguments. | Runs when associate_frames reaches the expression. | candidates.sort |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | used_rgb = set() | Assignment / annotation | Updates used_rgb from set(). | Evaluated in associate_frames; state changes may affect later calls. | used_rgb |
| 107 | used_depth = set() | Assignment / annotation | Updates used_depth from set(). | Evaluated in associate_frames; state changes may affect later calls. | used_depth |
| 108 | pairs = [] | Assignment / annotation | Updates pairs from []. | Evaluated in associate_frames; state changes may affect later calls. | pairs |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | for _, rgb_index, depth_index in candidates: | Iteration | Binds (_, rgb_index, depth_index) for members of candidates. | Repeats the enclosed operations in associate_frames. | Loop body |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if rgb_index in used_rgb: | Conditional | Checks rgb_index in used_rgb. | Only the matching branch executes in associate_frames. | Branch body |
| 113 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | if depth_index in used_depth: | Conditional | Checks depth_index in used_depth. | Only the matching branch executes in associate_frames. | Branch body |
| 116 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | pairs.append( | Function or method call | Applies pairs.append to RGBDPair(rgb_frames[rgb_index], depth_frames[depth_index]). | Runs when associate_frames reaches the expression. | pairs.append |
| 119 | RGBDPair( | Function or method call | Applies RGBDPair to rgb_frames[rgb_index], depth_frames[depth_index]. | Runs when associate_frames reaches the expression. | RGBDPair |
| 120 | rgb_frames[rgb_index], | Statement / continuation | Contributes rgb_frames[rgb_index], to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 121 | depth_frames[depth_index], | Statement / continuation | Contributes depth_frames[depth_index], to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 122 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | used_rgb.add(rgb_index) | Function or method call | Applies used_rgb.add to rgb_index. | Runs when associate_frames reaches the expression. | used_rgb.add |
| 126 | used_depth.add(depth_index) | Function or method call | Applies used_depth.add to depth_index. | Runs when associate_frames reaches the expression. | used_depth.add |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | pairs.sort( | Function or method call | Applies pairs.sort to the configured arguments. | Runs when associate_frames reaches the expression. | pairs.sort |
| 129 | key=lambda pair: pair.rgb.timestamp | Statement / continuation | Contributes key=lambda pair: pair.rgb.timestamp to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 130 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | if not pairs: | Conditional | Checks not pairs. | Only the matching branch executes in associate_frames. | Branch body |
| 133 | raise RuntimeError( | Exception | Raises RuntimeError('No synchronized RGB-D pairs found'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 134 | "No synchronized RGB-D pairs found" | Statement / continuation | Contributes "No synchronized RGB-D pairs found" to the surrounding expression, declaration or configuration. | Interpreted in associate_frames; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | return pairs | Return | Exits with pairs. | Control and any result return to the caller. | Caller |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | def load_pair(pair): | Function definition | Binds load_pair with arguments pair . | Defines the callable during module or class initialization; body runs on invocation. | load_pair |
| 141 | rgb = cv2.imread( | Assignment / annotation | Updates rgb from cv2.imread(str(pair.rgb.path), cv2.IMREAD_COLOR). | Evaluated in load_pair; state changes may affect later calls. | rgb |
| 142 | str(pair.rgb.path), | Function or method call | Applies str to pair.rgb.path. | Runs when load_pair reaches the expression. | str |
| 143 | cv2.IMREAD_COLOR, | Statement / continuation | Contributes cv2.IMREAD_COLOR, to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 144 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | raw_depth = cv2.imread( | Assignment / annotation | Updates raw_depth from cv2.imread(str(pair.depth.path), cv2.IMREAD_UNCHANGED). | Evaluated in load_pair; state changes may affect later calls. | raw_depth |
| 147 | str(pair.depth.path), | Function or method call | Applies str to pair.depth.path. | Runs when load_pair reaches the expression. | str |
| 148 | cv2.IMREAD_UNCHANGED, | Statement / continuation | Contributes cv2.IMREAD_UNCHANGED, to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 149 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if rgb is None: | Conditional | Checks rgb is None. | Only the matching branch executes in load_pair. | Branch body |
| 152 | raise RuntimeError( | Exception | Raises RuntimeError(f'Cannot load RGB: {pair.rgb.path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 153 | f"Cannot load RGB: {pair.rgb.path}" | Statement / continuation | Contributes f"Cannot load RGB: {pair.rgb.path}" to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if raw_depth is None: | Conditional | Checks raw_depth is None. | Only the matching branch executes in load_pair. | Branch body |
| 157 | raise RuntimeError( | Exception | Raises RuntimeError(f'Cannot load depth: {pair.depth.path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 158 | f"Cannot load depth: {pair.depth.path}" | Statement / continuation | Contributes f"Cannot load depth: {pair.depth.path}" to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 159 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | if rgb.shape != (480, 640, 3): | Conditional | Checks rgb.shape != (480, 640, 3). | Only the matching branch executes in load_pair. | Branch body |
| 162 | raise ValueError( | Exception | Raises ValueError(f'Unexpected RGB shape: {rgb.shape}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 163 | f"Unexpected RGB shape: {rgb.shape}" | Statement / continuation | Contributes f"Unexpected RGB shape: {rgb.shape}" to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 164 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | if raw_depth.shape != (480, 640): | Conditional | Checks raw_depth.shape != (480, 640). | Only the matching branch executes in load_pair. | Branch body |
| 167 | raise ValueError( | Exception | Raises ValueError(f'Unexpected depth shape: {raw_depth.shape}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 168 | f"Unexpected depth shape: {raw_depth.shape}" | Statement / continuation | Contributes f"Unexpected depth shape: {raw_depth.shape}" to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 169 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | if raw_depth.dtype != np.uint16: | Conditional | Checks raw_depth.dtype != np.uint16. | Only the matching branch executes in load_pair. | Branch body |
| 172 | raise ValueError( | Exception | Raises ValueError(f'Unexpected depth type: {raw_depth.dtype}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 173 | f"Unexpected depth type: {raw_depth.dtype}" | Statement / continuation | Contributes f"Unexpected depth type: {raw_depth.dtype}" to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 174 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | depth_mm = ( | Assignment / annotation | Updates depth_mm from ((raw_depth.astype(np.uint32) + 2) // 5).astype(np.uint16). | Evaluated in load_pair; state changes may affect later calls. | depth_mm |
| 177 | (raw_depth.astype(np.uint32) + 2) // 5 | Function or method call | Applies raw_depth.astype to np.uint32. | Runs when load_pair reaches the expression. | raw_depth.astype |
| 178 | ).astype(np.uint16) | Statement / continuation | Contributes ).astype(np.uint16) to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | # Preserve zero as invalid depth. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | depth_mm[ | Assignment / annotation | Updates depth_mm[(raw_depth &gt; 0) & (depth_mm == 0)] from 1. | Evaluated in load_pair; state changes may affect later calls. | depth_mm[(raw_depth &gt; 0) & (depth_mm == 0)] |
| 182 | (raw_depth &gt; 0) & (depth_mm == 0) | Statement / continuation | Contributes (raw_depth &gt; 0) & (depth_mm == 0) to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 183 | ] = 1 | Statement / continuation | Contributes ] = 1 to the surrounding expression, declaration or configuration. | Interpreted in load_pair; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | return rgb, depth_mm | Return | Exits with (rgb, depth_mm). | Control and any result return to the caller. | Caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def load_dataset( | Function definition | Binds load_dataset with arguments dataset_root, max_difference=0.02 . | Defines the callable during module or class initialization; body runs on invocation. | load_dataset |
| 189 | dataset_root, | Statement / continuation | Contributes dataset_root, to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 190 | max_difference=0.020, | Statement / continuation | Contributes max_difference=0.020, to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 191 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 192 | rgb_frames = read_index( | Assignment / annotation | Updates rgb_frames from read_index(dataset_root, 'rgb.txt'). | Evaluated in load_dataset; state changes may affect later calls. | rgb_frames |
| 193 | dataset_root, "rgb.txt" | Statement / continuation | Contributes dataset_root, "rgb.txt" to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 194 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | depth_frames = read_index( | Assignment / annotation | Updates depth_frames from read_index(dataset_root, 'depth.txt'). | Evaluated in load_dataset; state changes may affect later calls. | depth_frames |
| 197 | dataset_root, "depth.txt" | Statement / continuation | Contributes dataset_root, "depth.txt" to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | pairs = associate_frames( | Assignment / annotation | Updates pairs from associate_frames(rgb_frames, depth_frames, max_difference). | Evaluated in load_dataset; state changes may affect later calls. | pairs |
| 201 | rgb_frames, | Statement / continuation | Contributes rgb_frames, to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 202 | depth_frames, | Statement / continuation | Contributes depth_frames, to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 203 | max_difference, | Statement / continuation | Contributes max_difference, to the surrounding expression, declaration or configuration. | Interpreted in load_dataset; effects depend on adjacent lines. | Enclosing construct |
| 204 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | return rgb_frames, depth_frames, pairs | Return | Exits with (rgb_frames, depth_frames, pairs). | Control and any result return to the caller. | Caller |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 210 | parser = argparse.ArgumentParser() | Assignment / annotation | Updates parser from argparse.ArgumentParser(). | Evaluated in main; state changes may affect later calls. | parser |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | parser.add_argument("dataset_root") | Function or method call | Applies parser.add_argument to 'dataset_root'. | Runs when main reaches the expression. | parser.add_argument |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | parser.add_argument( | Function or method call | Applies parser.add_argument to '--max-difference'. | Runs when main reaches the expression. | parser.add_argument |
| 215 | "--max-difference", | Statement / continuation | Contributes "--max-difference", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 216 | type=float, | Statement / continuation | Contributes type=float, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 217 | default=0.020, | Statement / continuation | Contributes default=0.020, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 218 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | rgb_frames, depth_frames, pairs = load_dataset( | Assignment / annotation | Updates (rgb_frames, depth_frames, pairs) from load_dataset(args.dataset_root, args.max_difference). | Evaluated in main; state changes may affect later calls. | (rgb_frames, depth_frames, pairs) |
| 223 | args.dataset_root, | Statement / continuation | Contributes args.dataset_root, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 224 | args.max_difference, | Statement / continuation | Contributes args.max_difference, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 225 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | differences_ms = np.array([ | Assignment / annotation | Updates differences_ms from np.array([pair.difference_seconds * 1000.0 for pair in pairs]). | Evaluated in main; state changes may affect later calls. | differences_ms |
| 228 | pair.difference_seconds * 1000.0 | Statement / continuation | Contributes pair.difference_seconds * 1000.0 to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 229 | for pair in pairs | Statement / continuation | Contributes for pair in pairs to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 230 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | duration = ( | Assignment / annotation | Updates duration from pairs[-1].rgb.timestamp - pairs[0].rgb.timestamp. | Evaluated in main; state changes may affect later calls. | duration |
| 233 | pairs[-1].rgb.timestamp | Statement / continuation | Contributes pairs[-1].rgb.timestamp to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 234 | - pairs[0].rgb.timestamp | Statement / continuation | Contributes - pairs[0].rgb.timestamp to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 235 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | print(f"RGB frames: {len(rgb_frames)}") | Function or method call | Applies print to f'RGB frames: {len(rgb_frames)}'. | Runs when main reaches the expression. | print |
| 238 | print(f"Depth frames: {len(depth_frames)}") | Function or method call | Applies print to f'Depth frames: {len(depth_frames)}'. | Runs when main reaches the expression. | print |
| 239 | print(f"Associated pairs: {len(pairs)}") | Function or method call | Applies print to f'Associated pairs: {len(pairs)}'. | Runs when main reaches the expression. | print |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | print( | Function or method call | Applies print to f'Unmatched RGB: {len(rgb_frames) - len(pairs)}'. | Runs when main reaches the expression. | print |
| 242 | f"Unmatched RGB: " | Statement / continuation | Contributes f"Unmatched RGB: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 243 | f"{len(rgb_frames) - len(pairs)}" | Function or method call | Applies len to rgb_frames. | Runs when main reaches the expression. | len |
| 244 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | print( | Function or method call | Applies print to f'Unmatched depth: {len(depth_frames) - len(pairs)}'. | Runs when main reaches the expression. | print |
| 247 | f"Unmatched depth: " | Statement / continuation | Contributes f"Unmatched depth: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 248 | f"{len(depth_frames) - len(pairs)}" | Function or method call | Applies len to depth_frames. | Runs when main reaches the expression. | len |
| 249 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | print(f"Duration: {duration:.3f} s") | Function or method call | Applies print to f'Duration: {duration:.3f} s'. | Runs when main reaches the expression. | print |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | if duration &gt; 0: | Conditional | Checks duration &gt; 0. | Only the matching branch executes in main. | Branch body |
| 254 | print( | Function or method call | Applies print to f'Average paired FPS: {(len(pairs) - 1) / duration:.2f}'. | Runs when main reaches the expression. | print |
| 255 | f"Average paired FPS: " | Statement / continuation | Contributes f"Average paired FPS: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 256 | f"{(len(pairs) - 1) / duration:.2f}" | Function or method call | Applies len to pairs. | Runs when main reaches the expression. | len |
| 257 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | print( | Function or method call | Applies print to f'Mean timestamp difference: {differences_ms.mean():.3f} ms'. | Runs when main reaches the expression. | print |
| 260 | f"Mean timestamp difference: " | Statement / continuation | Contributes f"Mean timestamp difference: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 261 | f"{differences_ms.mean():.3f} ms" | Function or method call | Applies differences_ms.mean to the configured arguments. | Runs when main reaches the expression. | differences_ms.mean |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | print( | Function or method call | Applies print to f'Maximum timestamp difference: {differences_ms.max():.3f} ms'. | Runs when main reaches the expression. | print |
| 265 | f"Maximum timestamp difference: " | Statement / continuation | Contributes f"Maximum timestamp difference: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 266 | f"{differences_ms.max():.3f} ms" | Function or method call | Applies differences_ms.max to the configured arguments. | Runs when main reaches the expression. | differences_ms.max |
| 267 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | print( | Function or method call | Applies print to f'95th percentile difference: {np.percentile(differences_ms, 95):.3f} ms'. | Runs when main reaches the expression. | print |
| 270 | f"95th percentile difference: " | Statement / continuation | Contributes f"95th percentile difference: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 271 | f"{np.percentile(differences_ms, 95):.3f} ms" | Function or method call | Applies np.percentile to differences_ms, 95. | Runs when main reaches the expression. | np.percentile |
| 272 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | rgb, depth = load_pair(pairs[0]) | Assignment / annotation | Updates (rgb, depth) from load_pair(pairs[0]). | Evaluated in main; state changes may affect later calls. | (rgb, depth) |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | valid_depth = depth[depth &gt; 0] | Assignment / annotation | Updates valid_depth from depth[depth &gt; 0]. | Evaluated in main; state changes may affect later calls. | valid_depth |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | if valid_depth.size == 0: | Conditional | Checks valid_depth.size == 0. | Only the matching branch executes in main. | Branch body |
| 279 | raise RuntimeError("No valid depth pixels") | Exception | Raises RuntimeError('No valid depth pixels'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | print(f"RGB shape: {rgb.shape}") | Function or method call | Applies print to f'RGB shape: {rgb.shape}'. | Runs when main reaches the expression. | print |
| 282 | print(f"RGB dtype: {rgb.dtype}") | Function or method call | Applies print to f'RGB dtype: {rgb.dtype}'. | Runs when main reaches the expression. | print |
| 283 | print(f"Depth shape: {depth.shape}") | Function or method call | Applies print to f'Depth shape: {depth.shape}'. | Runs when main reaches the expression. | print |
| 284 | print(f"Depth dtype: {depth.dtype}") | Function or method call | Applies print to f'Depth dtype: {depth.dtype}'. | Runs when main reaches the expression. | print |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | print( | Function or method call | Applies print to f'Minimum valid depth: {valid_depth.min()} mm'. | Runs when main reaches the expression. | print |
| 287 | f"Minimum valid depth: " | Statement / continuation | Contributes f"Minimum valid depth: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 288 | f"{valid_depth.min()} mm" | Function or method call | Applies valid_depth.min to the configured arguments. | Runs when main reaches the expression. | valid_depth.min |
| 289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | print( | Function or method call | Applies print to f'Maximum valid depth: {valid_depth.max()} mm'. | Runs when main reaches the expression. | print |
| 292 | f"Maximum valid depth: " | Statement / continuation | Contributes f"Maximum valid depth: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 293 | f"{valid_depth.max()} mm" | Function or method call | Applies valid_depth.max to the configured arguments. | Runs when main reaches the expression. | valid_depth.max |
| 294 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | print( | Function or method call | Applies print to f'Valid depth pixels: {100.0 * valid_depth.size / depth.size:.2f}%'. | Runs when main reaches the expression. | print |
| 297 | f"Valid depth pixels: " | Statement / continuation | Contributes f"Valid depth pixels: " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 298 | f"{100.0 * valid_depth.size / depth.size:.2f}%" | Statement / continuation | Contributes f"{100.0 * valid_depth.size / depth.size:.2f}%" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 299 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | print("[PASS] TUM RGB-D DATASET ASSOCIATION") | Function or method call | Applies print to '[PASS] TUM RGB-D DATASET ASSOCIATION'. | Runs when main reaches the expression. | print |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 305 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-f7037098226218"></a>

#### 10.160 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py

- Package and format booster_t2_slam · python · mode depends on caller. 255 lines.
- Role Bounded, receive-only checks for the Booster T2 RTAB-Map ROS graph..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions stamp L35, image_depth L39, Checks L53, environment L65, inspect_samples L90, main L143, __init__ L54, report L57, verify L61, receive L180, tf_receiver L190, callback L181, callback L191.

**Original source with line numbers**

```python
    1  """Bounded, receive-only checks for the Booster T2 RTAB-Map ROS graph."""
    2  
    3  import argparse
    4  from collections import defaultdict
    5  from importlib.metadata import PackageNotFoundError, version
    6  import math
    7  from pathlib import Path
    8  import platform
    9  import subprocess
   10  import time
   11  
   12  from ament_index_python.packages import PackageNotFoundError as RosPackageNotFound
   13  from ament_index_python.packages import get_package_prefix
   14  from geometry_msgs.msg import PoseWithCovarianceStamped
   15  from nav_msgs.msg import OccupancyGrid, Odometry
   16  import numpy as np
   17  import rclpy
   18  from rclpy.parameter import Parameter
   19  from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
   20  from rclpy.time import Time
   21  from rosgraph_msgs.msg import Clock
   22  from rtabmap_msgs.msg import Info, MapData, MapGraph
   23  from sensor_msgs.msg import CameraInfo, Image, Imu, JointState, PointCloud2
   24  from sensor_msgs_py import point_cloud2
   25  from tf2_msgs.msg import TFMessage
   26  from tf2_ros import Buffer, TransformException, TransformListener
   27  
   28  
   29  OUTPUTS = (
   30      ("map", OccupancyGrid), ("cloud_map", PointCloud2), ("localization_pose", PoseWithCovarianceStamped),
   31      ("mapGraph", MapGraph), ("mapData", MapData), ("info", Info),
   32  )
   33  
   34  
   35  def stamp(msg):
   36      return msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec
   37  
   38  
   39  def image_depth(msg):
   40      encodings = {"32FC1": ("f4", 1.), "16UC1": ("u2", 0.001), "mono16": ("u2", 0.001)}
   41      if msg.encoding not in encodings:
   42          return None
   43      kind, scale = encodings[msg.encoding]
   44      dtype = np.dtype((">" if msg.is_bigendian else "<") + kind)
   45      if msg.step < msg.width * dtype.itemsize or len(msg.data) < msg.step * msg.height:
   46          return None
   47      pixels = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data,
   48                          strides=(msg.step, dtype.itemsize))
   49      values = pixels[np.isfinite(pixels) & (pixels > 0)]
   50      return (values.size, float(np.median(values) * scale)) if values.size else (0, math.nan)
   51  
   52  
   53  class Checks:
   54      def __init__(self):
   55          self.failures = 0
   56  
   57      def report(self, status, message):
   58          print(f"[{status}] {message}", flush=True)
   59          self.failures += status == "FAIL"
   60  
   61      def verify(self, condition, message):
   62          self.report("PASS" if condition else "FAIL", message)
   63  
   64  
   65  def environment(checks, simulation):
   66      os_info = platform.freedesktop_os_release()
   67      checks.report("PASS" if os_info.get("VERSION_ID") == "24.04" else "WARN",
   68                    f"{os_info.get('PRETTY_NAME', 'Unknown OS')}; {platform.machine()}; Python {platform.python_version()}")
   69      import os
   70      checks.verify(os.environ.get("ROS_DISTRO") == "kilted", "ROS_DISTRO=kilted")
   71      for package in ("booster_t2_slam", "rtabmap_slam", "rtabmap_launch",
   72                      *(("ros_gz_bridge", "robot_state_publisher") if simulation else ())):
   73          try:
   74              checks.report("PASS", f"{package}: {get_package_prefix(package)}")
   75          except RosPackageNotFound:
   76              checks.report("FAIL", f"{package} unavailable")
   77      if simulation:
   78          try:
   79              gz = subprocess.run(["gz", "sim", "--versions"], capture_output=True, text=True, timeout=8)
   80              checks.verify(gz.returncode == 0, f"Gazebo Sim version: {gz.stdout.strip()}")
   81          except (OSError, subprocess.TimeoutExpired) as exc:
   82              checks.report("FAIL", f"Gazebo Sim version unavailable: {exc}")
   83      for package in ("boosteros", "booster_robotics_sdk_python"):
   84          try:
   85              checks.report("PASS", f"{package} {version(package)}")
   86          except PackageNotFoundError:
   87              checks.report("NOT TESTED", f"{package} unavailable in this Python environment; standard ROS inputs used")
   88  
   89  
   90  def inspect_samples(checks, latest, counts, timestamps, topics, outputs, args):
   91      for label, topic, _, required in (*topics, *outputs):
   92          count = counts[label]
   93          samples = timestamps[label]
   94          period = samples[-1] - samples[0] if len(samples) > 1 else 0.
   95          hz = f", {(len(samples)-1)/period:.2f} Hz by stamp" if period > 0 else ""
   96          if count:
   97              checks.report("PASS", f"{label}: {count} samples on {topic}{hz}")
   98              if any(b < a for a, b in zip(samples, samples[1:])):
   99                  checks.report("FAIL", f"{label}: timestamps moved backwards")
  100          else:
  101              checks.report("FAIL" if required else "NOT TESTED", f"{label}: no samples from {topic}")
  102  
  103      rgb, depth, info = (latest.get(name) for name in ("RGB", "depth", "camera_info"))
  104      if all(msg is not None for msg in (rgb, depth, info)):
  105          checks.verify(rgb.width > 0 and rgb.height > 0 and rgb.encoding in ("rgb8", "bgr8", "mono8", "rgba8", "bgra8"),
  106                        f"RGB encoding {rgb.encoding}, {rgb.width} × {rgb.height}")
  107          checks.verify((rgb.width, rgb.height) == (depth.width, depth.height) == (info.width, info.height),
  108                        f"Image and calibration dimensions agree ({rgb.width} × {rgb.height})")
  109          checks.verify(all(math.isfinite(x) for x in info.k) and min(info.k[0], info.k[4]) > 0
  110                        and 0 <= info.k[2] < info.width and 0 <= info.k[5] < info.height,
  111                        f"Calibration intrinsics fx={info.k[0]:.2f}, fy={info.k[4]:.2f}, frame={info.header.frame_id}")
  112          valid = image_depth(depth)
  113          checks.verify(valid is not None and valid[0] > 0,
  114                        f"Depth encoding {depth.encoding}, valid pixels and median meters: {valid}")
  115          if args.simulation:
  116              checks.verify({rgb.header.frame_id, depth.header.frame_id, info.header.frame_id} == {args.camera_frame},
  117                            f"Gazebo uses the configured optical frame {args.camera_frame} for all camera data")
  118          skews = [min(abs(t - other) for other in timestamps["depth"]) for t in timestamps["RGB"]]
  119          calib_skews = [min(abs(t - other) for other in timestamps["camera_info"]) for t in timestamps["RGB"]]
  120          p90 = max(float(np.percentile(skews, 90)), float(np.percentile(calib_skews, 90)))
  121          checks.verify(p90 <= args.max_skew, f"RGB/depth/calibration stamp skew p90 ≤ {args.max_skew}s ({p90:.6f}s)")
  122  
  123      if "odom" in latest:
  124          pose = latest["odom"]
  125          xyz = pose.pose.pose.position
  126          checks.verify(all(map(math.isfinite, (xyz.x, xyz.y, xyz.z))) and
  127                        pose.header.frame_id == args.odom_frame and pose.child_frame_id == args.base_frame,
  128                        f"Finite odometry with frames {pose.header.frame_id} → {pose.child_frame_id}")
  129      if "map" in latest:
  130          data = np.asarray(latest["map"].data)
  131          checks.verify(np.count_nonzero(data == 0) > 0 and np.count_nonzero(data >= 50) > 0,
  132                        f"Occupancy has {np.count_nonzero(data == 0)} free and {np.count_nonzero(data >= 50)} occupied cells")
  133      if "cloud_map" in latest:
  134          cloud = latest["cloud_map"]
  135          points = point_cloud2.read_points_numpy(cloud, field_names=("x", "y", "z"), skip_nans=True)
  136          valid_points = int(np.count_nonzero(np.isfinite(points).all(axis=1)))
  137          checks.verify(valid_points > 0 and cloud.header.frame_id == args.map_frame,
  138                        f"3D map has {valid_points} finite points in {cloud.header.frame_id}")
  139      if "info" in latest:
  140          checks.verify(counts["info"] >= 2, "RTAB-Map processed multiple synchronized observations")
  141  
  142  
  143  def main():
  144      parser = argparse.ArgumentParser(description=__doc__)
  145      parser.add_argument("--simulation", action="store_true")
  146      parser.add_argument("--seconds", type=float, default=12)
  147      parser.add_argument("--max-skew", type=float, default=0.05)
  148      for flag, value in (
  149          ("rgb-topic", "/boostercamera/head/rgb"), ("depth-topic", "/boostercamera/head/depth"),
  150          ("camera-info-topic", "/boostercamera/head/rgb/camera_info"), ("odom-topic", "/odom"),
  151          ("imu-topic", "/imu/data"), ("joint-states-topic", "/joint_states"),
  152          ("map-frame", "map"), ("base-frame", "base_footprint"),
  153          ("camera-frame", "head_booster_stereo_rgb_link"), ("namespace", "/rtabmap"),
  154      ):
  155          parser.add_argument(f"--{flag}", default=value)
  156      parser.add_argument("--odom-frame", help="Parent frame in the odometry message")
  157      parser.add_argument("--tf-odom-frame", help="Parent of the base in the mapping TF tree")
  158      parser.add_argument("--database", type=Path, help="Check a saved database file after orderly shutdown")
  159      args = parser.parse_args()
  160      if not math.isfinite(args.seconds) or args.seconds <= 0 or args.max_skew < 0:
  161          parser.error("Provide a positive sample duration and nonnegative maximum skew")
  162      args.tf_odom_frame = args.tf_odom_frame or args.odom_frame or ("gazebo_cart_odom" if args.simulation else "odom")
  163      args.odom_frame = args.odom_frame or ("wheel_odom" if args.simulation else "odom")
  164      checks = Checks()
  165      environment(checks, args.simulation)
  166      topics = (
  167          ("RGB", args.rgb_topic, Image, True), ("depth", args.depth_topic, Image, True),
  168          ("camera_info", args.camera_info_topic, CameraInfo, True), ("odom", args.odom_topic, Odometry, True),
  169          ("IMU", args.imu_topic, Imu, args.simulation),
  170          ("joint_states", args.joint_states_topic, JointState, args.simulation),
  171          *((("clock", "/clock", Clock, True),) if args.simulation else ()),
  172      )
  173      outputs = tuple((label, f"{args.namespace.rstrip('/')}/{label}", cls,
  174                       label in ("map", "cloud_map", "info")) for label, cls in OUTPUTS)
  175      latest = {}
  176      counts = defaultdict(int)
  177      timestamps = defaultdict(list)
  178      owners = defaultdict(set)
  179  
  180      def receive(label):
  181          def callback(msg):
  182              latest[label] = msg
  183              counts[label] += 1
  184              if hasattr(msg, "header"):
  185                  timestamps[label].append(stamp(msg))
  186              elif label == "clock":
  187                  timestamps[label].append(msg.clock.sec + 1e-9 * msg.clock.nanosec)
  188          return callback
  189  
  190      def tf_receiver(topic):
  191          def callback(msg, info):
  192              for transform in msg.transforms:
  193                  owners[(transform.header.frame_id, transform.child_frame_id)].add(
  194                      (topic, repr(info["publisher_gid"])))
  195          return callback
  196  
  197      with rclpy.init(args=[]):
  198          node = rclpy.create_node("validate_booster_slam", parameter_overrides=[Parameter("use_sim_time", value=args.simulation)])
  199          tf = Buffer()
  200          listener = TransformListener(tf, node)
  201          durable = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
  202          for label, topic, cls, _ in (*topics, *outputs):
  203              node.create_subscription(cls, topic, receive(label), durable if label in ("map", "cloud_map", "mapGraph") else qos_profile_sensor_data)
  204          node.create_subscription(TFMessage, "/tf", tf_receiver("/tf"), QoSProfile(depth=100))
  205          node.create_subscription(TFMessage, "/tf_static", tf_receiver("/tf_static"), durable)
  206  
  207          try:
  208              deadline = time.monotonic() + args.seconds
  209              while time.monotonic() < deadline:
  210                  rclpy.spin_once(node, timeout_sec=min(0.2, max(0., deadline - time.monotonic())))
  211              for label, topic, cls, required in (*topics, *outputs):
  212                  publishers = node.get_publishers_info_by_topic(topic)
  213                  expected_type = f"{cls.__module__.split('.')[0]}/msg/{cls.__name__}"
  214                  if publishers:
  215                      listed = ", ".join(f"{item.topic_type} ({item.qos_profile.reliability.name}, "
  216                                         f"{item.qos_profile.durability.name})" for item in publishers)
  217                      checks.verify(any(item.topic_type == expected_type for item in publishers),
  218                                    f"{topic}: {len(publishers)} publishers, {listed}")
  219                  else:
  220                      checks.report("FAIL" if required else "NOT TESTED", f"{topic}: no publisher discovered")
  221              inspect_samples(checks, latest, counts, timestamps, topics, outputs, args)
  222              for parent, child in ((args.base_frame, args.camera_frame), (args.tf_odom_frame, args.base_frame),
  223                                    (args.map_frame, args.tf_odom_frame)):
  224                  try:
  225                      transform = tf.lookup_transform(parent, child, Time()).transform
  226                      q = transform.rotation
  227                      checks.verify(abs(math.sqrt(q.x*q.x + q.y*q.y + q.z*q.z + q.w*q.w) - 1.) < 1e-3,
  228                                    f"Valid TF {parent} → {child}")
  229                  except TransformException as exc:
  230                      checks.report("FAIL", f"Missing TF {parent} → {child}: {exc}")
  231              for edge in ((args.tf_odom_frame, args.base_frame), (args.map_frame, args.tf_odom_frame)):
  232                  checks.verify(len(owners[edge]) == 1, f"{edge[0]} → {edge[1]} has {len(owners[edge])} observed TF writers")
  233              graph = node.get_node_names_and_namespaces()
  234              checks.verify(graph.count(("rtabmap", args.namespace)) == 1,
  235                            f"Exactly one RTAB-Map SLAM node in {args.namespace}")
  236              scans = [topic for topic, _ in node.get_subscriber_names_and_types_by_node("rtabmap", args.namespace)
  237                       if topic.endswith(("/scan", "/scan_cloud"))]
  238              checks.verify(not scans, f"No RTAB-Map LiDAR subscriptions ({scans})")
  239          finally:
  240              del listener
  241              node.destroy_node()
  242      if args.database:
  243          from sqlite3 import connect
  244          try:
  245              with connect(f"{args.database.resolve().as_uri()}?mode=ro", uri=True) as db:
  246                  checks.verify(db.execute("PRAGMA quick_check").fetchone()[0] == "ok" and
  247                                db.execute("SELECT count(*) FROM Node").fetchone()[0] > 0,
  248                                f"Readable saved database with graph nodes: {args.database}")
  249          except Exception as exc:
  250              checks.report("FAIL", f"Could not check saved database: {exc}")
  251      return 1 if checks.failures else 0
  252  
  253  
  254  if __name__ == "__main__":
  255      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Bounded, receive-only checks for the Booster T2 RTAB-Map ROS graph.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from collections import defaultdict | Python import | from collections import defaultdict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from importlib.metadata import PackageNotFoundError, version | Python import | from importlib.metadata import PackageNotFoundError, version | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import platform | Python import | import platform | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from ament_index_python.packages import PackageNotFoundError as RosPackageNotFound | Python import | from ament_index_python.packages import PackageNotFoundError as RosPackageNotFound | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from ament_index_python.packages import get_package_prefix | Python import | from ament_index_python.packages import get_package_prefix | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from geometry_msgs.msg import PoseWithCovarianceStamped | Python import | from geometry_msgs.msg import PoseWithCovarianceStamped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from nav_msgs.msg import OccupancyGrid, Odometry | Python import | from nav_msgs.msg import OccupancyGrid, Odometry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from rclpy.parameter import Parameter | Python import | from rclpy.parameter import Parameter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from rosgraph_msgs.msg import Clock | Python import | from rosgraph_msgs.msg import Clock | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from rtabmap_msgs.msg import Info, MapData, MapGraph | Python import | from rtabmap_msgs.msg import Info, MapData, MapGraph | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from sensor_msgs.msg import CameraInfo, Image, Imu, JointState, PointCloud2 | Python import | from sensor_msgs.msg import CameraInfo, Image, Imu, JointState, PointCloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from sensor_msgs_py import point_cloud2 | Python import | from sensor_msgs_py import point_cloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | OUTPUTS = ( | Assignment / annotation | Updates OUTPUTS from (('map', OccupancyGrid), ('cloud_map', PointCloud2), ('localization_pose', PoseWithCovarianceStamped), ('mapGraph', MapGraph), ('mapData', MapData), ('info', I…. | Evaluated in module / file scope; state changes may affect later calls. | OUTPUTS |
| 30 | ("map", OccupancyGrid), ("cloud_map", PointCloud2), ("localization_pose", PoseWithCovarianceStamped), | Statement / continuation | Contributes ("map", OccupancyGrid), ("cloud_map", PointCloud2), ("localization_pose", PoseWithCovarianceStamped), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ("mapGraph", MapGraph), ("mapData", MapData), ("info", Info), | Statement / continuation | Contributes ("mapGraph", MapGraph), ("mapData", MapData), ("info", Info), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def stamp(msg): | Function definition | Binds stamp with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | stamp |
| 36 | return msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec | Return | Exits with msg.header.stamp.sec + 1e-09 * msg.header.stamp.nanosec. | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def image_depth(msg): | Function definition | Binds image_depth with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | image_depth |
| 40 | encodings = {"32FC1": ("f4", 1.), "16UC1": ("u2", 0.001), "mono16": ("u2", 0.001)} | Assignment / annotation | Updates encodings from {'32FC1': ('f4', 1.0), '16UC1': ('u2', 0.001), 'mono16': ('u2', 0.001)}. | Evaluated in image_depth; state changes may affect later calls. | encodings |
| 41 | if msg.encoding not in encodings: | Conditional | Checks msg.encoding not in encodings. | Only the matching branch executes in image_depth. | Branch body |
| 42 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 43 | kind, scale = encodings[msg.encoding] | Assignment / annotation | Updates (kind, scale) from encodings[msg.encoding]. | Evaluated in image_depth; state changes may affect later calls. | (kind, scale) |
| 44 | dtype = np.dtype(("&gt;" if msg.is_bigendian else "&lt;") + kind) | Assignment / annotation | Updates dtype from np.dtype(('&gt;' if msg.is_bigendian else '&lt;') + kind). | Evaluated in image_depth; state changes may affect later calls. | dtype |
| 45 | if msg.step &lt; msg.width * dtype.itemsize or len(msg.data) &lt; msg.step * msg.height: | Conditional | Checks msg.step &lt; msg.width * dtype.itemsize or len(msg.data) &lt; msg.step * msg.height. | Only the matching branch executes in image_depth. | Branch body |
| 46 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 47 | pixels = np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data, | Assignment / annotation | Updates pixels from np.ndarray((msg.height, msg.width), dtype=dtype, buffer=msg.data, strides=(msg.step, dtype.itemsize)). | Evaluated in image_depth; state changes may affect later calls. | pixels |
| 48 | strides=(msg.step, dtype.itemsize)) | Statement / continuation | Contributes strides=(msg.step, dtype.itemsize)) to the surrounding expression, declaration or configuration. | Interpreted in image_depth; effects depend on adjacent lines. | Enclosing construct |
| 49 | values = pixels[np.isfinite(pixels) & (pixels &gt; 0)] | Assignment / annotation | Updates values from pixels[np.isfinite(pixels) & (pixels &gt; 0)]. | Evaluated in image_depth; state changes may affect later calls. | values |
| 50 | return (values.size, float(np.median(values) * scale)) if values.size else (0, math.nan) | Return | Exits with (values.size, float(np.median(values) * scale)) if values.size else (0, math.nan). | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | class Checks: | Class definition | Binds Checks with bases object. | Class body is evaluated when the definition is reached. | Checks |
| 54 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 55 | self.failures = 0 | Assignment / annotation | Updates self.failures from 0. | Evaluated in Checks.__init__; state changes may affect later calls. | self.failures |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def report(self, status, message): | Function definition | Binds report with arguments self, status, message . | Defines the callable during module or class initialization; body runs on invocation. | report |
| 58 | print(f"[{status}] {message}", flush=True) | Function or method call | Applies print to f'[{status}] {message}'. | Runs when Checks.report reaches the expression. | print |
| 59 | self.failures += status == "FAIL" | Assignment / annotation | Updates self.failures from status == 'FAIL'. | Evaluated in Checks.report; state changes may affect later calls. | self.failures |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def verify(self, condition, message): | Function definition | Binds verify with arguments self, condition, message . | Defines the callable during module or class initialization; body runs on invocation. | verify |
| 62 | self.report("PASS" if condition else "FAIL", message) | Function or method call | Applies self.report to 'PASS' if condition else 'FAIL', message. | Runs when Checks.verify reaches the expression. | self.report |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def environment(checks, simulation): | Function definition | Binds environment with arguments checks, simulation . | Defines the callable during module or class initialization; body runs on invocation. | environment |
| 66 | os_info = platform.freedesktop_os_release() | Assignment / annotation | Updates os_info from platform.freedesktop_os_release(). | Evaluated in environment; state changes may affect later calls. | os_info |
| 67 | checks.report("PASS" if os_info.get("VERSION_ID") == "24.04" else "WARN", | Function or method call | Applies checks.report to 'PASS' if os_info.get('VERSION_ID') == '24.04' else 'WARN', f'{os_info.get('PRETTY_NAME', 'Unknown OS')}; {platform.machine()}; Python {platform…. | Runs when environment reaches the expression. | checks.report |
| 68 | f"{os_info.get('PRETTY_NAME', 'Unknown OS')}; {platform.machine()}; Python {platform.python_version()}") | Function or method call | Applies os_info.get to 'PRETTY_NAME', 'Unknown OS'. | Runs when environment reaches the expression. | os_info.get |
| 69 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 70 | checks.verify(os.environ.get("ROS_DISTRO") == "kilted", "ROS_DISTRO=kilted") | Function or method call | Applies checks.verify to os.environ.get('ROS_DISTRO') == 'kilted', 'ROS_DISTRO=kilted'. | Runs when environment reaches the expression. | checks.verify |
| 71 | for package in ("booster_t2_slam", "rtabmap_slam", "rtabmap_launch", | Iteration | Binds package for members of ('booster_t2_slam', 'rtabmap_slam', 'rtabmap_launch', *(('ros_gz_bridge', 'robot_state_publisher') if simulation else ())). | Repeats the enclosed operations in environment. | Loop body |
| 72 | *(("ros_gz_bridge", "robot_state_publisher") if simulation else ())): | Statement / continuation | Contributes *(("ros_gz_bridge", "robot_state_publisher") if simulation else ())): to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 73 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 74 | checks.report("PASS", f"{package}: {get_package_prefix(package)}") | Function or method call | Applies checks.report to 'PASS', f'{package}: {get_package_prefix(package)}'. | Runs when environment reaches the expression. | checks.report |
| 75 | except RosPackageNotFound: | Statement / continuation | Contributes except RosPackageNotFound: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 76 | checks.report("FAIL", f"{package} unavailable") | Function or method call | Applies checks.report to 'FAIL', f'{package} unavailable'. | Runs when environment reaches the expression. | checks.report |
| 77 | if simulation: | Conditional | Checks simulation. | Only the matching branch executes in environment. | Branch body |
| 78 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 79 | gz = subprocess.run(["gz", "sim", "--versions"], capture_output=True, text=True, timeout=8) | API call | Invokes subprocess.run with the resolved arguments. | ['gz', 'sim', '--versions'], capture_output=True, text=True, timeout=8. Runs in environment. | subprocess.run |
| 80 | checks.verify(gz.returncode == 0, f"Gazebo Sim version: {gz.stdout.strip()}") | Function or method call | Applies checks.verify to gz.returncode == 0, f'Gazebo Sim version: {gz.stdout.strip()}'. | Runs when environment reaches the expression. | checks.verify |
| 81 | except (OSError, subprocess.TimeoutExpired) as exc: | Statement / continuation | Contributes except (OSError, subprocess.TimeoutExpired) as exc: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 82 | checks.report("FAIL", f"Gazebo Sim version unavailable: {exc}") | Function or method call | Applies checks.report to 'FAIL', f'Gazebo Sim version unavailable: {exc}'. | Runs when environment reaches the expression. | checks.report |
| 83 | for package in ("boosteros", "booster_robotics_sdk_python"): | Iteration | Binds package for members of ('boosteros', 'booster_robotics_sdk_python'). | Repeats the enclosed operations in environment. | Loop body |
| 84 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 85 | checks.report("PASS", f"{package} {version(package)}") | Function or method call | Applies checks.report to 'PASS', f'{package} {version(package)}'. | Runs when environment reaches the expression. | checks.report |
| 86 | except PackageNotFoundError: | Statement / continuation | Contributes except PackageNotFoundError: to the surrounding expression, declaration or configuration. | Interpreted in environment; effects depend on adjacent lines. | Enclosing construct |
| 87 | checks.report("NOT TESTED", f"{package} unavailable in this Python environment; standard ROS inputs used") | Function or method call | Applies checks.report to 'NOT TESTED', f'{package} unavailable in this Python environment; standard ROS inputs used'. | Runs when environment reaches the expression. | checks.report |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def inspect_samples(checks, latest, counts, timestamps, topics, outputs, args): | Function definition | Binds inspect_samples with arguments checks, latest, counts, timestamps, topics, outputs, args . | Defines the callable during module or class initialization; body runs on invocation. | inspect_samples |
| 91 | for label, topic, _, required in (*topics, *outputs): | Iteration | Binds (label, topic, _, required) for members of (*topics, *outputs). | Repeats the enclosed operations in inspect_samples. | Loop body |
| 92 | count = counts[label] | Assignment / annotation | Updates count from counts[label]. | Evaluated in inspect_samples; state changes may affect later calls. | count |
| 93 | samples = timestamps[label] | Assignment / annotation | Updates samples from timestamps[label]. | Evaluated in inspect_samples; state changes may affect later calls. | samples |
| 94 | period = samples[-1] - samples[0] if len(samples) &gt; 1 else 0. | Assignment / annotation | Updates period from samples[-1] - samples[0] if len(samples) &gt; 1 else 0.0. | Evaluated in inspect_samples; state changes may affect later calls. | period |
| 95 | hz = f", {(len(samples)-1)/period:.2f} Hz by stamp" if period &gt; 0 else "" | Assignment / annotation | Updates hz from f', {(len(samples) - 1) / period:.2f} Hz by stamp' if period &gt; 0 else ''. | Evaluated in inspect_samples; state changes may affect later calls. | hz |
| 96 | if count: | Conditional | Checks count. | Only the matching branch executes in inspect_samples. | Branch body |
| 97 | checks.report("PASS", f"{label}: {count} samples on {topic}{hz}") | Function or method call | Applies checks.report to 'PASS', f'{label}: {count} samples on {topic}{hz}'. | Runs when inspect_samples reaches the expression. | checks.report |
| 98 | if any(b &lt; a for a, b in zip(samples, samples[1:])): | Conditional | Checks any((b &lt; a for a, b in zip(samples, samples[1:]))). | Only the matching branch executes in inspect_samples. | Branch body |
| 99 | checks.report("FAIL", f"{label}: timestamps moved backwards") | Function or method call | Applies checks.report to 'FAIL', f'{label}: timestamps moved backwards'. | Runs when inspect_samples reaches the expression. | checks.report |
| 100 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 101 | checks.report("FAIL" if required else "NOT TESTED", f"{label}: no samples from {topic}") | Function or method call | Applies checks.report to 'FAIL' if required else 'NOT TESTED', f'{label}: no samples from {topic}'. | Runs when inspect_samples reaches the expression. | checks.report |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | rgb, depth, info = (latest.get(name) for name in ("RGB", "depth", "camera_info")) | Assignment / annotation | Updates (rgb, depth, info) from (latest.get(name) for name in ('RGB', 'depth', 'camera_info')). | Evaluated in inspect_samples; state changes may affect later calls. | (rgb, depth, info) |
| 104 | if all(msg is not None for msg in (rgb, depth, info)): | Conditional | Checks all((msg is not None for msg in (rgb, depth, info))). | Only the matching branch executes in inspect_samples. | Branch body |
| 105 | checks.verify(rgb.width &gt; 0 and rgb.height &gt; 0 and rgb.encoding in ("rgb8", "bgr8", "mono8", "rgba8", "bgra8"), | Function or method call | Applies checks.verify to rgb.width &gt; 0 and rgb.height &gt; 0 and (rgb.encoding in ('rgb8', 'bgr8', 'mono8', 'rgba8', 'bgra8')), f'RGB encoding {rgb.encoding}, {rgb.width} ×…. | Runs when inspect_samples reaches the expression. | checks.verify |
| 106 | f"RGB encoding {rgb.encoding}, {rgb.width} × {rgb.height}") | Statement / continuation | Contributes f"RGB encoding {rgb.encoding}, {rgb.width} × {rgb.height}") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 107 | checks.verify((rgb.width, rgb.height) == (depth.width, depth.height) == (info.width, info.height), | Function or method call | Applies checks.verify to (rgb.width, rgb.height) == (depth.width, depth.height) == (info.width, info.height), f'Image and calibration dimensions agree ({rgb.width} × {rg…. | Runs when inspect_samples reaches the expression. | checks.verify |
| 108 | f"Image and calibration dimensions agree ({rgb.width} × {rgb.height})") | Statement / continuation | Contributes f"Image and calibration dimensions agree ({rgb.width} × {rgb.height})") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 109 | checks.verify(all(math.isfinite(x) for x in info.k) and min(info.k[0], info.k[4]) &gt; 0 | Function or method call | Applies checks.verify to all((math.isfinite(x) for x in info.k)) and min(info.k[0], info.k[4]) &gt; 0 and (0 &lt;= info.k[2] &lt; info.width) and (0 &lt;= info.k[5] &lt; info.height), …. | Runs when inspect_samples reaches the expression. | checks.verify |
| 110 | and 0 &lt;= info.k[2] &lt; info.width and 0 &lt;= info.k[5] &lt; info.height, | Statement / continuation | Contributes and 0 &lt;= info.k[2] &lt; info.width and 0 &lt;= info.k[5] &lt; info.height, to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 111 | f"Calibration intrinsics fx={info.k[0]:.2f}, fy={info.k[4]:.2f}, frame={info.header.frame_id}") | Statement / continuation | Contributes f"Calibration intrinsics fx={info.k[0]:.2f}, fy={info.k[4]:.2f}, frame={info.header.frame_id}") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 112 | valid = image_depth(depth) | Assignment / annotation | Updates valid from image_depth(depth). | Evaluated in inspect_samples; state changes may affect later calls. | valid |
| 113 | checks.verify(valid is not None and valid[0] &gt; 0, | Function or method call | Applies checks.verify to valid is not None and valid[0] &gt; 0, f'Depth encoding {depth.encoding}, valid pixels and median meters: {valid}'. | Runs when inspect_samples reaches the expression. | checks.verify |
| 114 | f"Depth encoding {depth.encoding}, valid pixels and median meters: {valid}") | Statement / continuation | Contributes f"Depth encoding {depth.encoding}, valid pixels and median meters: {valid}") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 115 | if args.simulation: | Conditional | Checks args.simulation. | Only the matching branch executes in inspect_samples. | Branch body |
| 116 | checks.verify({rgb.header.frame_id, depth.header.frame_id, info.header.frame_id} == {args.camera_frame}, | Function or method call | Applies checks.verify to {rgb.header.frame_id, depth.header.frame_id, info.header.frame_id} == {args.camera_frame}, f'Gazebo uses the configured optical frame {args.came…. | Runs when inspect_samples reaches the expression. | checks.verify |
| 117 | f"Gazebo uses the configured optical frame {args.camera_frame} for all camera data") | Statement / continuation | Contributes f"Gazebo uses the configured optical frame {args.camera_frame} for all camera data") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 118 | skews = [min(abs(t - other) for other in timestamps["depth"]) for t in timestamps["RGB"]] | Assignment / annotation | Updates skews from [min((abs(t - other) for other in timestamps['depth'])) for t in timestamps['RGB']]. | Evaluated in inspect_samples; state changes may affect later calls. | skews |
| 119 | calib_skews = [min(abs(t - other) for other in timestamps["camera_info"]) for t in timestamps["RGB"]] | Assignment / annotation | Updates calib_skews from [min((abs(t - other) for other in timestamps['camera_info'])) for t in timestamps['RGB']]. | Evaluated in inspect_samples; state changes may affect later calls. | calib_skews |
| 120 | p90 = max(float(np.percentile(skews, 90)), float(np.percentile(calib_skews, 90))) | Assignment / annotation | Updates p90 from max(float(np.percentile(skews, 90)), float(np.percentile(calib_skews, 90))). | Evaluated in inspect_samples; state changes may affect later calls. | p90 |
| 121 | checks.verify(p90 &lt;= args.max_skew, f"RGB/depth/calibration stamp skew p90 ≤ {args.max_skew}s ({p90:.6f}s)") | Function or method call | Applies checks.verify to p90 &lt;= args.max_skew, f'RGB/depth/calibration stamp skew p90 ≤ {args.max_skew}s ({p90:.6f}s)'. | Runs when inspect_samples reaches the expression. | checks.verify |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | if "odom" in latest: | Conditional | Checks 'odom' in latest. | Only the matching branch executes in inspect_samples. | Branch body |
| 124 | pose = latest["odom"] | Assignment / annotation | Updates pose from latest['odom']. | Evaluated in inspect_samples; state changes may affect later calls. | pose |
| 125 | xyz = pose.pose.pose.position | Assignment / annotation | Updates xyz from pose.pose.pose.position. | Evaluated in inspect_samples; state changes may affect later calls. | xyz |
| 126 | checks.verify(all(map(math.isfinite, (xyz.x, xyz.y, xyz.z))) and | Function or method call | Applies checks.verify to all(map(math.isfinite, (xyz.x, xyz.y, xyz.z))) and pose.header.frame_id == args.odom_frame and (pose.child_frame_id == args.base_frame), f'Finit…. | Runs when inspect_samples reaches the expression. | checks.verify |
| 127 | pose.header.frame_id == args.odom_frame and pose.child_frame_id == args.base_frame, | Statement / continuation | Contributes pose.header.frame_id == args.odom_frame and pose.child_frame_id == args.base_frame, to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 128 | f"Finite odometry with frames {pose.header.frame_id} → {pose.child_frame_id}") | Statement / continuation | Contributes f"Finite odometry with frames {pose.header.frame_id} → {pose.child_frame_id}") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 129 | if "map" in latest: | Conditional | Checks 'map' in latest. | Only the matching branch executes in inspect_samples. | Branch body |
| 130 | data = np.asarray(latest["map"].data) | Assignment / annotation | Updates data from np.asarray(latest['map'].data). | Evaluated in inspect_samples; state changes may affect later calls. | data |
| 131 | checks.verify(np.count_nonzero(data == 0) &gt; 0 and np.count_nonzero(data &gt;= 50) &gt; 0, | Function or method call | Applies checks.verify to np.count_nonzero(data == 0) &gt; 0 and np.count_nonzero(data &gt;= 50) &gt; 0, f'Occupancy has {np.count_nonzero(data == 0)} free and {np.count_nonzero(d…. | Runs when inspect_samples reaches the expression. | checks.verify |
| 132 | f"Occupancy has {np.count_nonzero(data == 0)} free and {np.count_nonzero(data &gt;= 50)} occupied cells") | Function or method call | Applies np.count_nonzero to data == 0. | Runs when inspect_samples reaches the expression. | np.count_nonzero |
| 133 | if "cloud_map" in latest: | Conditional | Checks 'cloud_map' in latest. | Only the matching branch executes in inspect_samples. | Branch body |
| 134 | cloud = latest["cloud_map"] | Assignment / annotation | Updates cloud from latest['cloud_map']. | Evaluated in inspect_samples; state changes may affect later calls. | cloud |
| 135 | points = point_cloud2.read_points_numpy(cloud, field_names=("x", "y", "z"), skip_nans=True) | Assignment / annotation | Updates points from point_cloud2.read_points_numpy(cloud, field_names=('x', 'y', 'z'), skip_nans=True). | Evaluated in inspect_samples; state changes may affect later calls. | points |
| 136 | valid_points = int(np.count_nonzero(np.isfinite(points).all(axis=1))) | Assignment / annotation | Updates valid_points from int(np.count_nonzero(np.isfinite(points).all(axis=1))). | Evaluated in inspect_samples; state changes may affect later calls. | valid_points |
| 137 | checks.verify(valid_points &gt; 0 and cloud.header.frame_id == args.map_frame, | Function or method call | Applies checks.verify to valid_points &gt; 0 and cloud.header.frame_id == args.map_frame, f'3D map has {valid_points} finite points in {cloud.header.frame_id}'. | Runs when inspect_samples reaches the expression. | checks.verify |
| 138 | f"3D map has {valid_points} finite points in {cloud.header.frame_id}") | Statement / continuation | Contributes f"3D map has {valid_points} finite points in {cloud.header.frame_id}") to the surrounding expression, declaration or configuration. | Interpreted in inspect_samples; effects depend on adjacent lines. | Enclosing construct |
| 139 | if "info" in latest: | Conditional | Checks 'info' in latest. | Only the matching branch executes in inspect_samples. | Branch body |
| 140 | checks.verify(counts["info"] &gt;= 2, "RTAB-Map processed multiple synchronized observations") | Function or method call | Applies checks.verify to counts['info'] &gt;= 2, 'RTAB-Map processed multiple synchronized observations'. | Runs when inspect_samples reaches the expression. | checks.verify |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 144 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 145 | parser.add_argument("--simulation", action="store_true") | Function or method call | Applies parser.add_argument to '--simulation'. | Runs when main reaches the expression. | parser.add_argument |
| 146 | parser.add_argument("--seconds", type=float, default=12) | Function or method call | Applies parser.add_argument to '--seconds'. | Runs when main reaches the expression. | parser.add_argument |
| 147 | parser.add_argument("--max-skew", type=float, default=0.05) | Function or method call | Applies parser.add_argument to '--max-skew'. | Runs when main reaches the expression. | parser.add_argument |
| 148 | for flag, value in ( | Iteration | Binds (flag, value) for members of (('rgb-topic', '/boostercamera/head/rgb'), ('depth-topic', '/boostercamera/head/depth'), ('camera-info-topic', '/boostercamera/head/rgb/cam…. | Repeats the enclosed operations in main. | Loop body |
| 149 | ("rgb-topic", "/boostercamera/head/rgb"), ("depth-topic", "/boostercamera/head/depth"), | Statement / continuation | Contributes ("rgb-topic", "/boostercamera/head/rgb"), ("depth-topic", "/boostercamera/head/depth"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 150 | ("camera-info-topic", "/boostercamera/head/rgb/camera_info"), ("odom-topic", "/odom"), | Statement / continuation | Contributes ("camera-info-topic", "/boostercamera/head/rgb/camera_info"), ("odom-topic", "/odom"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 151 | ("imu-topic", "/imu/data"), ("joint-states-topic", "/joint_states"), | Statement / continuation | Contributes ("imu-topic", "/imu/data"), ("joint-states-topic", "/joint_states"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 152 | ("map-frame", "map"), ("base-frame", "base_footprint"), | Statement / continuation | Contributes ("map-frame", "map"), ("base-frame", "base_footprint"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 153 | ("camera-frame", "head_booster_stereo_rgb_link"), ("namespace", "/rtabmap"), | Statement / continuation | Contributes ("camera-frame", "head_booster_stereo_rgb_link"), ("namespace", "/rtabmap"), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 154 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 155 | parser.add_argument(f"--{flag}", default=value) | Function or method call | Applies parser.add_argument to f'--{flag}'. | Runs when main reaches the expression. | parser.add_argument |
| 156 | parser.add_argument("--odom-frame", help="Parent frame in the odometry message") | Function or method call | Applies parser.add_argument to '--odom-frame'. | Runs when main reaches the expression. | parser.add_argument |
| 157 | parser.add_argument("--tf-odom-frame", help="Parent of the base in the mapping TF tree") | Function or method call | Applies parser.add_argument to '--tf-odom-frame'. | Runs when main reaches the expression. | parser.add_argument |
| 158 | parser.add_argument("--database", type=Path, help="Check a saved database file after orderly shutdown") | Function or method call | Applies parser.add_argument to '--database'. | Runs when main reaches the expression. | parser.add_argument |
| 159 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 160 | if not math.isfinite(args.seconds) or args.seconds &lt;= 0 or args.max_skew &lt; 0: | Conditional | Checks not math.isfinite(args.seconds) or args.seconds &lt;= 0 or args.max_skew &lt; 0. | Only the matching branch executes in main. | Branch body |
| 161 | parser.error("Provide a positive sample duration and nonnegative maximum skew") | Function or method call | Applies parser.error to 'Provide a positive sample duration and nonnegative maximum skew'. | Runs when main reaches the expression. | parser.error |
| 162 | args.tf_odom_frame = args.tf_odom_frame or args.odom_frame or ("gazebo_cart_odom" if args.simulation else "odom") | Assignment / annotation | Updates args.tf_odom_frame from args.tf_odom_frame or args.odom_frame or ('gazebo_cart_odom' if args.simulation else 'odom'). | Evaluated in main; state changes may affect later calls. | args.tf_odom_frame |
| 163 | args.odom_frame = args.odom_frame or ("wheel_odom" if args.simulation else "odom") | Assignment / annotation | Updates args.odom_frame from args.odom_frame or ('wheel_odom' if args.simulation else 'odom'). | Evaluated in main; state changes may affect later calls. | args.odom_frame |
| 164 | checks = Checks() | Assignment / annotation | Updates checks from Checks(). | Evaluated in main; state changes may affect later calls. | checks |
| 165 | environment(checks, args.simulation) | Function or method call | Applies environment to checks, args.simulation. | Runs when main reaches the expression. | environment |
| 166 | topics = ( | Assignment / annotation | Updates topics from (('RGB', args.rgb_topic, Image, True), ('depth', args.depth_topic, Image, True), ('camera_info', args.camera_info_topic, CameraInfo, True), ('odom', args.odom_…. | Evaluated in main; state changes may affect later calls. | topics |
| 167 | ("RGB", args.rgb_topic, Image, True), ("depth", args.depth_topic, Image, True), | Statement / continuation | Contributes ("RGB", args.rgb_topic, Image, True), ("depth", args.depth_topic, Image, True), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 168 | ("camera_info", args.camera_info_topic, CameraInfo, True), ("odom", args.odom_topic, Odometry, True), | Statement / continuation | Contributes ("camera_info", args.camera_info_topic, CameraInfo, True), ("odom", args.odom_topic, Odometry, True), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 169 | ("IMU", args.imu_topic, Imu, args.simulation), | Statement / continuation | Contributes ("IMU", args.imu_topic, Imu, args.simulation), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 170 | ("joint_states", args.joint_states_topic, JointState, args.simulation), | Statement / continuation | Contributes ("joint_states", args.joint_states_topic, JointState, args.simulation), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 171 | *((("clock", "/clock", Clock, True),) if args.simulation else ()), | Statement / continuation | Contributes *((("clock", "/clock", Clock, True),) if args.simulation else ()), to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | outputs = tuple((label, f"{args.namespace.rstrip('/')}/{label}", cls, | Assignment / annotation | Updates outputs from tuple(((label, f'{args.namespace.rstrip('/')}/{label}', cls, label in ('map', 'cloud_map', 'info')) for label, cls in OUTPUTS)). | Evaluated in main; state changes may affect later calls. | outputs |
| 174 | label in ("map", "cloud_map", "info")) for label, cls in OUTPUTS) | Statement / continuation | Contributes label in ("map", "cloud_map", "info")) for label, cls in OUTPUTS) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 175 | latest = {} | Assignment / annotation | Updates latest from {}. | Evaluated in main; state changes may affect later calls. | latest |
| 176 | counts = defaultdict(int) | Assignment / annotation | Updates counts from defaultdict(int). | Evaluated in main; state changes may affect later calls. | counts |
| 177 | timestamps = defaultdict(list) | Assignment / annotation | Updates timestamps from defaultdict(list). | Evaluated in main; state changes may affect later calls. | timestamps |
| 178 | owners = defaultdict(set) | Assignment / annotation | Updates owners from defaultdict(set). | Evaluated in main; state changes may affect later calls. | owners |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def receive(label): | Function definition | Binds receive with arguments label . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 181 | def callback(msg): | Function definition | Binds callback with arguments msg . | Defines the callable during module or class initialization; body runs on invocation. | callback |
| 182 | latest[label] = msg | Assignment / annotation | Updates latest[label] from msg. | Evaluated in main.receive.callback; state changes may affect later calls. | latest[label] |
| 183 | counts[label] += 1 | Assignment / annotation | Updates counts[label] from 1. | Evaluated in main.receive.callback; state changes may affect later calls. | counts[label] |
| 184 | if hasattr(msg, "header"): | Conditional | Checks hasattr(msg, 'header'). | Only the matching branch executes in main.receive.callback. | Branch body |
| 185 | timestamps[label].append(stamp(msg)) | Function or method call | Applies timestamps[label].append to stamp(msg). | Runs when main.receive.callback reaches the expression. | timestamps[label].append |
| 186 | elif label == "clock": | Conditional | Checks label == 'clock'. | Only the matching branch executes in main.receive.callback. | Branch body |
| 187 | timestamps[label].append(msg.clock.sec + 1e-9 * msg.clock.nanosec) | Function or method call | Applies timestamps[label].append to msg.clock.sec + 1e-09 * msg.clock.nanosec. | Runs when main.receive.callback reaches the expression. | timestamps[label].append |
| 188 | return callback | Return | Exits with callback. | Control and any result return to the caller. | Caller |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def tf_receiver(topic): | Function definition | Binds tf_receiver with arguments topic . | Defines the callable during module or class initialization; body runs on invocation. | tf_receiver |
| 191 | def callback(msg, info): | Function definition | Binds callback with arguments msg, info . | Defines the callable during module or class initialization; body runs on invocation. | callback |
| 192 | for transform in msg.transforms: | Iteration | Binds transform for members of msg.transforms. | Repeats the enclosed operations in main.tf_receiver.callback. | Loop body |
| 193 | owners[(transform.header.frame_id, transform.child_frame_id)].add( | Function or method call | Applies owners[transform.header.frame_id, transform.child_frame_id].add to (topic, repr(info['publisher_gid'])). | Runs when main.tf_receiver.callback reaches the expression. | owners[transform.header.frame_id, transform.child_frame_id].add |
| 194 | (topic, repr(info["publisher_gid"]))) | Function or method call | Applies repr to info['publisher_gid']. | Runs when main.tf_receiver.callback reaches the expression. | repr |
| 195 | return callback | Return | Exits with callback. | Control and any result return to the caller. | Caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | with rclpy.init(args=[]): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 198 | node = rclpy.create_node("validate_booster_slam", parameter_overrides=[Parameter("use_sim_time", value=args.simulation)]) | API call | Invokes rclpy.create_node with the resolved arguments. | 'validate_booster_slam', parameter_overrides=[Parameter('use_sim_time', value=args.simulation)]. Runs in main. | rclpy.create_node |
| 199 | tf = Buffer() | Assignment / annotation | Updates tf from Buffer(). | Evaluated in main; state changes may affect later calls. | tf |
| 200 | listener = TransformListener(tf, node) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | tf, node. Runs in main. | TransformListener |
| 201 | durable = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL) | Assignment / annotation | Updates durable from QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL). | Evaluated in main; state changes may affect later calls. | durable |
| 202 | for label, topic, cls, _ in (*topics, *outputs): | Iteration | Binds (label, topic, cls, _) for members of (*topics, *outputs). | Repeats the enclosed operations in main. | Loop body |
| 203 | node.create_subscription(cls, topic, receive(label), durable if label in ("map", "cloud_map", "mapGraph") else qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | cls, topic, receive(label), durable if label in ('map', 'cloud_map', 'mapGraph') else qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 204 | node.create_subscription(TFMessage, "/tf", tf_receiver("/tf"), QoSProfile(depth=100)) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/tf', tf_receiver('/tf'), QoSProfile(depth=100). Runs in main. | node.create_subscription |
| 205 | node.create_subscription(TFMessage, "/tf_static", tf_receiver("/tf_static"), durable) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/tf_static', tf_receiver('/tf_static'), durable. Runs in main. | node.create_subscription |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 208 | deadline = time.monotonic() + args.seconds | Assignment / annotation | Updates deadline from time.monotonic() + args.seconds. | Evaluated in main; state changes may affect later calls. | deadline |
| 209 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 210 | rclpy.spin_once(node, timeout_sec=min(0.2, max(0., deadline - time.monotonic()))) | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=min(0.2, max(0.0, deadline - time.monotonic())). Runs in main. | rclpy.spin_once |
| 211 | for label, topic, cls, required in (*topics, *outputs): | Iteration | Binds (label, topic, cls, required) for members of (*topics, *outputs). | Repeats the enclosed operations in main. | Loop body |
| 212 | publishers = node.get_publishers_info_by_topic(topic) | Assignment / annotation | Updates publishers from node.get_publishers_info_by_topic(topic). | Evaluated in main; state changes may affect later calls. | publishers |
| 213 | expected_type = f"{cls.__module__.split('.')[0]}/msg/{cls.__name__}" | Assignment / annotation | Updates expected_type from f'{cls.__module__.split('.')[0]}/msg/{cls.__name__}'. | Evaluated in main; state changes may affect later calls. | expected_type |
| 214 | if publishers: | Conditional | Checks publishers. | Only the matching branch executes in main. | Branch body |
| 215 | listed = ", ".join(f"{item.topic_type} ({item.qos_profile.reliability.name}, " | Assignment / annotation | Updates listed from ', '.join((f'{item.topic_type} ({item.qos_profile.reliability.name}, {item.qos_profile.durability.name})' for item in publishers)). | Evaluated in main; state changes may affect later calls. | listed |
| 216 | f"{item.qos_profile.durability.name})" for item in publishers) | Statement / continuation | Contributes f"{item.qos_profile.durability.name})" for item in publishers) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 217 | checks.verify(any(item.topic_type == expected_type for item in publishers), | Function or method call | Applies checks.verify to any((item.topic_type == expected_type for item in publishers)), f'{topic}: {len(publishers)} publishers, {listed}'. | Runs when main reaches the expression. | checks.verify |
| 218 | f"{topic}: {len(publishers)} publishers, {listed}") | Function or method call | Applies len to publishers. | Runs when main reaches the expression. | len |
| 219 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 220 | checks.report("FAIL" if required else "NOT TESTED", f"{topic}: no publisher discovered") | Function or method call | Applies checks.report to 'FAIL' if required else 'NOT TESTED', f'{topic}: no publisher discovered'. | Runs when main reaches the expression. | checks.report |
| 221 | inspect_samples(checks, latest, counts, timestamps, topics, outputs, args) | Function or method call | Applies inspect_samples to checks, latest, counts, timestamps, topics, outputs, args. | Runs when main reaches the expression. | inspect_samples |
| 222 | for parent, child in ((args.base_frame, args.camera_frame), (args.tf_odom_frame, args.base_frame), | Iteration | Binds (parent, child) for members of ((args.base_frame, args.camera_frame), (args.tf_odom_frame, args.base_frame), (args.map_frame, args.tf_odom_frame)). | Repeats the enclosed operations in main. | Loop body |
| 223 | (args.map_frame, args.tf_odom_frame)): | Statement / continuation | Contributes (args.map_frame, args.tf_odom_frame)): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 224 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 225 | transform = tf.lookup_transform(parent, child, Time()).transform | Assignment / annotation | Updates transform from tf.lookup_transform(parent, child, Time()).transform. | Evaluated in main; state changes may affect later calls. | transform |
| 226 | q = transform.rotation | Assignment / annotation | Updates q from transform.rotation. | Evaluated in main; state changes may affect later calls. | q |
| 227 | checks.verify(abs(math.sqrt(q.x*q.x + q.y*q.y + q.z*q.z + q.w*q.w) - 1.) &lt; 1e-3, | Function or method call | Applies checks.verify to abs(math.sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w) - 1.0) &lt; 0.001, f'Valid TF {parent} → {child}'. | Runs when main reaches the expression. | checks.verify |
| 228 | f"Valid TF {parent} → {child}") | Statement / continuation | Contributes f"Valid TF {parent} → {child}") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 229 | except TransformException as exc: | Statement / continuation | Contributes except TransformException as exc: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 230 | checks.report("FAIL", f"Missing TF {parent} → {child}: {exc}") | Function or method call | Applies checks.report to 'FAIL', f'Missing TF {parent} → {child}: {exc}'. | Runs when main reaches the expression. | checks.report |
| 231 | for edge in ((args.tf_odom_frame, args.base_frame), (args.map_frame, args.tf_odom_frame)): | Iteration | Binds edge for members of ((args.tf_odom_frame, args.base_frame), (args.map_frame, args.tf_odom_frame)). | Repeats the enclosed operations in main. | Loop body |
| 232 | checks.verify(len(owners[edge]) == 1, f"{edge[0]} → {edge[1]} has {len(owners[edge])} observed TF writers") | Function or method call | Applies checks.verify to len(owners[edge]) == 1, f'{edge[0]} → {edge[1]} has {len(owners[edge])} observed TF writers'. | Runs when main reaches the expression. | checks.verify |
| 233 | graph = node.get_node_names_and_namespaces() | Assignment / annotation | Updates graph from node.get_node_names_and_namespaces(). | Evaluated in main; state changes may affect later calls. | graph |
| 234 | checks.verify(graph.count(("rtabmap", args.namespace)) == 1, | Function or method call | Applies checks.verify to graph.count(('rtabmap', args.namespace)) == 1, f'Exactly one RTAB-Map SLAM node in {args.namespace}'. | Runs when main reaches the expression. | checks.verify |
| 235 | f"Exactly one RTAB-Map SLAM node in {args.namespace}") | Statement / continuation | Contributes f"Exactly one RTAB-Map SLAM node in {args.namespace}") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 236 | scans = [topic for topic, _ in node.get_subscriber_names_and_types_by_node("rtabmap", args.namespace) | Assignment / annotation | Updates scans from [topic for topic, _ in node.get_subscriber_names_and_types_by_node('rtabmap', args.namespace) if topic.endswith(('/scan', '/scan_cloud'))]. | Evaluated in main; state changes may affect later calls. | scans |
| 237 | if topic.endswith(("/scan", "/scan_cloud"))] | Function or method call | Applies topic.endswith to ('/scan', '/scan_cloud'). | Runs when main reaches the expression. | topic.endswith |
| 238 | checks.verify(not scans, f"No RTAB-Map LiDAR subscriptions ({scans})") | Function or method call | Applies checks.verify to not scans, f'No RTAB-Map LiDAR subscriptions ({scans})'. | Runs when main reaches the expression. | checks.verify |
| 239 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 240 | del listener | Statement / continuation | Contributes del listener to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 241 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 242 | if args.database: | Conditional | Checks args.database. | Only the matching branch executes in main. | Branch body |
| 243 | from sqlite3 import connect | Python import | from sqlite3 import connect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 244 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 245 | with connect(f"{args.database.resolve().as_uri()}?mode=ro", uri=True) as db: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 246 | checks.verify(db.execute("PRAGMA quick_check").fetchone()[0] == "ok" and | Function or method call | Applies checks.verify to db.execute('PRAGMA quick_check').fetchone()[0] == 'ok' and db.execute('SELECT count(*) FROM Node').fetchone()[0] &gt; 0, f'Readable saved database …. | Runs when main reaches the expression. | checks.verify |
| 247 | db.execute("SELECT count(*) FROM Node").fetchone()[0] &gt; 0, | Function or method call | Applies db.execute('SELECT count(*) FROM Node').fetchone to the configured arguments. | Runs when main reaches the expression. | db.execute('SELECT count(*) FROM Node').fetchone |
| 248 | f"Readable saved database with graph nodes: {args.database}") | Statement / continuation | Contributes f"Readable saved database with graph nodes: {args.database}") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 249 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 250 | checks.report("FAIL", f"Could not check saved database: {exc}") | Function or method call | Applies checks.report to 'FAIL', f'Could not check saved database: {exc}'. | Runs when main reaches the expression. | checks.report |
| 251 | return 1 if checks.failures else 0 | Return | Exits with 1 if checks.failures else 0. | Control and any result return to the caller. | Caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 255 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-506ad7939b0c27"></a>

#### 10.161 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.config

- Package and format booster_t2_slam · xml · simulation. 15 lines.
- Role gazebo corridor — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](part_016.md#f-5953dae5c4a8a2), [Booster_T2/tools/run_t2_gazebo_preview.py](part_089.md#f-7666ab75992e13).

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <window>
    3    <width>1120</width>
    4    <height>780</height>
    5  </window>
    6  <plugin filename="MinimalScene" name="Booster T2 rectangular corridor">
    7    <gz-gui>
    8      <property type="string" key="state">docked</property>
    9    </gz-gui>
   10    <engine>ogre2</engine>
   11    <scene>scene</scene>
   12    <camera_pose>6 -19 26 0 0.87 1.57079633</camera_pose>
   13  </plugin>
   14  <plugin filename="GzSceneManager" name="Scene Manager"/>
   15  <plugin filename="InteractiveViewControl" name="Interactive view control"/>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;window&gt; | Markup element | Defines or closes the window element. | Parsed by the owning manifest, model or markup loader. | window |
| 3 | &lt;width&gt;1120&lt;/width&gt; | Markup element | Defines or closes the width element. | Parsed by the owning manifest, model or markup loader. | width |
| 4 | &lt;height&gt;780&lt;/height&gt; | Markup element | Defines or closes the height element. | Parsed by the owning manifest, model or markup loader. | height |
| 5 | &lt;/window&gt; | Markup element | Defines or closes the window element. | Parsed by the owning manifest, model or markup loader. | window |
| 6 | &lt;plugin filename="MinimalScene" name="Booster T2 rectangular corridor"&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 7 | &lt;gz-gui&gt; | Markup element | Defines or closes the gz-gui element. | Parsed by the owning manifest, model or markup loader. | gz-gui |
| 8 | &lt;property type="string" key="state"&gt;docked&lt;/property&gt; | Markup element | Defines or closes the property element. | Parsed by the owning manifest, model or markup loader. | property |
| 9 | &lt;/gz-gui&gt; | Markup element | Defines or closes the gz-gui element. | Parsed by the owning manifest, model or markup loader. | gz-gui |
| 10 | &lt;engine&gt;ogre2&lt;/engine&gt; | Markup element | Defines or closes the engine element. | Parsed by the owning manifest, model or markup loader. | engine |
| 11 | &lt;scene&gt;scene&lt;/scene&gt; | Markup element | Defines or closes the scene element. | Parsed by the owning manifest, model or markup loader. | scene |
| 12 | &lt;camera_pose&gt;6 -19 26 0 0.87 1.57079633&lt;/camera_pose&gt; | Markup element | Defines or closes the camera_pose element. | Parsed by the owning manifest, model or markup loader. | camera_pose |
| 13 | &lt;/plugin&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 14 | &lt;plugin filename="GzSceneManager" name="Scene Manager"/&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 15 | &lt;plugin filename="InteractiveViewControl" name="Interactive view control"/&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |

<a id="f-2e49cb6f394e72"></a>

#### 10.162 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.rviz

- Package and format booster_t2_slam · yaml · simulation. 86 lines.
- Role gazebo corridor — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f).

**Original source with line numbers**

```yaml
    1  Panels:
    2    - Class: rviz_common/Displays
    3      Name: Displays
    4  Visualization Manager:
    5    Global Options:
    6      Background Color: 36; 40; 46
    7      Fixed Frame: map
    8      Frame Rate: 30
    9    Displays:
   10      - Class: rviz_default_plugins/Map
   11        Enabled: true
   12        Name: SLAM occupancy grid
   13        Topic:
   14          Value: /rtabmap/map
   15          Reliability Policy: Reliable
   16          Durability Policy: Transient Local
   17      - Class: rviz_default_plugins/Grid
   18        Enabled: true
   19        Name: Floor grid
   20        Plane: XY
   21        Cell Size: 0.5
   22      - Class: rviz_default_plugins/PointCloud2
   23        Enabled: true
   24        Name: RTAB-Map 3D map
   25        Topic:
   26          Value: /rtabmap/cloud_map
   27          Reliability Policy: Best Effort
   28        Style: Points
   29        Size (Pixels): 3
   30        Color Transformer: RGB8
   31      - Class: rviz_default_plugins/Odometry
   32        Enabled: true
   33        Name: Wheel and IMU odometry
   34        Topic:
   35          Value: /booster_corridor/odom
   36          Reliability Policy: Best Effort
   37        Keep: 1000
   38        Position Tolerance: 0.03
   39        Angle Tolerance: 0.08
   40        Shape:
   41          Value: Axes
   42          Axes Length: 0.10
   43          Axes Radius: 0.01
   44        Covariance:
   45          Value: false
   46      - Class: rviz_default_plugins/Image
   47        Enabled: true
   48        Name: Camera RGB
   49        Topic:
   50          Value: /boostercamera/head/rgb
   51          Reliability Policy: Best Effort
   52      - Class: rviz_default_plugins/Image
   53        Enabled: true
   54        Name: Camera depth
   55        Topic:
   56          Value: /boostercamera/head/depth
   57          Reliability Policy: Best Effort
   58        Normalize Range: true
   59      - Class: rviz_default_plugins/Path
   60        Enabled: true
   61        Name: Planned route
   62        Topic:
   63          Value: /rgbd_navigation/path
   64          Durability Policy: Transient Local
   65        Color: 255; 220; 45
   66        Line Style: Billboards
   67        Line Width: 0.035
   68    Tools:
   69      - Class: rviz_default_plugins/Interact
   70      - Class: rviz_default_plugins/MoveCamera
   71      - Class: rviz_default_plugins/SetGoal
   72        Topic:
   73          Value: /goal_pose
   74    Views:
   75      Current:
   76        Class: rviz_default_plugins/Orbit
   77        Distance: 31
   78        Focal Point:
   79          X: 6
   80          Y: 4
   81          Z: 0
   82        Pitch: 1.05
   83        Yaw: 0.75
   84  Window Geometry:
   85    Width: 1000
   86    Height: 730
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | Panels: | Configuration field | Sets Panels to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | - Class: rviz_common/Displays | Configuration field | Sets Class to rviz_common/Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | Name: Displays | Configuration field | Sets Name to Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | Visualization Manager: | Statement / continuation | Contributes Visualization Manager: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Global Options: | Statement / continuation | Contributes Global Options: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Background Color: 36; 40; 46 | Statement / continuation | Contributes Background Color: 36; 40; 46 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | Fixed Frame: map | Statement / continuation | Contributes Fixed Frame: map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Frame Rate: 30 | Statement / continuation | Contributes Frame Rate: 30 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | - Class: rviz_default_plugins/Map | Configuration field | Sets Class to rviz_default_plugins/Map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | Name: SLAM occupancy grid | Configuration field | Sets Name to SLAM occupancy grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | Value: /rtabmap/map | Configuration field | Sets Value to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | - Class: rviz_default_plugins/Grid | Configuration field | Sets Class to rviz_default_plugins/Grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | Name: Floor grid | Configuration field | Sets Name to Floor grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | Plane: XY | Configuration field | Sets Plane to XY. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | Cell Size: 0.5 | Statement / continuation | Contributes Cell Size: 0.5 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | - Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | Name: RTAB-Map 3D map | Configuration field | Sets Name to RTAB-Map 3D map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | Value: /rtabmap/cloud_map | Configuration field | Sets Value to /rtabmap/cloud_map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | Size (Pixels): 3 | Statement / continuation | Contributes Size (Pixels): 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | - Class: rviz_default_plugins/Odometry | Configuration field | Sets Class to rviz_default_plugins/Odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | Name: Wheel and IMU odometry | Configuration field | Sets Name to Wheel and IMU odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | Value: /booster_corridor/odom | Configuration field | Sets Value to /booster_corridor/odom. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | Keep: 1000 | Configuration field | Sets Keep to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | Position Tolerance: 0.03 | Statement / continuation | Contributes Position Tolerance: 0.03 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | Angle Tolerance: 0.08 | Statement / continuation | Contributes Angle Tolerance: 0.08 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Shape: | Configuration field | Sets Shape to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | Value: Axes | Configuration field | Sets Value to Axes. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | Axes Length: 0.10 | Statement / continuation | Contributes Axes Length: 0.10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | Axes Radius: 0.01 | Statement / continuation | Contributes Axes Radius: 0.01 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | Covariance: | Configuration field | Sets Covariance to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | Name: Camera RGB | Configuration field | Sets Name to Camera RGB. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | Value: /boostercamera/head/rgb | Configuration field | Sets Value to /boostercamera/head/rgb. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | Name: Camera depth | Configuration field | Sets Name to Camera depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | Value: /boostercamera/head/depth | Configuration field | Sets Value to /boostercamera/head/depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | Normalize Range: true | Statement / continuation | Contributes Normalize Range: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | - Class: rviz_default_plugins/Path | Configuration field | Sets Class to rviz_default_plugins/Path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | Name: Planned route | Configuration field | Sets Name to Planned route. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | Value: /rgbd_navigation/path | Configuration field | Sets Value to /rgbd_navigation/path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | Color: 255; 220; 45 | Configuration field | Sets Color to 255; 220; 45. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | Line Style: Billboards | Statement / continuation | Contributes Line Style: Billboards to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | Line Width: 0.035 | Statement / continuation | Contributes Line Width: 0.035 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | Tools: | Configuration field | Sets Tools to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | - Class: rviz_default_plugins/Interact | Configuration field | Sets Class to rviz_default_plugins/Interact. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | - Class: rviz_default_plugins/MoveCamera | Configuration field | Sets Class to rviz_default_plugins/MoveCamera. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | - Class: rviz_default_plugins/SetGoal | Configuration field | Sets Class to rviz_default_plugins/SetGoal. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | Value: /goal_pose | Configuration field | Sets Value to /goal_pose. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | Views: | Configuration field | Sets Views to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | Class: rviz_default_plugins/Orbit | Configuration field | Sets Class to rviz_default_plugins/Orbit. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | Distance: 31 | Configuration field | Sets Distance to 31. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | Focal Point: | Statement / continuation | Contributes Focal Point: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | X: 6 | Configuration field | Sets X to 6. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | Y: 4 | Configuration field | Sets Y to 4. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | Z: 0 | Configuration field | Sets Z to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | Pitch: 1.05 | Configuration field | Sets Pitch to 1.05. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | Yaw: 0.75 | Configuration field | Sets Yaw to 0.75. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | Window Geometry: | Statement / continuation | Contributes Window Geometry: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | Width: 1000 | Configuration field | Sets Width to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | Height: 730 | Configuration field | Sets Height to 730. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-b99c5dd7cb0051"></a>

#### 10.163 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml

- Package and format booster_t2_slam · yaml · simulation. 29 lines.
- Role gazebo corridor navigation — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f).

**Original source with line numbers**

```yaml
    1  planner_server:
    2    ros__parameters:
    3      planner_plugins: ["GridBased"]
    4      costmap_update_timeout: 5.0
    5      GridBased:
    6        plugin: "nav2_navfn_planner::NavfnPlanner"
    7        tolerance: 0.0
    8        use_astar: true
    9        allow_unknown: false
   10  
   11  global_costmap:
   12    global_costmap:
   13      ros__parameters:
   14        global_frame: map
   15        robot_base_frame: base_footprint
   16        track_unknown_space: true
   17        robot_radius: 0.31
   18        update_frequency: 2.0
   19        publish_frequency: 1.0
   20        always_send_full_costmap: true
   21        plugins: ["static_layer", "inflation_layer"]
   22        static_layer:
   23          plugin: "nav2_costmap_2d::StaticLayer"
   24          map_topic: /rtabmap/map
   25          map_subscribe_transient_local: true
   26        inflation_layer:
   27          plugin: "nav2_costmap_2d::InflationLayer"
   28          inflation_radius: 0.60
   29          cost_scaling_factor: 3.0
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | planner_server: | Configuration field | Sets planner_server to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | planner_plugins: ["GridBased"] | Configuration field | Sets planner_plugins to ["GridBased"]. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | costmap_update_timeout: 5.0 | Configuration field | Sets costmap_update_timeout to 5.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | GridBased: | Configuration field | Sets GridBased to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | plugin: "nav2_navfn_planner::NavfnPlanner" | Configuration field | Sets plugin to "nav2_navfn_planner::NavfnPlanner". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | tolerance: 0.0 | Configuration field | Sets tolerance to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | use_astar: true | Configuration field | Sets use_astar to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | allow_unknown: false | Configuration field | Sets allow_unknown to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | global_costmap: | Configuration field | Sets global_costmap to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | global_costmap: | Configuration field | Sets global_costmap to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | global_frame: map | Configuration field | Sets global_frame to map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | robot_base_frame: base_footprint | Configuration field | Sets robot_base_frame to base_footprint. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | track_unknown_space: true | Configuration field | Sets track_unknown_space to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | robot_radius: 0.31 | Configuration field | Sets robot_radius to 0.31. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | update_frequency: 2.0 | Configuration field | Sets update_frequency to 2.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | publish_frequency: 1.0 | Configuration field | Sets publish_frequency to 1.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | always_send_full_costmap: true | Configuration field | Sets always_send_full_costmap to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | plugins: ["static_layer", "inflation_layer"] | Configuration field | Sets plugins to ["static_layer", "inflation_layer"]. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | static_layer: | Configuration field | Sets static_layer to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | plugin: "nav2_costmap_2d::StaticLayer" | Configuration field | Sets plugin to "nav2_costmap_2d::StaticLayer". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | map_topic: /rtabmap/map | Configuration field | Sets map_topic to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | map_subscribe_transient_local: true | Configuration field | Sets map_subscribe_transient_local to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | inflation_layer: | Configuration field | Sets inflation_layer to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | plugin: "nav2_costmap_2d::InflationLayer" | Configuration field | Sets plugin to "nav2_costmap_2d::InflationLayer". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | inflation_radius: 0.60 | Configuration field | Sets inflation_radius to 0.60. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | cost_scaling_factor: 3.0 | Configuration field | Sets cost_scaling_factor to 3.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-3686d74b8cdfa3"></a>

#### 10.164 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml

- Package and format booster_t2_slam · yaml · simulation. 7 lines.
- Role gazebo corridor survey — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f), [Booster_T2/tools/dashboard_simulation_tasks.py](part_088.md#f-8f6643e63b0b0c).

**Original source with line numbers**

```yaml
    1  # Generated by Booster_T2/tools/generate_gazebo_corridor.py.
    2  gazebo_corridor_mission:
    3    ros__parameters:
    4      survey_waypoints: [5.00, 0.00, 5.00, -4.10, 8.70, -4.10, 8.70, -6.70, 8.70, -4.10, 5.00, -4.10, 5.00, 0.00, 8.20, 0.00, 9.05, 0.75, 10.70, 0.75, 11.40, 0.00, 12.00, 0.00, 12.00, 3.40, 16.10, 3.40, 16.10, 7.10, 18.70, 7.10, 16.10, 7.10, 16.10, 3.40, 12.00, 3.40, 11.25, 4.35, 11.25, 6.00, 12.00, 6.60, 12.00, 8.00, 10.30, 7.25, 8.35, 7.25, 7.75, 8.00, 7.00, 8.00, 7.00, 12.10, 3.30, 12.10, 3.30, 14.70, 3.30, 12.10, 7.00, 12.10, 7.00, 8.00, 0.00, 8.00, 0.00, 4.60, -4.10, 4.60, -4.10, 4.25, -4.10, 0.90, -7.15, 0.90, -7.15, -1.60, -7.15, 0.90, -4.10, 0.90, -4.10, 4.25, -4.10, 4.60, 0.00, 4.60, 0.00, 0.00]
    5      inspection_indices: [3, 15, 29, 36, 39]
    6      inspection_names: ['hardware', 'portrait_east', 'portrait_north', 'sports_balls', 'blocking_desk']
    7      navigation_goal_index: 22
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # Generated by Booster_T2/tools/generate_gazebo_corridor.py. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | gazebo_corridor_mission: | Configuration field | Sets gazebo_corridor_mission to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | survey_waypoints: [5.00, 0.00, 5.00, -4.10, 8.70, -4.10, 8.70, -6.70, 8.70, -4.10, 5.00, -4.10, 5.00, 0.00, 8.20, 0.00, 9.05, 0.75, 10.70, 0.75, 11.40, 0.00, 12.00, 0.00, 12.00, 3.40, 16.10, 3.40, 16.10, 7.10, 18.70, 7.10, 16.10, 7.10, 16.10, 3.40, 12.00, 3.40, 11.25, 4.35, 11.25, 6.00, 12.00, 6.60, 12.00, 8.00, 10.30, 7.25, 8.35, 7.25, 7.75, 8.00, 7.00, 8.00, 7.00, 12.10, 3.30, 12.10, 3.30, 14.70, 3.30, 12.10, 7.00, 12.10, 7.00, 8.00, 0.00, 8.00, 0.00, 4.60, -4.10, 4.60, -4.10, 4.25, -4.10, 0.90, -7.15, 0.90, -7.15, -1.60, -7.15, 0.90, -4.10, 0.90, -4.10, 4.25, -4.10, 4.60, 0.00, 4.60, 0.00, 0.00] | Configuration field | Sets survey_waypoints to [5.00, 0.00, 5.00, -4.10, 8.70, -4.10, 8.70, -6.70, 8.70, -4.10, 5.00, -4.10, 5.00, 0.00, 8.20, 0.00, 9.05, 0.75, 10.70, 0.75, 11.40, 0.00,…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | inspection_indices: [3, 15, 29, 36, 39] | Configuration field | Sets inspection_indices to [3, 15, 29, 36, 39]. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | inspection_names: ['hardware', 'portrait_east', 'portrait_north', 'sports_balls', 'blocking_desk'] | Configuration field | Sets inspection_names to ['hardware', 'portrait_east', 'portrait_north', 'sports_balls', 'blocking_desk']. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | navigation_goal_index: 22 | Configuration field | Sets navigation_goal_index to 22. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-c05d68718460f8"></a>

#### 10.165 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf

- Package and format booster_t2_slam · xml · simulation. 34 lines.
- Role gazebo head — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](part_016.md#f-5953dae5c4a8a2).

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <robot name="t2_slam_gazebo_head">
    3    <link name="base_footprint"/>
    4    <link name="trunk"/>
    5    <!-- Elevate the standard T2 head chain to the legacy rig's camera height. -->
    6    <joint name="sim_trunk_mount" type="fixed">
    7      <parent link="base_footprint"/>
    8      <child link="trunk"/>
    9      <origin xyz="0 0 0.977412" rpy="0 0 0"/>
   10    </joint>
   11    <!-- Joint geometry and limits from T2_31dof.urdf. -->
   12    <link name="head_yaw_link"/>
   13    <joint name="aa_head_yaw_joint" type="revolute">
   14      <parent link="trunk"/>
   15      <child link="head_yaw_link"/>
   16      <origin xyz="0.0537 0 0.2174" rpy="0 0 0"/>
   17      <axis xyz="0 0 1"/>
   18      <limit lower="-1.099557429" upper="1.099557429" effort="22" velocity="18.53539666"/>
   19    </joint>
   20    <link name="head_pitch_link"/>
   21    <joint name="head_pitch_joint" type="revolute">
   22      <parent link="head_yaw_link"/>
   23      <child link="head_pitch_link"/>
   24      <origin xyz="0 0 0.08506" rpy="0 0 0"/>
   25      <axis xyz="0 1 0"/>
   26      <limit lower="-0.314159265" upper="0.401425728" effort="22" velocity="18.53539666"/>
   27    </joint>
   28    <link name="head_booster_stereo_rgb_link"/>
   29    <joint name="head_booster_stereo_rgb_joint" type="fixed">
   30      <parent link="head_pitch_link"/>
   31      <child link="head_booster_stereo_rgb_link"/>
   32      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181 0 -1.57079633"/>
   33    </joint>
   34  </robot>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;robot name="t2_slam_gazebo_head"&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 3 | &lt;link name="base_footprint"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 4 | &lt;link name="trunk"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 5 | &lt;!-- Elevate the standard T2 head chain to the legacy rig's camera height. --&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | &lt;joint name="sim_trunk_mount" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 7 | &lt;parent link="base_footprint"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 8 | &lt;child link="trunk"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 9 | &lt;origin xyz="0 0 0.977412" rpy="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 10 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 11 | &lt;!-- Joint geometry and limits from T2_31dof.urdf. --&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | &lt;link name="head_yaw_link"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 13 | &lt;joint name="aa_head_yaw_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 14 | &lt;parent link="trunk"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 15 | &lt;child link="head_yaw_link"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 16 | &lt;origin xyz="0.0537 0 0.2174" rpy="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 17 | &lt;axis xyz="0 0 1"/&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 18 | &lt;limit lower="-1.099557429" upper="1.099557429" effort="22" velocity="18.53539666"/&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 19 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 20 | &lt;link name="head_pitch_link"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 21 | &lt;joint name="head_pitch_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 22 | &lt;parent link="head_yaw_link"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 23 | &lt;child link="head_pitch_link"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 24 | &lt;origin xyz="0 0 0.08506" rpy="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 25 | &lt;axis xyz="0 1 0"/&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 26 | &lt;limit lower="-0.314159265" upper="0.401425728" effort="22" velocity="18.53539666"/&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 27 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 28 | &lt;link name="head_booster_stereo_rgb_link"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 29 | &lt;joint name="head_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 30 | &lt;parent link="head_pitch_link"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 31 | &lt;child link="head_booster_stereo_rgb_link"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 32 | &lt;origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181 0 -1.57079633"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 33 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 34 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-51ea4662c2019c"></a>

#### 10.166 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd.rviz

- Package and format booster_t2_slam · yaml · simulation. 86 lines.
- Role gazebo rgbd — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](part_016.md#f-e98706b933c47e).

**Original source with line numbers**

```yaml
    1  Panels:
    2    - Class: rviz_common/Displays
    3      Name: Displays
    4  Visualization Manager:
    5    Global Options:
    6      Background Color: 36; 40; 46
    7      Fixed Frame: map
    8      Frame Rate: 30
    9    Displays:
   10      - Class: rviz_default_plugins/Map
   11        Enabled: false
   12        Name: SLAM occupancy grid
   13        Topic:
   14          Value: /rtabmap/map
   15          Reliability Policy: Reliable
   16          Durability Policy: Transient Local
   17      - Class: rviz_default_plugins/Grid
   18        Enabled: true
   19        Name: Floor grid
   20        Plane: XY
   21        Cell Size: 0.5
   22      - Class: rviz_default_plugins/PointCloud2
   23        Enabled: true
   24        Name: RTAB-Map 3D map
   25        Topic:
   26          Value: /rtabmap/cloud_map
   27          Reliability Policy: Best Effort
   28        Style: Points
   29        Size (Pixels): 3
   30        Color Transformer: RGB8
   31      - Class: rviz_default_plugins/Odometry
   32        Enabled: true
   33        Name: Visual odometry
   34        Topic:
   35          Value: /rtabmap/odom
   36          Reliability Policy: Best Effort
   37        Keep: 1000
   38        Position Tolerance: 0.03
   39        Angle Tolerance: 0.08
   40        Shape:
   41          Value: Axes
   42          Axes Length: 0.10
   43          Axes Radius: 0.01
   44        Covariance:
   45          Value: false
   46      - Class: rviz_default_plugins/Image
   47        Enabled: true
   48        Name: Camera RGB
   49        Topic:
   50          Value: /boostercamera/head/rgb
   51          Reliability Policy: Best Effort
   52      - Class: rviz_default_plugins/Image
   53        Enabled: true
   54        Name: Camera depth
   55        Topic:
   56          Value: /boostercamera/head/depth
   57          Reliability Policy: Best Effort
   58        Normalize Range: true
   59      - Class: rviz_default_plugins/Path
   60        Enabled: true
   61        Name: Planned route
   62        Topic:
   63          Value: /rgbd_navigation/path
   64          Durability Policy: Transient Local
   65        Color: 255; 220; 45
   66        Line Style: Billboards
   67        Line Width: 0.035
   68    Tools:
   69      - Class: rviz_default_plugins/Interact
   70      - Class: rviz_default_plugins/MoveCamera
   71      - Class: rviz_default_plugins/SetGoal
   72        Topic:
   73          Value: /goal_pose
   74    Views:
   75      Current:
   76        Class: rviz_default_plugins/Orbit
   77        Distance: 8
   78        Focal Point:
   79          X: 0
   80          Y: 1.25
   81          Z: 0
   82        Pitch: 0.65
   83        Yaw: 0.75
   84  Window Geometry:
   85    Width: 1000
   86    Height: 730
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | Panels: | Configuration field | Sets Panels to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | - Class: rviz_common/Displays | Configuration field | Sets Class to rviz_common/Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | Name: Displays | Configuration field | Sets Name to Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | Visualization Manager: | Statement / continuation | Contributes Visualization Manager: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Global Options: | Statement / continuation | Contributes Global Options: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Background Color: 36; 40; 46 | Statement / continuation | Contributes Background Color: 36; 40; 46 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | Fixed Frame: map | Statement / continuation | Contributes Fixed Frame: map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Frame Rate: 30 | Statement / continuation | Contributes Frame Rate: 30 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | - Class: rviz_default_plugins/Map | Configuration field | Sets Class to rviz_default_plugins/Map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | Enabled: false | Configuration field | Sets Enabled to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | Name: SLAM occupancy grid | Configuration field | Sets Name to SLAM occupancy grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | Value: /rtabmap/map | Configuration field | Sets Value to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | - Class: rviz_default_plugins/Grid | Configuration field | Sets Class to rviz_default_plugins/Grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | Name: Floor grid | Configuration field | Sets Name to Floor grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | Plane: XY | Configuration field | Sets Plane to XY. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | Cell Size: 0.5 | Statement / continuation | Contributes Cell Size: 0.5 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | - Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | Name: RTAB-Map 3D map | Configuration field | Sets Name to RTAB-Map 3D map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | Value: /rtabmap/cloud_map | Configuration field | Sets Value to /rtabmap/cloud_map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | Size (Pixels): 3 | Statement / continuation | Contributes Size (Pixels): 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | - Class: rviz_default_plugins/Odometry | Configuration field | Sets Class to rviz_default_plugins/Odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | Name: Visual odometry | Configuration field | Sets Name to Visual odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | Value: /rtabmap/odom | Configuration field | Sets Value to /rtabmap/odom. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | Keep: 1000 | Configuration field | Sets Keep to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | Position Tolerance: 0.03 | Statement / continuation | Contributes Position Tolerance: 0.03 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | Angle Tolerance: 0.08 | Statement / continuation | Contributes Angle Tolerance: 0.08 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Shape: | Configuration field | Sets Shape to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | Value: Axes | Configuration field | Sets Value to Axes. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | Axes Length: 0.10 | Statement / continuation | Contributes Axes Length: 0.10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | Axes Radius: 0.01 | Statement / continuation | Contributes Axes Radius: 0.01 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | Covariance: | Configuration field | Sets Covariance to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | Name: Camera RGB | Configuration field | Sets Name to Camera RGB. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | Value: /boostercamera/head/rgb | Configuration field | Sets Value to /boostercamera/head/rgb. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | Name: Camera depth | Configuration field | Sets Name to Camera depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | Value: /boostercamera/head/depth | Configuration field | Sets Value to /boostercamera/head/depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | Normalize Range: true | Statement / continuation | Contributes Normalize Range: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | - Class: rviz_default_plugins/Path | Configuration field | Sets Class to rviz_default_plugins/Path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | Name: Planned route | Configuration field | Sets Name to Planned route. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | Value: /rgbd_navigation/path | Configuration field | Sets Value to /rgbd_navigation/path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | Color: 255; 220; 45 | Configuration field | Sets Color to 255; 220; 45. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | Line Style: Billboards | Statement / continuation | Contributes Line Style: Billboards to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | Line Width: 0.035 | Statement / continuation | Contributes Line Width: 0.035 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | Tools: | Configuration field | Sets Tools to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | - Class: rviz_default_plugins/Interact | Configuration field | Sets Class to rviz_default_plugins/Interact. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | - Class: rviz_default_plugins/MoveCamera | Configuration field | Sets Class to rviz_default_plugins/MoveCamera. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | - Class: rviz_default_plugins/SetGoal | Configuration field | Sets Class to rviz_default_plugins/SetGoal. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | Value: /goal_pose | Configuration field | Sets Value to /goal_pose. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | Views: | Configuration field | Sets Views to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | Class: rviz_default_plugins/Orbit | Configuration field | Sets Class to rviz_default_plugins/Orbit. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | Distance: 8 | Configuration field | Sets Distance to 8. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | Focal Point: | Statement / continuation | Contributes Focal Point: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | X: 0 | Configuration field | Sets X to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | Y: 1.25 | Configuration field | Sets Y to 1.25. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | Z: 0 | Configuration field | Sets Z to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | Pitch: 0.65 | Configuration field | Sets Pitch to 0.65. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | Yaw: 0.75 | Configuration field | Sets Yaw to 0.75. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | Window Geometry: | Statement / continuation | Contributes Window Geometry: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | Width: 1000 | Configuration field | Sets Width to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | Height: 730 | Configuration field | Sets Height to 730. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-671a77059e065b"></a>

#### 10.167 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml

- Package and format booster_t2_slam · yaml · simulation. 25 lines.
- Role gazebo rgbd bridge — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](part_016.md#f-e98706b933c47e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](part_016.md#f-5953dae5c4a8a2), [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).

**Original source with line numbers**

```yaml
    1  - ros_topic_name: /clock
    2    gz_topic_name: /world/booster_rgbd/clock
    3    ros_type_name: rosgraph_msgs/msg/Clock
    4    gz_type_name: gz.msgs.Clock
    5    direction: GZ_TO_ROS
    6  - ros_topic_name: /boostercamera/head/rgb
    7    gz_topic_name: /booster_rgbd/image
    8    ros_type_name: sensor_msgs/msg/Image
    9    gz_type_name: gz.msgs.Image
   10    direction: GZ_TO_ROS
   11  - ros_topic_name: /boostercamera/head/depth
   12    gz_topic_name: /booster_rgbd/depth_image
   13    ros_type_name: sensor_msgs/msg/Image
   14    gz_type_name: gz.msgs.Image
   15    direction: GZ_TO_ROS
   16  - ros_topic_name: /boostercamera/head/rgb/camera_info
   17    gz_topic_name: /booster_rgbd/camera_info
   18    ros_type_name: sensor_msgs/msg/CameraInfo
   19    gz_type_name: gz.msgs.CameraInfo
   20    direction: GZ_TO_ROS
   21  - ros_topic_name: /booster_rgbd/ground_truth
   22    gz_topic_name: /booster_rgbd/ground_truth
   23    ros_type_name: tf2_msgs/msg/TFMessage
   24    gz_type_name: gz.msgs.Pose_V
   25    direction: GZ_TO_ROS
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | - ros_topic_name: /clock | Configuration field | Sets ros_topic_name to /clock. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | gz_topic_name: /world/booster_rgbd/clock | Configuration field | Sets gz_topic_name to /world/booster_rgbd/clock. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | ros_type_name: rosgraph_msgs/msg/Clock | Configuration field | Sets ros_type_name to rosgraph_msgs/msg/Clock. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | gz_type_name: gz.msgs.Clock | Configuration field | Sets gz_type_name to gz.msgs.Clock. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | direction: GZ_TO_ROS | Configuration field | Sets direction to GZ_TO_ROS. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | - ros_topic_name: /boostercamera/head/rgb | Configuration field | Sets ros_topic_name to /boostercamera/head/rgb. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | gz_topic_name: /booster_rgbd/image | Configuration field | Sets gz_topic_name to /booster_rgbd/image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | ros_type_name: sensor_msgs/msg/Image | Configuration field | Sets ros_type_name to sensor_msgs/msg/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | gz_type_name: gz.msgs.Image | Configuration field | Sets gz_type_name to gz.msgs.Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | direction: GZ_TO_ROS | Configuration field | Sets direction to GZ_TO_ROS. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | - ros_topic_name: /boostercamera/head/depth | Configuration field | Sets ros_topic_name to /boostercamera/head/depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | gz_topic_name: /booster_rgbd/depth_image | Configuration field | Sets gz_topic_name to /booster_rgbd/depth_image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | ros_type_name: sensor_msgs/msg/Image | Configuration field | Sets ros_type_name to sensor_msgs/msg/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | gz_type_name: gz.msgs.Image | Configuration field | Sets gz_type_name to gz.msgs.Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | direction: GZ_TO_ROS | Configuration field | Sets direction to GZ_TO_ROS. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | - ros_topic_name: /boostercamera/head/rgb/camera_info | Configuration field | Sets ros_topic_name to /boostercamera/head/rgb/camera_info. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | gz_topic_name: /booster_rgbd/camera_info | Configuration field | Sets gz_topic_name to /booster_rgbd/camera_info. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | ros_type_name: sensor_msgs/msg/CameraInfo | Configuration field | Sets ros_type_name to sensor_msgs/msg/CameraInfo. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | gz_type_name: gz.msgs.CameraInfo | Configuration field | Sets gz_type_name to gz.msgs.CameraInfo. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | direction: GZ_TO_ROS | Configuration field | Sets direction to GZ_TO_ROS. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | - ros_topic_name: /booster_rgbd/ground_truth | Configuration field | Sets ros_topic_name to /booster_rgbd/ground_truth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | gz_topic_name: /booster_rgbd/ground_truth | Configuration field | Sets gz_topic_name to /booster_rgbd/ground_truth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | ros_type_name: tf2_msgs/msg/TFMessage | Configuration field | Sets ros_type_name to tf2_msgs/msg/TFMessage. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | gz_type_name: gz.msgs.Pose_V | Configuration field | Sets gz_type_name to gz.msgs.Pose_V. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | direction: GZ_TO_ROS | Configuration field | Sets direction to GZ_TO_ROS. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-51d516e0775b33"></a>

#### 10.168 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_room.config

- Package and format booster_t2_slam · xml · simulation. 16 lines.
- Role gazebo room — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](part_016.md#f-e98706b933c47e).

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <window>
    3    <width>1000</width>
    4    <height>730</height>
    5  </window>
    6  
    7  <plugin filename="MinimalScene" name="Booster T2 test room">
    8    <gz-gui>
    9      <property type="string" key="state">docked</property>
   10    </gz-gui>
   11    <engine>ogre2</engine>
   12    <scene>scene</scene>
   13    <camera_pose>-5 -4 6 0 0.71 0.81</camera_pose>
   14  </plugin>
   15  <plugin filename="GzSceneManager" name="Scene Manager"/>
   16  <plugin filename="InteractiveViewControl" name="Interactive view control"/>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;window&gt; | Markup element | Defines or closes the window element. | Parsed by the owning manifest, model or markup loader. | window |
| 3 | &lt;width&gt;1000&lt;/width&gt; | Markup element | Defines or closes the width element. | Parsed by the owning manifest, model or markup loader. | width |
| 4 | &lt;height&gt;730&lt;/height&gt; | Markup element | Defines or closes the height element. | Parsed by the owning manifest, model or markup loader. | height |
| 5 | &lt;/window&gt; | Markup element | Defines or closes the window element. | Parsed by the owning manifest, model or markup loader. | window |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | &lt;plugin filename="MinimalScene" name="Booster T2 test room"&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 8 | &lt;gz-gui&gt; | Markup element | Defines or closes the gz-gui element. | Parsed by the owning manifest, model or markup loader. | gz-gui |
| 9 | &lt;property type="string" key="state"&gt;docked&lt;/property&gt; | Markup element | Defines or closes the property element. | Parsed by the owning manifest, model or markup loader. | property |
| 10 | &lt;/gz-gui&gt; | Markup element | Defines or closes the gz-gui element. | Parsed by the owning manifest, model or markup loader. | gz-gui |
| 11 | &lt;engine&gt;ogre2&lt;/engine&gt; | Markup element | Defines or closes the engine element. | Parsed by the owning manifest, model or markup loader. | engine |
| 12 | &lt;scene&gt;scene&lt;/scene&gt; | Markup element | Defines or closes the scene element. | Parsed by the owning manifest, model or markup loader. | scene |
| 13 | &lt;camera_pose&gt;-5 -4 6 0 0.71 0.81&lt;/camera_pose&gt; | Markup element | Defines or closes the camera_pose element. | Parsed by the owning manifest, model or markup loader. | camera_pose |
| 14 | &lt;/plugin&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 15 | &lt;plugin filename="GzSceneManager" name="Scene Manager"/&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 16 | &lt;plugin filename="InteractiveViewControl" name="Interactive view control"/&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |

<a id="f-a27f092f8ea099"></a>

#### 10.169 Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_t2_walk.rviz

- Package and format booster_t2_slam · yaml · simulation. 159 lines.
- Role gazebo t2 walk — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```yaml
    1  Panels:
    2    - Class: rviz_common/Displays
    3      Help Height: 70
    4      Name: Displays
    5      Property Tree Widget:
    6        Expanded: ~
    7        Splitter Ratio: 0.5
    8      Tree Height: 171
    9  Visualization Manager:
   10    Class: ""
   11    Displays:
   12      - Class: rviz_default_plugins/Path
   13        Color: 255; 102; 193
   14        Enabled: true
   15        Line Style: Billboards
   16        Line Width: 0.045
   17        Name: Walking route
   18        Topic:
   19          Durability Policy: Transient Local
   20          Reliability Policy: Reliable
   21          Value: /booster_t2/explore/path
   22        Value: true
   23      - Class: rviz_default_plugins/Map
   24        Alpha: 0.45
   25        Enabled: false
   26        Name: SLAM occupancy grid
   27        Topic:
   28          Durability Policy: Transient Local
   29          Reliability Policy: Reliable
   30          Value: /rtabmap/map
   31        Value: false
   32      - Class: rviz_default_plugins/PointCloud2
   33        Color Transformer: RGB8
   34        Enabled: true
   35        Name: SLAM 3D map
   36        Size (Pixels): 3
   37        Style: Points
   38        Topic:
   39          Reliability Policy: Best Effort
   40          Value: /rtabmap/cloud_map
   41        Value: true
   42      - Class: rviz_default_plugins/Image
   43        Enabled: true
   44        Max Value: 1
   45        Median window: 5
   46        Min Value: 0
   47        Name: RGB
   48        Normalize Range: true
   49        Topic:
   50          Depth: 5
   51          Durability Policy: Volatile
   52          History Policy: Keep Last
   53          Reliability Policy: Best Effort
   54          Value: /boostercamera/head/rgb
   55        Value: true
   56      - Class: rviz_default_plugins/Image
   57        Enabled: true
   58        Max Value: 1
   59        Median window: 5
   60        Min Value: 0
   61        Name: Depth
   62        Normalize Range: true
   63        Topic:
   64          Depth: 5
   65          Durability Policy: Volatile
   66          History Policy: Keep Last
   67          Reliability Policy: Best Effort
   68          Value: /booster_t2/gazebo/depth_view
   69        Value: true
   70      - Alpha: 1
   71        Autocompute Intensity Bounds: true
   72        Autocompute Value Bounds:
   73          Max Value: 10
   74          Min Value: -10
   75          Value: true
   76        Axis: Z
   77        Channel Name: intensity
   78        Class: rviz_default_plugins/PointCloud2
   79        Color: 255; 255; 255
   80        Color Transformer: RGB8
   81        Decay Time: 0
   82        Enabled: false
   83        Invert Rainbow: false
   84        Max Color: 255; 255; 255
   85        Max Intensity: 4096
   86        Min Color: 0; 0; 0
   87        Min Intensity: 0
   88        Name: Live RGB-D cloud
   89        Position Transformer: XYZ
   90        Selectable: true
   91        Size (Pixels): 3
   92        Size (m): 0.009999999776482582
   93        Style: Points
   94        Topic:
   95          Depth: 5
   96          Durability Policy: Volatile
   97          History Policy: Keep Last
   98          Reliability Policy: Best Effort
   99          Value: /booster_t2/gazebo/cloud
  100        Use Fixed Frame: true
  101        Use rainbow: true
  102        Value: false
  103    Enabled: true
  104    Global Options:
  105      Background Color: 28; 31; 37
  106      Fixed Frame: map
  107      Frame Rate: 30
  108    Name: root
  109    Tools:
  110      - Class: rviz_default_plugins/Interact
  111        Hide Inactive Objects: true
  112      - Class: rviz_default_plugins/MoveCamera
  113      - Class: rviz_default_plugins/SetGoal
  114        Topic:
  115          Value: /booster_t2/explore/goal
  116      - Class: rviz_default_plugins/PublishPoint
  117        Single click: true
  118        Topic: /booster_t2/explore/clicked_point
  119    Transformation:
  120      Current:
  121        Class: rviz_default_plugins/TF
  122    Value: true
  123    Views:
  124      Current:
  125        Class: rviz_default_plugins/Orbit
  126        Distance: 30
  127        Enable Stereo Rendering:
  128          Stereo Eye Separation: 0.05999999865889549
  129          Stereo Focal Distance: 1
  130          Swap Stereo Eyes: false
  131          Value: false
  132        Focal Point:
  133          X: 6
  134          Y: 4
  135          Z: 0
  136        Focal Shape Fixed Size: true
  137        Focal Shape Size: 0.05000000074505806
  138        Invert Z Axis: false
  139        Name: Current View
  140        Near Clip Distance: 0.009999999776482582
  141        Pitch: 0.5549998879432678
  142        Target Frame: <Fixed Frame>
  143        Value: Orbit (rviz_default_plugins)
  144        Yaw: 2.6900014877319336
  145      Saved: ~
  146  Window Geometry:
  147    Depth:
  148      collapsed: false
  149    Displays:
  150      collapsed: false
  151    Height: 755
  152    Hide Left Dock: false
  153    Hide Right Dock: false
  154    QMainWindow State: 000000ff00000000fd0000000100000000000001560000029dfc0200000003fb0000000a00440065007000740068010000003b000000b30000001600fffffffb0000000600520047004201000000f4000000b20000001600fffffffb000000100044006900730070006c00610079007301000001ac0000012c000000c700ffffff000002be0000029d00000004000000040000000800000008fc0000000100000002000000010000000a0054006f006f006c00730100000000ffffffff0000000000000000
  155    RGB:
  156      collapsed: false
  157    Width: 1050
  158    X: 753
  159    Y: 134
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | Panels: | Configuration field | Sets Panels to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | - Class: rviz_common/Displays | Configuration field | Sets Class to rviz_common/Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | Help Height: 70 | Statement / continuation | Contributes Help Height: 70 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Name: Displays | Configuration field | Sets Name to Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | Property Tree Widget: | Statement / continuation | Contributes Property Tree Widget: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Expanded: ~ | Configuration field | Sets Expanded to ~. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | Splitter Ratio: 0.5 | Statement / continuation | Contributes Splitter Ratio: 0.5 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Tree Height: 171 | Statement / continuation | Contributes Tree Height: 171 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Visualization Manager: | Statement / continuation | Contributes Visualization Manager: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | Class: "" | Configuration field | Sets Class to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | - Class: rviz_default_plugins/Path | Configuration field | Sets Class to rviz_default_plugins/Path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | Color: 255; 102; 193 | Configuration field | Sets Color to 255; 102; 193. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | Line Style: Billboards | Statement / continuation | Contributes Line Style: Billboards to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Line Width: 0.045 | Statement / continuation | Contributes Line Width: 0.045 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Name: Walking route | Configuration field | Sets Name to Walking route. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | Value: /booster_t2/explore/path | Configuration field | Sets Value to /booster_t2/explore/path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | - Class: rviz_default_plugins/Map | Configuration field | Sets Class to rviz_default_plugins/Map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | Alpha: 0.45 | Configuration field | Sets Alpha to 0.45. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | Enabled: false | Configuration field | Sets Enabled to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | Name: SLAM occupancy grid | Configuration field | Sets Name to SLAM occupancy grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | Value: /rtabmap/map | Configuration field | Sets Value to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | - Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | Name: SLAM 3D map | Configuration field | Sets Name to SLAM 3D map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | Size (Pixels): 3 | Statement / continuation | Contributes Size (Pixels): 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Value: /rtabmap/cloud_map | Configuration field | Sets Value to /rtabmap/cloud_map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | Max Value: 1 | Statement / continuation | Contributes Max Value: 1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | Median window: 5 | Statement / continuation | Contributes Median window: 5 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | Min Value: 0 | Statement / continuation | Contributes Min Value: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | Name: RGB | Configuration field | Sets Name to RGB. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | Normalize Range: true | Statement / continuation | Contributes Normalize Range: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | Depth: 5 | Configuration field | Sets Depth to 5. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | Durability Policy: Volatile | Statement / continuation | Contributes Durability Policy: Volatile to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | History Policy: Keep Last | Statement / continuation | Contributes History Policy: Keep Last to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | Value: /boostercamera/head/rgb | Configuration field | Sets Value to /boostercamera/head/rgb. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | - Class: rviz_default_plugins/Image | Configuration field | Sets Class to rviz_default_plugins/Image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | Max Value: 1 | Statement / continuation | Contributes Max Value: 1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | Median window: 5 | Statement / continuation | Contributes Median window: 5 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | Min Value: 0 | Statement / continuation | Contributes Min Value: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | Name: Depth | Configuration field | Sets Name to Depth. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | Normalize Range: true | Statement / continuation | Contributes Normalize Range: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | Depth: 5 | Configuration field | Sets Depth to 5. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | Durability Policy: Volatile | Statement / continuation | Contributes Durability Policy: Volatile to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | History Policy: Keep Last | Statement / continuation | Contributes History Policy: Keep Last to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | Value: /booster_t2/gazebo/depth_view | Configuration field | Sets Value to /booster_t2/gazebo/depth_view. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | - Alpha: 1 | Configuration field | Sets Alpha to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | Autocompute Intensity Bounds: true | Statement / continuation | Contributes Autocompute Intensity Bounds: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | Autocompute Value Bounds: | Statement / continuation | Contributes Autocompute Value Bounds: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | Max Value: 10 | Statement / continuation | Contributes Max Value: 10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | Min Value: -10 | Statement / continuation | Contributes Min Value: -10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | Axis: Z | Configuration field | Sets Axis to Z. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | Channel Name: intensity | Statement / continuation | Contributes Channel Name: intensity to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | Color: 255; 255; 255 | Configuration field | Sets Color to 255; 255; 255. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | Decay Time: 0 | Statement / continuation | Contributes Decay Time: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | Enabled: false | Configuration field | Sets Enabled to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | Invert Rainbow: false | Statement / continuation | Contributes Invert Rainbow: false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | Max Color: 255; 255; 255 | Statement / continuation | Contributes Max Color: 255; 255; 255 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | Max Intensity: 4096 | Statement / continuation | Contributes Max Intensity: 4096 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | Min Color: 0; 0; 0 | Statement / continuation | Contributes Min Color: 0; 0; 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | Min Intensity: 0 | Statement / continuation | Contributes Min Intensity: 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | Name: Live RGB-D cloud | Configuration field | Sets Name to Live RGB-D cloud. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | Position Transformer: XYZ | Statement / continuation | Contributes Position Transformer: XYZ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | Selectable: true | Configuration field | Sets Selectable to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | Size (Pixels): 3 | Statement / continuation | Contributes Size (Pixels): 3 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | Size (m): 0.009999999776482582 | Statement / continuation | Contributes Size (m): 0.009999999776482582 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | Depth: 5 | Configuration field | Sets Depth to 5. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | Durability Policy: Volatile | Statement / continuation | Contributes Durability Policy: Volatile to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | History Policy: Keep Last | Statement / continuation | Contributes History Policy: Keep Last to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | Reliability Policy: Best Effort | Statement / continuation | Contributes Reliability Policy: Best Effort to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | Value: /booster_t2/gazebo/cloud | Configuration field | Sets Value to /booster_t2/gazebo/cloud. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | Use Fixed Frame: true | Statement / continuation | Contributes Use Fixed Frame: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | Use rainbow: true | Statement / continuation | Contributes Use rainbow: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | Global Options: | Statement / continuation | Contributes Global Options: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | Background Color: 28; 31; 37 | Statement / continuation | Contributes Background Color: 28; 31; 37 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | Fixed Frame: map | Statement / continuation | Contributes Fixed Frame: map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | Frame Rate: 30 | Statement / continuation | Contributes Frame Rate: 30 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | Name: root | Configuration field | Sets Name to root. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | Tools: | Configuration field | Sets Tools to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | - Class: rviz_default_plugins/Interact | Configuration field | Sets Class to rviz_default_plugins/Interact. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | Hide Inactive Objects: true | Statement / continuation | Contributes Hide Inactive Objects: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | - Class: rviz_default_plugins/MoveCamera | Configuration field | Sets Class to rviz_default_plugins/MoveCamera. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | - Class: rviz_default_plugins/SetGoal | Configuration field | Sets Class to rviz_default_plugins/SetGoal. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | Value: /booster_t2/explore/goal | Configuration field | Sets Value to /booster_t2/explore/goal. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | - Class: rviz_default_plugins/PublishPoint | Configuration field | Sets Class to rviz_default_plugins/PublishPoint. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | Single click: true | Statement / continuation | Contributes Single click: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | Topic: /booster_t2/explore/clicked_point | Configuration field | Sets Topic to /booster_t2/explore/clicked_point. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | Transformation: | Configuration field | Sets Transformation to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | Class: rviz_default_plugins/TF | Configuration field | Sets Class to rviz_default_plugins/TF. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | Views: | Configuration field | Sets Views to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | Class: rviz_default_plugins/Orbit | Configuration field | Sets Class to rviz_default_plugins/Orbit. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | Distance: 30 | Configuration field | Sets Distance to 30. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | Enable Stereo Rendering: | Statement / continuation | Contributes Enable Stereo Rendering: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | Stereo Eye Separation: 0.05999999865889549 | Statement / continuation | Contributes Stereo Eye Separation: 0.05999999865889549 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | Stereo Focal Distance: 1 | Statement / continuation | Contributes Stereo Focal Distance: 1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | Swap Stereo Eyes: false | Statement / continuation | Contributes Swap Stereo Eyes: false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | Focal Point: | Statement / continuation | Contributes Focal Point: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | X: 6 | Configuration field | Sets X to 6. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | Y: 4 | Configuration field | Sets Y to 4. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | Z: 0 | Configuration field | Sets Z to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | Focal Shape Fixed Size: true | Statement / continuation | Contributes Focal Shape Fixed Size: true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | Focal Shape Size: 0.05000000074505806 | Statement / continuation | Contributes Focal Shape Size: 0.05000000074505806 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | Invert Z Axis: false | Statement / continuation | Contributes Invert Z Axis: false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | Name: Current View | Configuration field | Sets Name to Current View. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | Near Clip Distance: 0.009999999776482582 | Statement / continuation | Contributes Near Clip Distance: 0.009999999776482582 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | Pitch: 0.5549998879432678 | Configuration field | Sets Pitch to 0.5549998879432678. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | Target Frame: &lt;Fixed Frame&gt; | Statement / continuation | Contributes Target Frame: &lt;Fixed Frame&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | Value: Orbit (rviz_default_plugins) | Configuration field | Sets Value to Orbit (rviz_default_plugins). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | Yaw: 2.6900014877319336 | Configuration field | Sets Yaw to 2.6900014877319336. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | Saved: ~ | Configuration field | Sets Saved to ~. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | Window Geometry: | Statement / continuation | Contributes Window Geometry: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | Depth: | Configuration field | Sets Depth to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | collapsed: false | Configuration field | Sets collapsed to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | collapsed: false | Configuration field | Sets collapsed to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | Height: 755 | Configuration field | Sets Height to 755. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | Hide Left Dock: false | Statement / continuation | Contributes Hide Left Dock: false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | Hide Right Dock: false | Statement / continuation | Contributes Hide Right Dock: false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | QMainWindow State: 000000ff00000000fd0000000100000000000001560000029dfc0200000003fb0000000a00440065007000740068010000003b000000b30000001600fffffffb0000000600520047004201000000f4000000b20000001600fffffffb000000100044006900730070006c00610079007301000001ac0000012c000000c700ffffff000002be0000029d00000004000000040000000800000008fc0000000100000002000000010000000a0054006f006f006c00730100000000ffffffff0000000000000000 | Statement / continuation | Contributes QMainWindow State: 000000ff00000000fd0000000100000000000001560000029dfc0200000003fb0000000a00440065007000740068010000003b000000b30000001600fffffffb00… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | RGB: | Configuration field | Sets RGB to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | collapsed: false | Configuration field | Sets collapsed to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | Width: 1050 | Configuration field | Sets Width to 1050. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | X: 753 | Configuration field | Sets X to 753. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | Y: 134 | Configuration field | Sets Y to 134. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-9ca4f0e266e84f"></a>

#### 10.170 Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz

- Package and format booster_t2_slam · yaml · hardware-facing or SDK; inspect gates. 44 lines.
- Role physical navigation — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](part_016.md#f-63e03bf2b6dbae), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](part_016.md#f-1771fecb1e0bf9).

**Original source with line numbers**

```yaml
    1  Panels:
    2    - Class: rviz_common/Displays
    3      Name: Displays
    4  Visualization Manager:
    5    Class: ""
    6    Displays:
    7      - Class: rviz_default_plugins/PointCloud2
    8        Name: Accumulated RGB-D map
    9        Enabled: true
   10        Color Transformer: RGB8
   11        Size (Pixels): 2
   12        Style: Points
   13        Topic:
   14          Value: /rtabmap/cloud_map
   15          Durability Policy: Transient Local
   16          Reliability Policy: Reliable
   17      - Class: rviz_default_plugins/Path
   18        Name: Route preview
   19        Enabled: true
   20        Topic:
   21          Value: /rgbd_navigation/path
   22          Durability Policy: Transient Local
   23          Reliability Policy: Reliable
   24      - Class: rviz_default_plugins/Path
   25        Name: Frontier exploration route
   26        Enabled: true
   27        Color: 0; 210; 170
   28        Topic:
   29          Value: /booster_t2/autonomy/path
   30          Durability Policy: Transient Local
   31          Reliability Policy: Reliable
   32    Global Options:
   33      Fixed Frame: map
   34    Tools:
   35      - Class: rviz_default_plugins/Interact
   36      - Class: rviz_default_plugins/MoveCamera
   37      - Class: rviz_default_plugins/SetGoal
   38        Topic:
   39          Value: /goal_pose
   40    Views:
   41      Current:
   42        Class: rviz_default_plugins/Orbit
   43        Distance: 10
   44        Pitch: 0.8
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | Panels: | Configuration field | Sets Panels to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | - Class: rviz_common/Displays | Configuration field | Sets Class to rviz_common/Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | Name: Displays | Configuration field | Sets Name to Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | Visualization Manager: | Statement / continuation | Contributes Visualization Manager: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Class: "" | Configuration field | Sets Class to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | - Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | Name: Accumulated RGB-D map | Configuration field | Sets Name to Accumulated RGB-D map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | Size (Pixels): 2 | Statement / continuation | Contributes Size (Pixels): 2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | Value: /rtabmap/cloud_map | Configuration field | Sets Value to /rtabmap/cloud_map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | - Class: rviz_default_plugins/Path | Configuration field | Sets Class to rviz_default_plugins/Path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | Name: Route preview | Configuration field | Sets Name to Route preview. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | Value: /rgbd_navigation/path | Configuration field | Sets Value to /rgbd_navigation/path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | - Class: rviz_default_plugins/Path | Configuration field | Sets Class to rviz_default_plugins/Path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | Name: Frontier exploration route | Configuration field | Sets Name to Frontier exploration route. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | Color: 0; 210; 170 | Configuration field | Sets Color to 0; 210; 170. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | Value: /booster_t2/autonomy/path | Configuration field | Sets Value to /booster_t2/autonomy/path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | Global Options: | Statement / continuation | Contributes Global Options: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | Fixed Frame: map | Statement / continuation | Contributes Fixed Frame: map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | Tools: | Configuration field | Sets Tools to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | - Class: rviz_default_plugins/Interact | Configuration field | Sets Class to rviz_default_plugins/Interact. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | - Class: rviz_default_plugins/MoveCamera | Configuration field | Sets Class to rviz_default_plugins/MoveCamera. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | - Class: rviz_default_plugins/SetGoal | Configuration field | Sets Class to rviz_default_plugins/SetGoal. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | Value: /goal_pose | Configuration field | Sets Value to /goal_pose. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | Views: | Configuration field | Sets Views to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | Class: rviz_default_plugins/Orbit | Configuration field | Sets Class to rviz_default_plugins/Orbit. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | Distance: 10 | Configuration field | Sets Distance to 10. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | Pitch: 0.8 | Configuration field | Sets Pitch to 0.8. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-a16fb98559635a"></a>

#### 10.171 Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml

- Package and format booster_t2_slam · yaml · mode depends on caller. 29 lines.
- Role rgbd navigation — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](part_016.md#f-1771fecb1e0bf9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](part_016.md#f-7a98e7cead08cc).

**Original source with line numbers**

```yaml
    1  planner_server:
    2    ros__parameters:
    3      planner_plugins: ["GridBased"]
    4      costmap_update_timeout: 5.0
    5      GridBased:
    6        plugin: "nav2_navfn_planner::NavfnPlanner"
    7        tolerance: 0.0
    8        use_astar: true
    9        allow_unknown: false
   10  
   11  global_costmap:
   12    global_costmap:
   13      ros__parameters:
   14        global_frame: map
   15        robot_base_frame: base_footprint
   16        track_unknown_space: true
   17        robot_radius: 0.25
   18        update_frequency: 2.0
   19        publish_frequency: 1.0
   20        always_send_full_costmap: true
   21        plugins: ["static_layer", "inflation_layer"]
   22        static_layer:
   23          plugin: "nav2_costmap_2d::StaticLayer"
   24          map_topic: /rtabmap/map
   25          map_subscribe_transient_local: true
   26        inflation_layer:
   27          plugin: "nav2_costmap_2d::InflationLayer"
   28          inflation_radius: 0.45
   29          cost_scaling_factor: 3.0
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | planner_server: | Configuration field | Sets planner_server to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | planner_plugins: ["GridBased"] | Configuration field | Sets planner_plugins to ["GridBased"]. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | costmap_update_timeout: 5.0 | Configuration field | Sets costmap_update_timeout to 5.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | GridBased: | Configuration field | Sets GridBased to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | plugin: "nav2_navfn_planner::NavfnPlanner" | Configuration field | Sets plugin to "nav2_navfn_planner::NavfnPlanner". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | tolerance: 0.0 | Configuration field | Sets tolerance to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | use_astar: true | Configuration field | Sets use_astar to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | allow_unknown: false | Configuration field | Sets allow_unknown to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | global_costmap: | Configuration field | Sets global_costmap to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | global_costmap: | Configuration field | Sets global_costmap to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | global_frame: map | Configuration field | Sets global_frame to map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | robot_base_frame: base_footprint | Configuration field | Sets robot_base_frame to base_footprint. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | track_unknown_space: true | Configuration field | Sets track_unknown_space to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | robot_radius: 0.25 | Configuration field | Sets robot_radius to 0.25. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | update_frequency: 2.0 | Configuration field | Sets update_frequency to 2.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | publish_frequency: 1.0 | Configuration field | Sets publish_frequency to 1.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | always_send_full_costmap: true | Configuration field | Sets always_send_full_costmap to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | plugins: ["static_layer", "inflation_layer"] | Configuration field | Sets plugins to ["static_layer", "inflation_layer"]. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | static_layer: | Configuration field | Sets static_layer to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | plugin: "nav2_costmap_2d::StaticLayer" | Configuration field | Sets plugin to "nav2_costmap_2d::StaticLayer". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | map_topic: /rtabmap/map | Configuration field | Sets map_topic to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | map_subscribe_transient_local: true | Configuration field | Sets map_subscribe_transient_local to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | inflation_layer: | Configuration field | Sets inflation_layer to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | plugin: "nav2_costmap_2d::InflationLayer" | Configuration field | Sets plugin to "nav2_costmap_2d::InflationLayer". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | inflation_radius: 0.45 | Configuration field | Sets inflation_radius to 0.45. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | cost_scaling_factor: 3.0 | Configuration field | Sets cost_scaling_factor to 3.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-76e33b594f00ce"></a>

#### 10.172 Booster_T2/ros2_ws/src/booster_t2_slam/config/slam.rviz

- Package and format booster_t2_slam · yaml · mode depends on caller. 48 lines.
- Role slam — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](part_016.md#f-30a8576839ff4e).

**Original source with line numbers**

```yaml
    1  Panels:
    2    - Class: rviz_common/Displays
    3      Name: Displays
    4  Visualization Manager:
    5    Class: ""
    6    Displays:
    7      - Class: rviz_default_plugins/PointCloud2
    8        Name: Accumulated RGB-D map
    9        Enabled: true
   10        Color Transformer: RGB8
   11        Size (Pixels): 2
   12        Style: Points
   13        Topic:
   14          Durability Policy: Transient Local
   15          Reliability Policy: Reliable
   16          Value: /rtabmap/cloud_map
   17        Value: true
   18      - Class: rviz_default_plugins/Map
   19        Name: Occupancy grid
   20        Enabled: false
   21        Alpha: 0.3
   22        Topic:
   23          Durability Policy: Transient Local
   24          Reliability Policy: Reliable
   25          Value: /rtabmap/map
   26        Value: false
   27      - Class: rviz_default_plugins/TF
   28        Name: TF
   29        Enabled: false
   30        Value: false
   31    Global Options:
   32      Fixed Frame: map
   33      Background Color: 28; 31; 37
   34      Frame Rate: 20
   35    Tools:
   36      - Class: rviz_default_plugins/Interact
   37      - Class: rviz_default_plugins/MoveCamera
   38      - Class: rviz_default_plugins/SetInitialPose
   39    Views:
   40      Current:
   41        Class: rviz_default_plugins/Orbit
   42        Distance: 18
   43        Pitch: 0.8
   44        Yaw: 2.7
   45        Focal Point:
   46          X: 3
   47          Y: 0
   48          Z: 0
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | Panels: | Configuration field | Sets Panels to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | - Class: rviz_common/Displays | Configuration field | Sets Class to rviz_common/Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | Name: Displays | Configuration field | Sets Name to Displays. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | Visualization Manager: | Statement / continuation | Contributes Visualization Manager: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Class: "" | Configuration field | Sets Class to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | Displays: | Configuration field | Sets Displays to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | - Class: rviz_default_plugins/PointCloud2 | Configuration field | Sets Class to rviz_default_plugins/PointCloud2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | Name: Accumulated RGB-D map | Configuration field | Sets Name to Accumulated RGB-D map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | Enabled: true | Configuration field | Sets Enabled to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | Color Transformer: RGB8 | Statement / continuation | Contributes Color Transformer: RGB8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | Size (Pixels): 2 | Statement / continuation | Contributes Size (Pixels): 2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | Style: Points | Configuration field | Sets Style to Points. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Value: /rtabmap/cloud_map | Configuration field | Sets Value to /rtabmap/cloud_map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | Value: true | Configuration field | Sets Value to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | - Class: rviz_default_plugins/Map | Configuration field | Sets Class to rviz_default_plugins/Map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | Name: Occupancy grid | Configuration field | Sets Name to Occupancy grid. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | Enabled: false | Configuration field | Sets Enabled to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | Alpha: 0.3 | Configuration field | Sets Alpha to 0.3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | Topic: | Configuration field | Sets Topic to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | Durability Policy: Transient Local | Statement / continuation | Contributes Durability Policy: Transient Local to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | Reliability Policy: Reliable | Statement / continuation | Contributes Reliability Policy: Reliable to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | Value: /rtabmap/map | Configuration field | Sets Value to /rtabmap/map. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | - Class: rviz_default_plugins/TF | Configuration field | Sets Class to rviz_default_plugins/TF. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | Name: TF | Configuration field | Sets Name to TF. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | Enabled: false | Configuration field | Sets Enabled to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | Value: false | Configuration field | Sets Value to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | Global Options: | Statement / continuation | Contributes Global Options: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | Fixed Frame: map | Statement / continuation | Contributes Fixed Frame: map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | Background Color: 28; 31; 37 | Statement / continuation | Contributes Background Color: 28; 31; 37 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | Frame Rate: 20 | Statement / continuation | Contributes Frame Rate: 20 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | Tools: | Configuration field | Sets Tools to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | - Class: rviz_default_plugins/Interact | Configuration field | Sets Class to rviz_default_plugins/Interact. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | - Class: rviz_default_plugins/MoveCamera | Configuration field | Sets Class to rviz_default_plugins/MoveCamera. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | - Class: rviz_default_plugins/SetInitialPose | Configuration field | Sets Class to rviz_default_plugins/SetInitialPose. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | Views: | Configuration field | Sets Views to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | Current: | Configuration field | Sets Current to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | Class: rviz_default_plugins/Orbit | Configuration field | Sets Class to rviz_default_plugins/Orbit. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | Distance: 18 | Configuration field | Sets Distance to 18. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | Pitch: 0.8 | Configuration field | Sets Pitch to 0.8. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | Yaw: 2.7 | Configuration field | Sets Yaw to 2.7. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | Focal Point: | Statement / continuation | Contributes Focal Point: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | X: 3 | Configuration field | Sets X to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | Y: 0 | Configuration field | Sets Y to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | Z: 0 | Configuration field | Sets Z to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-59f27621275924"></a>

#### 10.173 Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 35 lines.
- Role ROS launch graph for camera tf.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](part_016.md#f-e98706b933c47e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](part_016.md#f-d3f4ca0512075d).
- Definitions generate_launch_description L9.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  """Static camera coordinate transformation."""
    4  
    5  from launch import LaunchDescription
    6  from launch_ros.actions import Node
    7  
    8  
    9  def generate_launch_description():
   10  
   11      return LaunchDescription([
   12  
   13          Node(
   14              package="tf2_ros",
   15              executable="static_transform_publisher",
   16              name="camera_optical_tf",
   17              output="screen",
   18  
   19              arguments=[
   20                  "--x", "0.0",
   21                  "--y", "0.0",
   22                  "--z", "0.0",
   23  
   24                  "--roll", "-1.5707963267948966",
   25                  "--pitch", "0.0",
   26                  "--yaw", "-1.5707963267948966",
   27  
   28                  "--frame-id", "camera_link",
   29  
   30                  "--child-frame-id",
   31                  "camera_optical_frame",
   32              ],
   33          ),
   34  
   35      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | """Static camera coordinate transformation.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | return LaunchDescription([ | Return | Exits with LaunchDescription([Node(package='tf2_ros', executable='static_transform_publisher', name='camera_optical_tf', output='screen', arguments=['--x',…. | Control and any result return to the caller. | Caller |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='tf2_ros', executable='static_transform_publisher', name='camera_optical_tf', output='screen', arguments=['--x', '0.0', '--y', '0.0', '--z', '0.0', '--roll', '-1.5707…. Runs in generate_launch_description. | Node |
| 14 | package="tf2_ros", | Statement / continuation | Contributes package="tf2_ros", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | executable="static_transform_publisher", | Statement / continuation | Contributes executable="static_transform_publisher", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 16 | name="camera_optical_tf", | Statement / continuation | Contributes name="camera_optical_tf", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 17 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | arguments=[ | Statement / continuation | Contributes arguments=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | "--x", "0.0", | Statement / continuation | Contributes "--x", "0.0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | "--y", "0.0", | Statement / continuation | Contributes "--y", "0.0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | "--z", "0.0", | Statement / continuation | Contributes "--z", "0.0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | "--roll", "-1.5707963267948966", | Statement / continuation | Contributes "--roll", "-1.5707963267948966", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | "--pitch", "0.0", | Statement / continuation | Contributes "--pitch", "0.0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | "--yaw", "-1.5707963267948966", | Statement / continuation | Contributes "--yaw", "-1.5707963267948966", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | "--frame-id", "camera_link", | Statement / continuation | Contributes "--frame-id", "camera_link", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | "--child-frame-id", | Statement / continuation | Contributes "--child-frame-id", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 31 | "camera_optical_frame", | Statement / continuation | Contributes "camera_optical_frame", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

