"""Robot-neutral navigation helpers (Stage 26).

Builds ``NavigationSnapshot`` sections with the Stage 23 data-group rules and
the snapshot of a robot without a navigation interface. Nothing here knows a
robot, ROS, a planner or a map server.
"""

from __future__ import annotations

import time
from typing import Any, Optional

from app.models.navigation import (
    SECTION_LABELS,
    SECTION_MODELS,
    NavigationCommand,
    NavigationCommands,
    NavigationSection,
    NavigationSnapshot,
    NavigationState,
)
from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState
from app.models.status import Freshness


def nav_section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None,
                source: Optional[str] = None, origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -> NavigationSection:
    if state in AVAILABLE_STATES and values is None:
        state, reason = SensorState.NO_DATA, reason or f"No {SECTION_LABELS[key].lower()} reported"
    if state not in AVAILABLE_STATES:
        values = None
    return SECTION_MODELS[key](
        key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None,
        state=state, freshness=freshness,
        timestamp=freshness.last_update if freshness is not None and freshness.received else None,
        source=source, origin=origin, reason=reason, values=values,
    )


def unsupported_commands(detail: str) -> NavigationCommands:
    """No navigation interface: no goal, and no navigation stop (never replaced by the teleop STOP)."""
    return NavigationCommands(
        goal=NavigationCommand(supported=False, detail=detail),
        cancel=NavigationCommand(supported=False, detail=f"{detail}; navigation stop / cancel is not supported (the teleop STOP is not a navigation stop)"),
    )


def no_navigation_snapshot(
    robot_id: RobotId,
    capability: CapabilitySupport,
    detail: str,
    *,
    sections: Optional[dict[str, NavigationSection]] = None,
    origin: SensorOrigin = SensorOrigin.NONE,
    sources: Optional[list[SensorSource]] = None,
) -> NavigationSnapshot:
    """A robot without a navigation interface; ``sections`` may still carry real reads (e.g. an odometry pose)."""
    state = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get(
        capability, SensorState.NOT_REPORTED
    )
    given = sections or {}
    return NavigationSnapshot(
        robot_id=robot_id,
        server_time=time.time() * 1000.0,
        capability=capability,
        supported=False,
        available=False,
        state=NavigationState.UNSUPPORTED,
        origin=origin,
        reason=detail,
        goal=None,
        commands=unsupported_commands(detail),
        sources=sources or [],
        **{key: given.get(key) or nav_section(key, state, reason=detail) for key in SECTION_MODELS},
    )
