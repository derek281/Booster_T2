"""Wires settings, the robot registry and the attached robot's paths for one app.

Robot-neutral (Stages 07–08): the container builds the registry, asks one
adapter to attach its runtime, and wires the common services (logs, hub,
robot lookup) to the paths that adapter returns. It imports no robot package
and constructs no robot object; which classes implement the paths is the
adapter's business.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Optional

from app.config.settings import Settings
from app.models.robots import RobotId
from app.robots.identity import RobotIdentityError, source_robot_id
from app.robots.paths import AdapterContext, MotionPath, RuntimeHandle, TelemetryPath, TeleopPath
from app.robots.registry import RobotRegistry
from app.services.log_service import LogService
from app.services.robot_scope import RobotScope
from app.services.telemetry_hub import TelemetryHub


@dataclass
class Services:
    settings: Settings
    logs: LogService
    # The robot registry (one per app): robot lookup and the active robot.
    registry: RobotRegistry
    # robot_id -> adapter -> availability -> the robot's own path.
    robots: RobotScope
    # Robot whose runtime this backend attached (legacy routes serve it).
    feed_robot_id: RobotId
    # The attached runtime's lifecycle (app lifespan) and the paths the hub
    # streams. Routes reach robot paths only through `robots`.
    runtime: RuntimeHandle
    status: TelemetryPath
    teleop: Optional[TeleopPath]
    motions: Optional[MotionPath]
    hub: TelemetryHub
    # Backend process start (monotonic), for /api/health uptime.
    started: float = field(default_factory=time.monotonic)

    @property
    def uptime_s(self) -> float:
        return time.monotonic() - self.started


def build_services(
    settings: Settings,
    feed: Any = None,
    registry: RobotRegistry | None = None,
) -> Services:
    """Build one app's services and attach exactly one robot.

    ``feed`` injects a data source (tests); it must declare its robot
    (``robot_id``), and that robot's adapter attaches it. Otherwise the
    registry's default robot attaches its own runtime.
    """
    registry = registry if registry is not None else RobotRegistry()
    logs = LogService(settings.log_buffer_size)
    attached_id = source_robot_id(feed, "injected feed") if feed is not None else registry.default_robot_id
    owner = registry.adapter(attached_id)
    if owner is None:
        raise RobotIdentityError(f"no adapter registered for {attached_id}")
    paths = owner.attach(AdapterContext(settings=settings, logs=logs, active=registry, feed=feed))
    if paths.telemetry is None or paths.runtime is None:
        raise RobotIdentityError(f"{owner.descriptor.name} attached without a telemetry path and runtime")
    return Services(
        settings=settings,
        logs=logs,
        registry=registry,
        robots=RobotScope(registry),
        feed_robot_id=owner.robot_id,
        runtime=paths.runtime,
        status=paths.telemetry,
        teleop=paths.teleop,
        motions=paths.motions,
        hub=TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz),
    )
