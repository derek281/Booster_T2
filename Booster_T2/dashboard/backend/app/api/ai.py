"""AI endpoint: the robot's AI conversation (read-only).

Served by the telemetry path of the robot whose runtime the backend attached,
through its adapter. There is no canonical robot-scoped form yet (Stage 06
gap G27: the capability that gates it is undecided).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.ai import AiState
from app.services.container import Services

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/state", response_model=AiState)
def state(limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)) -> AiState:
    return services.robots.telemetry(services.feed_robot_id).ai_state(limit)
