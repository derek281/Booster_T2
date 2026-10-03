"""Robot-neutral helpers to build a ``SensorSnapshot`` (Stage 23).

Adapters translate their own data with these; nothing here knows a robot.
Freshness is the Stage 11 ``Freshness`` each robot already computes (no
second timer): a group's state comes from its source's freshness.
"""

from __future__ import annotations

import math
import time
from typing import Any, Iterable, Optional

from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import (
    AVAILABLE_STATES,
    GROUP_LABELS,
    GROUP_MODELS,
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
