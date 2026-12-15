"""Record simulation feedback and preview observations beside live shadow feedback."""

import json
import math
from pathlib import Path
import time

import rclpy
from rclpy.clock import Clock, ClockType
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import String
from std_srvs.srv import Trigger

from .motion_file import save, validate


class Capture(Node):
    def __init__(self):
        super().__init__("sim2real_motion_capture")
        self.mode = self.declare_parameter("mode", "SIM").value
        if self.mode not in ("SIM", "SHADOW", "REAL"):
            raise ValueError("Select SIM, SHADOW, or REAL")
        self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()
        self.declare_parameter("preview_file", "")
        self.last_comparison = 0.0
        self.latest = None
        self.recording = None
        self.preview = []
        self.preview_origin = 0
        self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value,
                                 self.observe, qos_profile_sensor_data)
        self.status = self.create_publisher(String, "/sim2real/motion_status", 10)
        self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10)
        for name, handler in (("start_recording", self.start), ("save_recording", self.finish),
                              ("preview", self.load), ("cancel", self.cancel)):
            self.create_service(Trigger, f"/sim2real/{name}", handler)
        self.steady = Clock(clock_type=ClockType.STEADY_TIME)
        self.create_timer(.02, self.tick, clock=self.steady)

    def observe(self, msg):
        stamp = msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec
        if (stamp <= 0 or not msg.name or len(msg.position) != len(msg.name)
                or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))):
            return
        self.latest = (msg, time.monotonic())
        if self.recording is None:
            return
        if msg.name != self.recording["joints"] or len(self.recording["samples"]) >= 30000:
            self.recording = None
            self.status.publish(String(data="Recording cancelled after joint layout change or sample limit"))
            return
        samples = self.recording["samples"]
        if not samples or stamp > samples[-1]["time_ns"]:
            samples.append({"time_ns": stamp, "positions": list(msg.position), "velocities": list(msg.velocity)})

    def start(self, _, response):
        if self.mode != "SIM" or self.recording is not None or not self.latest or time.monotonic() - self.latest[1] > 1:
            response.message = "Recording requires SIM mode and fresh joint feedback"
            return response
        msg = self.latest[0]
        self.recording = {"schema": 1, "model": "Booster T2", "type": "observed_joint_states",
                          "units": {"angular": "rad", "angular_velocity": "rad/s"},
                          "hardware_execution": "unsupported", "frame": msg.header.frame_id,
                          "joints": list(msg.name), "samples": []}
        response.success = True
        response.message = "Recording simulation observations"
        return response

    def finish(self, _, response):
        if self.recording is None:
            response.message = "No recording"
            return response
        try:
            response.message = str(save(self.directory, f"sim-{time.time_ns()}", self.recording))
        except (OSError, ValueError) as error:
            response.message = str(error)
            return response
        self.recording = None
        response.success = True
        return response

    def load(self, _, response):
        try:
            if self.mode != "SIM" and (not self.latest or time.monotonic() - self.latest[1] > 1):
                raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL")
            expected = None if self.mode == "SIM" else self.latest[0].name
            path = Path(self.get_parameter("preview_file").value).expanduser()
            if path.stat().st_size > 64_000_000:
                raise ValueError("Motion file exceeds 64 MB")
            motion = validate(json.loads(path.read_text()), expected)
        except (OSError, ValueError, KeyError, TypeError) as error:
            response.message = str(error)
            return response
        self.preview = list(reversed(motion["samples"]))
        self.preview_names = motion["joints"]
        self.preview_origin = time.monotonic_ns() - self.preview[-1]["time_ns"]
        response.success = True
        response.message = "Publishing visualization-only joint preview"
        return response

    def tick(self):
        if self.preview and self.mode != "SIM":
            actual, received = self.latest
            if time.monotonic() - received > 1 or actual.name != self.preview_names:
                self.preview.clear()
                self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed"))

        sample = None
        stamp = time.monotonic_ns() - self.preview_origin
        while self.preview and self.preview[-1]["time_ns"] <= stamp:
            sample = self.preview.pop()
        if sample:
            msg = JointState(name=self.preview_names, position=sample["positions"], velocity=sample["velocities"])
            msg.header.stamp = self.get_clock().now().to_msg()
            self.view.publish(msg)
            now = time.monotonic()
            if self.mode != "SIM" and now - self.last_comparison >= .5:
                error = max(abs(a - b) for a, b in zip(sample["positions"], actual.position, strict=True))
                self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad"))
                self.last_comparison = now

    def cancel(self, _, response):
        self.recording = None
        self.preview.clear()
        response.success = True
        response.message = "Cancelled mapping-independent motion recording and preview"
        return response


def main():
    with rclpy.init():
        node = Capture()
        try:
            rclpy.spin(node)
        except (KeyboardInterrupt, ExternalShutdownException):
            pass
        finally:
            node.destroy_node()
