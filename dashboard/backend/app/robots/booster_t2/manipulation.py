"""Booster T2 manipulation in the common model (Stage 27).

Built from what the dashboard already has for the T2, nothing new:

* actions: the end-effector entries of the Booster SDK motion catalog
  (``motion_catalog``: gripper, dexterous hand, arm Cartesian / custom
  control), with the modes the Booster motion path offers. Hand and gripper
  actions are not approved in the Booster action port, so they are dry-run
  validation only; arm Cartesian motion is not supported on T2 (SDK 1.7.3)
  and upper-body custom control is excluded by project policy. No action is
  added here.
* arm state: the arm joints of the Booster sensor snapshot (Stage 23, the
  T2 joint layout's "Left Arm" / "Right Arm" groups); no layout, no arms.
* hand / gripper state and manipulation activity: not published to the
  dashboard (``rt/booster_hand_data`` is not bridged to ROS 2).

Requests go through the Booster motion path (``MotionService``) unchanged.
"""

from __future__ import annotations

import time
from typing import Optional

from app.models.manipulation import (
    ActionKind,
    ActivitySection,
    ArmSection,
    ArmValues,
    Effector,
    HandSection,
    ManipulationAction,
    ManipulationCommand,
    ManipulationIssue,
    ManipulationSnapshot,
)
from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionMode
from app.models.perception import PerceptionSnapshot
from app.models.robots import CapabilitySupport
from app.models.sensors import SensorSnapshot, SensorState
from app.models.status import CapabilityState
from app.robots.manipulation import manip_section, manipulation_capability, targets_from_perception

BOOSTER_T2_ID = "booster_t2"

# Motion catalog categories that are manipulation on T2.
MANIPULATION_CATEGORIES = ("gripper", "dexterous_hand", "arms")
# Booster catalog id -> (kind, effector); side comes from the id suffix.
_KINDS: dict[str, tuple[ActionKind, Effector]] = {
    "gripper_open": ("open", "gripper"),
    "gripper_close": ("close", "gripper"),
    "hand_open": ("open", "dexterous_hand"),
    "hand_close": ("close", "dexterous_hand"),
    "hand_grasp": ("grasp", "dexterous_hand"),
    "hand_ee_move": ("cartesian", "arm"),
    "dual_hand_ee_move": ("cartesian", "arm"),
    "hand_ee_stop": ("stop", "arm"),
    "upper_body_custom": ("custom", "arm"),
}
# States in which an action may be requested (the motion catalog lists unsupported ones too).
_REQUESTABLE = (CapabilityState.DRY_RUN, CapabilityState.AVAILABLE, CapabilityState.TEST_LATER)
SIDES = (("left", "Left Arm"), ("right", "Right Arm"))
HAND_REASON = "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
ACTIVITY_REASON = "The Booster ROS 2 interface reports no manipulation task state"


def _action(a: MotionActionModel, reachable: bool) -> ManipulationAction:
    side = next((s for s in ("left", "right") if a.id.endswith(f"_{s}")), None)
    base = a.id[: -len(side) - 1] if side else a.id
    kind, effector = _KINDS.get(base, ("other", "arm" if a.category == "arms" else "hand"))
    requestable = reachable and a.availability in _REQUESTABLE
    return ManipulationAction(
        id=a.id, label=a.label, kind=kind, effector=effector, side=side, group=a.group, description=a.description,
        availability=a.availability, availability_detail=a.availability_detail,
        modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if requestable else [],
        mode_detail=a.mode_detail, param=a.param, requirement=a.requirement, hazard=a.hazard, protected=a.protected,
        extensions=a.extensions,
    )


def _arms(sensors: SensorSnapshot) -> tuple[list[ArmSection], str]:
    joints = sensors.joints
    if not joints.available or joints.values is None:
        return [manip_section(ArmSection, f"arm:{side}", label, joints.state, side=side, freshness=joints.freshness,
                              source=joints.source, origin=joints.origin, reason=joints.reason or "No joint data")
                for side, label in SIDES], ""
    if joints.values.layout is None:
        return [], "Joint layout not recognised: arm joints cannot be told apart (joints are on the Sensors page)"
    sections = []
    for side, label in SIDES:
        arm = [j for j in joints.values.joints if j.group == label]
        sections.append(manip_section(
            ArmSection, f"arm:{side}", label, joints.state if arm else SensorState.NO_DATA,
            values=ArmValues(side=side, joints=arm) if arm else None, side=side, freshness=joints.freshness,
            source=joints.source, origin=joints.origin, reason=joints.reason if arm else f"No {label.lower()} joints in the layout",
        ))
    return sections, ""


def booster_manipulation_snapshot(
    sensors: SensorSnapshot,
    catalog: Optional[MotionCatalogResponse],
    support: CapabilitySupport,
    perception: Optional[PerceptionSnapshot],
) -> ManipulationSnapshot:
    """``catalog`` None = the Booster motion path is not attached in this backend (no requests)."""
    if sensors.robot_id != BOOSTER_T2_ID or (catalog is not None and catalog.robot_id != BOOSTER_T2_ID):
        raise ValueError("Booster manipulation mapping got another robot's data")
    reachable = catalog is not None
    capability = manipulation_capability(support, reachable)
    entries = [a for a in catalog.actions if a.category in MANIPULATION_CATEGORIES] if catalog is not None else []
    usable = capability in ("available", "test_later")
    actions = [_action(a, usable) for a in entries]
    modes = sorted({m for a in actions for m in a.modes}, key=list(MotionMode).index)
    arms, arms_reason = _arms(sensors)
    targets, dependency = targets_from_perception(perception)

    if not reachable:
        detail = "The Booster motion path is not attached in this backend: no manipulation requests"
    elif modes:
        detail = "Booster SDK end-effector actions through the Booster motion path: " + ", ".join(m.value for m in modes)
    else:
        detail = "No Booster end-effector action can be requested now"
    issues = [
        ManipulationIssue(code="end_effector_unverified", severity="info",
                          message="Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"),
        ManipulationIssue(code="hand_state_not_reported", severity="info", message=HAND_REASON),
    ]
    if reachable and MotionMode.SIMULATE not in modes:
        issues.append(ManipulationIssue(
            code="no_simulation", severity="info",
            message="Simulation is not offered: hand and gripper actions are not approved in the Booster action port",
        ))
    if not dependency.available:
        issues.append(ManipulationIssue(code="no_object_source", severity="info", message=f"No object targets: {targets.reason}"))
    return ManipulationSnapshot(
        robot_id=BOOSTER_T2_ID,
        server_time=time.time() * 1000.0,
        capability=capability,
        supported=capability in ("available", "test_later", "unavailable"),
        available=usable,
        origin=sensors.origin,
        reason=detail,
        execution=catalog.execution if catalog is not None else None,
        arms=arms,
        arms_reason=arms_reason,
        hands=[manip_section(HandSection, f"hand:{side}", f"{label.split()[0]} hand / gripper", SensorState.NOT_REPORTED,
                             side=side, reason=HAND_REASON) for side, label in SIDES],
        activity=manip_section(ActivitySection, "activity", "Manipulation activity", SensorState.NOT_REPORTED, reason=ACTIVITY_REASON),
        targets=targets,
        perception=dependency,
        actions=actions,
        actions_reason="" if actions else "The Booster motion path is not attached in this backend",
        commands=ManipulationCommand(supported=bool(modes), modes=modes, detail=detail),
        issues=issues,
    )
