"""Read only project-owned exploration and simulated scan outputs."""

from __future__ import annotations

import json
import math
import threading
import time

from geometry_msgs.msg import PointStamped
from nav_msgs.msg import Path
from rclpy.qos import DurabilityPolicy, QoSProfile, qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool, Float64, String


class ExplorationBridge:
    FRESHNESS_S = 4.0

    def __init__(self, node, *, simulated: bool, control: bool = False) -> None:
        self._node = node
        self._lock = threading.Lock()
        self._samples: dict[str, tuple[object, float]] = {}
        self._simulated = simulated
        self._publishers: set[str] = set()
        self._topics: dict[str, str] = {}
        self._subscribe(node, String, "ocr", "/ocr/results", self._ocr, 10)
        if simulated:
            self._subscribe(node, String, "scan", "/auto_scan/status", lambda m: m.data, 10)
            self._subscribe(node, JointState, "joints", "/booster_t2/gazebo/joint_states",
                            self._joints, qos_profile_sensor_data)
        else:
            retained = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
            prefix = "/booster_t2/autonomy"
            self._subscribe(node, String, "status", f"{prefix}/status", lambda m: m.data, retained)
            self._subscribe(node, Float64, "coverage_m2", f"{prefix}/observed_area_m2",
                            lambda m: m.data if math.isfinite(m.data) and m.data >= 0 else None, retained)
            self._subscribe(node, Path, "route", f"{prefix}/path", self._path, retained)

        self._goal = self._permit = None
        if not simulated:
            prefix = "/booster_t2/dashboard_navigation"
            self._subscribe(node, String, "dashboard_navigation", f"{prefix}/state", lambda m: json.loads(m.data), 1)
            if control:
                self._goal = node.create_publisher(PointStamped, f"{prefix}/goal", 1)
                self._permit = node.create_publisher(Bool, f"{prefix}/permit", 1)

    def dashboard_navigation(self):
        with self._lock:
            sample = self._samples.get("dashboard_navigation")
        if sample is None or time.monotonic() - sample[1] > 1:
            return None
        return sample[0]

    def dashboard_command(self, *, target=None, held=None):
        if self._goal is None or not self._goal.get_subscription_count():
            return False
        if target is not None:
            msg = PointStamped()
            msg.header.frame_id = "map"
            msg.point.x, msg.point.y = target
            self._goal.publish(msg)
        else:
            self._permit.publish(Bool(data=held))
        return True

    def _subscribe(self, node, msg_type, key, topic, convert, qos) -> None:
        self._topics[key] = topic

        def receive(message):
            try:
                value = convert(message)
            except ValueError:
                return
            with self._lock:
                self._samples[key] = (value, time.monotonic())

        node.create_subscription(msg_type, topic, receive, qos)

    @staticmethod
    def _path(message):
        if message.header.frame_id != "map":
            return None
        points = [[p.pose.position.x, p.pose.position.y] for p in message.poses[:4096]]
        return points if all(math.isfinite(axis) for point in points for axis in point) else None

    @staticmethod
    def _ocr(message):
        if len(message.data) > 262144:
            return None
        try:
            record = json.loads(message.data)
        except ValueError:
            return None
        detections = record.get("detections") if isinstance(record, dict) else None
        if not isinstance(detections, list):
            return None
        results = []
        for item in detections[:100]:
            if not isinstance(item, dict):
                continue
            text, confidence = item.get("text"), item.get("confidence")
            if isinstance(text, str) and isinstance(confidence, (int, float)) and 0 <= confidence <= 1:
                results.append({"text": text[:512], "confidence": confidence})
        return results

    @staticmethod
    def _joints(message):
        return [{"name": name, "position_rad": value}
                for name, value in zip(message.name[:128], message.position[:128])
                if math.isfinite(value)]

    def refresh_publishers(self) -> None:
        live = {key for key, topic in self._topics.items() if self._node.count_publishers(topic)}
        with self._lock:
            for key in self._publishers - live:
                self._samples.pop(key, None)
            self._publishers = live

    def snapshot(self, *, ocr: bool = False) -> dict:
        now = time.monotonic()
        with self._lock:
            samples = dict(self._samples)
            live = self._publishers.copy()

        def value(key, *, continuous=False):
            sample = samples.get(key)
            if key not in live or sample is None:
                return None
            data, at = sample
            return None if continuous and now - at > self.FRESHNESS_S else data

        if ocr:
            return {"connected": "ocr" in live, "detections": value("ocr", continuous=True)}
        return {
            "source": "simulation_ros" if self._simulated else "ros",
            "connected": bool((samples.keys() & live) - {"ocr"}),
            "status": value("status"),
            "coverage_m2": value("coverage_m2", continuous=True),
            "path": value("route"),
            "scan": value("scan"),
            "joints": value("joints", continuous=True),
        }
