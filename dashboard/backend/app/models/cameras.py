"""A robot's camera streams as the dashboard shows them (Teleop camera panels).

``GET /api/robots/{robot_id}/cameras`` lists the streams and their state;
``.../cameras/{key}/frame`` is the latest frame as the robot sent it, and
``.../cameras/{key}/stream.mjpg`` a live MJPEG stream of a compressed stream.
Raw images (depth, raw colour) are relayed as pixel bytes and drawn by the
browser. The backend processes no image and never generates a frame.
"""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.models.robots import RobotId


class CameraStreamState(str, Enum):
    LIVE = "LIVE"
    # Frames arrived but none recently.
    STALE = "STALE"
    # Subscribed; no frame has arrived yet.
    WAITING = "WAITING"
    # The subscription failed or frames cannot be decoded.
    ERROR = "ERROR"


class CameraFrameMedia(str, Enum):
    # JPEG / PNG as sent by the robot: shown directly (MJPEG stream).
    COMPRESSED = "COMPRESSED"
    # sensor_msgs/Image pixel bytes; ``frame`` headers give width, height, encoding, step, endianness.
    RAW = "RAW"


class CameraStream(BaseModel):
    key: str
    label: str
    kind: str  # "color" | "depth"
    topic: str
    # The camera this stream belongs to (from the topic path): id, display name, mount.
    camera: str = ""
    camera_label: str = ""
    position: str = "other"  # "head" | "waist" | "other"
    state: CameraStreamState
    detail: str
    fps: Optional[float] = None
    age_ms: Optional[int] = None
    width: Optional[int] = None
    height: Optional[int] = None
    encoding: Optional[str] = None
    # How the latest frame is relayed; None until the first frame.
    media: Optional[CameraFrameMedia] = None
    frame_url: str
    # MJPEG stream of a COMPRESSED stream; None for RAW (the browser polls ``frame_url``).
    stream_url: Optional[str] = None


class CameraList(BaseModel):
    robot_id: RobotId
    # Whether this robot's camera images reach the dashboard at all.
    available: bool
    detail: str
    cameras: list[CameraStream] = Field(default_factory=list)
