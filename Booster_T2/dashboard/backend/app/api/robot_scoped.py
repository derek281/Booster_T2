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

import asyncio
import json
import os
import time

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import Response, StreamingResponse
from pydantic import BaseModel, FiniteFloat

from app.services.command_guard import ensure_command_target
from app.services.command_policy import CommandKind

from app.api.deps import get_services
from app.models.api import CmdVelRequest, CommandResult, DeadmanRequest, ExecuteRequest, StopRequest
from app.models.motions import MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse
from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse
from app.models.health import RobotHealthSnapshot
from app.models.runtime import RobotRuntimeSnapshot
from app.models.ai import AiState
from app.models.audio import AudioStatus, wav_header
from app.models.cameras import CameraFrameMedia, CameraList
from app.models.ai_tasks import AiContext, Task, TaskList, TaskProposalRequest
from app.models.logs import NativeAudit
from app.models.mapping import MappingRequest, MappingStatus
from app.models.manipulation import ManipulationRequest, ManipulationSnapshot
from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.perception_runtime import PerceptionFunctionsRequest, PerceptionRuntimeStatus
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


@router.get("/perception/runtime", response_model=PerceptionRuntimeStatus)
def robot_perception_runtime(robot_id: str, services: Services = Depends(get_services)) -> PerceptionRuntimeStatus:
    """The dashboard's own perception functions: which are on, their state and the latest results. Never starts anything."""
    return services.perception_runtime.status(robot_id)


@router.put("/perception/runtime", response_model=PerceptionRuntimeStatus)
def robot_perception_runtime_configure(robot_id: str, body: PerceptionFunctionsRequest,
                                       services: Services = Depends(get_services)) -> PerceptionRuntimeStatus:
    """Switches perception functions on / off (the active robot only). Only those switched on run; none on = no worker."""
    return services.perception_runtime.configure(robot_id, dict(body.functions), face_source=body.face_source)


@router.get("/perception/runtime/frames/{which}", response_class=Response)
def robot_perception_runtime_frame(robot_id: str, which: str, seq: int | None = Query(None),
                                   services: Services = Depends(get_services)) -> Response:
    """A processed frame as JPEG: ``color`` (the camera image) or ``depth`` (colourised); ``seq`` names the results it belongs to."""
    if which not in ("color", "depth"):
        raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed frame '{which}' (color or depth)", robot_id=robot_id)
    rid = services.robots.resolve(robot_id, allow_active=True).robot_id
    found = services.perception_runtime.frame(rid, which, seq)
    if found is None:
        raise ApiProblem(ErrorCode.NOT_FOUND, f"No processed {which} frame" + (f" {seq}" if seq is not None else ""), robot_id=rid)
    n, data = found
    # No JSON body to carry robot_id: the header names the robot the image is from.
    return Response(content=data, media_type="image/jpeg", headers={**NO_CACHE, "X-Robot-Id": rid, "X-Result-Seq": str(n)})


@router.get("/navigation", response_model=NavigationSnapshot)
def robot_navigation(robot_id: str, services: Services = Depends(get_services)) -> NavigationSnapshot:
    """Navigation state of this robot (Stage 26): map, localization, pose, path, goal, offered commands."""
    return services.navigation.snapshot(robot_id)


def _grid_response(rid: str, grid, what: str) -> Response:  # type: ignore[no-untyped-def]
    if grid is None:
        raise ApiProblem(ErrorCode.NOT_FOUND, f"No occupancy grid for {what}", robot_id=rid)
    # One byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown); the headers describe it.
    return Response(content=grid.data, media_type="application/octet-stream", headers={
        **NO_CACHE, "X-Robot-Id": rid, "X-Map-Seq": str(grid.seq), "X-Map-Width": str(grid.width), "X-Map-Height": str(grid.height),
        "X-Map-Resolution": f"{grid.resolution:.6f}", "X-Map-Origin-X": f"{grid.origin_x:.6f}", "X-Map-Origin-Y": f"{grid.origin_y:.6f}"})


@router.get("/navigation/mapping", response_model=MappingStatus)
def robot_mapping(robot_id: str, services: Services = Depends(get_services)) -> MappingStatus:
    """RTAB-Map mapping run by the dashboard (head RGB-D + IMU): state, inputs, SLAM, pose, saved maps. Never starts anything."""
    return services.mapping.status(robot_id)


@router.put("/navigation/mapping", response_model=MappingStatus)
def robot_mapping_configure(robot_id: str, body: MappingRequest, services: Services = Depends(get_services)) -> MappingStatus:
    """Start (new map, continue the working map or a saved one) or stop mapping; the active robot only. Reads sensors only."""
    return services.mapping.configure(robot_id, body)


@router.get("/navigation/mapping/grid", response_class=Response)
def robot_mapping_grid(robot_id: str, seq: int | None = Query(None), services: Services = Depends(get_services)) -> Response:
    """The working map's occupancy grid (binary); ``seq`` names the grid the status described."""
    rid = services.robots.resolve(robot_id, allow_active=True).robot_id
    return _grid_response(rid, services.mapping.grid(rid, seq), "the working map" + (f" (seq {seq})" if seq is not None else ""))


@router.put("/navigation/maps/{name}", response_model=MappingStatus)
def robot_map_save(robot_id: str, name: str, services: Services = Depends(get_services)) -> MappingStatus:
    """Save the stopped working map under ``name`` (database, map.pgm / map.yaml, grid)."""
    return services.mapping.save(robot_id, name)


@router.delete("/navigation/maps/{name}", response_model=MappingStatus)
def robot_map_delete(robot_id: str, name: str, services: Services = Depends(get_services)) -> MappingStatus:
    return services.mapping.delete(robot_id, name)


@router.get("/navigation/maps/{name}/grid", response_class=Response)
def robot_saved_map_grid(robot_id: str, name: str, services: Services = Depends(get_services)) -> Response:
    """A saved map's occupancy grid (binary, as ``/navigation/mapping/grid``)."""
    rid = services.robots.resolve(robot_id, allow_active=True).robot_id
    return _grid_response(rid, services.mapping.saved_grid(rid, name), f"the saved map '{name}'")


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


@router.get("/cameras", response_model=CameraList)
def robot_cameras(robot_id: str, services: Services = Depends(get_services)) -> CameraList:
    """This robot's camera streams (Teleop panels): topic, state, rate. Never starts anything."""
    return services.robots.resolve(robot_id, allow_active=True).camera_streams()


NO_CACHE = {"Cache-Control": "no-store"}
# Upper bound of frames sent per MJPEG stream (the robot's own rate is usually lower).
MJPEG_MAX_FPS = 30.0
MJPEG_BOUNDARY = "frame"


@router.get("/cameras/{key}/frame", response_class=Response)
def robot_camera_frame(robot_id: str, key: str, services: Services = Depends(get_services)) -> Response:
    """The latest frame of one camera stream, as the robot sent it.

    COMPRESSED: the JPEG / PNG. RAW: the sensor_msgs/Image pixel bytes, described by the
    ``X-Image-Width / -Height / -Encoding / -Step / -Big-Endian`` headers (drawn by the browser).
    """
    adapter = services.robots.resolve(robot_id, allow_active=True)
    frame = adapter.camera_frame(key)
    if frame is None:
        raise ApiProblem(ErrorCode.NOT_FOUND, f"No frame from camera stream '{key}' yet", robot_id=adapter.robot_id)
    # No JSON body to carry robot_id: the header names the robot the image is from.
    headers = {**NO_CACHE, "X-Robot-Id": adapter.robot_id, "X-Frame-Seq": str(frame.seq),
               "X-Image-Width": str(frame.width), "X-Image-Height": str(frame.height), "X-Image-Encoding": frame.encoding,
               "X-Image-Step": str(frame.step), "X-Image-Big-Endian": "1" if frame.big_endian else "0"}
    return Response(content=frame.data, media_type=frame.content_type, headers=headers)


@router.get("/cameras/{key}/stream.mjpg", response_class=StreamingResponse)
async def robot_camera_stream(robot_id: str, key: str, request: Request, services: Services = Depends(get_services)) -> StreamingResponse:
    """A compressed camera stream as MJPEG (for an <img>): each new frame once, until the client goes away."""
    adapter = services.robots.resolve(robot_id, allow_active=True)

    async def frames():  # type: ignore[no-untyped-def]
        last_seq = None
        while not await request.is_disconnected():
            frame = adapter.camera_frame(key)
            if frame is not None and frame.seq != last_seq and frame.media == CameraFrameMedia.COMPRESSED:
                last_seq = frame.seq
                head = f"--{MJPEG_BOUNDARY}\r\nContent-Type: {frame.content_type}\r\nContent-Length: {len(frame.data)}\r\n\r\n"
                yield head.encode() + frame.data + b"\r\n"
            await asyncio.sleep(1.0 / MJPEG_MAX_FPS)

    return StreamingResponse(frames(), media_type=f"multipart/x-mixed-replace; boundary={MJPEG_BOUNDARY}",
                             headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id})


@router.get("/audio", response_model=AudioStatus)
def robot_audio(robot_id: str, monitor: bool = Query(False), services: Services = Depends(get_services)) -> AudioStatus:
    """This robot's microphone: stream state and level.

    ``monitor=true`` (the Microphone panel) also holds a capture session on the robot's audio
    service, which closes a few seconds after the last monitored read. Without it nothing is opened.
    """
    return services.robots.resolve(robot_id, allow_active=True).audio_status(monitor=monitor)


# PCM sent to a listener at least this often (the robot sends 20 ms frames).
AUDIO_POLL_S = 0.02


@router.get("/audio/stream.wav", response_class=StreamingResponse)
async def robot_audio_stream(robot_id: str, request: Request, services: Services = Depends(get_services)) -> StreamingResponse:
    """The live microphone as an endless 16-bit WAV, until the client goes away; holds the capture session meanwhile."""
    adapter = services.robots.resolve(robot_id, allow_active=True)
    store = adapter.audio_source()
    if store is None:
        raise ApiProblem(ErrorCode.NOT_FOUND, adapter.audio_status().detail, robot_id=adapter.robot_id)
    store.open_listener()

    async def pcm():  # type: ignore[no-untyped-def]
        try:
            # The header needs the format: wait for the session's first frames (or the client to leave).
            while store.format()[0] is None or not store.chunks_after(0):
                if await request.is_disconnected():
                    return
                await asyncio.sleep(0.1)
            rate, channels = store.format()
            yield wav_header(rate, channels)
            last = store.latest_seq() - 1  # start at the newest frame: low latency
            while not await request.is_disconnected():
                for chunk in store.chunks_after(last):
                    last = chunk.seq
                    if (chunk.rate, chunk.channels) == (rate, channels):  # a format change would corrupt the WAV
                        yield chunk.pcm
                await asyncio.sleep(AUDIO_POLL_S)
        finally:
            store.close_listener()

    return StreamingResponse(pcm(), media_type="audio/wav", headers={**NO_CACHE, "X-Robot-Id": adapter.robot_id})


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


@router.get("/motions/retarget-library")
def robot_retarget_library(robot_id: str, services: Services = Depends(get_services)):
    from app.robots.booster_t2.adapter import BOOSTER_T2_ID
    from app.services.retarget_library import retarget_library

    adapter = services.robots.resolve(robot_id, allow_active=True)
    if adapter.robot_id != BOOSTER_T2_ID:
        return {"available": False, "detail": "The configured BVH batch library is for Booster T2.", "clips": []}
    return retarget_library()


@router.get("/perception/ocr")
def robot_ocr(robot_id: str, services: Services = Depends(get_services)):
    adapter = services.robots.resolve(robot_id, allow_active=True)
    bridge = getattr(adapter.paths.runtime, "exploration", None)
    if bridge is None:
        return {"robot_id": adapter.robot_id, "available": False}
    return {"robot_id": adapter.robot_id, "available": True, **bridge.snapshot(ocr=True)}


@router.get("/navigation/exploration")
def robot_exploration(robot_id: str, services: Services = Depends(get_services)):
    adapter = services.robots.resolve(robot_id, allow_active=True)
    bridge = getattr(adapter.paths.runtime, "exploration", None)
    if bridge is None:
        return {"robot_id": adapter.robot_id, "available": False}
    return {"robot_id": adapter.robot_id, "available": True, **bridge.snapshot()}


class DashboardMapTarget(BaseModel):
    x: FiniteFloat
    y: FiniteFloat


@router.get("/navigation/dashboard")
def robot_dashboard_navigation(robot_id: str, services: Services = Depends(get_services)):
    adapter = services.robots.resolve(robot_id, allow_active=True)
    bridge = getattr(adapter.paths.runtime, "exploration", None)
    navigation = bridge.dashboard_navigation() if bridge else None
    directory = os.environ.get("BOOSTER_DASHBOARD_PHYSICAL_DIR")
    if navigation is None or adapter.robot_id != "booster_t2" or not directory:
        return navigation
    try:
        with open(os.path.join(directory, "cart-perception.json"), encoding="utf-8") as stream:
            if time.time() - os.fstat(stream.fileno()).st_mtime < 4.:
                return {**navigation, "landmarks": json.load(stream)["landmarks"]}
    except (OSError, ValueError, KeyError):
        pass
    return navigation


def dashboard_navigation_bridge(robot_id, services, kind):
    adapter = services.robots.resolve(robot_id)
    ensure_command_target(services.runtime_manager, adapter.robot_id, "Dashboard navigation", kind)
    bridge = getattr(adapter.paths.runtime, "exploration", None)
    if services.settings.profile != "guarded_control" or bridge is None or bridge.dashboard_navigation() is None:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Start the physical dashboard launch and guarded ROS dashboard.")
    return bridge


@router.post("/navigation/dashboard/goal")
def robot_dashboard_goal(robot_id: str, target: DashboardMapTarget, services: Services = Depends(get_services)):
    bridge = dashboard_navigation_bridge(robot_id, services, CommandKind.SOFTWARE)
    if not bridge.dashboard_command(target=(target.x, target.y)):
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Physical route planner is unavailable.")
    return {"accepted": True}


@router.post("/navigation/dashboard/permit")
def robot_dashboard_permit(robot_id: str, body: DeadmanRequest, services: Services = Depends(get_services)):
    bridge = dashboard_navigation_bridge(robot_id, services, CommandKind.MOVEMENT if body.held else CommandKind.STOP)
    if not bridge.dashboard_command(held=body.held):
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Physical route planner is unavailable.")
    return {"accepted": True}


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
