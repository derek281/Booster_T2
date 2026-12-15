# capture.py

**Current workspace source**

Path: Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py

[Open source](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py)

## Original lines

```python
   1  """Record simulation feedback and preview observations beside live shadow feedback."""
   2  
   3  import json
   4  import math
   5  from pathlib import Path
   6  import time
   7  
   8  import rclpy
   9  from rclpy.clock import Clock, ClockType
  10  from rclpy.executors import ExternalShutdownException
  11  from rclpy.node import Node
  12  from rclpy.qos import qos_profile_sensor_data
  13  from sensor_msgs.msg import JointState
  14  from std_msgs.msg import String
  15  from std_srvs.srv import Trigger
  16  
  17  from .motion_file import save, validate
  18  
  19  
  20  class Capture(Node):
  21      def __init__(self):
  22          super().__init__("sim2real_motion_capture")
  23          self.mode = self.declare_parameter("mode", "SIM").value
  24          if self.mode not in ("SIM", "SHADOW", "REAL"):
  25              raise ValueError("Select SIM, SHADOW, or REAL")
  26          self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()
  27          self.declare_parameter("preview_file", "")
  28          self.last_comparison = 0.0
  29          self.latest = None
  30          self.recording = None
  31          self.preview = []
  32          self.preview_origin = 0
  33          self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value,
  34                                   self.observe, qos_profile_sensor_data)
  35          self.status = self.create_publisher(String, "/sim2real/motion_status", 10)
  36          self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10)
  37          for name, handler in (("start_recording", self.start), ("save_recording", self.finish),
  38                                ("preview", self.load), ("cancel", self.cancel)):
  39              self.create_service(Trigger, f"/sim2real/{name}", handler)
  40          self.steady = Clock(clock_type=ClockType.STEADY_TIME)
  41          self.create_timer(.02, self.tick, clock=self.steady)
  42  
  43      def observe(self, msg):
  44          stamp = msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec
  45          if (stamp <= 0 or not msg.name or len(msg.position) != len(msg.name)
  46                  or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))):
  47              return
  48          self.latest = (msg, time.monotonic())
  49          if self.recording is None:
  50              return
  51          if msg.name != self.recording["joints"] or len(self.recording["samples"]) >= 30000:
  52              self.recording = None
  53              self.status.publish(String(data="Recording cancelled after joint layout change or sample limit"))
  54              return
  55          samples = self.recording["samples"]
  56          if not samples or stamp > samples[-1]["time_ns"]:
  57              samples.append({"time_ns": stamp, "positions": list(msg.position), "velocities": list(msg.velocity)})
  58  
  59      def start(self, _, response):
  60          if self.mode != "SIM" or self.recording is not None or not self.latest or time.monotonic() - self.latest[1] > 1:
  61              response.message = "Recording requires SIM mode and fresh joint feedback"
  62              return response
  63          msg = self.latest[0]
  64          self.recording = {"schema": 1, "model": "Booster T2", "type": "observed_joint_states",
  65                            "units": {"angular": "rad", "angular_velocity": "rad/s"},
  66                            "hardware_execution": "unsupported", "frame": msg.header.frame_id,
  67                            "joints": list(msg.name), "samples": []}
  68          response.success = True
  69          response.message = "Recording simulation observations"
  70          return response
  71  
  72      def finish(self, _, response):
  73          if self.recording is None:
  74              response.message = "No recording"
  75              return response
  76          try:
  77              response.message = str(save(self.directory, f"sim-{time.time_ns()}", self.recording))
  78          except (OSError, ValueError) as error:
  79              response.message = str(error)
  80              return response
  81          self.recording = None
  82          response.success = True
  83          return response
  84  
  85      def load(self, _, response):
  86          try:
  87              if self.mode != "SIM" and (not self.latest or time.monotonic() - self.latest[1] > 1):
  88                  raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL")
  89              expected = None if self.mode == "SIM" else self.latest[0].name
  90              path = Path(self.get_parameter("preview_file").value).expanduser()
  91              if path.stat().st_size > 64_000_000:
  92                  raise ValueError("Motion file exceeds 64 MB")
  93              motion = validate(json.loads(path.read_text()), expected)
  94          except (OSError, ValueError, KeyError, TypeError) as error:
  95              response.message = str(error)
  96              return response
  97          self.preview = list(reversed(motion["samples"]))
  98          self.preview_names = motion["joints"]
  99          self.preview_origin = time.monotonic_ns() - self.preview[-1]["time_ns"]
 100          response.success = True
 101          response.message = "Publishing visualization-only joint preview"
 102          return response
 103  
 104      def tick(self):
 105          if self.preview and self.mode != "SIM":
 106              actual, received = self.latest
 107              if time.monotonic() - received > 1 or actual.name != self.preview_names:
 108                  self.preview.clear()
 109                  self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed"))
 110  
 111          sample = None
 112          stamp = time.monotonic_ns() - self.preview_origin
 113          while self.preview and self.preview[-1]["time_ns"] <= stamp:
 114              sample = self.preview.pop()
 115          if sample:
 116              msg = JointState(name=self.preview_names, position=sample["positions"], velocity=sample["velocities"])
 117              msg.header.stamp = self.get_clock().now().to_msg()
 118              self.view.publish(msg)
 119              now = time.monotonic()
 120              if self.mode != "SIM" and now - self.last_comparison >= .5:
 121                  error = max(abs(a - b) for a, b in zip(sample["positions"], actual.position, strict=True))
 122                  self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad"))
 123                  self.last_comparison = now
 124  
 125      def cancel(self, _, response):
 126          self.recording = None
 127          self.preview.clear()
 128          response.success = True
 129          response.message = "Cancelled mapping-independent motion recording and preview"
 130          return response
 131  
 132  
 133  def main():
 134      with rclpy.init():
 135          node = Capture()
 136          try:
 137              rclpy.spin(node)
 138          except (KeyboardInterrupt, ExternalShutdownException):
 139              pass
 140          finally:
 141              node.destroy_node()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | """Record simulation feedback and preview observations beside live shadow feedback.""" | Statement or continuation | Contributes """Record simulation feedback and preview observations beside live shadow feedback.""" to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | import json | Import | Loads the module and binds names via import json | — | Module dependency | Module / file scope |
| 4 | import math | Import | Loads the module and binds names via import math | — | Module dependency | Module / file scope |
| 5 | from pathlib import Path | Import | Loads the module and binds names via from pathlib import Path | — | Module dependency | Module / file scope |
| 6 | import time | Import | Loads the module and binds names via import time | — | Module dependency | Module / file scope |
| 7 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 8 | import rclpy | Import | Loads the module and binds names via import rclpy | — | Module dependency | Module / file scope |
| 9 | from rclpy.clock import Clock, ClockType | Import | Loads the module and binds names via from rclpy.clock import Clock, ClockType | — | Module dependency | Module / file scope |
| 10 | from rclpy.executors import ExternalShutdownException | Import | Loads the module and binds names via from rclpy.executors import ExternalShutdownException | — | Module dependency | Module / file scope |
| 11 | from rclpy.node import Node | Import | Loads the module and binds names via from rclpy.node import Node | — | Module dependency | Module / file scope |
| 12 | from rclpy.qos import qos_profile_sensor_data | Import | Loads the module and binds names via from rclpy.qos import qos_profile_sensor_data | — | Module dependency | Module / file scope |
| 13 | from sensor_msgs.msg import JointState | Import | Loads the module and binds names via from sensor_msgs.msg import JointState | — | Module dependency | Module / file scope |
| 14 | from std_msgs.msg import String | Import | Loads the module and binds names via from std_msgs.msg import String | — | Module dependency | Module / file scope |
| 15 | from std_srvs.srv import Trigger | Import | Loads the module and binds names via from std_srvs.srv import Trigger | — | Module dependency | Module / file scope |
| 16 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 17 | from .motion_file import save, validate | Import | Loads the module and binds names via from .motion_file import save, validate | — | Module dependency | Module / file scope |
| 18 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 19 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 20 | class Capture(Node): | Class declaration | Defines Capture and its scoped state/handlers | — | Node | Capture |
| 21 |     def __init__(self): | Function declaration | Defines __init__(self); body runs on invocation | — | Caller or registered executor callback | Capture.__init__ |
| 22 |         super().__init__("sim2real_motion_capture") | API call | Invokes super().__init__ with 'sim2real_motion_capture' | — | super().__init__ | Capture.__init__ |
| 23 |         self.mode = self.declare_parameter("mode", "SIM").value | Assignment | Updates self.mode using self.declare_parameter('mode', 'SIM').value | — | self.declare_parameter | Capture.__init__ |
| 24 |         if self.mode not in ("SIM", "SHADOW", "REAL"): | Condition or loop | Evaluates self.mode not in ('SIM', 'SHADOW', 'REAL') before executing the block | Predicate / bound test | Guarded body | Capture.__init__ |
| 25 |             raise ValueError("Select SIM, SHADOW, or REAL") | Statement or continuation | Contributes raise ValueError("Select SIM, SHADOW, or REAL") to the enclosing expression or block | — | Adjacent lines | Capture.__init__ |
| 26 |         self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser() | Assignment | Updates self.directory using Path(self.declare_parameter('motion_directory', '~/.ros/booster_motions').value).expanduser() | — | Path(self.declare_parameter('motion_directory', '~/.ros/booster_motions').value).expanduser, Path, self.declare_parameter | Capture.__init__ |
| 27 |         self.declare_parameter("preview_file", "") | API call | Invokes self.declare_parameter with 'preview_file', '' | — | self.declare_parameter | Capture.__init__ |
| 28 |         self.last_comparison = 0.0 | Assignment | Updates self.last_comparison using 0.0 | — | Enclosing state | Capture.__init__ |
| 29 |         self.latest = None | Assignment | Updates self.latest using None | — | Enclosing state | Capture.__init__ |
| 30 |         self.recording = None | Assignment | Updates self.recording using None | — | Enclosing state | Capture.__init__ |
| 31 |         self.preview = [] | Assignment | Updates self.preview using [] | — | Enclosing state | Capture.__init__ |
| 32 |         self.preview_origin = 0 | Assignment | Updates self.preview_origin using 0 | — | Enclosing state | Capture.__init__ |
| 33 |         self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value, | API call | Registers a typed reader and its callback | — | self.create_subscription | Capture.__init__ |
| 34 |                                  self.observe, qos_profile_sensor_data) | Statement or continuation | Contributes self.observe, qos_profile_sensor_data) to the enclosing expression or block | — | Adjacent lines | Capture.__init__ |
| 35 |         self.status = self.create_publisher(String, "/sim2real/motion_status", 10) | Assignment | Updates self.status using self.create_publisher(String, '/sim2real/motion_status', 10) | — | self.create_publisher | Capture.__init__ |
| 36 |         self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10) | Assignment | Updates self.view using self.create_publisher(JointState, '/sim2real/preview/joint_states', 10) | — | self.create_publisher | Capture.__init__ |
| 37 |         for name, handler in (("start_recording", self.start), ("save_recording", self.finish), | Iteration | Binds (name, handler) from (('start_recording', self.start), ('save_recording', self.finish), ('preview', self.load), ('cancel', self.cancel)) | Ordered iteration | Loop body | Capture.__init__ |
| 38 |                               ("preview", self.load), ("cancel", self.cancel)): | Statement or continuation | Contributes ("preview", self.load), ("cancel", self.cancel)): to the enclosing expression or block | — | Adjacent lines | Capture.__init__ |
| 39 |             self.create_service(Trigger, f"/sim2real/{name}", handler) | API call | Registers a typed request/response | — | self.create_service | Capture.__init__ |
| 40 |         self.steady = Clock(clock_type=ClockType.STEADY_TIME) | Assignment | Updates self.steady using Clock(clock_type=ClockType.STEADY_TIME) | — | Clock | Capture.__init__ |
| 41 |         self.create_timer(.02, self.tick, clock=self.steady) | API call | Adds a callback at the configured clock period | — | self.create_timer | Capture.__init__ |
| 42 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 43 |     def observe(self, msg): | Function declaration | Defines observe(self, msg); body runs on invocation | — | Caller or registered executor callback | Capture.observe |
| 44 |         stamp = msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec | Assignment | Updates stamp using msg.header.stamp.sec * 1000000000 + msg.header.stamp.nanosec | Record source or arrival time according to the named clock | Enclosing state | Capture.observe |
| 45 |         if (stamp &lt;= 0 or not msg.name or len(msg.position) != len(msg.name) | Condition or loop | Evaluates stamp &lt;= 0 or not msg.name or len(msg.position) != len(msg.name) or (len(set(msg.name)) != len(msg.name)) or (not all(map(math.isfinite, msg.position))) before executing the block | Predicate / bound test | Guarded body | Capture.observe |
| 46 |                 or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))): | API call | Invokes len with set(msg.name) | — | len | Capture.observe |
| 47 |             return | Return | Exits with None | — | Calling function or service transport | Capture.observe |
| 48 |         self.latest = (msg, time.monotonic()) | Assignment | Updates self.latest using (msg, time.monotonic()) | Record source or arrival time according to the named clock | time.monotonic | Capture.observe |
| 49 |         if self.recording is None: | Condition or loop | Evaluates self.recording is None before executing the block | Predicate / bound test | Guarded body | Capture.observe |
| 50 |             return | Return | Exits with None | — | Calling function or service transport | Capture.observe |
| 51 |         if msg.name != self.recording["joints"] or len(self.recording["samples"]) &gt;= 30000: | Condition or loop | Evaluates msg.name != self.recording['joints'] or len(self.recording['samples']) &gt;= 30000 before executing the block | Predicate / bound test | Guarded body | Capture.observe |
| 52 |             self.recording = None | Assignment | Updates self.recording using None | — | Enclosing state | Capture.observe |
| 53 |             self.status.publish(String(data="Recording cancelled after joint layout change or sample limit")) | API call | Submits the populated message to the configured writer | — | self.status.publish | Capture.observe |
| 54 |             return | Return | Exits with None | — | Calling function or service transport | Capture.observe |
| 55 |         samples = self.recording["samples"] | Assignment | Updates samples using self.recording['samples'] | — | Enclosing state | Capture.observe |
| 56 |         if not samples or stamp &gt; samples[-1]["time_ns"]: | Condition or loop | Evaluates not samples or stamp &gt; samples[-1]['time_ns'] before executing the block | Predicate / bound test | Guarded body | Capture.observe |
| 57 |             samples.append({"time_ns": stamp, "positions": list(msg.position), "velocities": list(msg.velocity)}) | API call | Invokes samples.append with {'time_ns': stamp, 'positions': list(msg.position), 'velocities': list(msg.velocity)} | — | samples.append | Capture.observe |
| 58 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 59 |     def start(self, _, response): | Function declaration | Defines start(self, _, response); body runs on invocation | — | Caller or registered executor callback | Capture.start |
| 60 |         if self.mode != "SIM" or self.recording is not None or not self.latest or time.monotonic() - self.latest[1] &gt; 1: | Condition or loop | Evaluates self.mode != 'SIM' or self.recording is not None or (not self.latest) or (time.monotonic() - self.latest[1] &gt; 1) before executing the block | Predicate / bound test | Guarded body | Capture.start |
| 61 |             response.message = "Recording requires SIM mode and fresh joint feedback" | Assignment | Updates response.message using 'Recording requires SIM mode and fresh joint feedback' | — | Enclosing state | Capture.start |
| 62 |             return response | Return | Exits with response | — | Calling function or service transport | Capture.start |
| 63 |         msg = self.latest[0] | Assignment | Updates msg using self.latest[0] | — | Enclosing state | Capture.start |
| 64 |         self.recording = {"schema": 1, "model": "Booster T2", "type": "observed_joint_states", | Assignment | Updates self.recording using {'schema': 1, 'model': 'Booster T2', 'type': 'observed_joint_states', 'units': {'angular': 'rad', 'angular_velocity': 'rad/s'}, 'hardware_execution': 'unsupported', 'frame': msg.header.frame | — | list | Capture.start |
| 65 |                           "units": {"angular": "rad", "angular_velocity": "rad/s"}, | Statement or continuation | Contributes "units": {"angular": "rad", "angular_velocity": "rad/s"}, to the enclosing expression or block | — | Adjacent lines | Capture.start |
| 66 |                           "hardware_execution": "unsupported", "frame": msg.header.frame_id, | Statement or continuation | Contributes "hardware_execution": "unsupported", "frame": msg.header.frame_id, to the enclosing expression or block | — | Adjacent lines | Capture.start |
| 67 |                           "joints": list(msg.name), "samples": []} | API call | Invokes list with msg.name | — | list | Capture.start |
| 68 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Capture.start |
| 69 |         response.message = "Recording simulation observations" | Assignment | Updates response.message using 'Recording simulation observations' | — | Enclosing state | Capture.start |
| 70 |         return response | Return | Exits with response | — | Calling function or service transport | Capture.start |
| 71 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 72 |     def finish(self, _, response): | Function declaration | Defines finish(self, _, response); body runs on invocation | — | Caller or registered executor callback | Capture.finish |
| 73 |         if self.recording is None: | Condition or loop | Evaluates self.recording is None before executing the block | Predicate / bound test | Guarded body | Capture.finish |
| 74 |             response.message = "No recording" | Assignment | Updates response.message using 'No recording' | — | Enclosing state | Capture.finish |
| 75 |             return response | Return | Exits with response | — | Calling function or service transport | Capture.finish |
| 76 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | Capture.finish |
| 77 |             response.message = str(save(self.directory, f"sim-{time.time_ns()}", self.recording)) | Assignment | Updates response.message using str(save(self.directory, f'sim-{time.time_ns()}', self.recording)) | Record source or arrival time according to the named clock | str, save, time.time_ns | Capture.finish |
| 78 |         except (OSError, ValueError) as error: | Statement or continuation | Contributes except (OSError, ValueError) as error: to the enclosing expression or block | — | Adjacent lines | Capture.finish |
| 79 |             response.message = str(error) | Assignment | Updates response.message using str(error) | — | str | Capture.finish |
| 80 |             return response | Return | Exits with response | — | Calling function or service transport | Capture.finish |
| 81 |         self.recording = None | Assignment | Updates self.recording using None | — | Enclosing state | Capture.finish |
| 82 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Capture.finish |
| 83 |         return response | Return | Exits with response | — | Calling function or service transport | Capture.finish |
| 84 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 85 |     def load(self, _, response): | Function declaration | Defines load(self, _, response); body runs on invocation | — | Caller or registered executor callback | Capture.load |
| 86 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | Capture.load |
| 87 |             if self.mode != "SIM" and (not self.latest or time.monotonic() - self.latest[1] &gt; 1): | Condition or loop | Evaluates self.mode != 'SIM' and (not self.latest or time.monotonic() - self.latest[1] &gt; 1) before executing the block | Predicate / bound test | Guarded body | Capture.load |
| 88 |                 raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL") | Statement or continuation | Contributes raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL") to the enclosing expression or block | — | Adjacent lines | Capture.load |
| 89 |             expected = None if self.mode == "SIM" else self.latest[0].name | Assignment | Updates expected using None if self.mode == 'SIM' else self.latest[0].name | — | Enclosing state | Capture.load |
| 90 |             path = Path(self.get_parameter("preview_file").value).expanduser() | Assignment | Updates path using Path(self.get_parameter('preview_file').value).expanduser() | — | Path(self.get_parameter('preview_file').value).expanduser, Path, self.get_parameter | Capture.load |
| 91 |             if path.stat().st_size &gt; 64_000_000: | Condition or loop | Evaluates path.stat().st_size &gt; 64000000 before executing the block | Predicate / bound test | Guarded body | Capture.load |
| 92 |                 raise ValueError("Motion file exceeds 64 MB") | Statement or continuation | Contributes raise ValueError("Motion file exceeds 64 MB") to the enclosing expression or block | — | Adjacent lines | Capture.load |
| 93 |             motion = validate(json.loads(path.read_text()), expected) | Assignment | Updates motion using validate(json.loads(path.read_text()), expected) | — | validate, json.loads, path.read_text | Capture.load |
| 94 |         except (OSError, ValueError, KeyError, TypeError) as error: | Statement or continuation | Contributes except (OSError, ValueError, KeyError, TypeError) as error: to the enclosing expression or block | — | Adjacent lines | Capture.load |
| 95 |             response.message = str(error) | Assignment | Updates response.message using str(error) | — | str | Capture.load |
| 96 |             return response | Return | Exits with response | — | Calling function or service transport | Capture.load |
| 97 |         self.preview = list(reversed(motion["samples"])) | Assignment | Updates self.preview using list(reversed(motion['samples'])) | — | list, reversed | Capture.load |
| 98 |         self.preview_names = motion["joints"] | Assignment | Updates self.preview_names using motion['joints'] | — | Enclosing state | Capture.load |
| 99 |         self.preview_origin = time.monotonic_ns() - self.preview[-1]["time_ns"] | Assignment | Updates self.preview_origin using time.monotonic_ns() - self.preview[-1]['time_ns'] | Record source or arrival time according to the named clock | time.monotonic_ns | Capture.load |
| 100 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Capture.load |
| 101 |         response.message = "Publishing visualization-only joint preview" | Assignment | Updates response.message using 'Publishing visualization-only joint preview' | — | Enclosing state | Capture.load |
| 102 |         return response | Return | Exits with response | — | Calling function or service transport | Capture.load |
| 103 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 104 |     def tick(self): | Function declaration | Defines tick(self); body runs on invocation | — | Caller or registered executor callback | Capture.tick |
| 105 |         if self.preview and self.mode != "SIM": | Condition or loop | Evaluates self.preview and self.mode != 'SIM' before executing the block | Predicate / bound test | Guarded body | Capture.tick |
| 106 |             actual, received = self.latest | Assignment | Updates (actual, received) using self.latest | — | Enclosing state | Capture.tick |
| 107 |             if time.monotonic() - received &gt; 1 or actual.name != self.preview_names: | Condition or loop | Evaluates time.monotonic() - received &gt; 1 or actual.name != self.preview_names before executing the block | Predicate / bound test | Guarded body | Capture.tick |
| 108 |                 self.preview.clear() | API call | Invokes self.preview.clear with the configured arguments | — | self.preview.clear | Capture.tick |
| 109 |                 self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed")) | API call | Submits the populated message to the configured writer | — | self.status.publish | Capture.tick |
| 110 |  | Blank line | Separates adjoining blocks | — | — | Capture.tick |
| 111 |         sample = None | Assignment | Updates sample using None | — | Enclosing state | Capture.tick |
| 112 |         stamp = time.monotonic_ns() - self.preview_origin | Assignment | Updates stamp using time.monotonic_ns() - self.preview_origin | Record source or arrival time according to the named clock | time.monotonic_ns | Capture.tick |
| 113 |         while self.preview and self.preview[-1]["time_ns"] &lt;= stamp: | Condition or loop | Evaluates self.preview and self.preview[-1]['time_ns'] &lt;= stamp before executing the block | Predicate / bound test | Guarded body | Capture.tick |
| 114 |             sample = self.preview.pop() | Assignment | Updates sample using self.preview.pop() | — | self.preview.pop | Capture.tick |
| 115 |         if sample: | Condition or loop | Evaluates sample before executing the block | Predicate / bound test | Guarded body | Capture.tick |
| 116 |             msg = JointState(name=self.preview_names, position=sample["positions"], velocity=sample["velocities"]) | Assignment | Updates msg using JointState(name=self.preview_names, position=sample['positions'], velocity=sample['velocities']) | — | JointState | Capture.tick |
| 117 |             msg.header.stamp = self.get_clock().now().to_msg() | Assignment | Updates msg.header.stamp using self.get_clock().now().to_msg() | Record source or arrival time according to the named clock | self.get_clock().now().to_msg, self.get_clock().now, self.get_clock | Capture.tick |
| 118 |             self.view.publish(msg) | API call | Submits the populated message to the configured writer | — | self.view.publish | Capture.tick |
| 119 |             now = time.monotonic() | Assignment | Updates now using time.monotonic() | Record source or arrival time according to the named clock | time.monotonic | Capture.tick |
| 120 |             if self.mode != "SIM" and now - self.last_comparison &gt;= .5: | Condition or loop | Evaluates self.mode != 'SIM' and now - self.last_comparison &gt;= 0.5 before executing the block | Predicate / bound test | Guarded body | Capture.tick |
| 121 |                 error = max(abs(a - b) for a, b in zip(sample["positions"], actual.position, strict=True)) | Assignment | Updates error using max((abs(a - b) for a, b in zip(sample['positions'], actual.position, strict=True))) | — | max, abs, zip | Capture.tick |
| 122 |                 self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad")) | API call | Submits the populated message to the configured writer | — | self.status.publish | Capture.tick |
| 123 |                 self.last_comparison = now | Assignment | Updates self.last_comparison using now | — | Enclosing state | Capture.tick |
| 124 |  | Blank line | Separates adjoining blocks | — | — | Capture |
| 125 |     def cancel(self, _, response): | Function declaration | Defines cancel(self, _, response); body runs on invocation | — | Caller or registered executor callback | Capture.cancel |
| 126 |         self.recording = None | Assignment | Updates self.recording using None | — | Enclosing state | Capture.cancel |
| 127 |         self.preview.clear() | API call | Invokes self.preview.clear with the configured arguments | — | self.preview.clear | Capture.cancel |
| 128 |         response.success = True | Assignment | Updates response.success using True | — | Enclosing state | Capture.cancel |
| 129 |         response.message = "Cancelled mapping-independent motion recording and preview" | Assignment | Updates response.message using 'Cancelled mapping-independent motion recording and preview' | — | Enclosing state | Capture.cancel |
| 130 |         return response | Return | Exits with response | — | Calling function or service transport | Capture.cancel |
| 131 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 132 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 133 | def main(): | Function declaration | Defines main(); body runs on invocation | — | Caller or registered executor callback | main |
| 134 |     with rclpy.init(): | Statement or continuation | Contributes with rclpy.init(): to the enclosing expression or block | — | Adjacent lines | main |
| 135 |         node = Capture() | Assignment | Updates node using Capture() | — | Capture | main |
| 136 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | main |
| 137 |             rclpy.spin(node) | API call | Invokes rclpy.spin with node | — | rclpy.spin | main |
| 138 |         except (KeyboardInterrupt, ExternalShutdownException): | Statement or continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the enclosing expression or block | — | Adjacent lines | main |
| 139 |             pass | Statement or continuation | Contributes pass to the enclosing expression or block | — | Adjacent lines | main |
| 140 |         finally: | Statement or continuation | Contributes finally: to the enclosing expression or block | — | Adjacent lines | main |
| 141 |             node.destroy_node() | API call | Invokes node.destroy_node with the configured arguments | — | node.destroy_node | main |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| Capture | 20 | Node | super().__init__, Path(self.declare_parameter('motion_directory', '~/.ros/booster_motions').value).expanduser, self.declare_parameter, self.create_subscription, self.create_publisher, Clock, |
| __init__ | 21 | self | super().__init__, Path(self.declare_parameter('motion_directory', '~/.ros/booster_motions').value).expanduser, self.declare_parameter, self.create_subscription, self.create_publisher, Clock, |
| observe | 43 | self, msg | time.monotonic, self.status.publish, samples.append, len, all, String, set, map, list |
| start | 59 | self, _, response | list, time.monotonic |
| finish | 72 | self, _, response | str, save, time.time_ns |
| load | 85 | self, _, response | list, Path(self.get_parameter('preview_file').value).expanduser, validate, reversed, time.monotonic_ns, ValueError, json.loads, str, Path, path.stat, path.read_text, time.monotonic, self.get |
| tick | 104 | self | time.monotonic_ns, self.preview.pop, JointState, self.get_clock().now().to_msg, self.view.publish, time.monotonic, self.preview.clear, self.status.publish, max, String, self.get_clock().now, |
| cancel | 125 | self, _, response | self.preview.clear |
| main | 133 |  | rclpy.init, Capture, rclpy.spin, node.destroy_node |
