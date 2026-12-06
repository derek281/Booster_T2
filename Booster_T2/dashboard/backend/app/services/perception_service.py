"""Robot-neutral perception reads (Stage 25): ``GET /api/robots/{robot_id}/perception``.

The robot's adapter builds the common ``PerceptionSnapshot`` from its own
perception source (``RobotAdapter.perception_snapshot()``); this service only
resolves the robot and refuses a snapshot that names another robot. A read
never creates, connects or starts anything. The dashboard runs no perception.
"""

from __future__ import annotations

from app.models.common import ErrorCode
from app.models.perception import PerceptionSnapshot
from app.services.errors import ApiProblem
from app.services.robot_scope import RobotScope


class PerceptionService:
    def __init__(self, scope: RobotScope) -> None:
        self._scope = scope

    def snapshot(self, robot_id: str) -> PerceptionSnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        snap = adapter.perception_snapshot()
        if snap.robot_id != adapter.robot_id:
            raise ApiProblem(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"The perception source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused",
                robot_id=adapter.robot_id,
                details={"capability": "perception", "served": snap.robot_id},
            )
        return snap
