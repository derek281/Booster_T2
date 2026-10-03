"""Status endpoints (legacy aliases, Stage 06).

They serve the robot whose runtime the backend attached (Booster T2,
``services.feed_robot_id``) without naming it, through its adapter.
Canonical: ``GET /api/robots/{robot_id}/telemetry`` and ``.../capabilities``.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_services
from app.models.status import DashboardSnapshot, RobotCapabilityStatus
from app.services.container import Services

router = APIRouter(tags=["status (legacy)"], deprecated=True)


@router.get("/status", response_model=DashboardSnapshot)
def status(services: Services = Depends(get_services)) -> DashboardSnapshot:
    return services.robots.telemetry(services.feed_robot_id).snapshot()


@router.get("/capabilities", response_model=list[RobotCapabilityStatus])
def capabilities(services: Services = Depends(get_services)) -> list[RobotCapabilityStatus]:
    snap = services.robots.telemetry(services.feed_robot_id).snapshot()
    return [RobotCapabilityStatus(robot_id=snap.robot_id, **c.model_dump()) for c in snap.capabilities]
