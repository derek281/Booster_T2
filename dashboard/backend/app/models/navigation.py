"""Robot-neutral navigation state and commands (Stage 26).

Read: ``GET /api/robots/{robot_id}/navigation``: map, localization, pose,
path (each a Stage 23 ``DataGroup``), the current goal, the navigation state,
and which navigation commands the robot's own navigation interface offers.

Commands: ``POST /api/robots/{robot_id}/navigation/goal`` and ``/cancel``,
explicit robot id only, through the Stage 21 command guard and, for physical
goals, the Stage 22 physical execution policy, to the robot's navigation
path. The dashboard has no planner, localization, path follower or velocity
controller: a robot without a navigation interface refuses every navigation
command (capability unsupported) and its "stop" is not the teleop STOP.
"""

from __future__ import annotations

import math
from enum import Enum
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator

from app.models.common import CommandRequestBase
from app.models.motions import MotionMode
from app.models.robots import CapabilitySupport, RobotId
from app.models.sensors import DataGroup, SensorOrigin, SensorSource

NavigationKey = Literal["map", "localization", "pose", "path"]


class Pose(BaseModel):
    """A planar pose in a named frame (robot-neutral; no ROS names required)."""

    frame: str = Field(min_length=1, max_length=64)
    x: float
    y: float
    z: Optional[float] = None
    yaw: Optional[float] = Field(None, description="radians")

    @field_validator("x", "y", "z", "yaw")
    @classmethod
    def _finite(cls, value: Optional[float]) -> Optional[float]:
        if value is not None and not math.isfinite(value):
            raise ValueError("pose values must be finite")
        return value


class MapInfo(BaseModel):
    frame: str
    width_m: Optional[float] = None
    height_m: Optional[float] = None
    resolution_m: Optional[float] = None


class LocalizationInfo(BaseModel):
    frame: str
    # Robot-reported quality / covariance summary, if any.
    quality: Optional[str] = None


class PathInfo(BaseModel):
    frame: str
    waypoints: int = 0
    length_m: Optional[float] = None


class NavigationSection(DataGroup):
    key: NavigationKey


class MapSection(NavigationSection):
    values: Optional[MapInfo] = None


class LocalizationSection(NavigationSection):
    values: Optional[LocalizationInfo] = None


class PoseSection(NavigationSection):
    values: Optional[Pose] = None


class PathSection(NavigationSection):
    values: Optional[PathInfo] = None


SECTION_LABELS = {"map": "Map", "localization": "Localization", "pose": "Pose", "path": "Path"}
SECTION_MODELS: dict[str, type[NavigationSection]] = {
    "map": MapSection, "localization": LocalizationSection, "pose": PoseSection, "path": PathSection,
}


class NavigationState(str, Enum):
    UNSUPPORTED = "UNSUPPORTED"  # the robot has no navigation interface
    UNAVAILABLE = "UNAVAILABLE"  # it has one, not reachable now
    IDLE = "IDLE"
    ACTIVE = "ACTIVE"  # a goal is being pursued by the robot's navigation
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"


class NavigationGoalState(str, Enum):
    VALIDATED = "VALIDATED"  # dry run: checked, nothing sent
    ACCEPTED = "ACCEPTED"  # the robot's navigation accepted it
    ACTIVE = "ACTIVE"
    SUCCEEDED = "SUCCEEDED"
    CANCELED = "CANCELED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"


class NavigationGoalRequest(CommandRequestBase):
    """A goal for one explicitly named robot (the robot is in the URL, never ``active``)."""

    model_config = {"extra": "forbid"}

    pose: Pose
    mode: MotionMode = MotionMode.DRY_RUN


class NavigationCancelRequest(CommandRequestBase):
    model_config = {"extra": "forbid"}

    # The goal to cancel; None = the robot's current goal.
    goal_id: Optional[str] = Field(None, min_length=1, max_length=64)


class NavigationGoalRecord(BaseModel):
    # Robot whose navigation handled the goal; a goal is never moved to another robot.
    robot_id: RobotId
    goal_id: str
    request_id: Optional[str] = None
    mode: MotionMode
    pose: Pose
    state: NavigationGoalState
    requested_at: float = Field(description="Epoch milliseconds")
    updated_at: float = Field(description="Epoch milliseconds")
    detail: str = ""
    # Which backend handled it ("validation", "simulation", or the robot's interface).
    backend: str


class NavigationCommand(BaseModel):
    """Whether the robot's navigation interface offers a command, and in which modes."""

    supported: bool
    modes: list[MotionMode] = Field(default_factory=list)
    detail: str


class NavigationCommands(BaseModel):
    goal: NavigationCommand
    # Navigation stop = cancel of the robot's navigation goal; never the teleop STOP.
    cancel: NavigationCommand


class NavigationSnapshot(BaseModel):
    # Robot whose navigation this is (source identity, never the active selection).
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    capability: CapabilitySupport
    supported: bool
    available: bool
    state: NavigationState
    origin: SensorOrigin
    reason: str = ""
    map: MapSection
    localization: LocalizationSection
    pose: PoseSection
    path: PathSection
    goal: Optional[NavigationGoalRecord] = None
    commands: NavigationCommands
    sources: list[SensorSource] = Field(default_factory=list)
    extensions: dict[str, object] = Field(default_factory=dict)

    def sections(self) -> list[NavigationSection]:
        return [getattr(self, key) for key in SECTION_MODELS]
