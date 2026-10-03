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
from app.services.errors import ApiProblem
from app.services.physical_policy import PhysicalExecutionService
from app.services.robot_scope import RobotScope


class NavigationService:
    def __init__(self, scope: RobotScope, gate: Any, physical: PhysicalExecutionService) -> None:
        self._scope = scope
        self._gate = gate
        self._physical = physical

    def snapshot(self, robot_id: str) -> NavigationSnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        snap = adapter.navigation_snapshot()
        self._same_robot(adapter.robot_id, snap.robot_id, adapter.descriptor.name)
        return snap

    def goal(self, robot_id: str, body: NavigationGoalRequest) -> NavigationGoalRecord:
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
        return record

    def cancel(self, robot_id: str, body: Optional[NavigationCancelRequest] = None) -> NavigationGoalRecord:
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
        record = path.cancel(body.goal_id if body else None, body.request_id if body else None)
        self._same_robot(rid, record.robot_id, rid)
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
