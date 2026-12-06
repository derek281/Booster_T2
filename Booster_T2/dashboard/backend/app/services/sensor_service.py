"""Robot-neutral sensor reads (Stage 23): ``GET /api/robots/{robot_id}/sensors``.

The robot's adapter translates its own data into the common ``SensorSnapshot``
(``RobotAdapter.sensor_snapshot()``); this service only resolves the robot and
refuses a snapshot that names another robot. A read never creates, connects or
starts a robot runtime: a robot without a source answers with every group
saying why (unsupported, integration pending, unavailable, not reported).
"""

from __future__ import annotations

import time

from typing import Optional

from app.models.common import ErrorCode
from app.models.sensors import ComputeValues, SensorOrigin, SensorSnapshot, SensorState
from app.models.status import Freshness
from app.robots.sensors import group
from app.services.errors import ApiProblem
from app.services.host_stats import HostStats
from app.services.robot_scope import RobotScope

# The host reading is re-sampled every few seconds; older than this it is shown as stale.
HOST_STALE_MS = 10_000


class SensorService:
    def __init__(self, scope: RobotScope, host: Optional[HostStats] = None) -> None:
        self._scope = scope
        # The dashboard computer's load: shown as Compute when the robot reports none.
        self._host = host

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
        if self._host is not None and snap.compute.state == SensorState.NOT_REPORTED:
            snap.compute = self._dashboard_compute(snap.compute.reason)
        return snap

    def _dashboard_compute(self, robot_reason: str):  # type: ignore[no-untyped-def]
        """Compute = the dashboard computer (labelled so), since the robot does not report its own."""
        r = self._host.reading()  # type: ignore[union-attr]
        age_ms = max(0, int((time.time() - r.taken_at) * 1000))
        fresh = Freshness(received=True, last_update=r.taken_at * 1000.0, age_ms=age_ms, stale=age_ms > HOST_STALE_MS,
                          stale_after_ms=HOST_STALE_MS)
        label = f"Dashboard computer ({r.host})"
        if r.error:
            return group("compute", SensorState.ERROR, freshness=fresh, source=label, origin=SensorOrigin.DASHBOARD, reason=r.error)
        values = ComputeValues(**{k: getattr(r, k) for k in ComputeValues.model_fields})
        return group("compute", SensorState.STALE if fresh.stale else SensorState.LIVE, values=values, freshness=fresh, source=label,
                     origin=SensorOrigin.DASHBOARD, reason=f"The robot does not report its own load ({robot_reason})")
