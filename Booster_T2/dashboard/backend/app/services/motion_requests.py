"""Common motion service (Stage 16): one place for every motion read and request.

    robot_id ─▶ RobotScope.motions()      explicit id for requests, capability and
                                           integration checks (404 / 409 / 501 / 503)
             ─▶ the robot's MotionPath     command guard (Stage 05 target, Stage 10
                                           lifecycle), validation, its modes

This service adds what is common to every robot: a request id on every
request (the client's, or a robot-scoped one), request identity (Stage 18:
the same robot and client request id never dispatches twice), and the
normalized motion status built from the path's own facts. It implements no
motion, validation or guard of its own and knows no robot.

Request identity: within one robot, a client ``request_id`` names one
request. Sending it again with the same action, mode and parameters returns
that request (current state) and dispatches nothing; with anything else it
is 409 ``REQUEST_ID_CONFLICT``. Ids are not shared across robots. Requests
refused before they were recorded (guard, policy) leave no trace, so a retry
is a new attempt. Identity lives in process memory (bounded by each path's
history): it does not survive a backend restart.
"""

from __future__ import annotations

import threading
import time
import uuid
from typing import Any, Optional

from app.models.motions import (
    TERMINAL_STATES,
    MotionCatalogResponse,
    MotionRequestBody,
    MotionRequestRecord,
    MotionStatusResponse,
)
from app.models.common import ErrorCode
from app.services.errors import ApiProblem
from app.services.robot_scope import RobotScope


def new_request_id(robot_id: str) -> str:
    """A request id for a request that came without one; it names its robot."""
    return f"{robot_id}-{uuid.uuid4().hex[:12]}"


class MotionRequests:
    def __init__(self, robots: RobotScope, physical: Optional[Any] = None) -> None:
        self._robots = robots
        # Physical execution policy gate (Stage 22); None = not reported.
        self._physical = physical
        # One lock per robot: identity check and dispatch are one step.
        self._locks: dict[str, threading.Lock] = {}
        self._locks_guard = threading.Lock()

    def _lock(self, robot_id: str) -> threading.Lock:
        with self._locks_guard:
            return self._locks.setdefault(robot_id, threading.Lock())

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
            prerequisites=path.prerequisites(),
            physical=self._physical.evaluate(path.robot_id, path.physical_facts()) if self._physical is not None else None,
        )

    # ---- requests (explicit robot id only) -------------------------------

    def request(self, robot_id: str, action_id: str, body: Optional[MotionRequestBody] = None) -> MotionRequestRecord:
        body = body or MotionRequestBody()
        path = self._robots.motions(robot_id)
        request_id = body.request_id or new_request_id(path.robot_id)
        try:
            return self._identified(path, action_id, body, request_id)
        except ApiProblem:
            raise
        except Exception as exc:  # noqa: BLE001 - never a raw exception; the record (if any) tells what happened
            raise ApiProblem(
                ErrorCode.RUNTIME_UNAVAILABLE,
                f"Motion path error ({type(exc).__name__}); check {path.robot_id}'s motion log for request {request_id}",
                robot_id=path.robot_id,
                details={"reason": "motion_path_error", "request_id": request_id},
            ) from exc

    def _identified(self, path, action_id: str, body: MotionRequestBody, request_id: str) -> MotionRequestRecord:  # type: ignore[no-untyped-def]
        if body.request_id is None:
            return path.request(action_id, body.mode, closure=body.closure, request_id=request_id)
        with self._lock(path.robot_id):
            existing = path.get(body.request_id)
            if existing is not None:
                same = (existing.action_id, existing.mode, existing.closure) == (action_id, body.mode, body.closure)
                if not same:
                    raise ApiProblem(
                        ErrorCode.REQUEST_ID_CONFLICT,
                        f"request id {body.request_id} already names another request on {path.robot_id}",
                        robot_id=path.robot_id,
                        details={"request_id": body.request_id, "action_id": existing.action_id, "mode": existing.mode.value},
                    )
                return existing  # the same request: nothing is dispatched again
            return path.request(action_id, body.mode, closure=body.closure, request_id=body.request_id)
