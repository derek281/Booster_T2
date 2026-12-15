"""Sweep the simulated head and hand synchronized observations to SLAM."""

import math
import time

import rclpy
from rclpy.clock import Clock, ClockType
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import CameraInfo, Image, JointState
from std_msgs.msg import Float64, String
from std_srvs.srv import Trigger


class Scan(Node):
    def __init__(self):
        super().__init__("simulated_stationary_scan")
        self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
        if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
            raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
        self.yaw = None
        self.frames = {}
        self.index = None
        self.settled = None
        self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1)
        self.status = self.create_publisher(String, "/auto_scan/status", 10)
        self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data)
        for kind, suffix in [(Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")]:
            self.create_subscription(kind, f"/boostercamera/head/{suffix}",
                                     lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data)
        self.create_service(Trigger, "/auto_scan/start", self.start)
        self.create_service(Trigger, "/auto_scan/cancel", self.cancel)
        self.steady = Clock(clock_type=ClockType.STEADY_TIME)
        self.create_timer(.1, self.tick, clock=self.steady)

    def camera(self, msg, key):
        self.frames[key] = (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9)

    def joints(self, msg):
        if "aa_head_yaw_joint" in msg.name:
            index = msg.name.index("aa_head_yaw_joint")
            if index < len(msg.position) and math.isfinite(msg.position[index]):
                self.yaw = (time.monotonic(), msg.position[index])

    def sensors_ready(self, now):
        if self.yaw is None or now - self.yaw[0] > 1 or len(self.frames) != 3:
            return False
        received, stamps = zip(*self.frames.values())
        return now - min(received) < 1 and min(stamps) > 0 and max(stamps) - min(stamps) < .25

    def start(self, _, response):
        if self.index is not None or not self.sensors_ready(time.monotonic()):
            response.message = "Wait for simulated head feedback and RGB-D before starting"
            return response
        self.index = 0
        self.begin()
        response.success = True
        response.message = "Simulated stationary scan started"
        return response

    def begin(self):
        self.deadline = time.monotonic() + 8
        self.settled = None
        self.yaw_pub.publish(Float64(data=self.angles[self.index]))
        self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}"))

    def end(self, status):
        self.index = None
        self.yaw_pub.publish(Float64(data=0.))
        self.status.publish(String(data=status))

    def cancel(self, _, response):
        if self.index is not None:
            self.end("CANCELLED")
        response.success = True
        response.message = "Scan cancelled"
        return response

    def tick(self):
        if self.index is None:
            return
        now = time.monotonic()
        if now > self.deadline or not self.sensors_ready(now):
            self.end("FAULT: simulated head or RGB-D feedback unavailable")
        elif abs(self.yaw[1] - self.angles[self.index]) < .06:
            if self.settled is None:
                self.settled = now
            elif now - self.settled > 1.25 and all(received > self.settled for received, _ in self.frames.values()):
                self.index += 1
                if self.index == len(self.angles):
                    self.end("COMPLETED")
                else:
                    self.begin()
        else:
            self.settled = None


def main():
    with rclpy.init():
        node = Scan()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
