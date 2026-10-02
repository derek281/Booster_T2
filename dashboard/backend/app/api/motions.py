"""Motions endpoints: catalog and dry-run requests (no execution path)."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.deps import get_services
from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord
from app.services.container import Services
from app.services.motion_service import ExecutionUnavailable, UnknownMotion

router = APIRouter(prefix="/motions", tags=["motions"])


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
    try:
        return services.motions.request(action_id, body.mode, closure=body.closure)
    except UnknownMotion as exc:
        raise HTTPException(404, f"Unknown motion '{action_id}'") from exc
    except ExecutionUnavailable as exc:
        raise HTTPException(409, str(exc)) from exc


@router.get("/log", response_model=list[MotionRequestRecord])
def log(limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)) -> list[MotionRequestRecord]:
    return services.motions.log(limit)
