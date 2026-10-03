"""Booster T2 dashboard adapter (Stage 07: owns the Booster paths).

The adapter is the authority for Booster's capabilities and paths. It
delegates to the existing Booster services and runtime; it does not replace
them and adds no command logic:

    telemetry  StatusService  ─┐
    teleop     TeleopService  ─┼─ TelemetryFeed: RosManager (ROS 2 → teleop core,
    motions    MotionService  ─┘                  dry run) or MockFeed

Moving that code into a Booster package is Stage 08. Physical execution
stays disabled: the ROS teleop core forces dry run and motions are
validated only.
"""

from __future__ import annotations

from types import MappingProxyType

from app.models.robot_api import RobotRuntimeStatus
from app.models.robots import (
    RobotDescriptor,
)
from app.robots.base import RobotAdapter
from app.robots.capabilities import summary_from_support
from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths

# Robot id of every Booster data source and command path in this backend.
BOOSTER_T2_ID = "booster_t2"

BOOSTER_T2_SUPPORT = MappingProxyType({
    "telemetry": "supported",
    "teleop": "supported",
    "motions": "supported",
    "sensors": "supported",
    "perception": "unsupported",
    "navigation": "unsupported",
    "manipulation": "supported",
    "audio": "unsupported",
    "ai": "unsupported",
})


def create_booster_feed(settings):  # type: ignore[no-untyped-def]
    """Booster's data source. Imported lazily: rclpy loads only in ROS mode."""
    if settings.mock_mode:
        from app.services.mock_feed import MockFeed

        return MockFeed(settings)
    from app.ros.ros_manager import RosManager

    return RosManager(settings)


class BoosterT2Adapter(RobotAdapter):

    capability_map = BOOSTER_T2_SUPPORT

    @property
    def descriptor(self) -> RobotDescriptor:
        return RobotDescriptor(
            id=BOOSTER_T2_ID,
            name="Booster T2",
            manufacturer="Booster Robotics",
            model="T2",
            workspace="/home/member1/robot_project/booster_t2",
            adapter="BoosterT2Adapter",
            integration_state="active",
            capabilities=summary_from_support(self.capability_map),
        )

    def attach(self, context: AdapterContext) -> RobotPaths:
        """Create the Booster feed (unless injected) and bind the existing services."""
        from app.robots.identity import RobotIdentityError, source_robot_id
        from app.services.motion_service import MotionService
        from app.services.status_service import StatusService
        from app.services.teleop_service import TeleopService

        if self._paths.telemetry is not None:
            raise AdapterAttachError("Booster T2 is already attached")
        feed = context.feed if context.feed is not None else create_booster_feed(context.settings)
        served = source_robot_id(feed, "Booster feed")
        if served != self.robot_id:
            raise RobotIdentityError(f"BoosterT2Adapter cannot attach a feed of {served}")
        status = StatusService(context.settings, feed)
        self._paths = RobotPaths(
            telemetry=status,
            teleop=TeleopService(context.settings, feed, context.logs, context.active),
            motions=MotionService(status, context.logs, context.active),
            feed=feed,
        )
        return self._paths

    def runtime_status(self) -> RobotRuntimeStatus:
        source = self.data_source
        if source is None:
            return RobotRuntimeStatus(
                loaded=False,
                attached=False,
                physical_commands_enabled=False,
                detail="Booster T2 feed not attached in this backend",
            )
        return RobotRuntimeStatus(
            loaded=True,
            attached=True,
            physical_commands_enabled=False,
            detail=f"Booster T2 {source.value} feed attached; teleop ends in the dry-run teleop core, motions are validated only",
        )
