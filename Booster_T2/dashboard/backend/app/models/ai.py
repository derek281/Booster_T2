"""AI page API models."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel

from app.models.robots import RobotId
from app.models.status import DataSource


class SubtitleEntryModel(BaseModel):
    seq: int
    text: str
    from_robot: bool
    language: str
    round_id: int
    definite: bool
    first_wall_ms: float
    last_wall_ms: float


class AiState(BaseModel):
    """Robot AI conversation as seen on the subtitle topic (read-only).

    The dashboard cannot start or stop the robot's AI chat, ASR or TTS: the
    ROS bridge exposes no interface for those SDK calls.
    """

    # Robot whose AI service produced the conversation (the feed's robot).
    robot_id: RobotId
    source: DataSource
    subtitle_topic: str
    messages: int
    last_message_age_s: Optional[float] = None
    entries: list[SubtitleEntryModel]
    control_available: bool = False
    control_detail: str
