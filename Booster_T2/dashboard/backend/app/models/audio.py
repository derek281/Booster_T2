"""A robot's microphone as the dashboard shows it (Sensors page, Microphone panel).

``GET /api/robots/{robot_id}/audio`` is the stream state and its level;
``.../audio/stream.wav`` is the live PCM as an endless WAV (16-bit) for
listening. Reading either with ``monitor`` holds a capture session on the
robot's audio service (the same protocol as the Booster SDK's
AudioCaptureStream); the session ends a few seconds after the last read.
Nothing is generated: without frames from the robot the stream is not LIVE.
"""

from __future__ import annotations

import struct
from enum import Enum
from typing import Optional

from pydantic import BaseModel

from app.models.robots import RobotId


class AudioStreamState(str, Enum):
    # No capture session: nobody is monitoring (sessions are opened on demand).
    IDLE = "IDLE"
    # Registering / opening the capture session, or waiting for the first frame.
    CONNECTING = "CONNECTING"
    LIVE = "LIVE"
    # Frames arrived but none recently.
    STALE = "STALE"
    # The robot's audio service is not on the network (or this robot has none).
    UNAVAILABLE = "UNAVAILABLE"
    # The service refused or failed a call; ``detail`` has its return code.
    ERROR = "ERROR"


class AudioStatus(BaseModel):
    robot_id: RobotId
    # Whether this robot's microphone can reach the dashboard at all.
    available: bool
    state: AudioStreamState
    detail: str
    # Where the audio comes from: the robot's audio service and the frame topic it named.
    service: str = ""
    topic: Optional[str] = None
    session_id: Optional[int] = None
    sample_rate: Optional[int] = None
    channels: Optional[int] = None
    frames: int = 0
    fps: Optional[float] = None
    age_ms: Optional[int] = None
    # Level of the last ~200 ms in dBFS (-120 = digital silence); None without frames.
    level_dbfs: Optional[float] = None
    peak_dbfs: Optional[float] = None
    # Endless WAV of the live stream (opening it also holds the session); None when unavailable.
    stream_url: Optional[str] = None


def wav_header(rate: int, channels: int) -> bytes:
    """Header of ``stream.wav``: 16-bit PCM with unknown (maximum) length, for an endless stream."""
    block = channels * 2
    return (b"RIFF" + struct.pack("<I", 0xFFFFFFFF) + b"WAVE"
            + b"fmt " + struct.pack("<IHHIIHH", 16, 1, channels, rate, rate * block, block, 16)
            + b"data" + struct.pack("<I", 0xFFFFFFFF))
