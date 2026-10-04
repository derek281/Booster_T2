"""Robot-neutral manipulation state and requests (Stage 27).

Read: ``GET /api/robots/{robot_id}/manipulation``: what the robot's own
manipulation interface offers and reports: arm and hand / gripper state (each
a Stage 23 ``DataGroup``: values only for LIVE / STALE data), the robot's
reported manipulation activity, object targets from the robot's perception
outputs (Stage 25 common model only), the high-level action catalog the
robot's adapter exposes, and which request modes it offers.

Request: ``POST /api/robots/{robot_id}/manipulation/request``: an explicit
robot (never ``active``), an action id from that robot's manipulation catalog
and an explicit mode. A request goes through the robot's existing motion path
(Stage 21 command guard, Stage 22 physical execution policy, the robot's own
validation); the dashboard has no arm controller, IK, trajectory planner,
grasp planner or joint command of its own.

Robot-specific facts (SDK call names, support classes) travel only in
``extensions``.
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.common import CommandRequestBase
from app.models.motions import MotionExecution, MotionMode, MotionRequestRecord
from app.models.navigation import Pose
from app.models.perception import BoundingBox
from app.models.robots import RobotId
from app.models.sensors import DataGroup, JointReading, SensorOrigin, SensorState
from app.models.status import CapabilityState

# What the dashboard can do with a robot's manipulation now (not inferred from the robot having arms):
#   available            the robot's manipulation actions can be requested (in the modes they offer)
#   test_later           implemented against the robot's interface; hardware test later
#   integration_pending  the robot has a manipulation interface the dashboard does not use yet
#   unavailable          supported, but not reachable in this backend now
#   unsupported          no manipulation interface
ManipulationCapability = Literal["available", "test_later", "integration_pending", "unavailable", "unsupported"]
Side = Literal["left", "right", "single"]
Effector = Literal["arm", "gripper", "dexterous_hand", "hand"]
ActionKind = Literal["open", "close", "grasp", "release", "reach_preset", "carry_posture", "arm_preset", "cartesian", "custom", "stop", "other"]


class ArmValues(BaseModel):
    side: Optional[Side] = None
    # Joints as the robot names them; any count (the common UI requires no names or counts).
    joints: list[JointReading] = Field(default_factory=list)
    # Only when the robot reports one.
    end_effector: Optional[Pose] = None


class HandValues(BaseModel):
    side: Optional[Side] = None
    kind: Effector = "hand"
    # 0 = open, 1 = closed, as the robot reports it.
    closure: Optional[float] = Field(None, ge=0.0, le=1.0)
    holding: Optional[bool] = None
    action: Optional[str] = None


class ActivityValues(BaseModel):
    """The manipulation action the robot reports it is running (not a dashboard request)."""

    action: Optional[str] = None
    holding: Optional[bool] = None
    detail: str = ""


class ObjectTarget(BaseModel):
    """An object the robot's perception reports, as a manipulation target candidate (no detector internals)."""

    id: str
    label: str
    source: str
    confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
    # Only when the perception output carries one; a 2D detection has none.
    pose: Optional[Pose] = None
    bbox: Optional[BoundingBox] = None
    timestamp: Optional[float] = Field(None, description="Epoch milliseconds")


class TargetValues(BaseModel):
    targets: list[ObjectTarget] = Field(default_factory=list)


class ManipulationSection(DataGroup):
    side: Optional[Side] = None


class ArmSection(ManipulationSection):
    values: Optional[ArmValues] = None


class HandSection(ManipulationSection):
    values: Optional[HandValues] = None


class ActivitySection(ManipulationSection):
    values: Optional[ActivityValues] = None


class TargetSection(ManipulationSection):
    values: Optional[TargetValues] = None


class ManipulationAction(BaseModel):
    """One high-level action of the robot's own manipulation catalog (from its adapter; never invented)."""

    id: str
    label: str
    kind: ActionKind
    effector: Effector
    side: Optional[Side] = None
    group: str = ""
    description: str = ""
    availability: CapabilityState
    availability_detail: str
    # Modes this action may be requested in now; empty = not requestable (shown, no control).
    modes: list[MotionMode] = Field(default_factory=list)
    mode_detail: Optional[str] = None
    # Request parameter this action needs (e.g. "closure"), None = none.
    param: Optional[str] = None
    requirement: Optional[str] = None
    hazard: Optional[str] = None
    protected: bool = False
    # Robot-specific facts (display only).
    extensions: dict[str, Any] = Field(default_factory=dict)


class ManipulationCommand(BaseModel):
    """Whether manipulation requests are accepted for this robot now, and in which modes."""

    supported: bool
    modes: list[MotionMode] = Field(default_factory=list)
    detail: str


class PerceptionDependency(BaseModel):
    """Where object targets come from: the robot's perception outputs (Stage 25), or why there are none."""

    state: SensorState
    available: bool
    source: Optional[str] = None
    reason: str = ""


class ManipulationIssue(BaseModel):
    code: str
    severity: Literal["info", "warning", "error"]
    message: str


class ManipulationSnapshot(BaseModel):
    # Robot whose manipulation this is (source identity, never the active selection).
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    capability: ManipulationCapability
    # The robot has a manipulation interface the dashboard uses (available / test_later / unavailable).
    supported: bool
    # Usable now (available / test_later).
    available: bool
    origin: SensorOrigin
    reason: str = ""
    # What the robot's motion path can do (dry run / simulate / physical facts); None = no path here.
    execution: Optional[MotionExecution] = None
    arms: list[ArmSection] = Field(default_factory=list)
    # Why no arm state is listed (empty when arms are listed).
    arms_reason: str = ""
    hands: list[HandSection] = Field(default_factory=list)
    hands_reason: str = ""
    activity: ActivitySection
    targets: TargetSection
    perception: PerceptionDependency
    actions: list[ManipulationAction] = Field(default_factory=list)
    actions_reason: str = ""
    commands: ManipulationCommand
    # The robot's latest manipulation request (its own motion log), None = none.
    last_request: Optional[MotionRequestRecord] = None
    issues: list[ManipulationIssue] = Field(default_factory=list)
    extensions: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _honest(self) -> "ManipulationSnapshot":
        """No controls without a request path, no request path without the capability, no foreign request."""
        if self.supported != (self.capability in ("available", "test_later", "unavailable")):
            raise ValueError(f"supported={self.supported} contradicts capability {self.capability}")
        if self.available != (self.capability in ("available", "test_later")):
            raise ValueError(f"available={self.available} contradicts capability {self.capability}")
        if self.commands.supported and not self.available:
            raise ValueError(f"manipulation requests cannot be offered while the capability is {self.capability}")
        offered = {m for a in self.actions for m in a.modes}
        if not self.commands.supported and offered:
            raise ValueError("actions offer modes, but manipulation requests are not supported")
        if self.commands.supported and not set(self.commands.modes) <= offered:
            raise ValueError("the request modes must be modes of the robot's actions")
        if self.last_request is not None and self.last_request.robot_id != self.robot_id:
            raise ValueError(f"a request of {self.last_request.robot_id} is not {self.robot_id}'s")
        return self


class ManipulationRequest(CommandRequestBase):
    """A request for one explicitly named robot (the robot is in the URL, never ``active``)."""

    model_config = {"extra": "forbid"}

    # An id of that robot's manipulation catalog; anything else is refused before any dispatch.
    action_id: str = Field(min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$")
    # Explicit: dry_run, simulate or physical (physical is refused by the Stage 22 policy).
    mode: MotionMode
    # For actions with param "closure": 0 = open, 1 = closed (validated by the robot's path).
    closure: Optional[float] = None
