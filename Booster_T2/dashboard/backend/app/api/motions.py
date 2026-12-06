"""Motions endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 15).

These serve the robot whose runtime the backend attached (Booster T2,
``services.feed_robot_id``) without naming it. The dashboard frontend no
longer uses them (Stage 15, gap G45): they remain for external callers only.

Each alias names that robot and calls the canonical robot-scoped handler
(``/api/robots/{robot_id}/motions/...``, ``app.api.robot_scoped``), so there
is one implementation per motion read and request: the same lookup,
capability check, command target guard, Stage 10 lifecycle guard and robot
motion path. The handlers are looked up on the module at call time
(``robot_scoped.<name>``). There is no execution path. Refusals are common
error responses (``app.api.errors``).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.api import robot_scoped
from app.api.deps import get_services
from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord
from app.services.container import Services

router = APIRouter(prefix="/motions", tags=["motions (legacy)"], deprecated=True)


@router.get("/catalog", response_model=MotionCatalogResponse)
def catalog(services: Services = Depends(get_services)) -> MotionCatalogResponse:
    return robot_scoped.robot_motion_catalog(services.feed_robot_id, services)


@router.post("/{action_id}/request", response_model=MotionRequestRecord)
def request(
    action_id: str,
    body: MotionRequestBody | None = None,
    services: Services = Depends(get_services),
) -> MotionRequestRecord:
    return robot_scoped.robot_motion_request(services.feed_robot_id, action_id, body, services)


@router.get("/log", response_model=list[MotionRequestRecord])
def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -> list[MotionRequestRecord]:
    return robot_scoped.robot_motion_log(services.feed_robot_id, limit, services)
