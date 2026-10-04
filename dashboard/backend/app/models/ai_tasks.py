"""Robot-neutral AI context and task orchestration models (Stage 28).

The AI layer reads a robot's common state and proposes tasks made of steps
that each name an approved common capability (inspect state, motion,
manipulation, navigation, wait, report) and, for commands, an action id of
that robot's own common catalog. It is not a command authority: every
command step is dispatched through the common services (and so the Stage 21
command guard and the Stage 22 physical execution policy) of the task's own
robot. No field can carry an SDK method, a vendor message, joints or code.

    GET  /api/robots/{robot_id}/ai/context                 common state the planner may read
    GET  /api/robots/{robot_id}/ai/tasks                   that robot's tasks (newest first)
    POST /api/robots/{robot_id}/ai/tasks                   propose (explicit robot)
    POST /api/robots/{robot_id}/ai/tasks/{task_id}/run     run / resume (explicit robot)
    POST /api/robots/{robot_id}/ai/tasks/{task_id}/cancel  cancel (explicit robot)
"""

from __future__ import annotations

from enum import Enum
from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.common import CommandRequestBase
from app.models.motions import MotionMode, MotionState
from app.models.navigation import Pose
from app.models.robots import CapabilityKey, CapabilitySupport, RobotId
from app.models.sensors import SensorState

# ---- context ------------------------------------------------------------------------------------------

ActionDomain = Literal["motion", "manipulation", "navigation"]
InspectTarget = Literal["health", "sensors", "safety", "perception", "navigation", "manipulation"]
WaitCondition = Literal["no_active_motion"]


class ContextAction(BaseModel):
    """One action the robot's common catalogs offer (the only actions a plan may name)."""

    domain: ActionDomain
    action_id: str
    label: str
    # Modes it may be requested in now (from the robot's own catalog); physical is never offered here.
    modes: list[MotionMode] = Field(default_factory=list)
    protected: bool = False
    hazard: Optional[str] = None


class ContextSection(BaseModel):
    """A summary of one common read (state + reason), never raw vendor data."""

    key: str
    state: str
    available: bool
    detail: str = ""


class AiContext(BaseModel):
    """What the AI layer may know about one robot: common snapshots only."""

    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    name: str
    selected: bool
    capabilities: dict[CapabilityKey, CapabilitySupport]
    health: ContextSection
    # Stage 21 command policy answers for software commands (dry run / simulate) and movement.
    software_commands_allowed: bool
    software_commands_reason: Optional[str] = None
    # The policy's refusal code (e.g. ROBOT_COMMAND_TARGET_MISMATCH: another robot is selected).
    software_commands_code: Optional[str] = None
    movement_commands_allowed: bool
    # The robot's motion path can simulate now (its action authority's simulation backend), and why not.
    simulation_available: bool = False
    simulation_detail: str = ""
    sections: list[ContextSection] = Field(default_factory=list)
    actions: list[ContextAction] = Field(default_factory=list)
    # Stage 22: physical execution for this robot (always refused today; the AI layer cannot change it).
    physical_execution_allowed: bool
    physical_reasons: list[str] = Field(default_factory=list)
    issues: list[str] = Field(default_factory=list)
    current_task: Optional[str] = None


# ---- tasks ----------------------------------------------------------------------------------------------


class TaskStatus(str, Enum):
    PROPOSED = "PROPOSED"  # the planner's proposal, not yet checked
    VALIDATED = "VALIDATED"  # every step resolved against the robot's catalogs and policies
    READY = "READY"  # validated and the robot is the active robot: may run
    RUNNING = "RUNNING"  # a step's request is in progress on the robot's own path
    WAITING = "WAITING"  # stopped before a step until a condition holds (e.g. robot switched back)
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"  # the plan cannot run (invalid, unsupported, protected, physical)
    CANCELLED = "CANCELLED"


TERMINAL_TASK_STATES = frozenset({TaskStatus.COMPLETED, TaskStatus.FAILED, TaskStatus.REJECTED, TaskStatus.CANCELLED})


class StepKind(str, Enum):
    INSPECT_STATE = "inspect_state"
    MOTION = "motion"
    MANIPULATION = "manipulation"
    NAVIGATE = "navigate"
    WAIT = "wait"
    REPORT = "report"


COMMAND_KINDS = frozenset({StepKind.MOTION, StepKind.MANIPULATION, StepKind.NAVIGATE})


class StepStatus(str, Enum):
    PENDING = "PENDING"
    VALID = "VALID"
    BLOCKED = "BLOCKED"  # refused at validation: never dispatched
    RUNNING = "RUNNING"  # dispatched; the robot's path reports it in progress
    DONE = "DONE"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"
    CANCELLED = "CANCELLED"


class AiReason(str, Enum):
    """Normalized reasons for blocked steps and stopped tasks (common error structure)."""

    UNSUPPORTED_CAPABILITY = "unsupported_capability"
    STALE_CONTEXT = "stale_context"
    RUNTIME_UNAVAILABLE = "runtime_unavailable"
    ACTION_PROTECTED = "action_protected"
    PHYSICAL_EXECUTION_DISABLED = "physical_execution_disabled"
    INVALID_PLAN = "invalid_plan"
    ROBOT_SWITCHED = "robot_switched"
    TASK_CONFLICT = "task_conflict"
    MODE_NOT_OFFERED = "mode_not_offered"
    REQUEST_FAILED = "request_failed"


class ProposedStep(BaseModel):
    """One step as a planner proposes it. Strict: no field for an SDK method, code, joints or a robot id."""

    model_config = {"extra": "forbid"}

    kind: StepKind
    description: str = Field("", max_length=200)
    # Command steps: an id of the robot's own common catalog (checked against it before anything runs).
    action_id: Optional[str] = Field(None, min_length=1, max_length=64, pattern=r"^[A-Za-z0-9_.:-]+$")
    # inspect_state: which common read.
    target: Optional[InspectTarget] = None
    # navigate: a goal pose for the robot's own navigation.
    pose: Optional[Pose] = None
    # manipulation actions with param "closure" (validated by the robot's path).
    closure: Optional[float] = None
    # wait: a condition from a fixed set (no sleep, no code).
    condition: Optional[WaitCondition] = None

    @model_validator(mode="after")
    def _fields_fit_kind(self) -> "ProposedStep":
        needs_action = self.kind in (StepKind.MOTION, StepKind.MANIPULATION)
        if needs_action != (self.action_id is not None):
            raise ValueError(f"{self.kind.value}: action_id is {'required' if needs_action else 'not allowed'}")
        if (self.kind == StepKind.INSPECT_STATE) != (self.target is not None):
            raise ValueError("inspect_state needs a target (and only it)")
        if (self.kind == StepKind.NAVIGATE) != (self.pose is not None):
            raise ValueError("navigate needs a pose (and only it)")
        if (self.kind == StepKind.WAIT) != (self.condition is not None):
            raise ValueError("wait needs a condition (and only it)")
        if self.closure is not None and self.kind != StepKind.MANIPULATION:
            raise ValueError("closure is a manipulation parameter")
        return self


class PlanProposal(BaseModel):
    """What a planner returns: steps only. Which robot and mode is the orchestrator's business."""

    model_config = {"extra": "forbid"}

    summary: str = Field("", max_length=300)
    steps: list[ProposedStep] = Field(default_factory=list, max_length=12)


class PlanStep(ProposedStep):
    """A step of a task: the proposal plus what the orchestrator decided and observed."""

    model_config = {"extra": "forbid"}

    index: int
    status: StepStatus = StepStatus.PENDING
    reason: Optional[AiReason] = None
    detail: str = ""
    # The common request this step created (motion / manipulation / navigation), if any.
    request_id: Optional[str] = None
    request_state: Optional[str] = None


class Task(BaseModel):
    task_id: str
    # The robot that owns the task: fixed at creation, never changed by a selection switch.
    robot_id: RobotId
    intent: str
    mode: MotionMode
    status: TaskStatus
    reason: Optional[AiReason] = None
    detail: str = ""
    planner: str
    summary: str = ""
    steps: list[PlanStep]
    current_step: Optional[int] = None
    created_at: float = Field(description="Epoch milliseconds")
    updated_at: float = Field(description="Epoch milliseconds")
    # When the context the plan was validated against was read.
    context_time: float = Field(description="Epoch milliseconds")

    @model_validator(mode="after")
    def _truthful(self) -> "Task":
        if self.mode == MotionMode.PHYSICAL and self.status not in (TaskStatus.REJECTED, TaskStatus.PROPOSED):
            raise ValueError("a physical task can only be rejected (Stage 22)")
        if self.status == TaskStatus.RUNNING and not any(s.status == StepStatus.RUNNING for s in self.steps):
            raise ValueError("RUNNING needs a step whose request is in progress")
        if self.status == TaskStatus.COMPLETED and any(s.status not in (StepStatus.DONE, StepStatus.SKIPPED) for s in self.steps):
            raise ValueError("COMPLETED needs every step done")
        return self


class TaskList(BaseModel):
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    planner: str
    planner_detail: str
    tasks: list[Task]


class TaskProposalRequest(CommandRequestBase):
    """Propose a task for the robot in the URL (never ``active``)."""

    model_config = {"extra": "forbid"}

    intent: str = Field(min_length=1, max_length=300)
    # Software modes only are runnable; physical is accepted here only to be rejected by policy.
    mode: MotionMode = MotionMode.DRY_RUN


# Request states that end a step (the robot path's own lifecycle, Stage 20).
STEP_DONE_STATES = frozenset({MotionState.VALIDATED.value, MotionState.COMPLETED.value, MotionState.ACKNOWLEDGED.value,
                              "SUCCEEDED"})
STEP_FAILED_STATES = frozenset({MotionState.REJECTED.value, MotionState.FAILED.value, MotionState.TIMED_OUT.value,
                                MotionState.UNCONFIRMED.value, "CANCELED"})
SECTION_STALE_STATES = frozenset({SensorState.STALE.value, SensorState.NO_DATA.value, SensorState.ERROR.value})
