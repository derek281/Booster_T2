"""Dashboard log / audit reads (Stages 03, 30). Bounded, ``seq`` ascending, redacted at write time.

Global route: entries of every robot plus global ones, each naming its robot
(``robot_id``) or none; filter with ``robot_id=<id>`` or ``robot_id=global``.
"""

from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.api import LogCategory, LogEntry
from app.models.common import ErrorCode
from app.models.status import Severity
from app.services.container import Services
from app.services.errors import ApiProblem
from app.services.log_service import GLOBAL, MAX_QUERY

router = APIRouter(tags=["logs"])

_ID = r"^[A-Za-z0-9._:-]+$"


@router.get("/logs", response_model=list[LogEntry])
def logs(
    limit: int = Query(200, ge=1, le=MAX_QUERY),
    min_severity: Severity = Severity.DEBUG,
    subsystem: Optional[str] = Query(None, max_length=64),
    after_seq: int = Query(0, ge=0),
    before_seq: Optional[int] = Query(None, ge=1),
    search: Optional[str] = Query(None, max_length=200),
    robot_id: Optional[str] = Query(None, max_length=64, description="a robot id, or 'global' for entries of no robot"),
    category: Optional[LogCategory] = None,
    code: Optional[str] = Query(None, max_length=64, pattern=_ID),
    request_id: Optional[str] = Query(None, max_length=64, pattern=_ID),
    task_id: Optional[str] = Query(None, max_length=64, pattern=_ID),
    session_id: Optional[str] = Query(None, max_length=96, pattern=_ID),
    services: Services = Depends(get_services),
) -> list[LogEntry]:
    if robot_id is not None and robot_id != GLOBAL and services.registry.adapter(robot_id) is None:
        raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id})
    return services.logs.query(
        limit, min_severity, subsystem, after_seq, search, robot_id=robot_id, category=category, code=code,
        request_id=request_id, task_id=task_id, session_id=session_id, before_seq=before_seq,
    )
