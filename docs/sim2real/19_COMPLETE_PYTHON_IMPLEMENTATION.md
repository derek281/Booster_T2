# Proposed Python implementation

The proposed file is `Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/mock_audit.py`. It is a simulation-only audit adapter. It records only bounded candidate velocity requests in memory, has no SDK import and creates no velocity publisher. The top-level pure Python classes are usable without ROS. The ROS wrapper accepts **explicitly remapped fixture topics**. It is not intended for the physical command graph.

## Proposed source

```python
from collections import deque
from dataclasses import dataclass, field
import math
import time


@dataclass(frozen=True)
class JointSample:
    epoch: int
    stamp_ns: int
    names: tuple[str, ...]
    positions: tuple[float, ...]


@dataclass
class MockBackend:
    connected: bool = False
    fail_next: bool = False
    accepted: deque = field(default_factory=lambda: deque(maxlen=128))

    def connect(self):
        self.connected = True

    def disconnect(self):
        self.connected = False

    def record(self, velocity):
        if not self.connected or self.fail_next:
            self.fail_next = False
            return False
        self.accepted.append(tuple(velocity))
        return True


class Audit:
    def __init__(self, expected, max_age_ns=250_000_000, backend=None):
        self.expected = tuple(expected)
        if (not self.expected or any(not isinstance(name, str) or not name for name in self.expected)
                or len(self.expected) != len(set(self.expected)) or type(max_age_ns) is not int or max_age_ns <= 0):
            raise ValueError("Specify unique calibrated joint names and a positive age")
        self.max_age_ns = max_age_ns
        self.backend = backend if backend is not None else MockBackend()
        self.epoch = 0
        self.authorized = False
        self.sample = None
        self.last_stamp = -1

    def reconnect(self):
        self.invalidate()
        self.backend.connect()
        self.epoch += 1
        self.last_stamp = -1
        return self.epoch

    def invalidate(self):
        self.authorized = False
        self.sample = None
        self.backend.disconnect()

    def observe(self, epoch, stamp_ns, names, positions, now_ns):
        if epoch != self.epoch or not self.backend.connected:
            return False
        names, positions = tuple(names), tuple(positions)
        if (len(names) != len(positions) or len(set(names)) != len(names)
                or set(names) != set(self.expected) or not all(map(math.isfinite, positions))
                or not 0 < stamp_ns <= now_ns or now_ns - stamp_ns > self.max_age_ns
                or stamp_ns <= self.last_stamp):
            self.invalidate()
            return False
        by_name = dict(zip(names, positions, strict=True))
        ordered = tuple(by_name[name] for name in self.expected)
        self.sample = JointSample(epoch, stamp_ns, self.expected, ordered)
        self.last_stamp = stamp_ns
        return True

    def fresh(self, now_ns):
        return (self.backend.connected and self.sample is not None
                and 0 <= now_ns - self.sample.stamp_ns <= self.max_age_ns)

    def authorize_mock(self, now_ns):
        self.authorized = bool(self.fresh(now_ns))
        return self.authorized

    def submit(self, velocity, stamp_ns, now_ns):
        velocity = tuple(velocity)
        if (not self.authorized or not self.fresh(now_ns)
                or not 0 < stamp_ns <= now_ns or now_ns - stamp_ns > self.max_age_ns):
            self.invalidate()
            return "not authorized or stale"
        if (len(velocity) != 3 or not all(map(math.isfinite, velocity))
                or any(abs(v) > limit for v, limit in zip(velocity, (.15, .10, .25), strict=True))):
            self.invalidate()
            return "invalid candidate"
        if not self.backend.record(velocity):
            self.invalidate()
            return "mock backend rejected"
        return "recorded in mock"


def main():
    import rclpy
    from geometry_msgs.msg import TwistStamped
    from rclpy.clock import Clock, ClockType
    from rclpy.node import Node
    from rclpy.qos import qos_profile_sensor_data
    from sensor_msgs.msg import JointState
    from std_msgs.msg import String
    from std_srvs.srv import Trigger

    def stamp(header):
        return header.stamp.sec * 1_000_000_000 + header.stamp.nanosec

    class MockAuditNode(Node):
        def __init__(self):
            super().__init__("sim2real_mock_audit")
            names = self.declare_parameter("expected_joints", ["fixture_joint"]).value
            self.audit = Audit(names)
            self.epoch = self.audit.reconnect()
            self.status = self.create_publisher(String, "~/status", 10)
            self.create_subscription(JointState, "~/fixture_joint_states", self.state, qos_profile_sensor_data)
            self.create_subscription(TwistStamped, "~/fixture_candidate", self.candidate, 1)
            self.create_service(Trigger, "~/authorize_mock", self.authorize)
            self.create_service(Trigger, "~/reset_mock", self.reset)
            self.steady = Clock(clock_type=ClockType.STEADY_TIME)
            self.last_receipt = None
            self.create_timer(.05, self.check_receipt, clock=self.steady)

        def now_ns(self):
            return self.get_clock().now().nanoseconds

        def report(self, text):
            self.status.publish(String(data=text))

        def state(self, msg):
            if self.audit.observe(self.epoch, stamp(msg.header), msg.name, msg.position, self.now_ns()):
                self.last_receipt = time.monotonic()
            else:
                self.report("fixture state rejected")

        def candidate(self, msg):
            t = msg.twist
            self.report(self.audit.submit((t.linear.x, t.linear.y, t.angular.z), stamp(msg.header), self.now_ns()))

        def authorize(self, request, response):
            response.success = self.audit.authorize_mock(self.now_ns())
            response.message = "mock authorization only" if response.success else "fixture state unavailable"
            return response

        def reset(self, request, response):
            self.epoch = self.audit.reconnect()
            self.last_receipt = None
            response.success = True
            response.message = "mock reset; fresh fixture and authorization required"
            return response

        def check_receipt(self):
            if self.last_receipt is not None and time.monotonic() - self.last_receipt > .25:
                self.audit.invalidate()
                self.last_receipt = None
                self.report("fixture receive timeout")

    with rclpy.init():
        node = MockAuditNode()
        try:
            rclpy.spin(node)
        except KeyboardInterrupt:
            pass
        finally:
            node.audit.invalidate()
            node.destroy_node()
```

## Explanation by block

| Block | Inputs and computation | Execution and output |
| --- | --- | --- |
| Imports and data classes | A frozen sample stores epoch, source stamp, mapped names and radians. deque limits retained mock records. | Module import creates types only. There are no devices or ROS publishers in the pure core. |
| MockBackend | Connect/disconnect set a local Boolean. record returns failure on disconnection or a consumed failure injection. | Successful requests enter an in-memory ring buffer. No SDK call happens. |
| Audit constructor | Ordered unique names define the expected input layout. The age budget is integer nanoseconds. Fixture velocity limits below are examples, not a measured T2 envelope. | Starts disconnected, unauthorized, with no accepted sample. |
| Reconnect and invalidate | Reset drops sample and permission. Reconnect increments the generation before future callbacks can add samples. | Pending packets from an older generation are rejected at the pure API. The ROS wrapper has one local generation and still relies on header age; it cannot authenticate a publisher. |
| Observe | Checks name sets and lengths, finite positions, shared-clock age and strictly increasing headers. Dictionary lookup maps incoming order into configuration order. | Invalid samples revoke the mock session. Fresh samples become immutable snapshots. Axis or offset conversion needs the calibrated profile described in the mapping guide, and is not assumed here. |
| Authorize and submit | Requires a fresh sample, a fresh candidate timestamp, finite forward/lateral/yaw values and per-axis bounds. | Writes to the mock or invalidates on any failure. These bounds are mock examples and do not certify locomotion. |
| ROS adapter initialization | Reads expected joint names and subscribes to fixture JointState and TwistStamped using distinct private topics. | Registers mock authorization/reset Trigger services, a status writer and a steady-time timer. It has no velocity output writer. |
| Header and clock | Source age compares timestamps in the selected ROS time domain. Receipt timeout separately uses monotonic elapsed time. | A paused simulator may leave ROS time frozen, but incoming fixture silence is checked against monotonic time. |
| Callback handling | State feeds validation; candidate extracts only the three modeled planar components; Trigger updates only local mock permission. | Results go to a diagnostic string. Never remap an actuator command topic into a fixture session on a live robot graph. |
| Shutdown | Process exit invalidates the mock backend and destroys the node. | There is no physical stop operation in this class. |

The ROS fixture uses source stamps from its selected clock. A real implementation would additionally require transport-derived identity, explicit source-bound ownership and an independent hardware stop. See the [mock tests](23_MOCK_SDK_TESTING_GUIDE.md) and [proposed launch/diffs](21_LAUNCH_AND_CONFIGURATION_GUIDE.md).
