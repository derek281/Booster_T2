from __future__ import annotations

from fastapi import APIRouter, Depends

from app import __version__
from app.api.deps import get_services
from app.models.api import HealthResponse
from app.services.container import Services

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health(services: Services = Depends(get_services)) -> HealthResponse:
    """Backend liveness. ``status`` is about the backend process only.

    ``mode`` and ``ros_link`` come from the attached robot's telemetry
    snapshot (common model), not from its feed.
    """
    snap = services.status.snapshot()
    return HealthResponse(
        status="ok",
        version=__version__,
        mode=snap.source,
        uptime_s=round(services.uptime_s, 1),
        ros_link=snap.connections.backend_ros.state,
    )
