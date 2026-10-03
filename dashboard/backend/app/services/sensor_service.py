"""Robot-neutral sensor reads (Stage 23): ``GET /api/robots/{robot_id}/sensors``.

The robot's adapter translates its own data into the common ``SensorSnapshot``
(``RobotAdapter.sensor_snapshot()``); this service only resolves the robot and
refuses a snapshot that names another robot. A read never creates, connects or
starts a robot runtime: a robot without a source answers with every group
saying why (unsupported, integration pending, unavailable, not reported).
"""

from __future__ import annotations

from app.models.common import ErrorCode
from app.models.sensors import SensorSnapshot
from app.services.errors import ApiProblem
from app.services.robot_scope import RobotScope


class SensorService:
    def __init__(self, scope: RobotScope) -> None:
        self._scope = scope

    def snapshot(self, robot_id: str) -> SensorSnapshot:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        snap = adapter.sensor_snapshot()
        if snap.robot_id != adapter.robot_id:
            # Never hand one robot's sensor data out as another's.
            raise ApiProblem(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"The sensor source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused",
                robot_id=adapter.robot_id,
                details={"capability": "sensors", "served": snap.robot_id},
            )
        return snap
