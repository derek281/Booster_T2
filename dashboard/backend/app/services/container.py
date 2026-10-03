"""Wires settings, the robot registry and the attached robot's paths for one app.

Stage 07: the container no longer builds robot services. It builds the
registry, asks one adapter to attach its runtime, and wires the common
services (logs, hub, robot lookup) to the paths that adapter returns. Which
objects implement those paths is the adapter's business.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.config.settings import Settings
from app.models.robots import RobotId
from app.robots.identity import RobotIdentityError, source_robot_id
from app.robots.paths import AdapterContext, MotionPath, TeleopPath
from app.robots.registry import RobotRegistry
from app.services.feed import TelemetryFeed
from app.services.log_service import LogService
from app.services.robot_scope import RobotScope
from app.services.status_service import StatusService
from app.services.telemetry_hub import TelemetryHub


@dataclass
class Services:
    settings: Settings
    # The attached robot's data source and paths, for the global endpoints
    # (health, WebSocket, AI subtitles, config) and the hub. `status` stays the
    # concrete StatusService: it also carries backend uptime (Stage 08 splits
    # that). Robot-scoped routes, legacy or canonical, reach paths only
    # through `robots`.
    feed: TelemetryFeed
    logs: LogService
    status: StatusService
    teleop: TeleopPath
    hub: TelemetryHub
    motions: MotionPath
    # The robot registry (one per app): robot lookup and the active robot.
    registry: RobotRegistry
    # robot_id -> adapter -> availability -> the robot's own path.
    robots: RobotScope
    # Robot whose runtime this backend attached (legacy routes serve it).
    feed_robot_id: RobotId


def build_services(
    settings: Settings,
    feed: TelemetryFeed | None = None,
    registry: RobotRegistry | None = None,
) -> Services:
    registry = registry if registry is not None else RobotRegistry()
    logs = LogService(settings.log_buffer_size)
    # Attach exactly one robot: the injected feed's robot, else the default.
    attached_id = source_robot_id(feed, "injected feed") if feed is not None else registry.default_robot_id
    owner = registry.adapter(attached_id)
    if owner is None:
        raise RobotIdentityError(f"no adapter registered for {attached_id}")
    paths = owner.attach(AdapterContext(settings=settings, logs=logs, active=registry, feed=feed))
    if paths.telemetry is None or paths.feed is None:
        raise RobotIdentityError(f"{owner.descriptor.name} attached without a telemetry path")
    hub = TelemetryHub(paths.telemetry, paths.teleop, logs, settings.telemetry_hz)  # type: ignore[arg-type]
    return Services(
        settings=settings,
        feed=paths.feed,
        logs=logs,
        status=paths.telemetry,  # type: ignore[arg-type]
        teleop=paths.teleop,  # type: ignore[arg-type]
        hub=hub,
        motions=paths.motions,  # type: ignore[arg-type]
        registry=registry,
        robots=RobotScope(registry),
        feed_robot_id=owner.robot_id,
    )
