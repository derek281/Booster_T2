"""Motions endpoints: catalog and dry-run requests (legacy aliases, Stage 06).

These serve the robot of the backend's motion catalog (Booster T2) without
naming it. The canonical routes are ``/api/robots/{robot_id}/motions/...``
(``app.api.robot_scoped``); both call the same ``MotionService``. There is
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
    return services.motions.catalog()


@router.post("/{action_id}/request", response_model=MotionRequestRecord)
def request(
    action_id: str,
    body: MotionRequestBody | None = None,
    services: Services = Depends(get_services),
) -> MotionRequestRecord:
    body = body or MotionRequestBody()
    return services.motions.request(action_id, body.mode, closure=body.closure, request_id=body.request_id)


@router.get("/log", response_model=list[MotionRequestRecord])
def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -> list[MotionRequestRecord]:
    return services.motions.log(limit)
