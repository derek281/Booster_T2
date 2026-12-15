"""Check the actual input topics without republishing data or claiming native names."""

import time

from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import CameraInfo, Image
from tf2_ros import Buffer, TransformException, TransformListener


class InputMonitor(Node):
    def __init__(self):
        super().__init__("booster_input_monitor")
        defaults = {
            "rgb": (Image, "/boostercamera/head/rgb"),
            "depth": (Image, "/boostercamera/head/depth"),
            "camera_info": (CameraInfo, "/boostercamera/head/rgb/camera_info"),
        }
        self.topics = {}
        self.recent = {}
        self.last_summary = ""
        self.base = self.declare_parameter("base_frame", "base_footprint").value
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)
        for key, (kind, default) in defaults.items():
            topic = self.declare_parameter(f"{key}_topic", default).value
            self.topics[key] = topic
            self.create_subscription(kind, topic, lambda msg, key=key: self.receive(key, msg),
                                     qos_profile_sensor_data)
        self.publisher = self.create_publisher(DiagnosticArray, "/booster/common/diagnostics", 10)
        # Continue diagnosing a missing /clock in SIM.
        from rclpy.clock import Clock, ClockType
        self.timer_clock = Clock(clock_type=ClockType.STEADY_TIME)
        self.create_timer(1.0, self.report, clock=self.timer_clock)

    def receive(self, key, msg):
        stamp = Time.from_msg(msg.header.stamp).nanoseconds
        valid = stamp > 0 and bool(msg.header.frame_id) and msg.width > 0 and msg.height > 0
        if key == "camera_info":
            valid = valid and msg.k[0] > 0 and msg.k[4] > 0
        else:
            valid = valid and bool(msg.data)
        self.recent[key] = time.monotonic(), stamp, msg.header.frame_id, valid

    def report(self):
        now = time.monotonic()
        statuses = []
        for key, topic in self.topics.items():
            sample = self.recent.get(key)
            if self.count_publishers(topic) == 0:
                message = "No publisher discovered"
            elif sample is None:
                message = "Publisher present, no samples received"
            elif now - sample[0] > 2:
                message = "Samples stopped"
            elif not sample[3]:
                message = "Invalid stamp, frame, or payload"
            else:
                message = "Receiving"
            statuses.append(DiagnosticStatus(name=f"RGB-D {key}", message=message,
                                             level=DiagnosticStatus.OK if message == "Receiving" else DiagnosticStatus.WARN,
                                             values=[KeyValue(key="topic", value=topic)]))
        problems = [f"{s.name}: {s.message}" for s in statuses if s.level != DiagnosticStatus.OK]
        if not problems:
            stamps = [sample[1] for sample in self.recent.values()]
            if max(stamps) - min(stamps) > 250_000_000:
                problems.append("Latest RGB-D stamps differ by more than 250 ms")
            camera = self.recent["rgb"][2]
            try:
                self.buffer.lookup_transform(self.base, camera, Time())
            except TransformException:
                problems.append(f"Waiting for TF {self.base} → {camera}")
        summary = "; ".join(problems) or "RGB-D inputs and camera TF present"
        statuses.append(DiagnosticStatus(name="RGB-D readiness", message=summary,
                                         level=DiagnosticStatus.WARN if problems else DiagnosticStatus.OK))
        self.publisher.publish(DiagnosticArray(status=statuses))
        if summary != self.last_summary:
            self.get_logger().info(summary)
            self.last_summary = summary


def main():
    with rclpy.init():
        node = InputMonitor()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
