"""Teleop endpoints (deprecated legacy aliases, Stage 06; delegating since Stage 14).

These serve the robot whose runtime the backend attached (Booster T2,
``services.feed_robot_id``) without naming it. The dashboard frontend no
longer uses them (Stage 14, gap G43): they remain for external callers only.

Each alias names that robot and calls the canonical robot-scoped handler
(``/api/robots/{robot_id}/teleop/...``, ``app.api.robot_scoped``), so there is
one implementation per teleop command: the same lookup, capability check,
command target guard, Stage 10 lifecycle guard and robot teleop path. The
handlers are looked up on the module at call time (``robot_scoped.<name>``).

A ``200`` response means the request was *forwarded* to the teleop core.
Whether the core accepted it is reported in ``GET /api/teleop/status``.
Refusals are common error responses (``app.api.errors``).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api import robot_scoped
from app.api.deps import get_services
from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
from app.models.status import TeleopStatusResponse
from app.services.container import Services

router = APIRouter(prefix="/teleop", tags=["teleop (legacy)"], deprecated=True)


@router.get("/status", response_model=TeleopStatusResponse)
def teleop_status(services: Services = Depends(get_services)) -> TeleopStatusResponse:
    return robot_scoped.robot_teleop_status(services.feed_robot_id, services)


@router.post("/deadman", response_model=CommandResult)
def deadman(body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
    return robot_scoped.robot_deadman(services.feed_robot_id, body, services)


@router.post("/execute-request", response_model=CommandResult)
def execute_request(body: ExecuteRequest, services: Services = Depends(get_services)) -> CommandResult:
    return robot_scoped.robot_execute_request(services.feed_robot_id, body, services)


@router.post("/cmd-vel", response_model=CommandResult)
def cmd_vel(body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
    return robot_scoped.robot_cmd_vel(services.feed_robot_id, body, services)


@router.post("/stop", response_model=CommandResult)
def stop(body: StopRequest | None = None, services: Services = Depends(get_services)) -> CommandResult:
    return robot_scoped.robot_stop(services.feed_robot_id, body, services)
