"""Robot-neutral manipulation (Stage 27): state and high-level requests, robot-scoped.

    GET  /api/robots/{robot_id}/manipulation            RobotAdapter.manipulation_snapshot()  ("active" allowed)
    POST /api/robots/{robot_id}/manipulation/request    explicit robot only

A request goes, in order: an explicit robot (``active`` → 400) → the robot's
manipulation capability (no request path: 501 / 503) → the action must be
in that robot's manipulation catalog (404; nothing else reaches a robot) →
the mode must be one the action offers (409; ``physical`` is left to the
Stage 22 policy) → the common motion service (request identity) → the
robot's motion path, which runs the Stage 21 command guard, the Stage 22
physical execution policy and the robot's own validation. No second guard,
no arm controller, IK, trajectory or joint command lives here.

Object targets come from the robot's perception outputs through the common
``PerceptionService`` (Stage 25 model only).
"""

from __future__ import annotations

from typing import Any, Optional

from app.models.common import ErrorCode
from app.models.manipulation import ManipulationRequest, ManipulationSnapshot
from app.models.motions import MotionMode, MotionRequestBody, MotionRequestRecord
from app.models.status import Severity
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.motion_requests import MotionRequests
from app.services.perception_service import PerceptionService
from app.services.robot_scope import RobotScope


class ManipulationService:
    def __init__(self, scope: RobotScope, motions: MotionRequests, perception: PerceptionService, logs: Optional[LogService] = None) -> None:
        self._scope = scope
        self._motions = motions
        self._perception = perception
        self._logs = logs

    def _log(self, severity: Severity, rid: str, message: str, code: str, body: ManipulationRequest, **details: Any) -> None:
        if self._logs is not None:
            self._logs.add(severity, "manipulation", message, robot_id=rid, category="manipulation", code=code,
                           request_id=body.request_id, execution_mode=body.mode.value, details={"action_id": body.action_id, **details})

    def snapshot(self, robot_id: str) -> ManipulationSnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        snap = adapter.manipulation_snapshot(self._perception.snapshot(rid))
        self._same_robot(rid, snap.robot_id, adapter.descriptor.name)
        last = self._last_request(rid, snap)
        return snap.model_copy(update={"last_request": last}) if last is not None else snap

    def request(self, robot_id: str, body: ManipulationRequest) -> MotionRequestRecord:
        try:
            record = self._request(robot_id, body)
        except ApiProblem as exc:
            if exc.robot_id:
                self._log(Severity.WARN, exc.robot_id, f"Manipulation request refused: {exc.message}", "command_refused", body,
                          reason=(exc.details or {}).get("reason"))
            raise
        self._log(Severity.INFO, record.robot_id, f"Manipulation {record.label} ({record.mode.value}): {record.state.value}",
                  "command_forwarded", body.model_copy(update={"request_id": record.request_id}), state=record.state.value)
        return record

    def _request(self, robot_id: str, body: ManipulationRequest) -> MotionRequestRecord:
        adapter = self._scope.resolve(robot_id)  # commands name their robot
        rid = adapter.robot_id
        snap = adapter.manipulation_snapshot()
        self._same_robot(rid, snap.robot_id, adapter.descriptor.name)
        if not snap.commands.supported:
            code = ErrorCode.CAPABILITY_UNAVAILABLE if snap.capability == "unavailable" else ErrorCode.CAPABILITY_UNSUPPORTED
            raise ApiProblem(code, f"Manipulation requests are not available for {rid}: {snap.commands.detail}", robot_id=rid,
                             details={"capability": "manipulation", "state": snap.capability})
        action = next((a for a in snap.actions if a.id == body.action_id), None)
        if action is None:
            raise ApiProblem(ErrorCode.NOT_FOUND, f"'{body.action_id}' is not in the manipulation catalog of {rid}", robot_id=rid,
                             details={"action_id": body.action_id, "reason": "not_in_manipulation_catalog"})
        if body.mode != MotionMode.PHYSICAL and body.mode not in action.modes:
            raise ApiProblem(
                ErrorCode.COMMAND_DISABLED,
                f"{action.label} on {rid} cannot be requested as {body.mode.value}: {action.mode_detail or action.availability_detail}",
                robot_id=rid,
                details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in action.modes]},
            )
        record = self._motions.request(rid, action.id, MotionRequestBody(mode=body.mode, closure=body.closure, request_id=body.request_id))
        self._same_robot(rid, record.robot_id, adapter.descriptor.name)
        return record

    def _last_request(self, rid: str, snap: ManipulationSnapshot) -> Optional[MotionRequestRecord]:
        ids = {a.id for a in snap.actions}
        if not ids:
            return None
        return next((r for r in self._motions.log(rid, 50) if r.action_id in ids and r.robot_id == rid), None)

    @staticmethod
    def _same_robot(expected: str, reported: str, name: str) -> None:
        if reported != expected:
            raise ApiProblem(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"The manipulation path of {name} reported {reported}; refused",
                robot_id=expected,
                details={"capability": "manipulation", "served": reported},
            )
