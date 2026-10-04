"""Canonical robot-scoped routes: ``/api/robots/{robot_id}/...`` (Stage 06).

The robot is named in the path. ``services.robots`` (``RobotScope``) resolves
it, checks its capability and integration state, and returns the backend
path that serves that robot, or raises a common error.

The teleop and motion handlers here are the one implementation of each
teleop command (Stage 14) and motion read / request (Stage 15): the dashboard
frontend calls them, and the deprecated ``/api/teleop/*`` and
``/api/motions/*`` aliases (``app.api.teleop``, ``app.api.motions``) delegate
to them.

* Reads accept ``robot_id = "active"`` (the selected robot). The response
  names the robot it is about.
* Commands need an explicit robot id. They also pass the Stage 05 command
  target guard: the robot must be the active robot.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_services
from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse
from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse
from app.models.health import RobotHealthSnapshot
from app.models.runtime import RobotRuntimeSnapshot
from app.models.ai import AiState
from app.models.ai_tasks import AiContext, Task, TaskList, TaskProposalRequest
from app.models.logs import NativeAudit
from app.models.manipulation import ManipulationRequest, ManipulationSnapshot
from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.safety import SafetySnapshot
from app.models.sensors import SensorSnapshot
from app.models.status import DashboardSnapshot, TeleopStatusResponse
from app.models.common import ErrorCode
from app.services.container import Services
from app.services.errors import ApiProblem

router = APIRouter(prefix="/robots/{robot_id}", tags=["robot-scoped"])


# ---- reads -------------------------------------------------------------------


@router.get("/status", response_model=RobotStatusResponse)
def robot_status(robot_id: str, services: Services = Depends(get_services)) -> RobotStatusResponse:
    """What the dashboard can do with this robot now. Metadata only."""
    return services.robots.status(robot_id)


@router.get("/runtime", response_model=RobotRuntimeSnapshot)
def robot_runtime(robot_id: str, services: Services = Depends(get_services)) -> RobotRuntimeSnapshot:
    """Lifecycle and connection of this robot (Stage 10). Never loads or connects a runtime."""
    return services.runtime_manager.snapshot(robot_id)


@router.get("/health", response_model=RobotHealthSnapshot)
def robot_health(robot_id: str, services: Services = Depends(get_services)) -> RobotHealthSnapshot:
    """Robot-neutral health of this robot (Stage 11). Never loads or connects a runtime."""
    return services.health.robot(robot_id)


@router.get("/capabilities", response_model=RobotCapabilitiesResponse)
def robot_capabilities(robot_id: str, services: Services = Depends(get_services)) -> RobotCapabilitiesResponse:
    return services.robots.capabilities(robot_id)


@router.get("/telemetry", response_model=DashboardSnapshot)
def robot_telemetry(robot_id: str, services: Services = Depends(get_services)) -> DashboardSnapshot:
    """The live snapshot of this robot (same model as the WebSocket ``snapshot``)."""
    return services.robots.telemetry(robot_id).snapshot()


@router.get("/sensors", response_model=SensorSnapshot)
def robot_sensors(robot_id: str, services: Services = Depends(get_services)) -> SensorSnapshot:
    """This robot's sensors in the common model (Stage 23). Never loads, connects or starts a runtime."""
    return services.sensors.snapshot(robot_id)


@router.get("/safety", response_model=SafetySnapshot)
def robot_safety(robot_id: str, services: Services = Depends(get_services)) -> SafetySnapshot:
    """Policy decisions and reported facts about this robot (Stage 24). Read-only; not a safety authority."""
    return services.safety.snapshot(robot_id)


@router.get("/perception", response_model=PerceptionSnapshot)
def robot_perception(robot_id: str, services: Services = Depends(get_services)) -> PerceptionSnapshot:
    """Outputs of this robot's own perception system (Stage 25). Display only; never starts anything."""
    return services.perception.snapshot(robot_id)


@router.get("/navigation", response_model=NavigationSnapshot)
def robot_navigation(robot_id: str, services: Services = Depends(get_services)) -> NavigationSnapshot:
    """Navigation state of this robot (Stage 26): map, localization, pose, path, goal, offered commands."""
    return services.navigation.snapshot(robot_id)


@router.get("/manipulation", response_model=ManipulationSnapshot)
def robot_manipulation(robot_id: str, services: Services = Depends(get_services)) -> ManipulationSnapshot:
    """Manipulation catalog and state of this robot (Stage 27): arms, hands, targets, offered actions."""
    return services.manipulation.snapshot(robot_id)


@router.get("/ai/context", response_model=AiContext)
def robot_ai_context(robot_id: str, services: Services = Depends(get_services)) -> AiContext:
    """The common state the AI layer may read about this robot (Stage 28); never vendor objects."""
    return services.tasks.context(robot_id)


@router.get("/ai/conversation", response_model=AiState)
def robot_ai_conversation(
    robot_id: str, limit: int = Query(100, ge=1, le=200), services: Services = Depends(get_services)
) -> AiState:
    """This robot's own AI conversation (read-only), from its telemetry path (Stage 28)."""
    return services.robots.telemetry(robot_id).ai_state(limit)


@router.get("/ai/tasks", response_model=TaskList)
def robot_ai_tasks(robot_id: str, services: Services = Depends(get_services)) -> TaskList:
    """This robot's AI tasks, newest first (Stage 28)."""
    return services.tasks.tasks(robot_id)


@router.get("/ai/tasks/{task_id}", response_model=Task)
def robot_ai_task(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
    return services.tasks.get(robot_id, task_id)


@router.get("/audit", response_model=NativeAudit)
def robot_native_audit(
    robot_id: str, limit: int = Query(200, ge=1, le=500), services: Services = Depends(get_services)
) -> NativeAudit:
    """This robot project's own audit records, normalized read-only (Stage 30). Never builds a runtime."""
    adapter = services.robots.resolve(robot_id, allow_active=True)
    audit = adapter.native_audit(limit)
    if audit.robot_id != adapter.robot_id:
        raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Audit of {audit.robot_id} received for {adapter.robot_id}; refused",
                         robot_id=adapter.robot_id)
    return audit


@router.get("/teleop/status", response_model=TeleopStatusResponse)
def robot_teleop_status(robot_id: str, services: Services = Depends(get_services)) -> TeleopStatusResponse:
    services.robots.teleop(robot_id, allow_active=True)
    snap = services.robots.telemetry(robot_id).snapshot()
    return TeleopStatusResponse(robot_id=snap.robot_id, **snap.teleop.model_dump())


@router.get("/motions/catalog", response_model=MotionCatalogResponse)
def robot_motion_catalog(robot_id: str, services: Services = Depends(get_services)) -> MotionCatalogResponse:
    return services.motion_requests.catalog(robot_id)


@router.get("/motions/log", response_model=list[MotionRequestRecord])
def robot_motion_log(
    robot_id: str, limit: int = Query(50, ge=1, le=200), services: Services = Depends(get_services)
) -> list[MotionRequestRecord]:
    return services.motion_requests.log(robot_id, limit)


@router.get("/motions/status", response_model=MotionStatusResponse)
def robot_motion_status(robot_id: str, services: Services = Depends(get_services)) -> MotionStatusResponse:
    """Motion lifecycle of this robot (Stage 16): execution facts, active and last request, robot report."""
    return services.motion_requests.status(robot_id)


# ---- commands (explicit robot id only) ------------------------------------------


@router.post("/teleop/cmd-vel", response_model=CommandResult)
def robot_cmd_vel(robot_id: str, body: CmdVelRequest, services: Services = Depends(get_services)) -> CommandResult:
    return services.robots.teleop(robot_id).cmd_vel(body)


@router.post("/teleop/deadman", response_model=CommandResult)
def robot_deadman(robot_id: str, body: DeadmanRequest, services: Services = Depends(get_services)) -> CommandResult:
    return services.robots.teleop(robot_id).deadman(body.held, body.request_id)


@router.post("/teleop/execute-request", response_model=CommandResult)
def robot_execute_request(
    robot_id: str, body: ExecuteRequest, services: Services = Depends(get_services)
) -> CommandResult:
    return services.robots.teleop(robot_id).execute_request(body.requested, body.request_id)


@router.post("/teleop/stop", response_model=CommandResult)
def robot_stop(
    robot_id: str, body: StopRequest | None = None, services: Services = Depends(get_services)
) -> CommandResult:
    return services.robots.teleop(robot_id).stop(body.request_id if body else None)


@router.post("/navigation/goal", response_model=NavigationGoalRecord)
def robot_navigation_goal(
    robot_id: str, body: NavigationGoalRequest, services: Services = Depends(get_services)
) -> NavigationGoalRecord:
    """A goal for this robot's own navigation (Stage 26); guard and physical policy first."""
    return services.navigation.goal(robot_id, body)


@router.post("/navigation/cancel", response_model=NavigationGoalRecord)
def robot_navigation_cancel(
    robot_id: str, body: NavigationCancelRequest | None = None, services: Services = Depends(get_services)
) -> NavigationGoalRecord:
    """Navigation stop: cancel this robot's navigation goal. Never the teleop STOP (Stage 26)."""
    return services.navigation.cancel(robot_id, body)


@router.post("/manipulation/request", response_model=MotionRequestRecord)
def robot_manipulation_request(
    robot_id: str, body: ManipulationRequest, services: Services = Depends(get_services)
) -> MotionRequestRecord:
    """One high-level action of this robot's manipulation catalog (Stage 27), through its motion path's guards."""
    return services.manipulation.request(robot_id, body)


@router.post("/ai/tasks", response_model=Task)
def robot_ai_propose(robot_id: str, body: TaskProposalRequest, services: Services = Depends(get_services)) -> Task:
    """Plan a task for this robot (Stage 28): validated against its own catalogs and policies; nothing runs."""
    return services.tasks.propose(robot_id, body)


@router.post("/ai/tasks/{task_id}/run", response_model=Task)
def robot_ai_run(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
    """Run or continue this robot's task: each command step through the common services and their guards."""
    return services.tasks.run(robot_id, task_id)


@router.post("/ai/tasks/{task_id}/cancel", response_model=Task)
def robot_ai_cancel(robot_id: str, task_id: str, services: Services = Depends(get_services)) -> Task:
    """Stop orchestrating this robot's task (no further step is dispatched)."""
    return services.tasks.cancel(robot_id, task_id)


@router.post("/motions/{action_id}/request", response_model=MotionRequestRecord)
def robot_motion_request(
    robot_id: str,
    action_id: str,
    body: MotionRequestBody | None = None,
    services: Services = Depends(get_services),
) -> MotionRequestRecord:
    """Validate (``mode: dry_run``) or execute (``mode: execute``) one catalog action.

    Execution is refused unless the robot's motion path reports a software
    execution path (``catalog.execution``); no robot has one today.
    """
    return services.motion_requests.request(robot_id, action_id, body)
