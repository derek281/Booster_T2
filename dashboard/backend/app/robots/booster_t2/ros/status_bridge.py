"""Subscribes to the bridge/teleop status topics and fills the TopicCache.

Callbacks only store the raw payload; translation into API models happens in
``app.robots.booster_t2.translator`` so a malformed message can never crash the
executor thread.
"""

from __future__ import annotations

from typing import Any

from app.config.settings import TopicNames
from app.robots.booster_t2.ros.topic_cache import TopicCache


class StatusBridge:
    def __init__(self, node: Any, cache: TopicCache, topics: TopicNames) -> None:
        from std_msgs.msg import String  # imported lazily: ROS mode only

        self._cache = cache
        self._subscriptions = [
            node.create_subscription(
                String, topic, self._make_callback(topic), 10
            )
            for topic in (
                topics.bridge_status,
                topics.bridge_capabilities,
                topics.teleop_status,
            )
        ]

    def _make_callback(self, topic: str):
        def _callback(msg: Any) -> None:
            self._cache.put(topic, msg.data)

        return _callback
