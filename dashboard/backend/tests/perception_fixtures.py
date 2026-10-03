"""Deterministic perception fixtures (Stage 25), for software tests only.

A ``FixturePerceptionSource`` publishes one fixed frame (origin MOCK) with a
chosen age. Scenarios: no detections, one detection, many detections, stale
frame, malformed frame metadata, missing depth; "integration pending" is the
absence of a source. Small on purpose (at most 24 detections).
"""

from __future__ import annotations

import copy
import time
from dataclasses import dataclass, field
from typing import Any, Optional

from app.models.sensors import SensorOrigin
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.adapter import BOOSTER_T2_SUPPORT
from app.robots.perception import PerceptionFrame

STAMP_MS = 1_790_000_000_000.0


def detection(i: int, label: str = "person", **extra: Any) -> dict[str, Any]:
    return {"label": label, "confidence": round(0.5 + (i % 5) / 10, 2),
            "bbox": {"x": 10.0 + 40 * i, "y": 20.0, "width": 32.0, "height": 64.0}, "track_id": i + 1, **extra}


BASE_FRAME: dict[str, Any] = {
    "camera": "head_stereo_left", "sequence": 42, "stamp_ms": STAMP_MS, "width": 1280, "height": 720, "encoding": "rgb8",
    "detections": [],
    "depth": {"camera": "waist_stereo", "width": 640, "height": 400, "min_range_m": 0.2, "max_range_m": 6.0},
    "tracked_objects": [],
}


def frame(**changes: Any) -> dict[str, Any]:
    f = copy.deepcopy(BASE_FRAME)
    for key, value in changes.items():
        if value is _DROP:
            f.pop(key, None)
        else:
            f[key] = value
    return f


_DROP = object()

SCENARIOS: dict[str, tuple[Optional[dict[str, Any]], float]] = {
    "no_detections": (frame(), 0.0),
    "one_detection": (frame(detections=[detection(0, class_id=0, obj_conf=0.97)],
                            tracked_objects=[{"track_id": 1, "label": "person", "confidence": 0.5, "last_seen": STAMP_MS}]), 0.0),
    "many_detections": (frame(detections=[detection(i, label=("person", "chair", "bottle")[i % 3]) for i in range(24)]), 0.0),
    "stale_frame": (frame(detections=[detection(0)]), 5.0),
    "malformed_frame": (frame(detections=[{"label": "person", "confidence": 1.7}]), 0.0),
    "missing_depth": (frame(detections=[detection(0)], depth=None), 0.0),
}


@dataclass
class FixturePerceptionSource:
    raw: Optional[Any]
    age_s: float = 0.0
    robot_id: str = "booster_t2"
    name: str = "fixture:/perception/frame"
    origin: SensorOrigin = SensorOrigin.MOCK
    stale_after_ms: int = 1000
    provides: frozenset[str] = field(default_factory=lambda: frozenset({"camera", "depth", "detections", "tracked_objects"}))

    def latest(self) -> Optional[PerceptionFrame]:
        if self.raw is None:
            return None
        return PerceptionFrame(raw=self.raw, received_mono=time.monotonic() - self.age_s,
                               received_wall_ms=time.time() * 1000.0 - self.age_s * 1000.0)


def scenario(name: str, **kwargs: Any) -> FixturePerceptionSource:
    raw, age = SCENARIOS[name]
    return FixturePerceptionSource(raw=copy.deepcopy(raw), age_s=age, **kwargs)


class PerceivingBooster(BoosterT2Adapter):
    """Test-only Booster with an injected perception source (perception declared test_later here only)."""

    capability_map = {**BOOSTER_T2_SUPPORT, "perception": "test_later"}
