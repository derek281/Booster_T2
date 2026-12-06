"""Robot-neutral motion API models (Stage 16).

A robot's motion path reports its catalog, validates requests and reports
what it knows about their lifecycle. Nothing here names a robot, an SDK or a
transport: robot-specific facts travel in ``extensions``.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.common import CommandOutcome, CommandRequestBase
from app.models.robots import RobotId
from app.models.status import CapabilityState, DataSource


class MotionMode(str, Enum):
    """What a request asks for (Stage 18). Never inferred from each other.

    ``dry_run``: validate only. ``simulate``: run through the robot's action
    authority in simulation; nothing reaches the robot. ``physical``: real
    robot motion; refused while physical execution is disabled.
    """

    DRY_RUN = "dry_run"
    SIMULATE = "simulate"
    PHYSICAL = "physical"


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
    # Modes this action may be requested in now (Stage 18); dry run is always validation only.
    modes: list[MotionMode] = Field(default_factory=lambda: [MotionMode.DRY_RUN])
    # Why a mode is not offered for this action (e.g. protected, not approved), None = no restriction.
    mode_detail: Optional[str] = None
    # The robot's own hazard classification protects this action: dry run only until operator
    # protection exists (Stage 19; reported on the Safety page, Stage 24). Never enabled from here.
    protected: bool = False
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
    # That authority can run actions in simulation (mode "simulate"): nothing reaches the robot.
    simulation: bool = False
    # A hardware adapter to the robot's own high-level command service is installed.
    real_adapter: bool = False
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


class MotionRequestBody(CommandRequestBase):
    mode: MotionMode = MotionMode.DRY_RUN
    # Hand closure for actions with param "closure": 0 = open, 1 = closed.
    closure: Optional[float] = None


class MotionState(str, Enum):
    """Lifecycle of one motion request: only states a robot path reports.

    Dry run: VALIDATED or REJECTED (validation is synchronous). Execution,
    as the robot's action authority reports it: ACCEPTED, RUNNING, then
    COMPLETED / FAILED / TIMED_OUT; ACKNOWLEDGED when the robot confirms
    acceptance only (no completion is reported); REJECTED when refused;
    UNCONFIRMED when the outcome is unknown (no response, contact lost, an
    impossible report). There is no VALIDATING (synchronous) and no
    CANCELLING / CANCELLED (no robot path has a cancel).
    """

    VALIDATED = "VALIDATED"
    REJECTED = "REJECTED"
    ACCEPTED = "ACCEPTED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    UNCONFIRMED = "UNCONFIRMED"


ACTIVE_STATES = frozenset({MotionState.ACCEPTED, MotionState.RUNNING})
TERMINAL_STATES = frozenset(set(MotionState) - ACTIVE_STATES)

# States a request may start in: the outcome of validation, or a backend's first report.
INITIAL_STATES = frozenset(set(MotionState) - {MotionState.TIMED_OUT})

# Allowed state changes after a request's first state; terminal states have none.
MOTION_TRANSITIONS: dict[MotionState, frozenset[MotionState]] = {
    MotionState.ACCEPTED: frozenset({
        MotionState.RUNNING, MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED,
    }),
    MotionState.RUNNING: frozenset({
        MotionState.COMPLETED, MotionState.FAILED, MotionState.TIMED_OUT, MotionState.UNCONFIRMED,
    }),
    **{state: frozenset() for state in TERMINAL_STATES},
}


class InvalidMotionTransition(ValueError):
    """A lifecycle step the common state machine does not allow (Stage 20)."""


def check_motion_transition(old: MotionState, new: MotionState) -> None:
    if new not in MOTION_TRANSITIONS[old]:
        raise InvalidMotionTransition(f"{old.value} -> {new.value} is not a valid motion transition")


class MotionEvent(BaseModel):
    """One lifecycle step of a request."""

    state: MotionState
    at: float = Field(description="Unix epoch milliseconds")
    reason: str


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
    # When the robot's action authority took the request (None: it never did).
    started_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
    # Last lifecycle change.
    updated_at: Optional[float] = Field(None, description="Unix epoch milliseconds")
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
    # Who decided: "validation" (dry run, or refused by validation), "simulation" or "hardware".
    backend: str = "validation"
    # Whether the request reached physical hardware (never while physical execution is disabled).
    physical: bool = False
    # Lifecycle steps, oldest first.
    events: list[MotionEvent] = Field(default_factory=list)

    @model_validator(mode="after")
    def _lifecycle_is_consistent(self) -> "MotionRequestRecord":
        """Stage 20: a record is a valid walk of the state machine ending in its state."""
        if not self.events:
            return self
        if self.events[0].state not in INITIAL_STATES:
            raise InvalidMotionTransition(f"a request cannot start {self.events[0].state.value}")
        for old, new in zip(self.events, self.events[1:]):
            check_motion_transition(old.state, new.state)
        if self.events[-1].state != self.state:
            raise InvalidMotionTransition(f"last event {self.events[-1].state.value} is not the state {self.state.value}")
        if (self.state in TERMINAL_STATES) != (self.finished_at is not None):
            raise InvalidMotionTransition(f"{self.state.value}: finished_at must be set exactly for terminal states")
        if self.physical and self.backend != "hardware":
            raise InvalidMotionTransition("only the hardware backend reaches physical hardware")
        return self


class ReportedActions(BaseModel):
    """What the robot itself reports it is doing (read-only telemetry, not a dashboard request)."""

    actions: list[str]
    received: bool
    stale: bool
    detail: str


class MotionPrerequisite(BaseModel):
    """One condition a robot's action authority requires before it executes (e.g. an armed session)."""

    name: str
    # True met, False not met, None information only.
    ok: Optional[bool]
    detail: str


class PhysicalPrerequisite(BaseModel):
    """One prerequisite of physical execution (Stage 22): met (True), not met (False) or unknown (None)."""

    key: str
    name: str
    ok: Optional[bool]
    detail: str = ""


class PhysicalExecutionStatus(BaseModel):
    """Why physical execution is (not) allowed for one robot now (Stage 22). Separate facts, never one flag."""

    robot_id: RobotId
    # Software execution (dry run / simulate) is possible for this robot's motions.
    software_execution_ready: bool
    # A hardware backend to the robot's own action authority is configured.
    physical_backend_configured: bool
    # NOT_ACCEPTED until a hardware-acceptance stage (never toggled from the dashboard).
    hardware_acceptance: str
    physical_policy_enabled: bool
    physical_execution_allowed: bool
    prerequisites: list[PhysicalPrerequisite]
    # Unmet prerequisite keys, in policy order.
    reasons: list[str]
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
    # What the robot's action authority requires before it executes (empty: nothing reported).
    prerequisites: list[MotionPrerequisite] = Field(default_factory=list)
    # The physical execution policy for this robot now (Stage 22).
    physical: Optional[PhysicalExecutionStatus] = None
