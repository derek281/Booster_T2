"""Stable frontend-facing status models.

These models are the dashboard's public contract. ROS message formats are
translated into them in ``app.robots.booster_t2.translator`` so the frontend never
depends on raw ROS JSON. Bump ``SCHEMA_VERSION`` on breaking changes.
"""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.models.robots import RobotId

# 2: robot-specific payloads carry the source robot_id (Stage 05).
SCHEMA_VERSION = 2


class DataSource(str, Enum):
    MOCK = "MOCK"
    ROS = "ROS"


class LinkState(str, Enum):
    """State of one hop in the chain backend <-> ROS 2 <-> robot."""

    CONNECTED = "CONNECTED"
    DEGRADED = "DEGRADED"
    DISCONNECTED = "DISCONNECTED"
    UNKNOWN = "UNKNOWN"
    MOCK = "MOCK"
    ERROR = "ERROR"


class SubsystemState(str, Enum):
    OK = "OK"
    DEGRADED = "DEGRADED"
    STALE = "STALE"
    ERROR = "ERROR"
    OFFLINE = "OFFLINE"
    UNKNOWN = "UNKNOWN"
    NOT_CONFIGURED = "NOT_CONFIGURED"
    MOCK = "MOCK"


class CapabilityState(str, Enum):
    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"
    NOT_CONFIGURED = "NOT_CONFIGURED"
    DRY_RUN = "DRY_RUN"
    ACTIVE = "ACTIVE"
    STALE = "STALE"
    ERROR = "ERROR"
    TEST_LATER = "TEST_LATER"


class ApplicationState(str, Enum):
    """Names from ApplicationStateMachine::StateName() in the C++ core."""

    STARTUP = "STARTUP"
    IDLE = "IDLE"
    READY = "READY"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ERROR = "ERROR"
    SHUTDOWN = "SHUTDOWN"
    UNKNOWN = "UNKNOWN"


class ExecutionState(str, Enum):
    """Physical execution as reported by the core, never decided here.

    DRY_RUN         commands are evaluated but never reach the robot
    EXEC_REQUESTED  operator requested execution; core still dry-run only
    EXECUTING       core reports execution enabled and not dry-run
    """

    DRY_RUN = "DRY_RUN"
    EXEC_REQUESTED = "EXEC_REQUESTED"
    EXECUTING = "EXECUTING"
    UNAVAILABLE = "UNAVAILABLE"
    STALE = "STALE"
    ERROR = "ERROR"


class TeleopState(str, Enum):
    IDLE = "IDLE"
    DRY_RUN = "DRY_RUN"
    ACTIVE = "ACTIVE"
    STOP_REQUIRED = "STOP_REQUIRED"
    STALE = "STALE"
    UNAVAILABLE = "UNAVAILABLE"
    ERROR = "ERROR"


class Severity(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class Freshness(BaseModel):
    """Age of the newest data for one live source.

    ``last_update`` is wall-clock epoch milliseconds for display; ``age_ms``
    is computed from a monotonic clock so it is immune to clock changes.
    """

    received: bool = False
    last_update: Optional[float] = None
    age_ms: Optional[int] = None
    stale: bool = True
    stale_after_ms: int


class Link(BaseModel):
    state: LinkState
    detail: str = ""


class Connections(BaseModel):
    # frontend <-> backend is measured by the browser itself.
    backend_ros: Link
    ros_robot: Link


class BackendInfo(BaseModel):
    version: str
    uptime_s: float
    mode: DataSource


class Velocity(BaseModel):
    vx: float = 0.0
    vy: float = 0.0
    vyaw: float = 0.0


class BridgeStatus(BaseModel):
    """Translated /booster_t2/bridge/status."""

    initialized: Optional[bool] = None
    execution_enabled: Optional[bool] = None
    application_state: ApplicationState = ApplicationState.UNKNOWN
    backend_name: Optional[str] = None
    operation_count: Optional[int] = None
    error: Optional[str] = None
    freshness: Freshness


class TeleopStatus(BaseModel):
    """Translated /booster_t2/teleop/status (RosTeleopCore decision)."""

    state: TeleopState
    valid: Optional[bool] = None
    deadman: Optional[bool] = None
    execute_requested: Optional[bool] = None
    watchdog_ok: Optional[bool] = None
    limits_ok: Optional[bool] = None
    finite: Optional[bool] = None
    stop_required: Optional[bool] = None
    dry_run_only: Optional[bool] = None
    command: Optional[Velocity] = None
    reason: Optional[str] = None
    error: Optional[str] = None
    freshness: Freshness


class TeleopStatusResponse(TeleopStatus):
    """GET /api/teleop/status: the snapshot's teleop block plus its source robot."""

    # Source robot of this data (Stage 05), never the active selection.
    robot_id: RobotId


class CapabilityStatus(BaseModel):
    key: str
    label: str
    state: CapabilityState
    detail: str = ""


class RobotCapabilityStatus(CapabilityStatus):
    """GET /api/capabilities item: one capability of its source robot."""

    # Source robot of this data (Stage 05), never the active selection.
    robot_id: RobotId


class SystemHealth(BaseModel):
    key: str
    label: str
    state: SubsystemState
    detail: str = ""


class RobotStatus(BaseModel):
    """Robot-level summary.

    Fields the bridge does not publish yet stay ``None`` rather than being
    guessed; the UI renders them as UNAVAILABLE.
    """

    link: Link
    sdk: SubsystemState
    sdk_detail: str = ""
    application_state: ApplicationState
    robot_mode: Optional[str] = None
    execution: ExecutionState
    uptime_s: Optional[float] = None


class ImuSummary(BaseModel):
    """IMU from /low_state (radians, rad/s, m/s^2 as published)."""

    roll: Optional[float] = None
    pitch: Optional[float] = None
    yaw: Optional[float] = None
    gyro: list[Optional[float]] = Field(default_factory=list)
    acc: list[Optional[float]] = Field(default_factory=list)


class OdometrySummary(BaseModel):
    x: Optional[float] = None
    y: Optional[float] = None
    theta: Optional[float] = None


class BatterySummary(BaseModel):
    percent: Optional[float] = None
    voltage_v: Optional[float] = None
    current_a: Optional[float] = None
    temperature_c: Optional[float] = None
    # None = the battery does not say (never inferred from the current).
    charging: Optional[bool] = None


class MotorSummary(BaseModel):
    count: int = 0
    max_temp_c: Optional[float] = None
    mean_temp_c: Optional[float] = None
    hottest_index: Optional[int] = None
    lost_total: Optional[int] = None


class JointState(BaseModel):
    """One motor from /low_state (rad, rad/s, Nm, degrees C as published)."""

    index: int
    name: Optional[str] = None
    q: Optional[float] = None
    dq: Optional[float] = None
    tau: Optional[float] = None
    temp_c: Optional[float] = None
    lost: Optional[int] = None


class RobotTopicStatus(BaseModel):
    key: str
    topic: str
    rate_hz: Optional[float] = None
    error: Optional[str] = None
    freshness: Freshness


class RobotLiveState(BaseModel):
    """Robot state read directly from the robot's own ROS 2 topics.

    Values are the last received; check each topic's freshness before
    presenting them as live. ``stale_after_ms == 0`` marks an event topic
    (published on change), which is never considered stale.
    """

    link: Link
    mode: Optional[str] = None
    mode_code: Optional[int] = None
    body_control: Optional[str] = None
    body_control_code: Optional[int] = None
    actions: list[str] = Field(default_factory=list)
    fall_state: Optional[str] = None
    recovery_available: Optional[bool] = None
    imu: Optional[ImuSummary] = None
    odometry: Optional[OdometrySummary] = None
    motors: Optional[MotorSummary] = None
    battery: Optional[BatterySummary] = None
    joints: list[JointState] = Field(default_factory=list)
    # Name of the joint layout used for ``joints[].name`` (None = unnamed).
    joint_layout: Optional[str] = None
    topics: list[RobotTopicStatus] = Field(default_factory=list)


class Alert(BaseModel):
    severity: Severity
    subsystem: str
    message: str


class LocomotionLimitsModel(BaseModel):
    vx_max: float
    vy_max: float
    vyaw_max: float


class DashboardSnapshot(BaseModel):
    schema_version: int = SCHEMA_VERSION
    # Robot that produced this snapshot (the feed's robot), never the active
    # selection. Required: a snapshot without a source robot is not built.
    robot_id: RobotId
    source: DataSource
    server_time: float = Field(description="Epoch milliseconds")
    backend: BackendInfo
    connections: Connections
    robot: RobotStatus
    bridge: BridgeStatus
    teleop: TeleopStatus
    robot_state: RobotLiveState
    capabilities: list[CapabilityStatus]
    health: list[SystemHealth]
    alerts: list[Alert]
    limits: LocomotionLimitsModel
