"""Booster T2 recordings for the common replay (Stage 29): the Section 30 telemetry JSONL.

The Booster core's ``TelemetryLogger`` writes one JSON object per line to
``logs/telemetry/telemetry.jsonl`` (rotated files beside it):
``{"timestamp_ns", "sequence", "source", "payload": {...}}``. The file names no
session or robot (Section 31 ``ReplayArtifact``: both optional), so sessions in
this root belong to the Booster T2 and are named after their file. The C++
replay framework is not used or changed: this only maps a line to a common
frame (``source`` → stream). Reading never touches the robot or its runtime.
"""

from __future__ import annotations

from typing import Any

from app.replay.source import FrameError, unsigned

SECTION30_KEYS = {"timestamp_ns", "sequence", "source", "payload"}


def section30_frame(obj: dict[str, Any]) -> tuple[int, int, str, dict[str, Any]]:
    missing = SECTION30_KEYS - set(obj)
    if missing:
        raise FrameError(f"missing Section 30 fields {sorted(missing)}")
    source = obj["source"]
    if not isinstance(source, str) or not source:
        raise FrameError("source must be a non-empty string")
    payload = obj["payload"]
    if not isinstance(payload, dict):
        raise FrameError("payload must be an object")
    return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), source, payload
