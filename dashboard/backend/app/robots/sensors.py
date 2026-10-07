"""Robot-neutral helpers to build a ``SensorSnapshot`` (Stage 23).

Adapters translate their own data with these; nothing here knows a robot.
Freshness is the Stage 11 ``Freshness`` each robot already computes (no
second timer): a group's state comes from its source's freshness.
"""

from __future__ import annotations

import math
import time
from typing import Any, Iterable, Optional

from app.models.audio import AudioStatus, AudioStreamState
from app.models.cameras import CameraList, CameraStreamState
from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import (
    AVAILABLE_STATES,
    GROUP_LABELS,
    GROUP_MODELS,
    DeviceValues,
    SensorGroup,
    SensorOrigin,
    SensorSnapshot,
    SensorState,
)
from app.models.status import Freshness


def number(value: Any) -> Optional[float]:
    """A finite number, or None. Booleans, strings and NaN are not readings."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    value = float(value)
    return value if math.isfinite(value) else None


def component(values: Any, index: int) -> Optional[float]:
    """``values[index]`` as a reading; None when missing (never padded with zeros)."""
    try:
        return number(values[index])
    except (IndexError, KeyError, TypeError):
        return None


def state_from(freshness: Optional[Freshness], error: Optional[str] = None) -> SensorState:
    """A source's state from its Stage 11 freshness."""
    if error:
        return SensorState.ERROR
    if freshness is None or not freshness.received:
        return SensorState.NO_DATA
    return SensorState.STALE if freshness.stale else SensorState.LIVE


def group(
    key: str,
    state: SensorState,
    *,
    values: Any = None,
    freshness: Optional[Freshness] = None,
    source: Optional[str] = None,
    origin: SensorOrigin = SensorOrigin.NONE,
    reason: str = "",
    devices: Iterable[str] = (),
    extensions: Optional[dict[str, Any]] = None,
) -> SensorGroup:
    """One group. Values are kept only for LIVE / STALE; without values a live source is NO_DATA."""
    if state in AVAILABLE_STATES and values is None:
        state, reason = SensorState.NO_DATA, reason or "The source reports no values for this group"
    if state not in AVAILABLE_STATES:
        values = None
    return GROUP_MODELS[key](
        key=key,
        label=GROUP_LABELS[key],
        supported=state not in (SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED),
        available=values is not None,
        state=state,
        freshness=freshness,
        timestamp=freshness.last_update if freshness is not None and freshness.received else None,
        source=source,
        origin=origin,
        reason=reason,
        devices=list(devices),
        extensions=extensions or {},
        values=values,
    )


def not_reported(key: str, reason: str, devices: Iterable[str] = ()) -> SensorGroup:
    return group(key, SensorState.NOT_REPORTED, reason=reason, devices=devices)


def snapshot(
    robot_id: RobotId,
    capability: CapabilitySupport,
    origin: SensorOrigin,
    groups: dict[str, SensorGroup],
    *,
    detail: str = "",
    default_reason: str = "Not reported by this robot's dashboard integration",
    **extra: Any,
) -> SensorSnapshot:
    """The snapshot; every group not given is NOT_REPORTED with ``default_reason``."""
    unknown = set(groups) - set(GROUP_MODELS)
    if unknown:
        raise ValueError(f"unknown sensor groups {sorted(unknown)}")
    full = {key: groups.get(key) or not_reported(key, default_reason) for key in GROUP_MODELS}
    return SensorSnapshot(
        robot_id=robot_id,
        server_time=time.time() * 1000.0,
        capability=capability,
        origin=origin,
        detail=detail,
        **full,
        **extra,
    )


def placeholder_snapshot(robot_id: RobotId, capability: CapabilitySupport, detail: str) -> SensorSnapshot:
    """A robot without a sensor source: every group says why, nothing else."""
    state = {
        "unsupported": SensorState.UNSUPPORTED,
        "integration_pending": SensorState.INTEGRATION_PENDING,
    }.get(capability, SensorState.NOT_REPORTED)
    return snapshot(
        robot_id,
        capability,
        SensorOrigin.NONE,
        {key: group(key, state, reason=detail) for key in GROUP_MODELS},
        detail=detail,
    )


# ---- devices the dashboard already streams (cameras, depth, microphone) ----------------------


def _age_freshness(age_ms: Optional[int], stale: bool, stale_after_ms: int) -> Freshness:
    now_ms = time.time() * 1000.0
    return Freshness(received=age_ms is not None, last_update=now_ms - age_ms if age_ms is not None else None, age_ms=age_ms,
                     stale=stale, stale_after_ms=stale_after_ms)


def camera_groups(cameras: CameraList, origin: SensorOrigin, hardware: Iterable[str] = (),
                  stale_after_ms: int = 2000) -> dict[str, SensorGroup]:
    """``cameras`` (colour streams) and ``depth`` from the robot's camera streams (the Teleop / Perception streams)."""
    out: dict[str, SensorGroup] = {}
    for key, kind, what in (("cameras", "color", "colour"), ("depth", "depth", "depth")):
        known = list(hardware) if key == "cameras" else []
        streams = [c for c in cameras.cameras if c.kind == kind]
        if not cameras.available:
            out[key] = group(key, SensorState.UNAVAILABLE, reason=cameras.detail, devices=known)
            continue
        if not streams:
            out[key] = group(key, SensorState.NO_DATA, reason=f"No {what} camera stream on the ROS 2 graph", devices=known)
            continue
        source = ", ".join(c.topic for c in streams)
        names = [c.label for c in streams]
        receiving = [c for c in streams if c.state in (CameraStreamState.LIVE, CameraStreamState.STALE)]
        if not receiving:
            failed = all(c.state == CameraStreamState.ERROR for c in streams)
            out[key] = group(key, SensorState.ERROR if failed else SensorState.NO_DATA, source=source, origin=origin,
                             reason="; ".join(c.detail for c in streams), devices=names)
            continue
        live = [c for c in streams if c.state == CameraStreamState.LIVE]
        ages = [c.age_ms for c in receiving if c.age_ms is not None]
        devices = [
            {"name": c.label, "key": c.key, "topic": c.topic, "position": c.position, "state": c.state.value, "fps": c.fps,
             "width": c.width, "height": c.height, "encoding": c.encoding, "age_ms": c.age_ms, "detail": c.detail}
            for c in streams
        ]
        out[key] = group(
            key, SensorState.LIVE if live else SensorState.STALE, values=DeviceValues(devices=devices),
            freshness=_age_freshness(min(ages) if ages else None, not live, stale_after_ms), source=source, origin=origin,
            reason="" if len(live) == len(streams) else f"{len(live)} of {len(streams)} {what} streams live", devices=names,
        )
    return out


def audio_group(audio: AudioStatus, origin: SensorOrigin, stale_after_ms: int = 2000) -> SensorGroup:
    """``audio`` from the robot's microphone status (read without opening a capture session)."""
    names = ["Microphone"]
    if not audio.available or audio.state == AudioStreamState.UNAVAILABLE:
        return group("audio", SensorState.UNAVAILABLE, reason=audio.detail, devices=names)
    source = audio.service or audio.topic or "robot audio service"
    if audio.state == AudioStreamState.ERROR:
        return group("audio", SensorState.ERROR, source=source, origin=origin, reason=audio.detail, devices=names)
    if audio.state in (AudioStreamState.IDLE, AudioStreamState.CONNECTING):
        return group("audio", SensorState.NO_DATA, source=source, origin=origin, devices=names,
                     reason=f"On demand: the microphone streams only while someone listens (Microphone panel). {audio.detail}".strip())
    device = {"name": "Microphone", "service": audio.service, "topic": audio.topic, "state": audio.state.value,
              "sample_rate": audio.sample_rate, "channels": audio.channels, "fps": audio.fps, "level_dbfs": audio.level_dbfs}
    stale = audio.state == AudioStreamState.STALE
    return group("audio", SensorState.STALE if stale else SensorState.LIVE, values=DeviceValues(devices=[device]),
                 freshness=_age_freshness(audio.age_ms, stale, stale_after_ms), source=source, origin=origin, devices=names)
