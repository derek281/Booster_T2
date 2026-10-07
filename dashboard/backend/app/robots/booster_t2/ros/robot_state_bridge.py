"""Read-only subscriptions to the robot's own state topics.

The Booster SDK on the robot publishes rt/low_state, rt/robot_states, ...
with booster_interface types, which ROS 2 sees as /low_state, ... . Each
callback counts every message (for the receive rate) but converts and caches
at most `summary_hz` times per second, so a ~500 Hz low_state stream costs
little Python time.

Never subscribes to or publishes LowCmd / MotorCmd / joint control topics.
"""

from __future__ import annotations

import json
import time
from typing import Any, Callable

from app.config.settings import RobotTopicNames
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.booster_t2.ros.topic_cache import TopicCache
from app.robots.booster_t2.subtitle_log import SubtitleLog

RATE_WINDOW_S = 1.0


class _Throttle:
    def __init__(self, topic: str, cache: TopicCache, convert: Callable[[Any], dict], period_s: float) -> None:
        self.topic = topic
        self.cache = cache
        self.convert = convert
        self.period_s = period_s
        self.last_emit = 0.0
        self.window_start = time.monotonic()
        self.window_count = 0
        self.rate_hz: float | None = None

    def __call__(self, msg: Any) -> None:
        now = time.monotonic()
        self.window_count += 1
        elapsed = now - self.window_start
        if elapsed >= RATE_WINDOW_S:
            self.rate_hz = self.window_count / elapsed
            self.window_start, self.window_count = now, 0
        if now - self.last_emit < self.period_s:
            return
        self.last_emit = now
        try:
            data = self.convert(msg)
        except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor
            data = {"error": f"conversion failed: {exc}"}
        data["rx_rate_hz"] = round(self.rate_hz, 1) if self.rate_hz is not None else None
        self.cache.put(self.topic, json.dumps(data))


class RobotStateBridge:
    def __init__(
        self,
        node: Any,
        cache: TopicCache,
        topics: RobotTopicNames,
        summary_hz: float,
        subtitles: SubtitleLog | None = None,
    ) -> None:
        # Imported lazily: requires ros2_ws/install/setup.bash (booster_interface).
        from booster_interface.msg import FallDownState, LowState, Odometer, RobotStatesMsg, Subtitle
        from rclpy.qos import QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
        from sensor_msgs.msg import BatteryState

        period = 1.0 / summary_hz
        specs = (
            (LowState, topics.low_state, conv.low_state_to_dict),
            (RobotStatesMsg, topics.robot_states, conv.robot_states_to_dict),
            (Odometer, topics.odometer, conv.odometer_to_dict),
            (FallDownState, topics.fall_down, conv.fall_down_to_dict),
            # The SDK's rt/battery_state, republished by booster_t2_actions_node.
            (BatteryState, topics.battery, conv.battery_to_dict),
        )
        # Sensor-data QoS (best effort) matches both reliable and best-effort publishers.
        self._subscriptions = [
            node.create_subscription(msg_type, topic, _Throttle(topic, cache, fn, period), qos_profile_sensor_data)
            for msg_type, topic, fn in specs
        ]
        if subtitles is not None:
            # Every subtitle chunk matters (no throttling); best effort with a
            # deeper queue matches both reliable and best-effort publishers.
            qos = QoSProfile(depth=50, reliability=ReliabilityPolicy.BEST_EFFORT)

            def on_subtitle(msg: Any) -> None:
                try:
                    subtitles.add(conv.subtitle_to_dict(msg))
                except Exception:  # noqa: BLE001 - malformed message must not kill the executor
                    pass

            self._subscriptions.append(node.create_subscription(Subtitle, topics.ai_subtitle, on_subtitle, qos))
