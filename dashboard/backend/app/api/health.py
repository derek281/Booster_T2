from __future__ import annotations

import time

from fastapi import APIRouter, Depends

from app import __version__
from app.api.deps import get_services
from app.models.api import HealthResponse
from app.models.health import BackendHealth, HealthLevel
from app.services.container import Services

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health(services: Services = Depends(get_services)) -> HealthResponse:
    """Backend health and every robot's health (Stage 11). ``status`` is the backend process only.

    ``mode`` and ``ros_link`` (legacy) come from the attached robot's
    telemetry snapshot (common model), not from its feed. ``level`` is the
    active robot's: the shell shows the backend plus the active robot, never
    an aggregate of all registered robots. Never loads or connects a runtime.
    """
    snap = services.status.snapshot()
    robots = services.health.robots()
    active_id = services.registry.active().id
    active = next(r for r in robots if r.robot_id == active_id)
    uptime = round(services.uptime_s, 1)
    return HealthResponse(
        status="ok",
        version=__version__,
        mode=snap.source,
        uptime_s=uptime,
        ros_link=snap.connections.backend_ros.state,
        server_time=time.time() * 1000.0,
        backend=BackendHealth(level=HealthLevel.HEALTHY, version=__version__, uptime_s=uptime, detail="Serving API"),
        active_robot_id=active_id,
        runtime_owner_robot_id=services.runtime_manager.owner_robot_id,
        level=active.level,
        robots=robots,
    )
