"""Robot-neutral recorded-session replay models (Stage 29).

Replay is observational: recorded frames are data, shown as the robot's past.
Every replay response carries ``source = "REPLAY"`` (never LIVE / MOCK / ROS)
and the robot that recorded the session; the active robot selection never
changes it. Recorded command events (teleop, motion, manipulation,
navigation, AI tasks) are displayed and never re-issued.

    GET  /api/replay/sessions                          discovered sessions (metadata only)
    GET  /api/replay/sessions/{session_id}             one session's metadata and issues
    GET  /api/replay/sessions/{session_id}/frames      bounded page of frames (cursor: after_sequence)
    GET  /api/replay/sessions/{session_id}/state       replay-visible state at a timestamp (seek)
    POST /api/replay/import                            validate and store a session file (data only)
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import BaseModel, Field, model_validator

from app.models.robots import RobotId

REPLAY_SOURCE = "REPLAY"
# Dashboard replay format versions this backend reads; anything newer is refused, never guessed.
SUPPORTED_SCHEMA_VERSIONS = (1,)
CURRENT_SCHEMA_VERSION = 1
SESSION_ID_PATTERN = r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,95}$"
STREAM_PATTERN = r"^[a-z][a-z0-9_.-]{0,63}$"

# How a stream is shown. Command events are history: displayed, never dispatched.
StreamKind = Literal["telemetry", "command_event", "log", "unknown"]
SessionStatus = Literal["valid", "invalid", "empty", "unsupported_schema"]
SourceType = Literal["booster_section30", "dashboard"]

TELEMETRY_STREAMS = frozenset({
    "imu", "odometry", "low_level_state", "posture_state", "arm_state", "head_state", "battery_state",
    "system_health", "mode_status", "locomotion_supervisor", "sensors", "health", "safety", "perception",
    "navigation_state", "manipulation_state", "joint_state", "robot_state",
})
COMMAND_EVENT_STREAMS = frozenset({
    "keyboard_teleop", "gamepad_teleop", "remote_controller", "action_validation", "action_sequence",
    "trained_trajectory", "teleop", "motion", "manipulation", "navigation", "ai_task",
})
LOG_STREAMS = frozenset({"log", "logs"})


def stream_kind(stream: str) -> StreamKind:
    if stream in TELEMETRY_STREAMS:
        return "telemetry"
    if stream in COMMAND_EVENT_STREAMS:
        return "command_event"
    if stream in LOG_STREAMS:
        return "log"
    return "unknown"


class ReplayIssue(BaseModel):
    severity: Literal["info", "warning", "error"]
    code: str
    message: str
    line: Optional[int] = None


class StreamInfo(BaseModel):
    name: str
    kind: StreamKind
    frames: int


class ReplaySessionInfo(BaseModel):
    session_id: str
    # The robot that recorded the session (from the file or its root), never the active robot.
    # None only for a file whose header never named a registered robot (status not valid / empty).
    robot_id: Optional[RobotId]
    robot_display_name: Optional[str] = None
    robot_model: Optional[str] = None
    schema_version: int
    source_type: SourceType
    source: Literal["REPLAY"] = REPLAY_SOURCE
    file_name: str
    status: SessionStatus
    started_at_ns: Optional[int] = None
    ended_at_ns: Optional[int] = None
    duration_ns: Optional[int] = None
    frame_count: int = 0
    available_streams: list[StreamInfo] = Field(default_factory=list)
    created_at: Optional[float] = Field(None, description="Epoch milliseconds (file modification time)")
    notes: Optional[str] = None
    issues: list[ReplayIssue] = Field(default_factory=list)

    @model_validator(mode="after")
    def _owned(self) -> "ReplaySessionInfo":
        if self.robot_id is None and self.status in ("valid", "empty"):
            raise ValueError("a readable session belongs to a robot")
        if self.status != "valid" and self.frame_count:
            raise ValueError("only a valid session has frames")
        return self


class ReplaySessionList(BaseModel):
    source: Literal["REPLAY"] = REPLAY_SOURCE
    sessions: list[ReplaySessionInfo]
    # Where sessions are looked for (names only), and why a root was skipped.
    roots: list[str] = Field(default_factory=list)
    issues: list[ReplayIssue] = Field(default_factory=list)


class ReplayFrame(BaseModel):
    """One recorded frame. ``payload`` is data only: never evaluated, executed or dispatched."""

    sequence: int
    timestamp_ns: int
    # timestamp_ns minus the session start: small enough for exact browser numbers (absolute ns exceed 2^53).
    offset_ns: int = 0
    robot_id: RobotId
    stream: str
    kind: StreamKind
    payload: dict[str, Any]
    source: Literal["REPLAY"] = REPLAY_SOURCE


class ReplayFramePage(BaseModel):
    session_id: str
    robot_id: RobotId
    source: Literal["REPLAY"] = REPLAY_SOURCE
    frames: list[ReplayFrame]
    total: int
    # Cursor for the next page (pass as after_sequence), None at the end.
    next_after_sequence: Optional[int] = None


class ReplayState(BaseModel):
    """What the replay shows at one instant: the latest recorded frame of each stream at or before
    ``at_ns`` (nothing after it, nothing interpolated) and the recorded events up to it."""

    session_id: str
    robot_id: RobotId
    source: Literal["REPLAY"] = REPLAY_SOURCE
    at_ns: int
    offset_ns: int
    started_at_ns: int
    ended_at_ns: int
    duration_ns: int
    # Index (0-based) of the last frame at or before at_ns; None before the first frame.
    frame_index: Optional[int] = None
    frames_seen: int = 0
    streams: list[ReplayFrame] = Field(default_factory=list)
    # The most recent command / log events at or before at_ns, oldest first (bounded).
    events: list[ReplayFrame] = Field(default_factory=list)


class ReplayImportRequest(BaseModel):
    """A replay file as data. The name is a plain file name (no directories); nothing is executed."""

    model_config = {"extra": "forbid"}

    file_name: str = Field(min_length=1, max_length=80, pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}(\.[A-Za-z0-9]{1,12}){0,2}$")
    content: str = Field(min_length=1)
    # Needed for a header-less Section 30 file; a dashboard file names its robot itself.
    robot_id: Optional[RobotId] = None


class ReplayImportResult(BaseModel):
    source: Literal["REPLAY"] = REPLAY_SOURCE
    session: ReplaySessionInfo
    stored_as: str
