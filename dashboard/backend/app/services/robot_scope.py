"""Robot lookup, capability checks and path ownership (Stage 06).

The one place where a robot id from a request becomes a robot:

    robot_id ─▶ RobotRegistry.adapter()      404 ROBOT_NOT_FOUND
             ─▶ capability_support()         501 CAPABILITY_UNSUPPORTED
             ─▶ integration state            409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE
             ─▶ backend path for that robot  503 CAPABILITY_UNAVAILABLE

Each backend path serves exactly one robot (its ``robot_id``). A request for
another robot is refused; it never falls back to a path of a different robot.
Lookups use descriptors only and never create a robot runtime.

``"active"`` may stand for the selected robot in reads. Commands must name
their robot (409/400 rules in docs/stage06_common_backend_api.md section 5).
"""

from __future__ import annotations

import time
from typing import Optional, Protocol, TypeVar

from app.models.common import ErrorCode, execution_mode_for
from app.models.robot_api import (
    RobotCapabilitiesResponse,
    RobotCapabilityEntry,
    RobotPathStatus,
    RobotStatusResponse,
)
from app.models.robots import CAPABILITY_KEYS, RobotDescriptor
from app.robots.base import RobotAdapter
from app.robots.capabilities import capability_support
from app.robots.registry import RobotRegistry
from app.services.errors import ApiProblem
from app.services.motion_service import MotionService
from app.services.status_service import StatusService
from app.services.teleop_service import TeleopService

ACTIVE_ALIAS = "active"


class RobotPath(Protocol):
    """A backend service that serves one robot."""

    @property
    def robot_id(self) -> str: ...


P = TypeVar("P", bound=RobotPath)


class RobotScope:
    def __init__(
        self,
        registry: RobotRegistry,
        status: StatusService,
        teleop: TeleopService,
        motions: MotionService,
    ) -> None:
        self._registry = registry
        self._status = status
        self._teleop = teleop
        self._motions = motions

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

    # ---- checks ---------------------------------------------------------

    @staticmethod
    def integration_problem(descriptor: RobotDescriptor, details: Optional[dict] = None) -> Optional[ApiProblem]:
        """Why the dashboard cannot use ``descriptor``'s robot at all, or None."""
        state = descriptor.integration_state
        details = {**(details or {}), "integration_state": state}
        if state == "integration_pending":
            return ApiProblem(
                ErrorCode.ROBOT_INTEGRATION_PENDING,
                f"{descriptor.name} is integration_pending: registered, but the dashboard cannot use this robot yet",
                robot_id=descriptor.id,
                details=details,
            )
        if state == "unavailable":
            return ApiProblem(
                ErrorCode.ROBOT_UNAVAILABLE, f"{descriptor.name} is unavailable", robot_id=descriptor.id, details=details
            )
        return None

    @classmethod
    def capability_problem(cls, descriptor: RobotDescriptor, key: str) -> Optional[ApiProblem]:
        """Why ``descriptor``'s robot cannot use ``key`` at all, or None."""
        if capability_support(descriptor, key) == "unsupported":
            return ApiProblem(
                ErrorCode.CAPABILITY_UNSUPPORTED,
                f"{descriptor.name} does not support {key}",
                robot_id=descriptor.id,
                details={"capability": key},
            )
        return cls.integration_problem(descriptor, {"capability": key})

    def path_problem(self, descriptor: RobotDescriptor, key: str, path: RobotPath) -> Optional[ApiProblem]:
        """Why ``path`` cannot serve ``key`` for ``descriptor``'s robot, or None."""
        problem = self.capability_problem(descriptor, key)
        if problem is None and path.robot_id != descriptor.id:
            problem = ApiProblem(
                ErrorCode.CAPABILITY_UNAVAILABLE,
                f"This backend has no {key} path for {descriptor.name}",
                robot_id=descriptor.id,
                details={"capability": key},
            )
        return problem

    def require_capability(self, descriptor: RobotDescriptor, key: str) -> None:
        problem = self.capability_problem(descriptor, key)
        if problem is not None:
            raise problem

    def _path(self, robot_id: str, key: str, path: P, allow_active: bool) -> P:
        descriptor = self.descriptor(robot_id, allow_active=allow_active)
        problem = self.path_problem(descriptor, key, path)
        if problem is not None:
            raise problem
        return path

    # ---- robot paths ----------------------------------------------------

    def telemetry(self, robot_id: str) -> StatusService:
        return self._path(robot_id, "telemetry", self._status, allow_active=True)

    def teleop(self, robot_id: str, *, allow_active: bool = False) -> TeleopService:
        return self._path(robot_id, "teleop", self._teleop, allow_active)

    def motions(self, robot_id: str, *, allow_active: bool = False) -> MotionService:
        return self._path(robot_id, "motions", self._motions, allow_active)

    # ---- reads ----------------------------------------------------------

    def status(self, robot_id: str) -> RobotStatusResponse:
        descriptor = self.descriptor(robot_id, allow_active=True)
        paths = []
        for key, path in (("telemetry", self._status), ("teleop", self._teleop), ("motions", self._motions)):
            problem = self.path_problem(descriptor, key, path)
            paths.append(
                RobotPathStatus(
                    key=key,
                    available=problem is None,
                    detail=problem.message if problem else f"{self._status.source.value} {key} path",
                    error_code=problem.code if problem else None,
                )
            )
        owns_feed = self._status.robot_id == descriptor.id
        has_command_path = any(p.available for p in paths if p.key != "telemetry")
        return RobotStatusResponse(
            robot_id=descriptor.id,
            server_time=time.time() * 1000.0,
            name=descriptor.name,
            integration_state=descriptor.integration_state,
            selectable=descriptor.selectable,
            selected=self._registry.active().id == descriptor.id,
            source=self._status.source if owns_feed else None,
            execution_mode=execution_mode_for(self._status.source) if has_command_path else None,
            paths=paths,
        )

    def capabilities(self, robot_id: str) -> RobotCapabilitiesResponse:
        descriptor = self.descriptor(robot_id, allow_active=True)
        runtime = None
        if self.path_problem(descriptor, "telemetry", self._status) is None:
            runtime = self._status.snapshot().capabilities
        return RobotCapabilitiesResponse(
            robot_id=descriptor.id,
            server_time=time.time() * 1000.0,
            integration_state=descriptor.integration_state,
            capabilities=[
                RobotCapabilityEntry(key=key, support=capability_support(descriptor, key)) for key in CAPABILITY_KEYS
            ],
            runtime=runtime,
        )
