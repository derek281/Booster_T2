"""Recorded-session replay routes (Stage 29): observational, bounded, always ``source = REPLAY``.

Sessions belong to the robot that recorded them (from the file or its root),
never to the active selection, so these routes are not robot-scoped by URL.
Nothing here can command a robot.
"""

from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.replay import ReplayFramePage, ReplayImportRequest, ReplayImportResult, ReplaySessionInfo, ReplaySessionList, ReplayState
from app.services.container import Services
from app.services.replay_service import MAX_PAGE

router = APIRouter(prefix="/replay", tags=["replay"])


@router.get("/sessions", response_model=ReplaySessionList)
def sessions(services: Services = Depends(get_services)) -> ReplaySessionList:
    return services.replay.sessions()


@router.get("/sessions/{session_id}", response_model=ReplaySessionInfo)
def session(session_id: str, services: Services = Depends(get_services)) -> ReplaySessionInfo:
    return services.replay.session(session_id)


@router.get("/sessions/{session_id}/frames", response_model=ReplayFramePage)
def frames(
    session_id: str,
    after_sequence: Optional[int] = Query(None, ge=0),
    limit: int = Query(200, ge=1, le=MAX_PAGE),
    stream: Optional[str] = Query(None, max_length=64),
    services: Services = Depends(get_services),
) -> ReplayFramePage:
    return services.replay.frames(session_id, after_sequence, limit, stream)


@router.get("/sessions/{session_id}/state", response_model=ReplayState)
def state(
    session_id: str,
    at_ns: Optional[int] = Query(None, ge=0),
    offset_ns: Optional[int] = Query(None, ge=0),
    services: Services = Depends(get_services),
) -> ReplayState:
    """Seek: what the replay shows at ``at_ns`` (absolute) or ``offset_ns`` (from the session start)."""
    return services.replay.state(session_id, at_ns, offset_ns)


@router.post("/import", response_model=ReplayImportResult)
def import_session(body: ReplayImportRequest, services: Services = Depends(get_services)) -> ReplayImportResult:
    """Validate a recording (data only) and store it in the dashboard's own replay directory."""
    return services.replay.import_session(body)
