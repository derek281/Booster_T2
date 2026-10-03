"""Request/response models for REST endpoints other than status."""

from __future__ import annotations

import math
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from app.models.robots import RobotId
from app.models.status import DataSource, LinkState, LocomotionLimitsModel, Severity


class HealthResponse(BaseModel):
    status: str
    version: str
    mode: DataSource
    uptime_s: float
    ros_link: LinkState


class LogEntry(BaseModel):
    seq: int
    timestamp: float = Field(description="Epoch milliseconds")
    severity: Severity
    subsystem: str
    message: str


class DeadmanRequest(BaseModel):
    held: bool


class ExecuteRequest(BaseModel):
    requested: bool


class CmdVelRequest(BaseModel):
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


class CommandResult(BaseModel):
    """Outcome of forwarding a command to ROS (or the mock feed).

    ``forwarded`` only means the request was published. Whether it was
    accepted is reported by the teleop core via /api/teleop/status.
    """

    # Robot whose command path received the request (Stage 05).
    robot_id: RobotId
    forwarded: bool
    source: DataSource
    message: str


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
