# mock_audit.py

**Proposed example**

Path: proposed/mock_audit.py

[Full proposal and design notes](../19_COMPLETE_PYTHON_IMPLEMENTATION.md)

## Original lines

```python
   1  from collections import deque
   2  from dataclasses import dataclass, field
   3  import math
   4  import time
   5  
   6  
   7  @dataclass(frozen=True)
   8  class JointSample:
   9      epoch: int
  10      stamp_ns: int
  11      names: tuple[str, ...]
  12      positions: tuple[float, ...]
  13  
  14  
  15  @dataclass
  16  class MockBackend:
  17      connected: bool = False
  18      fail_next: bool = False
  19      accepted: deque = field(default_factory=lambda: deque(maxlen=128))
  20  
  21      def connect(self):
  22          self.connected = True
  23  
  24      def disconnect(self):
  25          self.connected = False
  26  
  27      def record(self, velocity):
  28          if not self.connected or self.fail_next:
  29              self.fail_next = False
  30              return False
  31          self.accepted.append(tuple(velocity))
  32          return True
  33  
  34  
  35  class Audit:
  36      def __init__(self, expected, max_age_ns=250_000_000, backend=None):
  37          self.expected = tuple(expected)
  38          if (not self.expected or any(not isinstance(name, str) or not name for name in self.expected)
  39                  or len(self.expected) != len(set(self.expected)) or type(max_age_ns) is not int or max_age_ns <= 0):
  40              raise ValueError("Specify unique calibrated joint names and a positive age")
  41          self.max_age_ns = max_age_ns
  42          self.backend = backend if backend is not None else MockBackend()
  43          self.epoch = 0
  44          self.authorized = False
  45          self.sample = None
  46          self.last_stamp = -1
  47  
  48      def reconnect(self):
  49          self.invalidate()
  50          self.backend.connect()
  51          self.epoch += 1
  52          self.last_stamp = -1
  53          return self.epoch
  54  
  55      def invalidate(self):
  56          self.authorized = False
  57          self.sample = None
  58          self.backend.disconnect()
  59  
  60      def observe(self, epoch, stamp_ns, names, positions, now_ns):
  61          if epoch != self.epoch or not self.backend.connected:
  62              return False
  63          names, positions = tuple(names), tuple(positions)
  64          if (len(names) != len(positions) or len(set(names)) != len(names)
  65                  or set(names) != set(self.expected) or not all(map(math.isfinite, positions))
  66                  or not 0 < stamp_ns <= now_ns or now_ns - stamp_ns > self.max_age_ns
  67                  or stamp_ns <= self.last_stamp):
  68              self.invalidate()
  69              return False
  70          by_name = dict(zip(names, positions, strict=True))
  71          ordered = tuple(by_name[name] for name in self.expected)
  72          self.sample = JointSample(epoch, stamp_ns, self.expected, ordered)
  73          self.last_stamp = stamp_ns
  74          return True
  75  
  76      def fresh(self, now_ns):
  77          return (self.backend.connected and self.sample is not None
  78                  and 0 <= now_ns - self.sample.stamp_ns <= self.max_age_ns)
  79  
  80      def authorize_mock(self, now_ns):
  81          self.authorized = bool(self.fresh(now_ns))
  82          return self.authorized
  83  
  84      def submit(self, velocity, stamp_ns, now_ns):
  85          velocity = tuple(velocity)
  86          if (not self.authorized or not self.fresh(now_ns)
  87                  or not 0 < stamp_ns <= now_ns or now_ns - stamp_ns > self.max_age_ns):
  88              self.invalidate()
  89              return "not authorized or stale"
  90          if (len(velocity) != 3 or not all(map(math.isfinite, velocity))
  91                  or any(abs(v) > limit for v, limit in zip(velocity, (.15, .10, .25), strict=True))):
  92              self.invalidate()
  93              return "invalid candidate"
  94          if not self.backend.record(velocity):
  95              self.invalidate()
  96              return "mock backend rejected"
  97          return "recorded in mock"
  98  
  99  
 100  def main():
 101      import rclpy
 102      from geometry_msgs.msg import TwistStamped
 103      from rclpy.clock import Clock, ClockType
 104      from rclpy.node import Node
 105      from rclpy.qos import qos_profile_sensor_data
 106      from sensor_msgs.msg import JointState
 107      from std_msgs.msg import String
 108      from std_srvs.srv import Trigger
 109  
 110      def stamp(header):
 111          return header.stamp.sec * 1_000_000_000 + header.stamp.nanosec
 112  
 113      class MockAuditNode(Node):
 114          def __init__(self):
 115              super().__init__("sim2real_mock_audit")
 116              names = self.declare_parameter("expected_joints", ["fixture_joint"]).value
 117              self.audit = Audit(names)
 118              self.epoch = self.audit.reconnect()
 119              self.status = self.create_publisher(String, "~/status", 10)
 120              self.create_subscription(JointState, "~/fixture_joint_states", self.state, qos_profile_sensor_data)
 121              self.create_subscription(TwistStamped, "~/fixture_candidate", self.candidate, 1)
 122              self.create_service(Trigger, "~/authorize_mock", self.authorize)
 123              self.create_service(Trigger, "~/reset_mock", self.reset)
 124              self.steady = Clock(clock_type=ClockType.STEADY_TIME)
 125              self.last_receipt = None
 126              self.create_timer(.05, self.check_receipt, clock=self.steady)
 127  
 128          def now_ns(self):
 129              return self.get_clock().now().nanoseconds
 130  
 131          def report(self, text):
 132              self.status.publish(String(data=text))
 133  
 134          def state(self, msg):
 135              if self.audit.observe(self.epoch, stamp(msg.header), msg.name, msg.position, self.now_ns()):
 136                  self.last_receipt = time.monotonic()
 137              else:
 138                  self.report("fixture state rejected")
 139  
 140          def candidate(self, msg):
 141              t = msg.twist
 142              self.report(self.audit.submit((t.linear.x, t.linear.y, t.angular.z), stamp(msg.header), self.now_ns()))
 143  
 144          def authorize(self, request, response):
 145              response.success = self.audit.authorize_mock(self.now_ns())
 146              response.message = "mock authorization only" if response.success else "fixture state unavailable"
 147              return response
 148  
 149          def reset(self, request, response):
 150              self.epoch = self.audit.reconnect()
 151              self.last_receipt = None
 152              response.success = True
 153              response.message = "mock reset; fresh fixture and authorization required"
 154              return response
 155  
 156          def check_receipt(self):
 157              if self.last_receipt is not None and time.monotonic() - self.last_receipt > .25:
 158                  self.audit.invalidate()
 159                  self.last_receipt = None
 160                  self.report("fixture receive timeout")
 161  
 162      with rclpy.init():
 163          node = MockAuditNode()
 164          try:
 165              rclpy.spin(node)
 166          except KeyboardInterrupt:
 167              pass
 168          finally:
 169              node.audit.invalidate()
 170              node.destroy_node()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | from collections import deque | Import | Loads the module and binds names via from collections import deque | — | Module dependency | Module / file scope |
| 2 | from dataclasses import dataclass, field | Import | Loads the module and binds names via from dataclasses import dataclass, field | — | Module dependency | Module / file scope |
| 3 | import math | Import | Loads the module and binds names via import math | — | Module dependency | Module / file scope |
| 4 | import time | Import | Loads the module and binds names via import time | — | Module dependency | Module / file scope |
| 5 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 6 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 7 | @dataclass(frozen=True) | API call | Invokes dataclass with the configured arguments | — | dataclass | Module / file scope |
| 8 | class JointSample: | Class declaration | Defines JointSample and its scoped state/handlers | — |  | JointSample |
| 9 |     epoch: int | Assignment | Updates epoch using an annotation | — | Enclosing state | JointSample |
| 10 |     stamp_ns: int | Assignment | Updates stamp_ns using an annotation | Record source or arrival time according to the named clock | Enclosing state | JointSample |
| 11 |     names: tuple[str, ...] | Assignment | Updates names using an annotation | — | Enclosing state | JointSample |
| 12 |     positions: tuple[float, ...] | Assignment | Updates positions using an annotation | — | Enclosing state | JointSample |
| 13 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 14 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 15 | @dataclass | Statement or continuation | Contributes @dataclass to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 16 | class MockBackend: | Class declaration | Defines MockBackend and its scoped state/handlers | — |  | MockBackend |
| 17 |     connected: bool = False | Assignment | Updates connected using False | — | Enclosing state | MockBackend |
| 18 |     fail_next: bool = False | Assignment | Updates fail_next using False | — | Enclosing state | MockBackend |
| 19 |     accepted: deque = field(default_factory=lambda: deque(maxlen=128)) | Assignment | Updates accepted using field(default_factory=lambda: deque(maxlen=128)) | — | field, deque | MockBackend |
| 20 |  | Blank line | Separates adjoining blocks | — | — | MockBackend |
| 21 |     def connect(self): | Function declaration | Defines connect(self); body runs on invocation | — | Caller or registered executor callback | MockBackend.connect |
| 22 |         self.connected = True | Assignment | Updates self.connected using True | — | Enclosing state | MockBackend.connect |
| 23 |  | Blank line | Separates adjoining blocks | — | — | MockBackend |
| 24 |     def disconnect(self): | Function declaration | Defines disconnect(self); body runs on invocation | — | Caller or registered executor callback | MockBackend.disconnect |
| 25 |         self.connected = False | Assignment | Updates self.connected using False | — | Enclosing state | MockBackend.disconnect |
| 26 |  | Blank line | Separates adjoining blocks | — | — | MockBackend |
| 27 |     def record(self, velocity): | Function declaration | Defines record(self, velocity); body runs on invocation | — | Caller or registered executor callback | MockBackend.record |
| 28 |         if not self.connected or self.fail_next: | Condition or loop | Evaluates not self.connected or self.fail_next before executing the block | Predicate / bound test | Guarded body | MockBackend.record |
| 29 |             self.fail_next = False | Assignment | Updates self.fail_next using False | — | Enclosing state | MockBackend.record |
| 30 |             return False | Return | Exits with False | — | Calling function or service transport | MockBackend.record |
| 31 |         self.accepted.append(tuple(velocity)) | API call | Invokes self.accepted.append with tuple(velocity) | — | self.accepted.append | MockBackend.record |
| 32 |         return True | Return | Exits with True | — | Calling function or service transport | MockBackend.record |
| 33 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 34 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 35 | class Audit: | Class declaration | Defines Audit and its scoped state/handlers | — |  | Audit |
| 36 |     def __init__(self, expected, max_age_ns=250_000_000, backend=None): | Function declaration | Defines __init__(self, expected, max_age_ns=250000000, backend=None); body runs on invocation | — | Caller or registered executor callback | Audit.__init__ |
| 37 |         self.expected = tuple(expected) | Assignment | Updates self.expected using tuple(expected) | — | tuple | Audit.__init__ |
| 38 |         if (not self.expected or any(not isinstance(name, str) or not name for name in self.expected) | Condition or loop | Evaluates not self.expected or any((not isinstance(name, str) or not name for name in self.expected)) or len(self.expected) != len(set(self.expected)) or (type(max_age_ns) is not int) or (max_age_ns &lt; before executing the block | Predicate / bound test | Guarded body | Audit.__init__ |
| 39 |                 or len(self.expected) != len(set(self.expected)) or type(max_age_ns) is not int or max_age_ns &lt;= 0): | API call | Invokes len with self.expected | — | len | Audit.__init__ |
| 40 |             raise ValueError("Specify unique calibrated joint names and a positive age") | Statement or continuation | Contributes raise ValueError("Specify unique calibrated joint names and a positive age") to the enclosing expression or block | — | Adjacent lines | Audit.__init__ |
| 41 |         self.max_age_ns = max_age_ns | Assignment | Updates self.max_age_ns using max_age_ns | — | Enclosing state | Audit.__init__ |
| 42 |         self.backend = backend if backend is not None else MockBackend() | Assignment | Updates self.backend using backend if backend is not None else MockBackend() | — | MockBackend | Audit.__init__ |
| 43 |         self.epoch = 0 | Assignment | Updates self.epoch using 0 | — | Enclosing state | Audit.__init__ |
| 44 |         self.authorized = False | Assignment | Updates self.authorized using False | — | Enclosing state | Audit.__init__ |
| 45 |         self.sample = None | Assignment | Updates self.sample using None | — | Enclosing state | Audit.__init__ |
| 46 |         self.last_stamp = -1 | Assignment | Updates self.last_stamp using -1 | Record source or arrival time according to the named clock | Enclosing state | Audit.__init__ |
| 47 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 48 |     def reconnect(self): | Function declaration | Defines reconnect(self); body runs on invocation | — | Caller or registered executor callback | Audit.reconnect |
| 49 |         self.invalidate() | API call | Invokes self.invalidate with the configured arguments | — | self.invalidate | Audit.reconnect |
| 50 |         self.backend.connect() | API call | Invokes self.backend.connect with the configured arguments | — | self.backend.connect | Audit.reconnect |
| 51 |         self.epoch += 1 | Assignment | Updates self.epoch using 1 | — | Enclosing state | Audit.reconnect |
| 52 |         self.last_stamp = -1 | Assignment | Updates self.last_stamp using -1 | Record source or arrival time according to the named clock | Enclosing state | Audit.reconnect |
| 53 |         return self.epoch | Return | Exits with self.epoch | — | Calling function or service transport | Audit.reconnect |
| 54 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 55 |     def invalidate(self): | Function declaration | Defines invalidate(self); body runs on invocation | — | Caller or registered executor callback | Audit.invalidate |
| 56 |         self.authorized = False | Assignment | Updates self.authorized using False | — | Enclosing state | Audit.invalidate |
| 57 |         self.sample = None | Assignment | Updates self.sample using None | — | Enclosing state | Audit.invalidate |
| 58 |         self.backend.disconnect() | API call | Invokes self.backend.disconnect with the configured arguments | — | self.backend.disconnect | Audit.invalidate |
| 59 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 60 |     def observe(self, epoch, stamp_ns, names, positions, now_ns): | Function declaration | Defines observe(self, epoch, stamp_ns, names, positions, now_ns); body runs on invocation | — | Caller or registered executor callback | Audit.observe |
| 61 |         if epoch != self.epoch or not self.backend.connected: | Condition or loop | Evaluates epoch != self.epoch or not self.backend.connected before executing the block | Predicate / bound test | Guarded body | Audit.observe |
| 62 |             return False | Return | Exits with False | — | Calling function or service transport | Audit.observe |
| 63 |         names, positions = tuple(names), tuple(positions) | Assignment | Updates (names, positions) using (tuple(names), tuple(positions)) | — | tuple, tuple | Audit.observe |
| 64 |         if (len(names) != len(positions) or len(set(names)) != len(names) | Condition or loop | Evaluates len(names) != len(positions) or len(set(names)) != len(names) or set(names) != set(self.expected) or (not all(map(math.isfinite, positions))) or (not 0 &lt; stamp_ns &lt;= now_ns) or (now_ns - sta before executing the block | Predicate / bound test | Guarded body | Audit.observe |
| 65 |                 or set(names) != set(self.expected) or not all(map(math.isfinite, positions)) | API call | Invokes set with names | — | set | Audit.observe |
| 66 |                 or not 0 &lt; stamp_ns &lt;= now_ns or now_ns - stamp_ns &gt; self.max_age_ns | Statement or continuation | Contributes or not 0 &lt; stamp_ns &lt;= now_ns or now_ns - stamp_ns &gt; self.max_age_ns to the enclosing expression or block | — | Adjacent lines | Audit.observe |
| 67 |                 or stamp_ns &lt;= self.last_stamp): | Statement or continuation | Contributes or stamp_ns &lt;= self.last_stamp): to the enclosing expression or block | — | Adjacent lines | Audit.observe |
| 68 |             self.invalidate() | API call | Invokes self.invalidate with the configured arguments | — | self.invalidate | Audit.observe |
| 69 |             return False | Return | Exits with False | — | Calling function or service transport | Audit.observe |
| 70 |         by_name = dict(zip(names, positions, strict=True)) | Assignment | Updates by_name using dict(zip(names, positions, strict=True)) | — | dict, zip | Audit.observe |
| 71 |         ordered = tuple(by_name[name] for name in self.expected) | Assignment | Updates ordered using tuple((by_name[name] for name in self.expected)) | — | tuple | Audit.observe |
| 72 |         self.sample = JointSample(epoch, stamp_ns, self.expected, ordered) | Assignment | Updates self.sample using JointSample(epoch, stamp_ns, self.expected, ordered) | — | JointSample | Audit.observe |
| 73 |         self.last_stamp = stamp_ns | Assignment | Updates self.last_stamp using stamp_ns | Record source or arrival time according to the named clock | Enclosing state | Audit.observe |
| 74 |         return True | Return | Exits with True | — | Calling function or service transport | Audit.observe |
| 75 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 76 |     def fresh(self, now_ns): | Function declaration | Defines fresh(self, now_ns); body runs on invocation | — | Caller or registered executor callback | Audit.fresh |
| 77 |         return (self.backend.connected and self.sample is not None | Return | Exits with self.backend.connected and self.sample is not None and (0 &lt;= now_ns - self.sample.stamp_ns &lt;= self.max_age_ns) | — | Calling function or service transport | Audit.fresh |
| 78 |                 and 0 &lt;= now_ns - self.sample.stamp_ns &lt;= self.max_age_ns) | Statement or continuation | Contributes and 0 &lt;= now_ns - self.sample.stamp_ns &lt;= self.max_age_ns) to the enclosing expression or block | — | Adjacent lines | Audit.fresh |
| 79 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 80 |     def authorize_mock(self, now_ns): | Function declaration | Defines authorize_mock(self, now_ns); body runs on invocation | — | Caller or registered executor callback | Audit.authorize_mock |
| 81 |         self.authorized = bool(self.fresh(now_ns)) | Assignment | Updates self.authorized using bool(self.fresh(now_ns)) | — | bool, self.fresh | Audit.authorize_mock |
| 82 |         return self.authorized | Return | Exits with self.authorized | — | Calling function or service transport | Audit.authorize_mock |
| 83 |  | Blank line | Separates adjoining blocks | — | — | Audit |
| 84 |     def submit(self, velocity, stamp_ns, now_ns): | Function declaration | Defines submit(self, velocity, stamp_ns, now_ns); body runs on invocation | — | Caller or registered executor callback | Audit.submit |
| 85 |         velocity = tuple(velocity) | Assignment | Updates velocity using tuple(velocity) | — | tuple | Audit.submit |
| 86 |         if (not self.authorized or not self.fresh(now_ns) | Condition or loop | Evaluates not self.authorized or not self.fresh(now_ns) or (not 0 &lt; stamp_ns &lt;= now_ns) or (now_ns - stamp_ns &gt; self.max_age_ns) before executing the block | Predicate / bound test | Guarded body | Audit.submit |
| 87 |                 or not 0 &lt; stamp_ns &lt;= now_ns or now_ns - stamp_ns &gt; self.max_age_ns): | Statement or continuation | Contributes or not 0 &lt; stamp_ns &lt;= now_ns or now_ns - stamp_ns &gt; self.max_age_ns): to the enclosing expression or block | — | Adjacent lines | Audit.submit |
| 88 |             self.invalidate() | API call | Invokes self.invalidate with the configured arguments | — | self.invalidate | Audit.submit |
| 89 |             return "not authorized or stale" | Return | Exits with 'not authorized or stale' | — | Calling function or service transport | Audit.submit |
| 90 |         if (len(velocity) != 3 or not all(map(math.isfinite, velocity)) | Condition or loop | Evaluates len(velocity) != 3 or not all(map(math.isfinite, velocity)) or any((abs(v) &gt; limit for v, limit in zip(velocity, (0.15, 0.1, 0.25), strict=True))) before executing the block | Predicate / bound test | Guarded body | Audit.submit |
| 91 |                 or any(abs(v) &gt; limit for v, limit in zip(velocity, (.15, .10, .25), strict=True))): | API call | Invokes any with (abs(v) &gt; limit for v, limit in zip(velocity, (0.15, 0.1, 0.25), strict=True)) | — | any | Audit.submit |
| 92 |             self.invalidate() | API call | Invokes self.invalidate with the configured arguments | — | self.invalidate | Audit.submit |
| 93 |             return "invalid candidate" | Return | Exits with 'invalid candidate' | — | Calling function or service transport | Audit.submit |
| 94 |         if not self.backend.record(velocity): | Condition or loop | Evaluates not self.backend.record(velocity) before executing the block | Predicate / bound test | Guarded body | Audit.submit |
| 95 |             self.invalidate() | API call | Invokes self.invalidate with the configured arguments | — | self.invalidate | Audit.submit |
| 96 |             return "mock backend rejected" | Return | Exits with 'mock backend rejected' | — | Calling function or service transport | Audit.submit |
| 97 |         return "recorded in mock" | Return | Exits with 'recorded in mock' | — | Calling function or service transport | Audit.submit |
| 98 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 99 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 100 | def main(): | Function declaration | Defines main(); body runs on invocation | — | Caller or registered executor callback | main |
| 101 |     import rclpy | Import | Loads the module and binds names via import rclpy | — | Module dependency | main |
| 102 |     from geometry_msgs.msg import TwistStamped | Import | Loads the module and binds names via from geometry_msgs.msg import TwistStamped | — | Module dependency | main |
| 103 |     from rclpy.clock import Clock, ClockType | Import | Loads the module and binds names via from rclpy.clock import Clock, ClockType | — | Module dependency | main |
| 104 |     from rclpy.node import Node | Import | Loads the module and binds names via from rclpy.node import Node | — | Module dependency | main |
| 105 |     from rclpy.qos import qos_profile_sensor_data | Import | Loads the module and binds names via from rclpy.qos import qos_profile_sensor_data | — | Module dependency | main |
| 106 |     from sensor_msgs.msg import JointState | Import | Loads the module and binds names via from sensor_msgs.msg import JointState | — | Module dependency | main |
| 107 |     from std_msgs.msg import String | Import | Loads the module and binds names via from std_msgs.msg import String | — | Module dependency | main |
| 108 |     from std_srvs.srv import Trigger | Import | Loads the module and binds names via from std_srvs.srv import Trigger | — | Module dependency | main |
| 109 |  | Blank line | Separates adjoining blocks | — | — | main |
| 110 |     def stamp(header): | Function declaration | Defines stamp(header); body runs on invocation | — | Caller or registered executor callback | main.stamp |
| 111 |         return header.stamp.sec * 1_000_000_000 + header.stamp.nanosec | Return | Exits with header.stamp.sec * 1000000000 + header.stamp.nanosec | — | Calling function or service transport | main.stamp |
| 112 |  | Blank line | Separates adjoining blocks | — | — | main |
| 113 |     class MockAuditNode(Node): | Class declaration | Defines MockAuditNode and its scoped state/handlers | — | Node | main.MockAuditNode |
| 114 |         def __init__(self): | Function declaration | Defines __init__(self); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.__init__ |
| 115 |             super().__init__("sim2real_mock_audit") | API call | Invokes super().__init__ with 'sim2real_mock_audit' | — | super().__init__ | main.MockAuditNode.__init__ |
| 116 |             names = self.declare_parameter("expected_joints", ["fixture_joint"]).value | Assignment | Updates names using self.declare_parameter('expected_joints', ['fixture_joint']).value | — | self.declare_parameter | main.MockAuditNode.__init__ |
| 117 |             self.audit = Audit(names) | Assignment | Updates self.audit using Audit(names) | — | Audit | main.MockAuditNode.__init__ |
| 118 |             self.epoch = self.audit.reconnect() | Assignment | Updates self.epoch using self.audit.reconnect() | — | self.audit.reconnect | main.MockAuditNode.__init__ |
| 119 |             self.status = self.create_publisher(String, "~/status", 10) | Assignment | Updates self.status using self.create_publisher(String, '~/status', 10) | — | self.create_publisher | main.MockAuditNode.__init__ |
| 120 |             self.create_subscription(JointState, "~/fixture_joint_states", self.state, qos_profile_sensor_data) | API call | Registers a typed reader and its callback | — | self.create_subscription | main.MockAuditNode.__init__ |
| 121 |             self.create_subscription(TwistStamped, "~/fixture_candidate", self.candidate, 1) | API call | Registers a typed reader and its callback | — | self.create_subscription | main.MockAuditNode.__init__ |
| 122 |             self.create_service(Trigger, "~/authorize_mock", self.authorize) | API call | Registers a typed request/response | — | self.create_service | main.MockAuditNode.__init__ |
| 123 |             self.create_service(Trigger, "~/reset_mock", self.reset) | API call | Registers a typed request/response | — | self.create_service | main.MockAuditNode.__init__ |
| 124 |             self.steady = Clock(clock_type=ClockType.STEADY_TIME) | Assignment | Updates self.steady using Clock(clock_type=ClockType.STEADY_TIME) | — | Clock | main.MockAuditNode.__init__ |
| 125 |             self.last_receipt = None | Assignment | Updates self.last_receipt using None | — | Enclosing state | main.MockAuditNode.__init__ |
| 126 |             self.create_timer(.05, self.check_receipt, clock=self.steady) | API call | Adds a callback at the configured clock period | — | self.create_timer | main.MockAuditNode.__init__ |
| 127 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 128 |         def now_ns(self): | Function declaration | Defines now_ns(self); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.now_ns |
| 129 |             return self.get_clock().now().nanoseconds | Return | Exits with self.get_clock().now().nanoseconds | — | Calling function or service transport | main.MockAuditNode.now_ns |
| 130 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 131 |         def report(self, text): | Function declaration | Defines report(self, text); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.report |
| 132 |             self.status.publish(String(data=text)) | API call | Submits the populated message to the configured writer | — | self.status.publish | main.MockAuditNode.report |
| 133 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 134 |         def state(self, msg): | Function declaration | Defines state(self, msg); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.state |
| 135 |             if self.audit.observe(self.epoch, stamp(msg.header), msg.name, msg.position, self.now_ns()): | Condition or loop | Evaluates self.audit.observe(self.epoch, stamp(msg.header), msg.name, msg.position, self.now_ns()) before executing the block | Predicate / bound test | Guarded body | main.MockAuditNode.state |
| 136 |                 self.last_receipt = time.monotonic() | Assignment | Updates self.last_receipt using time.monotonic() | Record source or arrival time according to the named clock | time.monotonic | main.MockAuditNode.state |
| 137 |             else: | Statement or continuation | Contributes else: to the enclosing expression or block | — | Adjacent lines | main.MockAuditNode.state |
| 138 |                 self.report("fixture state rejected") | API call | Invokes self.report with 'fixture state rejected' | — | self.report | main.MockAuditNode.state |
| 139 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 140 |         def candidate(self, msg): | Function declaration | Defines candidate(self, msg); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.candidate |
| 141 |             t = msg.twist | Assignment | Updates t using msg.twist | — | Enclosing state | main.MockAuditNode.candidate |
| 142 |             self.report(self.audit.submit((t.linear.x, t.linear.y, t.angular.z), stamp(msg.header), self.now_ns())) | API call | Invokes self.report with self.audit.submit((t.linear.x, t.linear.y, t.angular.z), stamp(msg.header), self.now_ns()) | — | self.report | main.MockAuditNode.candidate |
| 143 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 144 |         def authorize(self, request, response): | Function declaration | Defines authorize(self, request, response); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.authorize |
| 145 |             response.success = self.audit.authorize_mock(self.now_ns()) | Assignment | Updates response.success using self.audit.authorize_mock(self.now_ns()) | — | self.audit.authorize_mock, self.now_ns | main.MockAuditNode.authorize |
| 146 |             response.message = "mock authorization only" if response.success else "fixture state unavailable" | Assignment | Updates response.message using 'mock authorization only' if response.success else 'fixture state unavailable' | — | Enclosing state | main.MockAuditNode.authorize |
| 147 |             return response | Return | Exits with response | — | Calling function or service transport | main.MockAuditNode.authorize |
| 148 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 149 |         def reset(self, request, response): | Function declaration | Defines reset(self, request, response); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.reset |
| 150 |             self.epoch = self.audit.reconnect() | Assignment | Updates self.epoch using self.audit.reconnect() | — | self.audit.reconnect | main.MockAuditNode.reset |
| 151 |             self.last_receipt = None | Assignment | Updates self.last_receipt using None | — | Enclosing state | main.MockAuditNode.reset |
| 152 |             response.success = True | Assignment | Updates response.success using True | — | Enclosing state | main.MockAuditNode.reset |
| 153 |             response.message = "mock reset; fresh fixture and authorization required" | Assignment | Updates response.message using 'mock reset; fresh fixture and authorization required' | — | Enclosing state | main.MockAuditNode.reset |
| 154 |             return response | Return | Exits with response | — | Calling function or service transport | main.MockAuditNode.reset |
| 155 |  | Blank line | Separates adjoining blocks | — | — | main.MockAuditNode |
| 156 |         def check_receipt(self): | Function declaration | Defines check_receipt(self); body runs on invocation | — | Caller or registered executor callback | main.MockAuditNode.check_receipt |
| 157 |             if self.last_receipt is not None and time.monotonic() - self.last_receipt &gt; .25: | Condition or loop | Evaluates self.last_receipt is not None and time.monotonic() - self.last_receipt &gt; 0.25 before executing the block | Predicate / bound test | Guarded body | main.MockAuditNode.check_receipt |
| 158 |                 self.audit.invalidate() | API call | Invokes self.audit.invalidate with the configured arguments | — | self.audit.invalidate | main.MockAuditNode.check_receipt |
| 159 |                 self.last_receipt = None | Assignment | Updates self.last_receipt using None | — | Enclosing state | main.MockAuditNode.check_receipt |
| 160 |                 self.report("fixture receive timeout") | API call | Invokes self.report with 'fixture receive timeout' | — | self.report | main.MockAuditNode.check_receipt |
| 161 |  | Blank line | Separates adjoining blocks | — | — | main |
| 162 |     with rclpy.init(): | Statement or continuation | Contributes with rclpy.init(): to the enclosing expression or block | — | Adjacent lines | main |
| 163 |         node = MockAuditNode() | Assignment | Updates node using MockAuditNode() | — | MockAuditNode | main |
| 164 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | main |
| 165 |             rclpy.spin(node) | API call | Invokes rclpy.spin with node | — | rclpy.spin | main |
| 166 |         except KeyboardInterrupt: | Statement or continuation | Contributes except KeyboardInterrupt: to the enclosing expression or block | — | Adjacent lines | main |
| 167 |             pass | Statement or continuation | Contributes pass to the enclosing expression or block | — | Adjacent lines | main |
| 168 |         finally: | Statement or continuation | Contributes finally: to the enclosing expression or block | — | Adjacent lines | main |
| 169 |             node.audit.invalidate() | API call | Invokes node.audit.invalidate with the configured arguments | — | node.audit.invalidate | main |
| 170 |             node.destroy_node() | API call | Invokes node.destroy_node with the configured arguments | — | node.destroy_node | main |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| JointSample | 8 |  | dataclass |
| MockBackend | 16 |  | field, self.accepted.append, tuple, deque |
| connect | 21 | self |  |
| disconnect | 24 | self |  |
| record | 27 | self, velocity | self.accepted.append, tuple |
| Audit | 35 |  | tuple, self.invalidate, self.backend.connect, self.backend.disconnect, dict, JointSample, bool, any, ValueError, MockBackend, zip, self.fresh, self.backend.record, len, type, set, all, map,  |
| __init__ | 36 | self, expected, max_age_ns=250000000, backend=None | tuple, any, ValueError, MockBackend, len, type, set, isinstance |
| reconnect | 48 | self | self.invalidate, self.backend.connect |
| invalidate | 55 | self | self.backend.disconnect |
| observe | 60 | self, epoch, stamp_ns, names, positions, now_ns | dict, tuple, JointSample, self.invalidate, zip, len, set, all, map |
| fresh | 76 | self, now_ns |  |
| authorize_mock | 80 | self, now_ns | bool, self.fresh |
| submit | 84 | self, velocity, stamp_ns, now_ns | tuple, self.invalidate, any, self.backend.record, self.fresh, len, all, map, abs, zip |
| main | 100 |  | rclpy.init, MockAuditNode, super().__init__, Audit, self.audit.reconnect, self.create_publisher, self.create_subscription, self.create_service, Clock, self.create_timer, self.status.publish, |
| stamp | 110 | header |  |
| MockAuditNode | 113 | Node | super().__init__, Audit, self.audit.reconnect, self.create_publisher, self.create_subscription, self.create_service, Clock, self.create_timer, self.status.publish, self.audit.observe, self.r |
| __init__ | 114 | self | super().__init__, Audit, self.audit.reconnect, self.create_publisher, self.create_subscription, self.create_service, Clock, self.create_timer, self.declare_parameter, super |
| now_ns | 128 | self | self.get_clock().now, self.get_clock |
| report | 131 | self, text | self.status.publish, String |
| state | 134 | self, msg | self.audit.observe, stamp, self.now_ns, time.monotonic, self.report |
| candidate | 140 | self, msg | self.report, self.audit.submit, stamp, self.now_ns |
| authorize | 144 | self, request, response | self.audit.authorize_mock, self.now_ns |
| reset | 149 | self, request, response | self.audit.reconnect |
| check_receipt | 156 | self | self.audit.invalidate, self.report, time.monotonic |
