"""Wires settings, feed and services together for one app instance."""

from __future__ import annotations

from dataclasses import dataclass

from app.config.settings import Settings
from app.robots.registry import RobotRegistry
from app.services.feed import TelemetryFeed
from app.services.log_service import LogService
from app.services.motion_service import MotionService
from app.services.robot_scope import RobotScope
from app.services.status_service import StatusService
from app.services.telemetry_hub import TelemetryHub
from app.services.teleop_service import TeleopService


@dataclass
class Services:
    settings: Settings
    feed: TelemetryFeed
    logs: LogService
    status: StatusService
    teleop: TeleopService
    hub: TelemetryHub
    motions: MotionService
    # The robot registry: robot lookup and the active robot (command target checks).
    registry: RobotRegistry
    # robot_id -> robot, capability checks, path ownership (Stage 06).
    robots: RobotScope


def create_feed(settings: Settings) -> TelemetryFeed:
    if settings.mock_mode:
        from app.services.mock_feed import MockFeed

        return MockFeed(settings)
    from app.ros.ros_manager import RosManager

    return RosManager(settings)


def build_services(
    settings: Settings,
    feed: TelemetryFeed | None = None,
    registry: RobotRegistry | None = None,
) -> Services:
    if registry is None:
        from app.robots.registry import registry as default_registry

        registry = default_registry
    feed = feed if feed is not None else create_feed(settings)
    logs = LogService(settings.log_buffer_size)
    status = StatusService(settings, feed)
    teleop = TeleopService(settings, feed, logs, registry)
    hub = TelemetryHub(status, teleop, logs, settings.telemetry_hz)
    motions = MotionService(status, logs, registry)
    robots = RobotScope(registry, status, teleop, motions)
    return Services(settings, feed, logs, status, teleop, hub, motions, registry, robots)
