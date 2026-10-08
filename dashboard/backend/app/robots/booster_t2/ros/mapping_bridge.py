"""Read-only subscriptions to the mapping launch's outputs (Navigation page).

Two topics, both small or rare: the T2 mapping node's status JSON (2 Hz) and
RTAB-Map's 2D occupancy grid (at most once a second, latched). Nothing is
published; with mapping stopped there are no publishers and nothing arrives.
"""

from __future__ import annotations

import math
from typing import Any

from app.services.mapping_store import MappingStore

NAMESPACE = "/booster_t2/mapping"  # mapping/t2_rtabmap.launch.py
STATUS_TOPIC = f"{NAMESPACE}/status"
MAP_TOPIC = f"{NAMESPACE}/map"


class MappingBridge:
    def __init__(self, node: Any, store: MappingStore) -> None:
        # Imported lazily: requires a sourced ROS 2 environment.
        from nav_msgs.msg import OccupancyGrid
        from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
        from std_msgs.msg import String

        self._store = store
        latched = QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self._subscriptions = [
            node.create_subscription(String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1),
            node.create_subscription(OccupancyGrid, MAP_TOPIC, self._on_grid, latched),
        ]

    def _on_grid(self, msg: Any) -> None:
        info = msg.info
        q = info.origin.orientation
        # RTAB-Map's grid is axis-aligned; a rotated origin is not drawn (and never guessed).
        if abs(2.0 * math.atan2(q.z, q.w)) > 1e-3 or abs(q.x) > 1e-3 or abs(q.y) > 1e-3:
            return
        try:
            self._store.put_grid(int(info.width), int(info.height), float(info.resolution),
                                 float(info.origin.position.x), float(info.origin.position.y), bytes(msg.data))
        except ValueError:
            pass  # a malformed grid must not stop the executor
