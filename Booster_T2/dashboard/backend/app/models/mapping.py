"""The dashboard's RTAB-Map mapping (Navigation page): head RGB-D camera + IMU.

Like the perception runtime, this is computed by the dashboard (RTAB-Map runs
on this computer, started on demand), not reported by the robot:

    GET    /api/robots/{robot_id}/navigation/mapping                    status, inputs, SLAM, pose, saved maps
    PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map}  start / stop mapping (active robot only)
    GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N         the occupancy grid cells (binary)
    PUT    /api/robots/{robot_id}/navigation/maps/{name}                save the stopped map under a name
    DELETE /api/robots/{robot_id}/navigation/maps/{name}                delete a saved map
    GET    /api/robots/{robot_id}/navigation/maps/{name}/grid           a saved map's grid cells (binary)

Grid cells are one byte each, row 0 at the grid origin (``y`` up): 0 free,
100 occupied, 1-99 the occupancy probability, 255 unknown (ROS OccupancyGrid).
"""

from __future__ import annotations

from enum import Enum
from typing import Literal, Optional

from pydantic import BaseModel, Field

from app.models.robots import RobotId

MAP_NAME_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$"


class MappingState(str, Enum):
    UNAVAILABLE = "UNAVAILABLE"  # this robot / backend cannot map (reason in detail)
    IDLE = "IDLE"  # not running
    STARTING = "STARTING"  # RTAB-Map launched, inputs not flowing yet
    MAPPING = "MAPPING"  # odometry and the SLAM graph update
    STOPPING = "STOPPING"  # RTAB-Map is writing its database
    ERROR = "ERROR"  # RTAB-Map exited by itself, or could not start (detail, log)


class InputState(str, Enum):
    OK = "OK"
    WAITING = "WAITING"  # expected, not received yet
    WARNING = "WARNING"  # used, with an assumption or a degraded value (detail)
    MISSING = "MISSING"  # mapping cannot start / run without it


class MappingInput(BaseModel):
    key: Literal["color", "depth", "camera_info", "imu", "tf", "clock"]
    label: str
    state: InputState
    source: Optional[str] = None  # topic or frame
    value: Optional[str] = None  # e.g. "640×480 · 15 Hz"
    detail: str = ""


class GridInfo(BaseModel):
    seq: int
    width: int
    height: int
    resolution_m: float
    origin_x: float
    origin_y: float
    url: str
    age_s: Optional[float] = None
    free_m2: float = 0.0
    occupied_m2: float = 0.0


class MapPose(BaseModel):
    frame: str
    x: float
    y: float
    z: Optional[float] = None
    yaw: Optional[float] = Field(None, description="radians")


class OdometryStatus(BaseModel):
    tracking: Literal["OK", "LOST", "WAITING"]
    inliers: Optional[int] = None
    features: Optional[int] = None
    time_ms: Optional[float] = None
    rate_hz: Optional[float] = None
    lost_events: int = 0


class SlamStatus(BaseModel):
    nodes: Optional[int] = None
    working_memory: Optional[int] = None
    loop_closures: int = 0
    last_loop_id: Optional[int] = None
    time_ms: Optional[float] = None
    rate_hz: Optional[float] = None
    path_length_m: Optional[float] = None


class BodyStatus(BaseModel):
    """What the T2 node computed from /low_state: trunk height above the floor, tilt, head angles (radians)."""

    height_m: Optional[float] = None
    roll: Optional[float] = None
    pitch: Optional[float] = None
    head_yaw: Optional[float] = None
    head_pitch: Optional[float] = None


class DatabaseStatus(BaseModel):
    path: str
    exists: bool
    size_mb: Optional[float] = None
    # The working map changed since it was saved or loaded (starting a new map discards it).
    unsaved: bool = False
    # The saved map the working database was loaded from, if any.
    loaded_from: Optional[str] = None


class SavedMap(BaseModel):
    name: str
    created_ms: float
    size_mb: float
    width: Optional[int] = None
    height: Optional[int] = None
    resolution_m: Optional[float] = None
    nodes: Optional[int] = None
    grid_url: Optional[str] = None


class MappingStatus(BaseModel):
    robot_id: RobotId
    server_time: float
    available: bool
    active: bool
    state: MappingState
    detail: str
    mode: Optional[Literal["new", "continue"]] = None
    elapsed_s: Optional[float] = None
    pid: Optional[int] = None
    cpu_percent: Optional[float] = None
    inputs: list[MappingInput] = []
    odometry: Optional[OdometryStatus] = None
    slam: Optional[SlamStatus] = None
    body: Optional[BodyStatus] = None
    pose: Optional[MapPose] = None
    path: list[tuple[float, float]] = []
    grid: Optional[GridInfo] = None
    database: Optional[DatabaseStatus] = None
    maps: list[SavedMap] = []
    log: list[str] = []
    can_start: bool = False
    can_stop: bool = False
    can_save: bool = False


class MappingRequest(BaseModel):
    """Start (``run``) or stop mapping. ``mode`` "new" starts an empty map; "continue" extends the
    working map, or the saved map ``map`` (copied into the working map first)."""

    model_config = {"extra": "forbid"}

    run: bool
    mode: Literal["new", "continue"] = "new"
    map: Optional[str] = Field(None, pattern=MAP_NAME_PATTERN)
