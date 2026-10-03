"""Teleop endpoints (legacy aliases, Stage 06).

These serve the robot of the backend's teleop path (Booster T2) without
naming it. The canonical routes are ``/api/robots/{robot_id}/teleop/...``
(``app.api.robot_scoped``); both call the same ``TeleopService``.

A ``200`` response means the request was *forwarded* to the teleop core.
Whether the core accepted it is reported in ``GET /api/teleop/status``.
Refusals are common error responses (``app.api.errors``).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_services
from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
from app.models.status import TeleopStatusResponse
from app.services.container import Services

router = APIRouter(prefix="/teleop", tags=["teleop (legacy)"], deprecated=True)


@router.get("/status", response_model=TeleopStatusResponse)
def teleop_status(services: Services = Depends(get_services)) -> TeleopStatusResponse:
    snap = services.status.snapshot()
    return TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump())


@router.post("/deadman", response_model=CommandResult)
def deadman(body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
    return services.teleop.deadman(body.held, body.request_id)


@router.post("/execute-request", response_model=CommandResult)
def execute_request(body: ExecuteRequest, services: Services = Depends(get_services)) -> CommandResult:
    return services.teleop.execute_request(body.requested, body.request_id)


@router.post("/cmd-vel", response_model=CommandResult)
def cmd_vel(body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
    return services.teleop.cmd_vel(body)


@router.post("/stop", response_model=CommandResult)
def stop(body: StopRequest | None = None, services: Services = Depends(get_services)) -> CommandResult:
    return services.teleop.stop(body.request_id if body else None)
