"""Motions endpoints: catalog and dry-run requests (legacy aliases, Stage 06).

These serve the robot whose runtime the backend attached (Booster T2,
``services.feed_robot_id``) without naming it. The canonical routes are
``/api/robots/{robot_id}/motions/...`` (``app.api.robot_scoped``); both reach
the robot's motion path through its adapter (``services.robots``). There is
no execution path. Refusals are common error responses (``app.api.errors``).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord
from app.services.container import Services

router = APIRouter(prefix="/motions", tags=["motions (legacy)"], deprecated=True)


@router.get("/catalog", response_model=MotionCatalogResponse)
def catalog(services: Services = Depends(get_services)) -> MotionCatalogResponse:
    return services.robots.motions(services.feed_robot_id).catalog()


@router.post("/{action_id}/request", response_model=MotionRequestRecord)
def request(
    action_id: str,
    body: MotionRequestBody | None = None,
    services: Services = Depends(get_services),
) -> MotionRequestRecord:
    body = body or MotionRequestBody()
    return services.robots.motions(services.feed_robot_id).request(
        action_id, body.mode, closure=body.closure, request_id=body.request_id
    )


@router.get("/log", response_model=list[MotionRequestRecord])
def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -> list[MotionRequestRecord]:
    return services.robots.motions(services.feed_robot_id).log(limit)
