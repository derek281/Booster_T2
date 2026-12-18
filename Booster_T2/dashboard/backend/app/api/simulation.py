"""Live views from the local Gazebo corridor simulation."""

import asyncio
import json
import os
from pathlib import Path
import socket
import time
from typing import Literal

from fastapi import APIRouter, Depends, Request
from fastapi.responses import Response, StreamingResponse
from pydantic import BaseModel, Field

from app.api.deps import get_services
from app.api.errors import ApiProblem
from app.services.container import Services
from app.models.common import ErrorCode


View = Literal["gazebo", "rviz", "physical-rviz"]
VIEWS = ("gazebo", "rviz", "physical-rviz")
FRAME_DIR = Path(os.environ.get("BOOSTER_DASHBOARD_SIM_DIR") or
                 Path(__file__).resolve().parents[5] / ".booster-runtime" / "dashboard-simulation").expanduser().resolve()
FRAME_TIMEOUT = 3.0
router = APIRouter(prefix="/simulation", tags=["simulation"])


def require_simulation(request: Request, services: Services = Depends(get_services)) -> None:
    if not services.settings.simulation_enabled:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Gazebo controls require a simulation dashboard profile.")
    if request.method == "POST" and services.registry.active().id != "booster_t2":
        raise ApiProblem(ErrorCode.COMMAND_DISABLED, "Select the virtual Booster T2 before sending Gazebo commands.")


simulation_only = [Depends(require_simulation)]


def fresh(stamp):
    return 0 <= time.time() - stamp <= FRAME_TIMEOUT


def available(view):
    try:
        return fresh((FRAME_DIR / f"{view}.jpg").stat().st_mtime)
    except FileNotFoundError:
        return False


class RobotState(BaseModel):
    activity: str
    position: tuple[float, float, float] | None
    heading_deg: float | None
    speed_mps: float | None
    sim_seconds: float
    automatic: bool | None = None


def robot_state() -> RobotState | None:
    try:
        with (FRAME_DIR / "robot.json").open() as file:
            if fresh(os.fstat(file.fileno()).st_mtime):
                return RobotState.model_validate_json(file.read())
    except (FileNotFoundError, ValueError):
        pass
    return None


@router.get("/status")
def status(services: Services = Depends(get_services)) -> dict[str, str | bool | RobotState | None]:
    settings = services.settings
    return {
        "profile": settings.profile,
        "enabled": settings.simulation_enabled,
        "gazebo": settings.simulation_enabled and available("gazebo"),
        "rviz": settings.simulation_enabled and available("rviz"),
        "physical-rviz": settings.physical_views_enabled and available("physical-rviz"),
        "robot": robot_state() if settings.simulation_enabled else None,
    }


@router.get("/{view}/stream.mjpg", response_class=StreamingResponse)
async def stream(view: View, request: Request, services: Services = Depends(get_services)) -> StreamingResponse:
    settings = services.settings
    allowed = settings.physical_views_enabled if view == "physical-rviz" else settings.simulation_enabled
    if not allowed or not available(view):
        raise ApiProblem(ErrorCode.NOT_FOUND, f"No live {view} stream")
    path = FRAME_DIR / f"{view}.jpg"

    def read_frame(last_stamp):
        with path.open("rb") as file:
            stamp = os.fstat(file.fileno()).st_mtime_ns
            if not fresh(stamp / 1e9):
                return None
            return stamp, file.read() if stamp != last_stamp else None

    async def frames():
        last_stamp = None
        while not await request.is_disconnected():
            try:
                frame = await asyncio.to_thread(read_frame, last_stamp)
            except FileNotFoundError:
                frame = None
            if frame is None:
                await asyncio.sleep(0.2)
                continue
            last_stamp, image = frame
            if image:
                yield (
                    f"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: {len(image)}\r\n\r\n".encode()
                    + image + b"\r\n"
                )
            await asyncio.sleep(0.1)

    return StreamingResponse(
        frames(), media_type="multipart/x-mixed-replace; boundary=frame",
        headers={"Cache-Control": "no-store"},
    )


@router.get("/task", dependencies=simulation_only)
def task_status() -> dict[str, str | bool] | None:
    path = FRAME_DIR / "tasks.json"
    try:
        with path.open() as file:
            return json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None
    except FileNotFoundError:
        return None


class TaskInput(BaseModel):
    text: str = Field(min_length=1, max_length=120)


@router.post("/task", dependencies=simulation_only, status_code=202)
def submit_task(task: TaskInput) -> dict[str, bool]:
    status = task_status()
    if status is None:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Start the walking simulation with --click-to-walk --dashboard.")
    if not status.get("accepting_tasks", True):
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Wait for the T2 to complete the survey and return to the start.")
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
            sender.settimeout(0.3)
            sender.sendto(task.text.encode(), str(FRAME_DIR / "tasks.sock"))
    except OSError:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The simulation task receiver is unavailable.") from None
    return {"accepted": True}


class MotionInput(BaseModel):
    command: Literal[
        "automatic", "manual", "forward", "backward", "left", "right",
        "forward_left", "forward_right", "backward_left", "backward_right", "stop",
    ]


@router.post("/motion", dependencies=simulation_only, status_code=202)
def submit_motion(motion: MotionInput) -> dict[str, bool]:
    state = robot_state()
    if state is None or state.automatic is None:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.")
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
            sender.setblocking(False)
            sender.sendto(motion.command.encode("ascii"), str(FRAME_DIR / "control.sock"))
    except OSError:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The virtual walking controller is unavailable.") from None
    return {"accepted": True}


@router.get("/navigation", dependencies=simulation_only)
def navigation_status() -> dict | None:
    try:
        with (FRAME_DIR / "navigation.json").open() as file:
            return json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None
    except (FileNotFoundError, ValueError):
        return None


@router.get("/perception", dependencies=simulation_only)
def cart_perception(services: Services = Depends(get_services)) -> dict | None:
    if services.registry.active().id != "booster_t2":
        return None
    navigation = navigation_status()
    if navigation is None or navigation.get("vehicle") != "cart":
        return None
    try:
        with (FRAME_DIR / "cart-perception.json").open() as file:
            if fresh(os.fstat(file.fileno()).st_mtime):
                return json.load(file)
    except (FileNotFoundError, ValueError):
        pass
    return None


@router.get("/navigation/grid", dependencies=simulation_only)
def navigation_grid(session: str, seq: int) -> Response:
    snapshot = navigation_status()
    grid = snapshot.get("grid") if snapshot and snapshot["session"] == session else None
    if grid and grid["seq"] == seq:
        try:
            with (FRAME_DIR / "navigation.grid").open("rb") as file:
                if file.readline(128) == f"{session}:{seq}\n".encode():
                    return Response(file.read(), media_type="application/octet-stream", headers={
                        "Cache-Control": "no-store",
                        "X-Robot-Id": "booster_t2",
                        "X-Map-Width": str(grid["width"]),
                        "X-Map-Height": str(grid["height"]),
                        "X-Map-Resolution": str(grid["resolution_m"]),
                        "X-Map-Origin-X": str(grid["origin_x"]),
                        "X-Map-Origin-Y": str(grid["origin_y"]),
                    })
        except FileNotFoundError:
            pass
    raise ApiProblem(ErrorCode.NOT_FOUND, "The simulation grid has changed or is unavailable.")


class NavigationInput(BaseModel):
    action: Literal["start", "pause", "cancel"]
    session: str = Field(pattern=r"^[0-9a-f]{32}$")
    request_id: str = Field(pattern=r"^[0-9a-f-]{36}$")
    x: float = Field(default=0.0, allow_inf_nan=False)
    y: float = Field(default=0.0, allow_inf_nan=False)
    yaw: float = Field(default=0.0, ge=-3.142, le=3.142, allow_inf_nan=False)


@router.post("/navigation", dependencies=simulation_only, status_code=202)
def submit_navigation(command: NavigationInput) -> dict[str, bool]:
    snapshot = navigation_status()
    if (snapshot is None or snapshot["session"] != command.session
            or command.action == "start" and not snapshot["ready"]):
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "Wait for a live map and automatic walking mode.")
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
            sender.settimeout(0.3)
            sender.sendto(command.model_dump_json().encode(), str(FRAME_DIR / "tasks.sock"))
    except OSError:
        raise ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "The walking controller is unavailable.") from None
    return {"accepted": True}
