"""A robot's own (native) audit records, normalized read-only (Stage 30).

``GET /api/robots/{robot_id}/audit``: what the robot's own project recorded
(e.g. the Unitree R1 command audit), as common log entries. The files are
read, never written, moved or copied; reading builds no runtime.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from app.models.api import LogEntry
from app.models.robots import RobotId


class NativeAudit(BaseModel):
    robot_id: RobotId
    # Whether this robot has a native audit the dashboard can read.
    available: bool
    detail: str
    # Where it is read from (directory name only).
    location: str = ""
    # Newest last, at most ``limit``; ``seq`` numbers the returned entries only (not the dashboard log).
    entries: list[LogEntry] = Field(default_factory=list)
    truncated: bool = False
