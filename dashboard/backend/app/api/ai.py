"""AI endpoints: the robot's AI conversation from rt/ai_subtitle (read-only)."""

from __future__ import annotations

from dataclasses import asdict

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.ai import AiState, SubtitleEntryModel
from app.services.container import Services

router = APIRouter(prefix="/ai", tags=["ai"])

CONTROL_DETAIL = (
    "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. "
    "The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles."
)


@router.get("/state", response_model=AiState)
def state(limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)) -> AiState:
    feed = services.feed
    messages, age = feed.subtitles.stats()
    entries = [SubtitleEntryModel(**{k: v for k, v in asdict(e).items() if k != "user_id"}) for e in feed.subtitles.entries(limit)]
    return AiState(
        # The subtitles come from the feed's robot (source identity).
        robot_id=services.status.robot_id,
        source=feed.source,
        subtitle_topic=services.settings.robot_topics.ai_subtitle,
        messages=messages,
        last_message_age_s=round(age, 2) if age is not None else None,
        entries=entries,
        control_detail=CONTROL_DETAIL,
    )
