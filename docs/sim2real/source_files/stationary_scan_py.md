# stationary_scan.py

**Current workspace source**

Path: Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py

[Open source](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py)

## Original lines

```python
   1  """Sweep the simulated head and hand synchronized observations to SLAM."""
   2  
   3  import math
   4  import time
   5  
   6  import rclpy
   7  from rclpy.clock import Clock, ClockType
   8  from rclpy.executors import ExternalShutdownException
   9  from rclpy.node import Node
  10  from rclpy.qos import qos_profile_sensor_data
  11  from sensor_msgs.msg import CameraInfo, Image, JointState
  12  from std_msgs.msg import Float64, String
  13  from std_srvs.srv import Trigger
  14  
  15  
  16  class Scan(Node):
  17      def __init__(self):
  18          super().__init__("simulated_stationary_scan")
  19          self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
  20          if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
  21              raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
  22          self.yaw = None
  23          self.frames = {}
  24          self.index = None
  25          self.settled = None
  26          self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1)
  27          self.status = self.create_publisher(String, "/auto_scan/status", 10)
  28          self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data)
  29          for kind, suffix in [(Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")]:
  30              self.create_subscription(kind, f"/boostercamera/head/{suffix}",
  31                                       lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data)
  32          self.create_service(Trigger, "/auto_scan/start", self.start)
  33          self.create_service(Trigger, "/auto_scan/cancel", self.cancel)
  34          self.steady = Clock(clock_type=ClockType.STEADY_TIME)
  35          self.create_timer(.1, self.tick, clock=self.steady)
  36  
  37      def camera(self, msg, key):
  38          self.frames[key] = (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9)
  39  
  40      def joints(self, msg):
  41          if "aa_head_yaw_joint" in msg.name:
  42              index = msg.name.index("aa_head_yaw_joint")
  43              if index < len(msg.position) and math.isfinite(msg.position[index]):
  44                  self.yaw = (time.monotonic(), msg.position[index])
  45  
  46      def sensors_ready(self, now):
  47          if self.yaw is None or now - self.yaw[0] > 1 or len(self.frames) != 3:
  48              return False
  49          received, stamps = zip(*self.frames.values())
  50          return now - min(received) < 1 and min(stamps) > 0 and max(stamps) - min(stamps) < .25
  51  
  52      def start(self, _, response):
  53          if self.index is not None or not self.sensors_ready(time.monotonic()):
  54              response.message = "Wait for simulated head feedback and RGB-D before starting"
  55              return response
  56          self.index = 0
  57          self.begin()
  58          response.success = True
  59          response.message = "Simulated stationary scan started"
  60          return response
  61  
  62      def begin(self):
  63          self.deadline = time.monotonic() + 8
  64          self.settled = None
  65          self.yaw_pub.publish(Float64(data=self.angles[self.index]))
  66          self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}"))
  67  
  68      def end(self, status):
  69          self.index = None
  70          self.yaw_pub.publish(Float64(data=0.))
  71          self.status.publish(String(data=status))
  72  
  73      def cancel(self, _, response):
  74          if self.index is not None:
  75              self.end("CANCELLED")
  76          response.success = True
  77          response.message = "Scan cancelled"
  78          return response
  79  
  80      def tick(self):
  81          if self.index is None:
  82              return
  83          now = time.monotonic()
  84          if now > self.deadline or not self.sensors_ready(now):
  85              self.end("FAULT: simulated head or RGB-D feedback unavailable")
  86          elif abs(self.yaw[1] - self.angles[self.index]) < .06:
  87              if self.settled is None:
  88                  self.settled = now
  89              elif now - self.settled > 1.25 and all(received > self.settled for received, _ in self.frames.values()):
  90                  self.index += 1
  91                  if self.index == len(self.angles):
  92                      self.end("COMPLETED")
  93                  else:
  94                      self.begin()
  95          else:
  96              self.settled = None
  97  
  98  
  99  def main():
 100      with rclpy.init():
 101          node = Scan()
 102          try:
 103              rclpy.spin(node)
 104          except (KeyboardInterrupt, ExternalShutdownException):
 105              pass
 106          finally:
 107              node.destroy_node()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | """Sweep the simulated head and hand synchronized observations to SLAM.""" | Statement or continuation | Contributes """Sweep the simulated head and hand synchronized observations to SLAM.""" to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | import math | Import | Loads the module and binds names via import math | — | Module dependency | Module / file scope |
| 4 | import time | Import | Loads the module and binds names via import time | — | Module dependency | Module / file scope |
| 5 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 6 | import rclpy | Import | Loads the module and binds names via import rclpy | — | Module dependency | Module / file scope |
| 7 | from rclpy.clock import Clock, ClockType | Import | Loads the module and binds names via from rclpy.clock import Clock, ClockType | — | Module dependency | Module / file scope |
| 8 | from rclpy.executors import ExternalShutdownException | Import | Loads the module and binds names via from rclpy.executors import ExternalShutdownException | — | Module dependency | Module / file scope |
| 9 | from rclpy.node import Node | Import | Loads the module and binds names via from rclpy.node import Node | — | Module dependency | Module / file scope |
| 10 | from rclpy.qos import qos_profile_sensor_data | Import | Loads the module and binds names via from rclpy.qos import qos_profile_sensor_data | — | Module dependency | Module / file scope |
| 11 | from sensor_msgs.msg import CameraInfo, Image, JointState | Import | Loads the module and binds names via from sensor_msgs.msg import CameraInfo, Image, JointState | — | Module dependency | Module / file scope |
| 12 | from std_msgs.msg import Float64, String | Import | Loads the module and binds names via from std_msgs.msg import Float64, String | — | Module dependency | Module / file scope |
| 13 | from std_srvs.srv import Trigger | Import | Loads the module and binds names via from std_srvs.srv import Trigger | — | Module dependency | Module / file scope |
| 14 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 15 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 16 | class Scan(Node): | Class declaration | Defines Scan and its scoped state/handlers | — | Node | Scan |
| 17 |     def __init__(self): | Function declaration | Defines __init__(self); body runs on invocation | — | Caller or registered executor callback | Scan.__init__ |
| 18 |         super().__init__("simulated_stationary_scan") | API call | Invokes super().__init__ with 'simulated_stationary_scan' | — | super().__init__ | Scan.__init__ |
| 19 |         self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value | Assignment | Updates self.angles using self.declare_parameter('viewpoints_rad', [-0.45, 0.0, 0.45, 0.0]).value | — | self.declare_parameter | Scan.__init__ |
| 20 |         if not self.angles or not all(math.isfinite(x) and abs(x) &lt;= .7 for x in self.angles): | Condition or loop | Evaluates not self.angles or not all((math.isfinite(x) and abs(x) &lt;= 0.7 for x in self.angles)) before executing the block | Predicate / bound test | Guarded body | Scan.__init__ |
| 21 |             raise ValueError("Use simulated yaw viewpoints within ±0.7 rad") | Statement or continuation | Contributes raise ValueError("Use simulated yaw viewpoints within ±0.7 rad") to the enclosing expression or block | — | Adjacent lines | Scan.__init__ |
| 22 |         self.yaw = None | Assignment | Updates self.yaw using None | — | Enclosing state | Scan.__init__ |
| 23 |         self.frames = {} | Assignment | Updates self.frames using {} | — | Enclosing state | Scan.__init__ |
| 24 |         self.index = None | Assignment | Updates self.index using None | — | Enclosing state | Scan.__init__ |
| 25 |         self.settled = None | Assignment | Updates self.settled using None | — | Enclosing state | Scan.__init__ |
| 26 |         self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1) | Assignment | Updates self.yaw_pub using self.create_publisher(Float64, '/slam_validation/head/aa_head_yaw_joint', 1) | — | self.create_publisher | Scan.__init__ |
| 27 |         self.status = self.create_publisher(String, "/auto_scan/status", 10) | Assignment | Updates self.status using self.create_publisher(String, '/auto_scan/status', 10) | — | self.create_publisher | Scan.__init__ |
| 28 |         self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data) | API call | Registers a typed reader and its callback | — | self.create_subscription | Scan.__init__ |
| 29 |         for kind, suffix in [(Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")]: | Iteration | Binds (kind, suffix) from [(Image, 'rgb'), (Image, 'depth'), (CameraInfo, 'rgb/camera_info')] | Ordered iteration | Loop body | Scan.__init__ |
| 30 |             self.create_subscription(kind, f"/boostercamera/head/{suffix}", | API call | Registers a typed reader and its callback | — | self.create_subscription | Scan.__init__ |
| 31 |                                      lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data) | API call | Invokes self.camera with msg, key | — | self.camera | Scan.__init__ |
| 32 |         self.create_service(Trigger, "/auto_scan/start", self.start) | API call | Registers a typed request/response | — | self.create_service | Scan.__init__ |
| 33 |         self.create_service(Trigger, "/auto_scan/cancel", self.cancel) | API call | Registers a typed request/response | — | self.create_service | Scan.__init__ |
| 34 |         self.steady = Clock(clock_type=ClockType.STEADY_TIME) | Assignment | Updates self.steady using Clock(clock_type=ClockType.STEADY_TIME) | — | Clock | Scan.__init__ |
| 35 |         self.create_timer(.1, self.tick, clock=self.steady) | API call | Adds a callback at the configured clock period | — | self.create_timer | Scan.__init__ |
| 36 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 37 |     def camera(self, msg, key): | Function declaration | Defines camera(self, msg, key); body runs on invocation | — | Caller or registered executor callback | Scan.camera |
| 38 |         self.frames[key] = (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9) | Assignment | Updates self.frames[key] using (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1000000000.0) | Record source or arrival time according to the named clock | time.monotonic | Scan.camera |
| 39 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 40 |     def joints(self, msg): | Function declaration | Defines joints(self, msg); body runs on invocation | — | Caller or registered executor callback | Scan.joints |
| 41 |         if "aa_head_yaw_joint" in msg.name: | Condition or loop | Evaluates 'aa_head_yaw_joint' in msg.name before executing the block | Predicate / bound test | Guarded body | Scan.joints |
| 42 |             index = msg.name.index("aa_head_yaw_joint") | Assignment | Updates index using msg.name.index('aa_head_yaw_joint') | — | msg.name.index | Scan.joints |
| 43 |             if index &lt; len(msg.position) and math.isfinite(msg.position[index]): | Condition or loop | Evaluates index &lt; len(msg.position) and math.isfinite(msg.position[index]) before executing the block | Predicate / bound test | Guarded body | Scan.joints |
| 44 |                 self.yaw = (time.monotonic(), msg.position[index]) | Assignment | Updates self.yaw using (time.monotonic(), msg.position[index]) | Record source or arrival time according to the named clock | time.monotonic | Scan.joints |
| 45 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 46 |     def sensors_ready(self, now): | Function declaration | Defines sensors_ready(self, now); body runs on invocation | — | Caller or registered executor callback | Scan.sensors_ready |
| 47 |         if self.yaw is None or now - self.yaw[0] &gt; 1 or len(self.frames) != 3: | Condition or loop | Evaluates self.yaw is None or now - self.yaw[0] &gt; 1 or len(self.frames) != 3 before executing the block | Predicate / bound test | Guarded body | Scan.sensors_ready |
| 48 |             return False | Return | Exits with False | — | Calling function or service transport | Scan.sensors_ready |
| 49 |         received, stamps = zip(*self.frames.values()) | Assignment | Updates (received, stamps) using zip(*self.frames.values()) | Record source or arrival time according to the named clock | zip, self.frames.values | Scan.sensors_ready |
| 50 |         return now - min(received) &lt; 1 and min(stamps) &gt; 0 and max(stamps) - min(stamps) &lt; .25 | Return | Exits with now - min(received) &lt; 1 and min(stamps) &gt; 0 and (max(stamps) - min(stamps) &lt; 0.25) | — | Calling function or service transport | Scan.sensors_ready |
| 51 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 52 |     def start(self, _, response): | Function declaration | Defines start(self, _, response); body runs on invocation | — | Caller or registered executor callback | Scan.start |
| 53 |         if self.index is not None or not self.sensors_ready(time.monotonic()): | Condition or loop | Evaluates self.index is not None or not self.sensors_ready(time.monotonic()) before executing the block | Predicate / bound test | Guarded body | Scan.start |
| 54 |             response.message = "Wait for simulated head feedback and RGB-D before starting" | Assignment | Updates response.message using 'Wait for simulated head feedback and RGB-D before starting' | — | Enclosing state | Scan.start |
| 55 |             return response | Return | Exits with response | — | Calling function or service transport | Scan.start |
| 56 |         self.index = 0 | Assignment | Updates self.index using 0 | — | Enclosing state | Scan.start |
| 57 |         self.begin() | API call | Invokes self.begin with the configured arguments | — | self.begin | Scan.start |
| 58 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Scan.start |
| 59 |         response.message = "Simulated stationary scan started" | Assignment | Updates response.message using 'Simulated stationary scan started' | — | Enclosing state | Scan.start |
| 60 |         return response | Return | Exits with response | — | Calling function or service transport | Scan.start |
| 61 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 62 |     def begin(self): | Function declaration | Defines begin(self); body runs on invocation | — | Caller or registered executor callback | Scan.begin |
| 63 |         self.deadline = time.monotonic() + 8 | Assignment | Updates self.deadline using time.monotonic() + 8 | Record source or arrival time according to the named clock | time.monotonic | Scan.begin |
| 64 |         self.settled = None | Assignment | Updates self.settled using None | — | Enclosing state | Scan.begin |
| 65 |         self.yaw_pub.publish(Float64(data=self.angles[self.index])) | API call | Submits the populated message to the configured writer | — | self.yaw_pub.publish | Scan.begin |
| 66 |         self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}")) | API call | Submits the populated message to the configured writer | — | self.status.publish | Scan.begin |
| 67 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 68 |     def end(self, status): | Function declaration | Defines end(self, status); body runs on invocation | — | Caller or registered executor callback | Scan.end |
| 69 |         self.index = None | Assignment | Updates self.index using None | — | Enclosing state | Scan.end |
| 70 |         self.yaw_pub.publish(Float64(data=0.)) | API call | Submits the populated message to the configured writer | — | self.yaw_pub.publish | Scan.end |
| 71 |         self.status.publish(String(data=status)) | API call | Submits the populated message to the configured writer | — | self.status.publish | Scan.end |
| 72 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 73 |     def cancel(self, _, response): | Function declaration | Defines cancel(self, _, response); body runs on invocation | — | Caller or registered executor callback | Scan.cancel |
| 74 |         if self.index is not None: | Condition or loop | Evaluates self.index is not None before executing the block | Predicate / bound test | Guarded body | Scan.cancel |
| 75 |             self.end("CANCELLED") | API call | Invokes self.end with 'CANCELLED' | — | self.end | Scan.cancel |
| 76 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Scan.cancel |
| 77 |         response.message = "Scan cancelled" | Assignment | Updates response.message using 'Scan cancelled' | — | Enclosing state | Scan.cancel |
| 78 |         return response | Return | Exits with response | — | Calling function or service transport | Scan.cancel |
| 79 |  | Blank line | Separates adjoining blocks | — | — | Scan |
| 80 |     def tick(self): | Function declaration | Defines tick(self); body runs on invocation | — | Caller or registered executor callback | Scan.tick |
| 81 |         if self.index is None: | Condition or loop | Evaluates self.index is None before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 82 |             return | Return | Exits with None | — | Calling function or service transport | Scan.tick |
| 83 |         now = time.monotonic() | Assignment | Updates now using time.monotonic() | Record source or arrival time according to the named clock | time.monotonic | Scan.tick |
| 84 |         if now &gt; self.deadline or not self.sensors_ready(now): | Condition or loop | Evaluates now &gt; self.deadline or not self.sensors_ready(now) before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 85 |             self.end("FAULT: simulated head or RGB-D feedback unavailable") | API call | Invokes self.end with 'FAULT: simulated head or RGB-D feedback unavailable' | — | self.end | Scan.tick |
| 86 |         elif abs(self.yaw[1] - self.angles[self.index]) &lt; .06: | Condition or loop | Evaluates abs(self.yaw[1] - self.angles[self.index]) &lt; 0.06 before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 87 |             if self.settled is None: | Condition or loop | Evaluates self.settled is None before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 88 |                 self.settled = now | Assignment | Updates self.settled using now | — | Enclosing state | Scan.tick |
| 89 |             elif now - self.settled &gt; 1.25 and all(received &gt; self.settled for received, _ in self.frames.values()): | Condition or loop | Evaluates now - self.settled &gt; 1.25 and all((received &gt; self.settled for received, _ in self.frames.values())) before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 90 |                 self.index += 1 | Assignment | Updates self.index using 1 | — | Enclosing state | Scan.tick |
| 91 |                 if self.index == len(self.angles): | Condition or loop | Evaluates self.index == len(self.angles) before executing the block | Predicate / bound test | Guarded body | Scan.tick |
| 92 |                     self.end("COMPLETED") | API call | Invokes self.end with 'COMPLETED' | — | self.end | Scan.tick |
| 93 |                 else: | Statement or continuation | Contributes else: to the enclosing expression or block | — | Adjacent lines | Scan.tick |
| 94 |                     self.begin() | API call | Invokes self.begin with the configured arguments | — | self.begin | Scan.tick |
| 95 |         else: | Statement or continuation | Contributes else: to the enclosing expression or block | — | Adjacent lines | Scan.tick |
| 96 |             self.settled = None | Assignment | Updates self.settled using None | — | Enclosing state | Scan.tick |
| 97 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 98 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 99 | def main(): | Function declaration | Defines main(); body runs on invocation | — | Caller or registered executor callback | main |
| 100 |     with rclpy.init(): | Statement or continuation | Contributes with rclpy.init(): to the enclosing expression or block | — | Adjacent lines | main |
| 101 |         node = Scan() | Assignment | Updates node using Scan() | — | Scan | main |
| 102 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | main |
| 103 |             rclpy.spin(node) | API call | Invokes rclpy.spin with node | — | rclpy.spin | main |
| 104 |         except (KeyboardInterrupt, ExternalShutdownException): | Statement or continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the enclosing expression or block | — | Adjacent lines | main |
| 105 |             pass | Statement or continuation | Contributes pass to the enclosing expression or block | — | Adjacent lines | main |
| 106 |         finally: | Statement or continuation | Contributes finally: to the enclosing expression or block | — | Adjacent lines | main |
| 107 |             node.destroy_node() | API call | Invokes node.destroy_node with the configured arguments | — | node.destroy_node | main |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| Scan | 16 | Node | super().__init__, self.create_publisher, self.create_subscription, self.create_service, Clock, self.create_timer, zip, self.begin, self.yaw_pub.publish, self.status.publish, time.monotonic,  |
| __init__ | 17 | self | super().__init__, self.create_publisher, self.create_subscription, self.create_service, Clock, self.create_timer, self.declare_parameter, ValueError, super, all, self.camera, math.isfinite,  |
| camera | 37 | self, msg, key | time.monotonic |
| joints | 40 | self, msg | msg.name.index, math.isfinite, len, time.monotonic |
| sensors_ready | 46 | self, now | zip, len, self.frames.values, min, max |
| start | 52 | self, _, response | self.begin, self.sensors_ready, time.monotonic |
| begin | 62 | self | self.yaw_pub.publish, self.status.publish, time.monotonic, Float64, String, len |
| end | 68 | self, status | self.yaw_pub.publish, self.status.publish, Float64, String |
| cancel | 73 | self, _, response | self.end |
| tick | 80 | self | time.monotonic, self.end, self.sensors_ready, abs, all, len, self.begin, self.frames.values |
| main | 99 |  | rclpy.init, Scan, rclpy.spin, node.destroy_node |
