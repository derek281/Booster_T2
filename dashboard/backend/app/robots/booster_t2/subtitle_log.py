"""Conversation log built from the robot's AI subtitle stream (read-only).

The Booster AI service publishes rt/ai_subtitle (booster_interface/Subtitle)
while it runs: recognized human speech (ASR) and the robot's own replies,
with ``user_id == "BoosterRobot"`` marking robot text. Text arrives in
chunks; a chunk that is not yet ``definite`` is refined by the next chunk
from the same speaker in the same round, so it replaces the open entry
instead of adding a new line.

Thread-safe: the ROS executor thread appends, the API thread reads.
"""

from __future__ import annotations

import threading
import time
from collections import deque
from dataclasses import dataclass, replace
from typing import Any, Optional

ROBOT_USER_ID = "BoosterRobot"


@dataclass(frozen=True)
class SubtitleEntry:
    seq: int
    text: str
    from_robot: bool
    user_id: str
    language: str
    round_id: int
    definite: bool
    first_wall_ms: float
    last_wall_ms: float


class SubtitleLog:
    def __init__(self, capacity: int = 200) -> None:
        self._lock = threading.Lock()
        self._entries: deque[SubtitleEntry] = deque(maxlen=capacity)
        self._seq = 0
        self._messages = 0
        self._last_mono: Optional[float] = None

    def add(self, data: dict[str, Any], wall_ms: Optional[float] = None) -> None:
        text = str(data.get("text") or "").strip()
        if not text:
            return
        wall = wall_ms if wall_ms is not None else time.time() * 1000.0
        user = str(data.get("user_id") or "")
        round_id = int(data.get("round_id") or 0)
        definite = bool(data.get("definite"))
        with self._lock:
            self._messages += 1
            self._last_mono = time.monotonic()
            open_entry = next(
                (
                    e
                    for e in reversed(self._entries)
                    if e.user_id == user and e.round_id == round_id and not e.definite
                ),
                None,
            )
            if open_entry is not None:
                idx = self._entries.index(open_entry)
                self._entries[idx] = replace(open_entry, text=text, definite=definite, last_wall_ms=wall)
                return
            self._seq += 1
            self._entries.append(
                SubtitleEntry(
                    seq=self._seq,
                    text=text,
                    from_robot=user == ROBOT_USER_ID,
                    user_id=user,
                    language=str(data.get("language") or ""),
                    round_id=round_id,
                    definite=definite,
                    first_wall_ms=wall,
                    last_wall_ms=wall,
                )
            )

    def entries(self, limit: int = 100) -> list[SubtitleEntry]:
        with self._lock:
            return list(self._entries)[-limit:]

    def stats(self) -> tuple[int, Optional[float]]:
        """(messages received, seconds since the last one or None)."""
        with self._lock:
            age = None if self._last_mono is None else time.monotonic() - self._last_mono
            return self._messages, age
