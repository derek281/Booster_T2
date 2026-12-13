"""Live views from the local Gazebo corridor simulation."""

import asyncio
import json
import os
from pathlib import Path
import socket
import time
from typing import Literal

from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.api.errors import ApiProblem
from app.models.common import ErrorCode


View = Literal["gazebo", "rviz"]
VIEWS = ("gazebo", "rviz")
FRAME_DIR = Path(__file__).resolve().parents[5] / ".booster-runtime" / "dashboard-simulation"
FRAME_TIMEOUT = 3.0
router = APIRouter(prefix="/simulation", tags=["simulation"])


def fresh(stamp):
    return 0 <= time.time() - stamp <= FRAME_TIMEOUT


def available(view):
    try:
        return fresh((FRAME_DIR / f"{view}.jpg").stat().st_mtime)
    except FileNotFoundError:
        return False


@router.get("/status")
def status() -> dict[str, bool]:
    return {view: available(view) for view in VIEWS}


@router.get("/{view}/stream.mjpg", response_class=StreamingResponse)
async def stream(view: View, request: Request) -> StreamingResponse:
    if not available(view):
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
                return
            if frame is None:
                return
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


@router.get("/task")
def task_status() -> dict[str, str | bool] | None:
    path = FRAME_DIR / "tasks.json"
    try:
        with path.open() as file:
            return json.load(file) if fresh(os.fstat(file.fileno()).st_mtime) else None
    except FileNotFoundError:
        return None


class TaskInput(BaseModel):
    text: str = Field(min_length=1, max_length=120)


@router.post("/task", status_code=202)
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
