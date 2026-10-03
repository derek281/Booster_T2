"""Teleop endpoints.

A ``200`` response means the request was *forwarded* to the teleop core.
Whether the core accepted it is reported in ``GET /api/teleop/status``.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_services
from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest
from app.models.status import TeleopStatusResponse
from app.services.command_guard import CommandTargetMismatch
from app.services.container import Services
from app.services.teleop_service import CommandRejected, FeedUnavailable

router = APIRouter(prefix="/teleop", tags=["teleop"])


def _run(action, *args) -> CommandResult:  # type: ignore[no-untyped-def]
    try:
        return action(*args)
    except CommandRejected as exc:
        raise HTTPException(422, str(exc)) from exc
    except FeedUnavailable as exc:
        raise HTTPException(503, str(exc)) from exc
    except CommandTargetMismatch as exc:
        raise HTTPException(409, exc.detail()) from exc


@router.get("/status", response_model=TeleopStatusResponse)
def teleop_status(services: Services = Depends(get_services)) -> TeleopStatusResponse:
    snap = services.status.snapshot()
    return TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump())


@router.post("/deadman", response_model=CommandResult)
def deadman(body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
    return _run(services.teleop.deadman, body.held)


@router.post("/execute-request", response_model=CommandResult)
def execute_request(body: ExecuteRequest, services: Services = Depends(get_services)) -> CommandResult:
    return _run(services.teleop.execute_request, body.requested)


@router.post("/cmd-vel", response_model=CommandResult)
def cmd_vel(body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
    return _run(services.teleop.cmd_vel, body)


@router.post("/stop", response_model=CommandResult)
def stop(services: Services = Depends(get_services)) -> CommandResult:
    return _run(services.teleop.stop)
