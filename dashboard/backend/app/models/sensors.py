"""Robot-neutral sensor snapshot (Stage 23).

One model for every robot's sensor data: ``GET /api/robots/{robot_id}/sensors``.
Each robot's adapter translates its own data into it; nothing here knows a
robot, a transport or a vendor message.

Every group is always present and says what it is, so the frontend never has
to infer support from missing fields:

    supported   the robot's dashboard integration has a source for this group
    available   values are present now (state LIVE or STALE)
    state       see ``SensorState``
    freshness   the source's Stage 11 freshness (None = no live source)
    timestamp   wall-clock epoch ms of the newest data (None = unknown)
    source      where the data comes from (topic, stream), None without one
    origin      ROBOT / MOCK / NONE: simulated data is always labelled
    reason      why the group is not LIVE, or a detail
    values      the group's typed values; None unless available

Missing data is ``None`` (or a group state), never zero. Units are explicit
in the value models. Robot-specific detail goes to ``extensions`` (per joint,
per group, or ``SensorSnapshot.extensions[<robot_id>]``).
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Literal, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.robots import CapabilitySupport, RobotId
from app.models.status import Freshness


class SensorState(str, Enum):
    LIVE = "LIVE"  # fresh data from the source
    STALE = "STALE"  # data received, older than the source's stale threshold (values kept, marked)
    NO_DATA = "NO_DATA"  # the source exists here, nothing usable received yet
    ERROR = "ERROR"  # the source reported an error or malformed data
    UNAVAILABLE = "UNAVAILABLE"  # supported, but no source in this backend now (runtime not loaded / not started)
    NOT_REPORTED = "NOT_REPORTED"  # no interface brings this data to the dashboard for this robot
    INTEGRATION_PENDING = "INTEGRATION_PENDING"  # the robot's sensors are not integrated yet
    UNSUPPORTED = "UNSUPPORTED"  # the robot has no sensors capability in the dashboard


# States with values on screen.
AVAILABLE_STATES = frozenset({SensorState.LIVE, SensorState.STALE})
# States of a group the robot's integration has no source for.
UNSUPPORTED_STATES = frozenset({SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED})


class SensorOrigin(str, Enum):
    ROBOT = "ROBOT"  # read from the robot's own interface
    MOCK = "MOCK"  # simulated by the dashboard's mock feed
    DASHBOARD = "DASHBOARD"  # measured on the computer the dashboard runs on (not the robot)
    NONE = "NONE"  # no data source


SensorGroupKey = Literal[
    "joints",
    "imu",
    "battery",
    "temperatures",
    "compute",
    "network",
    "odometry",
    "contact",
    "cameras",
    "depth",
    "lidar",
    "audio",
]


class SensorSource(BaseModel):
    """One data source behind the groups (a topic or stream), with its own freshness."""

    key: str
    name: str
    state: SensorState
    rate_hz: Optional[float] = None
    freshness: Optional[Freshness] = None
    error: Optional[str] = None


# ---- values ---------------------------------------------------------------------------------


class Vector3(BaseModel):
    x: Optional[float] = None
    y: Optional[float] = None
    z: Optional[float] = None
    unit: str


class Orientation(BaseModel):
    """Euler angles as the robot reports them."""

    roll: Optional[float] = None
    pitch: Optional[float] = None
    yaw: Optional[float] = None
    unit: Literal["rad"] = "rad"


class Quaternion(BaseModel):
    w: Optional[float] = None
    x: Optional[float] = None
    y: Optional[float] = None
    z: Optional[float] = None


class JointReading(BaseModel):
    """One joint as the robot reports it. Absent quantities are None."""

    name: str
    # The robot's own index for this joint (its layout), None if it has none.
    index: Optional[int] = None
    # Body part from the robot's own joint layout, None when the layout is unknown.
    group: Optional[str] = None
    # False: the robot's layout names this joint, but its data was not reported.
    reported: bool = True
    position: Optional[float] = None
    velocity: Optional[float] = None
    effort: Optional[float] = None
    temperature_c: Optional[float] = None
    extensions: dict[str, Any] = Field(default_factory=dict)


class JointValues(BaseModel):
    joints: list[JointReading] = Field(default_factory=list)
    # Name of the robot's joint layout; None = unrecognised (names are generated from indices).
    layout: Optional[str] = None
    # Joints the robot's layout expects; None = unknown. Never assumed equal between robots.
    expected_count: Optional[int] = None
    units: dict[str, str] = Field(
        default_factory=lambda: {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"}
    )


class ImuValues(BaseModel):
    orientation: Optional[Orientation] = None
    quaternion: Optional[Quaternion] = None
    angular_velocity: Optional[Vector3] = None  # rad/s
    linear_acceleration: Optional[Vector3] = None  # m/s²
    frame: Optional[str] = None


class BatteryValues(BaseModel):
    percent: Optional[float] = None
    voltage_v: Optional[float] = None
    current_a: Optional[float] = None
    temperature_c: Optional[float] = None
    charging: Optional[bool] = None


class TemperatureReading(BaseModel):
    name: str
    celsius: float
    # What is measured: motor, cpu, battery, ...
    kind: str
    group: Optional[str] = None


class TemperatureValues(BaseModel):
    readings: list[TemperatureReading] = Field(default_factory=list)
    max_c: Optional[float] = None
    mean_c: Optional[float] = None
    hottest: Optional[str] = None


class ComputeValues(BaseModel):
    # Whose load this is: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name.
    host: Optional[str] = None
    cpu_percent: Optional[float] = None
    cpu_cores: Optional[int] = None
    load_1m: Optional[float] = None
    memory_percent: Optional[float] = None
    memory_used_gb: Optional[float] = None
    memory_total_gb: Optional[float] = None
    cpu_temperature_c: Optional[float] = None
    gpu_name: Optional[str] = None
    gpu_percent: Optional[float] = None
    gpu_memory_percent: Optional[float] = None
    gpu_temperature_c: Optional[float] = None
    # The dashboard's perception worker, share of one core (100 = one core); None when it is not running.
    perception_cpu_percent: Optional[float] = None


class NetworkValues(BaseModel):
    """Whether the robot's data reaches this backend over its transport."""

    transport: str
    link: str
    detail: str = ""


class OdometryValues(BaseModel):
    x: Optional[float] = None
    y: Optional[float] = None
    yaw: Optional[float] = None
    frame: Optional[str] = None
    units: dict[str, str] = Field(default_factory=lambda: {"position": "m", "yaw": "rad"})


class ContactValues(BaseModel):
    contacts: dict[str, Optional[bool]] = Field(default_factory=dict)


class DeviceValues(BaseModel):
    """Cameras, depth, LiDAR, audio: a device inventory with per-device detail."""

    devices: list[dict[str, Any]] = Field(default_factory=list)


# ---- groups -----------------------------------------------------------------------------------


class DataGroup(BaseModel):
    """One group of robot data with its own state (Stage 23; perception sections reuse it in Stage 25)."""

    key: str
    label: str
    supported: bool
    available: bool = False
    state: SensorState
    freshness: Optional[Freshness] = None
    timestamp: Optional[float] = None
    source: Optional[str] = None
    origin: SensorOrigin = SensorOrigin.NONE
    reason: str = ""
    # Hardware the robot's integration knows about for this group (e.g. camera names), no data implied.
    devices: list[str] = Field(default_factory=list)
    extensions: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _consistent(self) -> "DataGroup":
        """No values without data, no data without a source: a group cannot carry a made-up reading."""
        values = getattr(self, "values", None)
        has_data = self.state in AVAILABLE_STATES
        if has_data != (values is not None):
            raise ValueError(f"{self.key}: values are required for LIVE / STALE and forbidden for {self.state.value}")
        if self.available != has_data:
            raise ValueError(f"{self.key}: available must be true exactly when values are present")
        if self.supported == (self.state in UNSUPPORTED_STATES):
            raise ValueError(f"{self.key}: supported={self.supported} contradicts state {self.state.value}")
        return self


class SensorGroup(DataGroup):
    key: SensorGroupKey


class JointGroup(SensorGroup):
    values: Optional[JointValues] = None


class ImuGroup(SensorGroup):
    values: Optional[ImuValues] = None


class BatteryGroup(SensorGroup):
    values: Optional[BatteryValues] = None


class TemperatureGroup(SensorGroup):
    values: Optional[TemperatureValues] = None


class ComputeGroup(SensorGroup):
    values: Optional[ComputeValues] = None


class NetworkGroup(SensorGroup):
    values: Optional[NetworkValues] = None


class OdometryGroup(SensorGroup):
    values: Optional[OdometryValues] = None


class ContactGroup(SensorGroup):
    values: Optional[ContactValues] = None


class DeviceGroup(SensorGroup):
    values: Optional[DeviceValues] = None


class RobotSensor(BaseModel):
    """A robot-specific sensor reading with no common group (e.g. a fall detector)."""

    key: str
    label: str
    state: SensorState
    value: Optional[str] = None
    detail: str = ""
    freshness: Optional[Freshness] = None
    source: Optional[str] = None
    origin: SensorOrigin = SensorOrigin.NONE


GROUP_LABELS: dict[str, str] = {
    "joints": "Joints",
    "imu": "IMU",
    "battery": "Battery",
    "temperatures": "Temperatures",
    "compute": "Compute",
    "network": "Network",
    "odometry": "Odometry",
    "contact": "Contact",
    "cameras": "Cameras",
    "depth": "Depth",
    "lidar": "LiDAR",
    "audio": "Microphones / audio",
}

GROUP_MODELS: dict[str, type[SensorGroup]] = {
    "joints": JointGroup,
    "imu": ImuGroup,
    "battery": BatteryGroup,
    "temperatures": TemperatureGroup,
    "compute": ComputeGroup,
    "network": NetworkGroup,
    "odometry": OdometryGroup,
    "contact": ContactGroup,
    "cameras": DeviceGroup,
    "depth": DeviceGroup,
    "lidar": DeviceGroup,
    "audio": DeviceGroup,
}


class SensorSnapshot(BaseModel):
    # Robot whose sensors these are (source identity, never the active selection).
    robot_id: RobotId
    server_time: float = Field(description="Epoch milliseconds")
    # The robot's sensors capability (adapter support state).
    capability: CapabilitySupport
    # Where this snapshot's data comes from; MOCK is simulated.
    origin: SensorOrigin
    detail: str = ""
    joints: JointGroup
    imu: ImuGroup
    battery: BatteryGroup
    temperatures: TemperatureGroup
    compute: ComputeGroup
    network: NetworkGroup
    odometry: OdometryGroup
    contact: ContactGroup
    cameras: DeviceGroup
    depth: DeviceGroup
    lidar: DeviceGroup
    audio: DeviceGroup
    robot_specific: list[RobotSensor] = Field(default_factory=list)
    sources: list[SensorSource] = Field(default_factory=list)
    # Robot-specific detail, keyed by robot id (``extensions["booster_t2"]``).
    extensions: dict[str, Any] = Field(default_factory=dict)

    def groups(self) -> list[SensorGroup]:
        return [getattr(self, key) for key in GROUP_MODELS]
