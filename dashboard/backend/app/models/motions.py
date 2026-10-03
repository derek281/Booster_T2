"""Robot-neutral motion API models (Stage 16).

A robot's motion path reports its catalog, validates requests and reports
what it knows about their lifecycle. Nothing here names a robot, an SDK or a
transport: robot-specific facts travel in ``extensions``.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field

from app.models.common import CommandOutcome, CommandRequestBase
from app.models.robots import RobotId
from app.models.status import CapabilityState, DataSource


class MotionActionModel(BaseModel):
    """One action of a robot's motion catalog."""

    id: str
    label: str
    category: str
    group: str
    description: str
    availability: CapabilityState
    availability_detail: str
    requirement: Optional[str] = None
    hazard: Optional[str] = None
    # Request parameter this action needs (e.g. "closure"), None when none.
    param: Optional[str] = None
    # Robot-specific facts (e.g. Booster: t2_support, sdk_call, section). Optional, display only.
    extensions: dict[str, Any] = Field(default_factory=dict)


class MotionCategory(BaseModel):
    key: str
    label: str
    total: int
    available: int


class MotionExecution(BaseModel):
    """What a robot's motion path can do, as separate facts (never one flag).

    Whether the robot's runtime accepts commands now is the Stage 10 guard's
    answer (health ``runtime.commands_enabled``), not part of this.
    """

    # Requests can be validated (dry run): nothing is sent to the robot.
    dry_run: bool
    # A software path hands actions to the robot's own action authority.
    software_execution: bool
    # Physical execution is enabled by policy.
    physical_execution: bool
    # An active action can be cancelled through that authority.
    cancel: bool
    detail: str


class MotionCatalogResponse(BaseModel):
    # Robot the catalog belongs to (the catalog owner, Stage 05).
    robot_id: RobotId
    categories: list[MotionCategory]
    actions: list[MotionActionModel]
    execution: MotionExecution


class MotionMode(str, Enum):
    DRY_RUN = "dry_run"
    EXECUTE = "execute"


class MotionRequestBody(CommandRequestBase):
    mode: MotionMode = MotionMode.DRY_RUN
    # Hand closure for actions with param "closure": 0 = open, 1 = closed.
    closure: Optional[float] = None


class MotionState(str, Enum):
    """Lifecycle of one motion request: only the states a robot path can report.

    Validation is synchronous and executes nothing, so a dry run ends in one of
    these two terminal states. A path with an action authority that reports
    acceptance, progress or completion would add those states with it.
    """

    VALIDATED = "VALIDATED"
    REJECTED = "REJECTED"


TERMINAL_STATES = frozenset({MotionState.VALIDATED, MotionState.REJECTED})


class MotionCheck(BaseModel):
    name: str
    # True = pass, False = fail, None = information only
    ok: Optional[bool]
    detail: str
    blocking: bool = False


class MotionRequestRecord(CommandOutcome):
    """One motion request (``command`` = "motion_request").

    ``robot_id`` is the robot whose path handled it; ``request_id`` is always
    set (the client's, or a robot-scoped one from the backend). ``accepted`` is
    true when the request passed validation (state VALIDATED).
    """

    seq: int
    requested_at: float = Field(description="Unix epoch milliseconds")
    # When the request reached a terminal state (None while it has not).
    finished_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
    action_id: str
    label: str
    category: str
    mode: MotionMode
    state: MotionState
    checks: list[MotionCheck]
    source: DataSource
    closure: Optional[float] = None


class ReportedActions(BaseModel):
    """What the robot itself reports it is doing (read-only telemetry, not a dashboard request)."""

    actions: list[str]
    received: bool
    stale: bool
    detail: str


class MotionStatusResponse(BaseModel):
    """GET /api/robots/{robot_id}/motions/status: motion lifecycle of one robot."""

    robot_id: RobotId
    server_time: float = Field(description="Unix epoch milliseconds")
    execution: MotionExecution
    # The latest dashboard request that has not reached a terminal state; None = no active motion.
    active: Optional[MotionRequestRecord] = None
    # The latest dashboard request (any state), None = none yet.
    last: Optional[MotionRequestRecord] = None
    # The robot's own activity report, None = the robot reports none.
    robot_reported: Optional[ReportedActions] = None
