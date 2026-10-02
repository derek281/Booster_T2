"""Thread-safe cache of the latest raw message per topic.

Written from the rclpy executor thread (or the mock feed), read from the
FastAPI event loop. Stores both a monotonic receive time (for age/stale
computation) and a wall-clock time (for display).
"""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class CachedMessage:
    raw: str
    received_mono: float
    received_wall_ms: float
    count: int
    rate_hz: Optional[float]


class TopicCache:
    # Exponential moving average weight for the message-rate estimate.
    _RATE_ALPHA = 0.2

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._entries: dict[str, CachedMessage] = {}

    def put(self, topic: str, raw: str) -> None:
        now_mono = time.monotonic()
        now_wall_ms = time.time() * 1000.0
        with self._lock:
            previous = self._entries.get(topic)
            rate: Optional[float] = None
            count = 1
            if previous is not None:
                count = previous.count + 1
                dt = now_mono - previous.received_mono
                if dt > 0:
                    instant = 1.0 / dt
                    rate = (
                        instant
                        if previous.rate_hz is None
                        else (1 - self._RATE_ALPHA) * previous.rate_hz
                        + self._RATE_ALPHA * instant
                    )
            self._entries[topic] = CachedMessage(
                raw=raw,
                received_mono=now_mono,
                received_wall_ms=now_wall_ms,
                count=count,
                rate_hz=rate,
            )

    def get(self, topic: str) -> Optional[CachedMessage]:
        with self._lock:
            return self._entries.get(topic)

    def clear(self) -> None:
        with self._lock:
            self._entries.clear()
