"""Common motion service (Stage 16): one place for every motion read and request.

    robot_id ─▶ RobotScope.motions()      explicit id for requests, capability and
                                           integration checks (404 / 409 / 501 / 503)
             ─▶ the robot's MotionPath     command guard (Stage 05 target, Stage 10
                                           lifecycle), validation, its modes

This service adds what is common to every robot: a request id on every
request (the client's, or a robot-scoped one), and the normalized motion
status built from the path's own facts. It implements no motion, validation
or guard of its own and knows no robot.
"""

from __future__ import annotations

import time
import uuid
from typing import Optional

from app.models.motions import (
    TERMINAL_STATES,
    MotionCatalogResponse,
    MotionRequestBody,
    MotionRequestRecord,
    MotionStatusResponse,
)
from app.services.robot_scope import RobotScope


def new_request_id(robot_id: str) -> str:
    """A request id for a request that came without one; it names its robot."""
    return f"{robot_id}-{uuid.uuid4().hex[:12]}"


class MotionRequests:
    def __init__(self, robots: RobotScope) -> None:
        self._robots = robots

    # ---- reads (``active`` allowed, Stage 06) ----------------------------

    def catalog(self, robot_id: str) -> MotionCatalogResponse:
        return self._robots.motions(robot_id, allow_active=True).catalog()

    def log(self, robot_id: str, limit: int = 50) -> list[MotionRequestRecord]:
        return self._robots.motions(robot_id, allow_active=True).log(limit)

    def status(self, robot_id: str) -> MotionStatusResponse:
        path = self._robots.motions(robot_id, allow_active=True)
        records = path.log(50)
        return MotionStatusResponse(
            robot_id=path.robot_id,
            server_time=time.time() * 1000.0,
            execution=path.catalog().execution,
            active=next((r for r in records if r.state not in TERMINAL_STATES), None),
            last=records[0] if records else None,
            robot_reported=path.reported_actions(),
        )

    # ---- requests (explicit robot id only) -------------------------------

    def request(self, robot_id: str, action_id: str, body: Optional[MotionRequestBody] = None) -> MotionRequestRecord:
        body = body or MotionRequestBody()
        path = self._robots.motions(robot_id)
        request_id = body.request_id or new_request_id(path.robot_id)
        return path.request(action_id, body.mode, closure=body.closure, request_id=request_id)
