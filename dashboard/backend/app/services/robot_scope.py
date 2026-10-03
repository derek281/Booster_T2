"""Robot lookup and path routing for robot-scoped routes (Stages 06–07).

The one place where a robot id from a request becomes a robot path:

    robot_id ─▶ RobotRegistry.adapter()        404 ROBOT_NOT_FOUND
             ─▶ adapter.availability(key)       501 CAPABILITY_UNSUPPORTED
                                                409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE
                                                503 CAPABILITY_UNAVAILABLE (no path of its own)
             ─▶ adapter.paths.<key>             the robot's own path

Since Stage 07 the adapter decides capability support and path ownership
(gap G28); this class holds no service and knows no robot. A request for a
robot is only ever served by that robot's adapter. Lookups never create a
robot runtime.

``"active"`` may stand for the selected robot in reads. Commands must name
their robot (docs/stage06_common_backend_api.md section 5).
"""

from __future__ import annotations

import time
from typing import Optional

from app.models.common import ErrorCode
from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse
from app.models.robots import RobotDescriptor
from app.robots.base import RobotAdapter
from app.robots.capabilities import integration_block
from app.robots.paths import PATH_KEYS, MotionPath, NavigationPath, PathKey, TelemetryPath, TeleopPath
from app.robots.registry import RobotRegistry
from app.services.errors import ApiProblem

ACTIVE_ALIAS = "active"

# Codes whose error details also name the robot's integration state.
_INTEGRATION_CODES = {ErrorCode.ROBOT_INTEGRATION_PENDING, ErrorCode.ROBOT_UNAVAILABLE}


class RobotScope:
    def __init__(self, registry: RobotRegistry) -> None:
        self._registry = registry

    # ---- lookup ---------------------------------------------------------

    def resolve(self, robot_id: str, *, allow_active: bool = False) -> RobotAdapter:
        """The adapter for ``robot_id``; ``"active"`` only when allowed (reads)."""
        if robot_id == ACTIVE_ALIAS:
            if not allow_active:
                raise ApiProblem(
                    ErrorCode.EXPLICIT_ROBOT_REQUIRED,
                    "Commands must name their target robot; 'active' is accepted for reads only",
                    details={"robot_id": robot_id},
                )
            selected = self._registry.active().id
            adapter = self._registry.adapter(selected)
        else:
            adapter = self._registry.adapter(robot_id)
        if adapter is None:
            raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id})
        return adapter

    def descriptor(self, robot_id: str, *, allow_active: bool = False) -> RobotDescriptor:
        return self.resolve(robot_id, allow_active=allow_active).descriptor

    @staticmethod
    def integration_problem(descriptor: RobotDescriptor) -> Optional[ApiProblem]:
        """Why the dashboard cannot use (or select) this robot at all, or None."""
        block = integration_block(descriptor)
        if block is None:
            return None
        code, message = block
        return ApiProblem(code, message, robot_id=descriptor.id, details={"integration_state": descriptor.integration_state})

    # ---- robot paths ----------------------------------------------------

    def _available(self, robot_id: str, key: PathKey, allow_active: bool) -> RobotAdapter:
        adapter = self.resolve(robot_id, allow_active=allow_active)
        status = adapter.availability(key)
        if not status.available:
            code = status.error_code or ErrorCode.CAPABILITY_UNAVAILABLE
            details: dict[str, str] = {"capability": key}
            if code in _INTEGRATION_CODES:
                details["integration_state"] = adapter.descriptor.integration_state
            raise ApiProblem(code, status.detail, robot_id=adapter.robot_id, details=details)
        return adapter

    def telemetry(self, robot_id: str) -> TelemetryPath:
        path = self._available(robot_id, "telemetry", allow_active=True).paths.telemetry
        assert path is not None  # availability() checked it
        return path

    def teleop(self, robot_id: str, *, allow_active: bool = False) -> TeleopPath:
        path = self._available(robot_id, "teleop", allow_active).paths.teleop
        assert path is not None
        return path

    def motions(self, robot_id: str, *, allow_active: bool = False) -> MotionPath:
        path = self._available(robot_id, "motions", allow_active).paths.motions
        assert path is not None
        return path

    def navigation(self, robot_id: str) -> NavigationPath:
        """The robot's navigation path, for commands: an explicit robot only (Stage 26)."""
        path = self._available(robot_id, "navigation", allow_active=False).paths.navigation
        assert path is not None
        return path

    # ---- reads ----------------------------------------------------------

    def status(self, robot_id: str) -> RobotStatusResponse:
        adapter = self.resolve(robot_id, allow_active=True)
        descriptor = adapter.descriptor
        paths = [adapter.availability(key) for key in PATH_KEYS]  # type: ignore[arg-type]
        has_command_path = any(p.available for p in paths if p.key != "telemetry")
        return RobotStatusResponse(
            robot_id=descriptor.id,
            server_time=time.time() * 1000.0,
            name=descriptor.name,
            integration_state=descriptor.integration_state,
            selectable=descriptor.selectable,
            selected=self._registry.active().id == descriptor.id,
            source=adapter.data_source if paths[0].available else None,
            execution_mode=adapter.execution_mode if has_command_path else None,
            paths=paths,
            runtime=adapter.runtime_status(),
        )

    def capabilities(self, robot_id: str) -> RobotCapabilitiesResponse:
        adapter = self.resolve(robot_id, allow_active=True)
        telemetry = adapter.paths.telemetry if adapter.availability("telemetry").available else None
        return RobotCapabilitiesResponse(
            robot_id=adapter.robot_id,
            server_time=time.time() * 1000.0,
            integration_state=adapter.descriptor.integration_state,
            capabilities=adapter.capabilities(),
            runtime=telemetry.snapshot().capabilities if telemetry is not None else None,
        )
