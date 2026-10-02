from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_services
from app.models.status import CapabilityStatus, DashboardSnapshot
from app.services.container import Services

router = APIRouter(tags=["status"])


@router.get("/status", response_model=DashboardSnapshot)
def status(services: Services = Depends(get_services)) -> DashboardSnapshot:
    return services.status.snapshot()


@router.get("/capabilities", response_model=list[CapabilityStatus])
def capabilities(services: Services = Depends(get_services)) -> list[CapabilityStatus]:
    return services.status.snapshot().capabilities
