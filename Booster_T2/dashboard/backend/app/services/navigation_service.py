"""Robot-neutral navigation (Stage 26): state, goals and cancel, robot-scoped.

    GET  /api/robots/{robot_id}/navigation          RobotAdapter.navigation_snapshot()  ("active" allowed)
    POST /api/robots/{robot_id}/navigation/goal     explicit robot only
    POST /api/robots/{robot_id}/navigation/cancel   explicit robot only

A command goes, in order: the robot's navigation path (capability; 501 when the
robot has no navigation interface) → the Stage 21 command guard (goal: kind by
mode, dry run / simulate = software, physical = movement; cancel: stop kind)
→ for a physical goal the Stage 22 physical execution policy → the modes the
robot's navigation offers → the path. The robot's navigation does the work;
the dashboard plans, localizes and drives nothing.

Navigation stop is the robot's navigation cancel. A robot without one refuses
it: it is never replaced by the teleop STOP or sent to another robot.
"""

from __future__ import annotations

from typing import Any, Optional

from app.models.common import ErrorCode
from app.models.motions import MotionMode
from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot
from app.services.command_guard import ensure_command_target
from app.services.command_policy import CommandKind, command_kind
from app.models.status import Severity
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.physical_policy import PhysicalExecutionService
from app.services.robot_scope import RobotScope


class NavigationService:
    def __init__(self, scope: RobotScope, gate: Any, physical: PhysicalExecutionService, logs: Optional[LogService] = None) -> None:
        self._scope = scope
        self._gate = gate
        self._physical = physical
        self._logs = logs

    def _log(self, rid: str, message: str, code: str, request_id: Optional[str], mode: Optional[str], refused: bool = False,
             **details: Any) -> None:
        if self._logs is not None:
            self._logs.add(Severity.WARN if refused else Severity.INFO, "navigation", message, robot_id=rid, category="navigation",
                           code=code, request_id=request_id, execution_mode=mode, details=details or None)

    def snapshot(self, robot_id: str) -> NavigationSnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        snap = adapter.navigation_snapshot()
        self._same_robot(adapter.robot_id, snap.robot_id, adapter.descriptor.name)
        return snap

    def goal(self, robot_id: str, body: NavigationGoalRequest) -> NavigationGoalRecord:
        try:
            path = self._scope.navigation(robot_id)
            rid = path.robot_id
            ensure_command_target(self._gate, rid, "navigation goal", command_kind(body.mode))
            if body.mode == MotionMode.PHYSICAL:
                self._physical.require(rid, path.physical_facts())
            offered = path.snapshot().commands.goal
            if not offered.supported or body.mode not in offered.modes:
                raise ApiProblem(
                    ErrorCode.COMMAND_DISABLED,
                    f"The navigation of {rid} does not offer {body.mode.value} goals: {offered.detail}",
                    robot_id=rid,
                    details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in offered.modes]},
                )
            record = path.goal(body.pose, body.mode, body.request_id)
            self._same_robot(rid, record.robot_id, rid)
        except ApiProblem as exc:
            if exc.robot_id:  # every refusal of a named robot's command is audited (Stage 30)
                self._log(exc.robot_id, f"Navigation goal refused: {exc.message}", "command_refused", body.request_id, body.mode.value,
                          refused=True, reason=(exc.details or {}).get("reason"))
            raise
        self._log(rid, f"Navigation goal {record.goal_id} ({record.mode.value}): {record.state.value}", "command_forwarded",
                  record.request_id, record.mode.value, goal_id=record.goal_id, frame=record.pose.frame)
        return record

    def cancel(self, robot_id: str, body: Optional[NavigationCancelRequest] = None) -> NavigationGoalRecord:
        request_id = body.request_id if body else None
        try:
            path = self._scope.navigation(robot_id)
            rid = path.robot_id
            offered = path.snapshot().commands.cancel
            if not offered.supported:
                raise ApiProblem(
                    ErrorCode.CAPABILITY_UNSUPPORTED,
                    f"Navigation stop / cancel is not supported for {rid}: {offered.detail}",
                    robot_id=rid,
                    details={"capability": "navigation", "command": "cancel"},
                )
            ensure_command_target(self._gate, rid, "navigation cancel", CommandKind.STOP)
            record = path.cancel(body.goal_id if body else None, request_id)
            self._same_robot(rid, record.robot_id, rid)
        except ApiProblem as exc:
            if exc.robot_id:
                self._log(exc.robot_id, f"Navigation cancel refused: {exc.message}", "command_refused", request_id, None, refused=True)
            raise
        self._log(rid, f"Navigation cancel of {record.goal_id}: {record.state.value}", "command_forwarded", request_id, None,
                  goal_id=record.goal_id)
        return record

    @staticmethod
    def _same_robot(expected: str, reported: str, name: str) -> None:
        if reported != expected:
            raise ApiProblem(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"The navigation path of {name} reported {reported}; refused",
                robot_id=expected,
                details={"capability": "navigation", "served": reported},
            )
