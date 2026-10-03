"""Runtime lifecycle and connection models (Stage 10).

Five different facts, kept apart on purpose:

* runtime loaded         a runtime object for the robot exists in this process
* transport initialized  its transport (ROS 2 context, DDS participant) was set up by this process
* robot connected        evidence that the robot's data arrives (``ConnectionState``)
* telemetry fresh        the newest robot data is younger than its threshold (``Freshness``)
* commands enabled       the backend would accept a command for the robot now

``RuntimeState`` is the lifecycle owned by ``RobotRuntimeManager``;
``ConnectionState`` is the Stage 01 section 11 model, derived from the
robot's own evidence (adapter) while its runtime runs.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Iterable, Optional

from pydantic import BaseModel, Field

from app.models.common import ErrorCode, ExecutionMode
from app.models.robots import RobotId
from app.models.status import DataSource, Freshness, Severity


class RuntimeState(str, Enum):
    """Lifecycle of one robot's runtime in this backend process."""

    UNLOADED = "UNLOADED"  # no runtime object in this process
    LOADING = "LOADING"  # being constructed / attached
    LOADED = "LOADED"  # exists; transport / state reception not running
    STARTING = "STARTING"
    RUNNING = "RUNNING"  # transport / state reception started
    STOPPING = "STOPPING"
    UNAVAILABLE = "UNAVAILABLE"  # cannot be loaded here (configuration, policy)
    FAILED = "FAILED"  # load or start raised


class ConnectionState(str, Enum):
    """Stage 01 section 11. MOCK is a data source, not a connection state."""

    OFFLINE = "OFFLINE"
    CONNECTING = "CONNECTING"
    CONNECTED = "CONNECTED"
    RECONNECTING = "RECONNECTING"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    ERROR = "ERROR"


# Stage 01 section 11: a robot's state is its worst hop, by this precedence.
CONNECTION_PRECEDENCE: tuple[ConnectionState, ...] = (
    ConnectionState.ERROR,
    ConnectionState.OFFLINE,
    ConnectionState.RECONNECTING,
    ConnectionState.CONNECTING,
    ConnectionState.STALE,
    ConnectionState.DEGRADED,
    ConnectionState.CONNECTED,
)


def worst_connection(states: Iterable[ConnectionState]) -> ConnectionState:
    """Worst of ``states`` by the Stage 01 precedence; OFFLINE when empty."""
    present = set(states)
    if not present:
        return ConnectionState.OFFLINE
    return next(s for s in CONNECTION_PRECEDENCE if s in present)


class ConnectionHop(BaseModel):
    """One hop between the backend and the robot (Stage 01 section 11 hop table)."""

    key: str
    label: str
    state: ConnectionState
    detail: str = ""
    # Commands travel this hop (Stage 21): only command-path hops decide movement permission.
    command_path: bool = True


class CommandPermission(BaseModel):
    """Whether the backend accepts one kind of command for this robot now (Stage 21)."""

    # "movement" | "stop" | "software" (app.services.command_policy.CommandKind)
    kind: str
    allowed: bool
    code: Optional[ErrorCode] = None
    # Structured reason (app.services.command_policy.CommandReason), None when allowed.
    reason: Optional[str] = None
    message: Optional[str] = None


class RobotIssue(BaseModel):
    """One structured problem or note about a robot (never a raw exception)."""

    code: str
    severity: Severity
    message: str
    subsystem: str
    # The condition may clear without operator action (e.g. a link that comes back).
    retryable: bool = False
    timestamp: float = Field(description="Unix epoch milliseconds when observed")


class RuntimeEvidence(BaseModel):
    """What a robot's adapter observes about its runtime now.

    Built from state the adapter already holds; producing it never creates a
    runtime, connects or opens a transport. Robot-specific detail goes in
    ``extensions`` (keyed by meaning, not by robot).
    """

    connection: ConnectionState
    detail: str
    hops: list[ConnectionHop] = Field(default_factory=list)
    # Freshness of the robot's primary state stream; None = no stream in this process.
    telemetry: Optional[Freshness] = None
    # None = not applicable (e.g. mock feed: no transport).
    transport_initialized: Optional[bool] = None
    state_reception_started: Optional[bool] = None
    issues: list[RobotIssue] = Field(default_factory=list)
    extensions: dict[str, Any] = Field(default_factory=dict)


class RobotRuntimeSnapshot(BaseModel):
    """GET /api/robots/{robot_id}/runtime: lifecycle and connection of one robot.

    Fields the robot cannot know are None, never guessed.
    """

    robot_id: RobotId
    server_time: float = Field(description="Unix epoch milliseconds")
    # Operator selection only; not command authority.
    selected: bool
    # This process owns this robot's runtime (one runtime per process, Stage 10 policy).
    runtime_owner: bool
    adapter_attached: bool
    runtime_state: RuntimeState
    runtime_loaded: bool
    transport_initialized: Optional[bool]
    state_reception_started: Optional[bool]
    connection_state: ConnectionState
    hops: list[ConnectionHop]
    telemetry: Optional[Freshness]
    # Would the backend accept a movement command for this robot now? (paths, selection, lifecycle)
    commands_enabled: bool
    command_block_code: Optional[ErrorCode]
    command_block_reason: Optional[str]
    # Per command kind (movement, stop, software), from the one command policy (Stage 21).
    command_permissions: list[CommandPermission] = Field(default_factory=list)
    # Always False until Stage 43.
    physical_commands_enabled: bool
    data_source: Optional[DataSource]
    execution_mode: Optional[ExecutionMode]
    # Can this process give the runtime up (stop and unload) without exiting?
    releasable: bool
    release_detail: Optional[str]
    detail: str
    last_transition: Optional[float] = Field(description="Unix epoch milliseconds of the last lifecycle transition")
    error: Optional[str]
