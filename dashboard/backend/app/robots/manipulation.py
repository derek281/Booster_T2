"""Robot-neutral manipulation helpers (Stage 27).

Sections with the Stage 23 data-group rules, the capability state, object
targets from the common perception model (Stage 25) and the snapshot of a
robot whose manipulation the dashboard does not use. Nothing here knows a
robot, an SDK or a perception implementation: targets come only from
``app.models.perception``.
"""

from __future__ import annotations

import time
from typing import Any, Optional

from app.models.manipulation import (
    ActivitySection,
    ManipulationCapability,
    ManipulationCommand,
    ManipulationIssue,
    ManipulationSection,
    ManipulationSnapshot,
    ObjectTarget,
    PerceptionDependency,
    TargetSection,
    TargetValues,
)
from app.models.perception import PerceptionSnapshot
from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorState
from app.models.status import Freshness

PENDING_STATE = {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}


def manipulation_capability(support: CapabilitySupport, reachable: bool) -> ManipulationCapability:
    """The adapter's declared support, and whether its request path exists in this backend."""
    if support in ("unsupported", "integration_pending"):
        return support
    if not reachable:
        return "unavailable"
    return "test_later" if support == "test_later" else "available"


def manip_section(model: type[ManipulationSection], key: str, label: str, state: SensorState, *, values: Any = None,
                  side: Optional[str] = None, freshness: Optional[Freshness] = None, source: Optional[str] = None,
                  origin: SensorOrigin = SensorOrigin.NONE, reason: str = "") -> Any:
    if state in AVAILABLE_STATES and values is None:
        state, reason = SensorState.NO_DATA, reason or f"No {label.lower()} reported"
    if state not in AVAILABLE_STATES:
        values = None
    return model(
        key=key, label=label, side=side, supported=state not in UNSUPPORTED_STATES, available=values is not None,
        state=state, freshness=freshness,
        timestamp=freshness.last_update if freshness is not None and freshness.received else None,
        source=source, origin=origin, reason=reason, values=values,
    )


def targets_from_perception(perception: Optional[PerceptionSnapshot]) -> tuple[TargetSection, PerceptionDependency]:
    """Object targets from the robot's perception detections (common model only), or why there are none."""
    if perception is None:
        why = "No perception outputs were read for this robot"
        return (manip_section(TargetSection, "targets", "Object targets", SensorState.NOT_REPORTED, reason=why),
                PerceptionDependency(state=SensorState.NOT_REPORTED, available=False, reason=why))
    det = perception.detections
    dependency = PerceptionDependency(state=det.state, available=det.available, source=det.source, reason=det.reason)
    if not det.available or det.values is None:
        return (manip_section(TargetSection, "targets", "Object targets", det.state,
                              reason=f"No object source: {det.reason or 'no perception detections'}"), dependency)
    source = det.source or "perception"
    targets = [
        ObjectTarget(
            id=d.track_id or f"det-{i}", label=d.label, source=source, confidence=d.confidence, bbox=d.bbox,
            timestamp=d.timestamp if d.timestamp is not None else det.timestamp,
        )
        for i, d in enumerate(det.values.detections)
    ]
    section = manip_section(TargetSection, "targets", "Object targets", det.state, values=TargetValues(targets=targets),
                            freshness=det.freshness, source=source, origin=det.origin, reason=det.reason)
    return section, dependency


def no_manipulation_snapshot(
    robot_id: RobotId,
    support: CapabilitySupport,
    detail: str,
    perception: Optional[PerceptionSnapshot],
    *,
    activity_reason: Optional[str] = None,
    arms_reason: Optional[str] = None,
    actions_reason: Optional[str] = None,
    issues: Optional[list[ManipulationIssue]] = None,
    extensions: Optional[dict[str, Any]] = None,
) -> ManipulationSnapshot:
    """A robot whose manipulation the dashboard does not use: no actions, no controls, every section says why."""
    capability = manipulation_capability(support, reachable=False)
    state = PENDING_STATE.get(capability, SensorState.UNAVAILABLE)
    targets, dependency = targets_from_perception(perception)
    return ManipulationSnapshot(
        robot_id=robot_id,
        server_time=time.time() * 1000.0,
        capability=capability,
        supported=capability == "unavailable",
        available=False,
        origin=SensorOrigin.NONE,
        reason=detail,
        arms=[],
        arms_reason=arms_reason or detail,
        hands=[],
        hands_reason=detail,
        activity=manip_section(ActivitySection, "activity", "Manipulation activity", state, reason=activity_reason or detail),
        targets=targets,
        perception=dependency,
        actions=[],
        actions_reason=actions_reason or detail,
        commands=ManipulationCommand(supported=False, detail=detail),
        issues=issues or [],
        extensions=extensions or {},
    )
