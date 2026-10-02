from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.api import LogEntry
from app.models.status import Severity
from app.services.container import Services

router = APIRouter(tags=["logs"])


@router.get("/logs", response_model=list[LogEntry])
def logs(
    limit: int = Query(200, ge=1, le=2000),
    min_severity: Severity = Severity.DEBUG,
    subsystem: Optional[str] = None,
    after_seq: int = Query(0, ge=0),
    search: Optional[str] = Query(None, max_length=200),
    services: Services = Depends(get_services),
) -> list[LogEntry]:
    return services.logs.query(limit, min_severity, subsystem, after_seq, search)
