"""Request/response models for REST endpoints other than status."""

from __future__ import annotations

import math
from typing import Any, Literal, Optional

from pydantic import BaseModel, Field, field_validator

from app.models.common import CommandOutcome, CommandRequestBase
from app.models.health import BackendHealth, HealthLevel, RobotHealthSnapshot
from app.models.robots import RobotId
from app.models.status import DataSource, LinkState, LocomotionLimitsModel, Severity


class HealthResponse(BaseModel):
    """GET /api/health: backend health plus every registered robot's health (Stage 11).

    Global payload: no whole-object ``robot_id``. The shell's rule: show the
    backend and the active robot (``active_robot_id``); other robots are
    listed for the selector, never merged into the global state.
    """

    # Backend process liveness ("ok" while it answers).
    status: str
    version: str
    # Legacy (pre-Stage 11): data source and ROS link of the runtime owner's feed.
    mode: DataSource
    uptime_s: float
    ros_link: LinkState
    # Stage 11
    server_time: float = Field(description="Unix epoch milliseconds")
    backend: BackendHealth
    active_robot_id: RobotId
    # Robot whose runtime this backend process owns (one per process, Stage 10).
    runtime_owner_robot_id: Optional[RobotId]
    # The active robot's health level (the global top-bar level).
    level: HealthLevel
    robots: list[RobotHealthSnapshot]


# Stage 30: what a log entry is about (optional; legacy entries may have none).
LogCategory = Literal[
    "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety",
    "perception", "navigation", "ai", "replay", "configuration", "audit",
]


class LogEntry(BaseModel):
    """One dashboard log / audit entry (Stage 30). The first five fields are the original model.

    ``robot_id`` names the robot the entry is about, set explicitly by the code that knows it
    (never inferred from the active selection); None = a global / backend entry. Correlation ids
    are copied only from the request, task or session that produced the entry. Message and
    details are redacted server-side before they are stored.
    """

    seq: int
    timestamp: float = Field(description="Epoch milliseconds")
    severity: Severity
    subsystem: str
    message: str
    robot_id: Optional[RobotId] = None
    category: Optional[LogCategory] = None
    # A short machine code (e.g. "command_forwarded", "command_refused").
    code: Optional[str] = None
    request_id: Optional[str] = None
    task_id: Optional[str] = None
    session_id: Optional[str] = None
    # dry_run / simulate / physical (requests), or the data source (MOCK / ROS) for observations.
    execution_mode: Optional[str] = None
    # Who wrote it: "dashboard", or an external audit (e.g. "unitree_r1_audit").
    source: str = "dashboard"
    details: dict[str, Any] = Field(default_factory=dict)


class DeadmanRequest(CommandRequestBase):
    held: bool


class ExecuteRequest(CommandRequestBase):
    requested: bool


class StopRequest(CommandRequestBase):
    """Optional body of a STOP request: STOP needs no parameters."""


class CmdVelRequest(CommandRequestBase):
    """Operator velocity request.

    Only finiteness is checked here; per-axis limits are checked against the
    configured limits in the teleop service so the error names the axis.
    The ROS teleop core re-validates everything independently.
    """

    vx: float = 0.0
    vy: float = 0.0
    vyaw: float = 0.0

    @field_validator("vx", "vy", "vyaw")
    @classmethod
    def _finite(cls, value: float) -> float:
        if not math.isfinite(value):
            raise ValueError("must be a finite number")
        return value


class CommandResult(CommandOutcome):
    """Outcome of forwarding a teleop command to ROS (or the mock feed).

    ``accepted`` / ``forwarded`` only mean the backend checks passed and the
    request was published. Whether the teleop core accepted it is reported
    in the teleop status.
    """

    forwarded: bool
    source: DataSource


class TopicConfig(BaseModel):
    bridge_status: str
    bridge_capabilities: str
    teleop_status: str
    teleop_cmd_vel: str
    teleop_deadman: str
    teleop_execute_enable: str


class RobotTopicConfig(BaseModel):
    low_state: str
    robot_states: str
    odometer: str
    fall_down: str
    ai_subtitle: str


class NetworkConfig(BaseModel):
    """Where the dashboard listens and how it reaches ROS 2."""

    host: str
    port: int
    # Always true: the backend binds loopback only and has no CORS.
    local_only: bool
    # RMW_IMPLEMENTATION from the environment; None = the ROS distro default.
    rmw_implementation: Optional[str]


class ExecutionConfig(BaseModel):
    """Execution facts (not settings): the dashboard cannot enable motion."""

    physical_execution_enabled: bool
    motion_execution_path: bool
    detail: str


class TeleopDefaultsModel(BaseModel):
    vx: float
    vy: float
    vyaw: float


class SystemIdentity(BaseModel):
    """Static facts about this installation (configuration, not telemetry)."""

    robot_model: str
    robot_variant: str
    sdk: str
    ros_distro: str
    workstation: str


class DashboardConfig(BaseModel):
    """Read-only backend configuration.

    Mixed scope (Stage 05.01 G25). ``feed_robot_id`` names the robot served by
    the configured data feed; these fields describe that robot's feed and
    command path: ``identity``, ``topics``, ``robot_topics``, ``limits``,
    ``teleop_defaults``, ``teleop_watchdog_ms``, ``deadman_lease_ms``,
    ``stale_thresholds_ms``, ``robot_summary_hz``, ``execution``. All other
    fields are global dashboard settings. There is deliberately no
    whole-object ``robot_id``.
    """

    version: str
    feed_robot_id: RobotId
    identity: SystemIdentity
    mode: DataSource
    mock_scenario: Optional[str]
    telemetry_hz: float
    ros_domain_id: int
    ros_namespace: str
    topics: TopicConfig
    limits: LocomotionLimitsModel
    teleop_defaults: TeleopDefaultsModel
    teleop_watchdog_ms: int
    deadman_lease_ms: int
    stale_thresholds_ms: dict[str, int]
    log_buffer_size: int
    robot_topics: RobotTopicConfig
    robot_summary_hz: float
    network: NetworkConfig
    execution: ExecutionConfig
