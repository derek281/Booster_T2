"""Booster T2 dashboard adapter (Stage 07 contract, Stage 08 integration).

The adapter is the single owner of Booster in the dashboard backend: its
capabilities, its feed, and its paths. ``attach()`` is the one place that
assembles them, once per app, from the existing Booster services of this
package; it adds no command logic:

    telemetry  StatusService  ─┐
    teleop     TeleopService  ─┼─ TelemetryFeed: RosManager (ROS 2 → teleop core,
    motions    MotionService  ─┘                  dry run) or MockFeed
                 └─ BoosterActionPort (Stage 17/18: <booster_t2>/python, simulation)
    runtime    the feed (started / stopped by RobotRuntimeManager, Stage 10)

In ROS mode the action port uses the local SDK bridge. Mock mode retains
validation and simulation without a hardware transport.
"""

from __future__ import annotations

import logging
from types import MappingProxyType
from pathlib import Path
from typing import Any, Callable, Optional

from app.models.audio import AudioStatus, AudioStreamState
from app.models.cameras import CameraList
from app.models.robot_api import RobotRuntimeStatus
from app.models.runtime import RuntimeEvidence
from app.models.manipulation import ManipulationSnapshot
from app.models.navigation import NavigationSnapshot
from app.models.perception import PerceptionSnapshot
from app.models.safety import SafetyFact
from app.models.sensors import SensorSnapshot
from app.models.robots import (
    RobotDescriptor,
)
from app.robots.base import RobotAdapter
from app.robots.capabilities import summary_from_support
from app.config.schema import FieldSpec
from app.replay.source import ReplaySource
from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths

# Robot id of every Booster data source and command path in this backend.
BOOSTER_T2_ID = "booster_t2"

# Stage 10: the feed can be stopped, but the backend's services are bound to
# the attached paths, so ownership cannot move to another robot in-process.
RELEASE_DETAIL = (
    "The Booster feed can be stopped, but this backend's services are bound to its paths; "
    "restart the backend to host another robot's runtime"
)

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
    """Booster's data source, chosen by the existing ``mock_mode`` setting.

    Imported lazily: the ROS modules load only in ROS mode, and rclpy only
    when the RosManager starts.
    """
    if settings.mock_mode:
        from app.robots.booster_t2.mock_feed import MockFeed

        return MockFeed(settings)
    from app.robots.booster_t2.ros.ros_manager import RosManager

    return RosManager(settings)


_log = logging.getLogger(__name__)


def default_action_port() -> Any:
    """The Booster action port, or None when its package cannot be loaded (validation only)."""
    from app.robots.booster_t2.actions import create_action_port

    try:
        return create_action_port()
    except (ImportError, OSError) as exc:
        _log.warning("Booster action interface not loaded: %s", exc)
        return None


class BoosterT2Adapter(RobotAdapter):

    capability_map = BOOSTER_T2_SUPPORT

    def __init__(self, *, action_port_factory: Optional[Callable[[], Any]] = None, perception_source: Any = None,
                 replay_root: Optional[Path] = None) -> None:
        # Builds the Booster action port at attach (tests inject one with a fake clock).
        self._action_port_factory = action_port_factory if action_port_factory is not None else default_action_port
        # Perception outputs (Stage 25). None in production: no Booster perception source exists yet;
        # tests inject deterministic fixtures.
        self._perception_source = perception_source
        # Section 30 telemetry recordings (Stage 29); tests point it at fixtures.
        self._replay_root = replay_root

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
        from app.robots.booster_t2.motion_service import MotionService
        from app.robots.booster_t2.status_service import StatusService
        from app.robots.booster_t2.teleop_service import TeleopService

        if self._paths.telemetry is not None:
            raise AdapterAttachError("Booster T2 is already attached")
        feed = context.feed if context.feed is not None else create_booster_feed(context.settings)
        served = source_robot_id(feed, "Booster feed")
        if served != self.robot_id:
            raise RobotIdentityError(f"BoosterT2Adapter cannot attach a feed of {served}")
        status = StatusService(context.settings, feed)
        actions = self._action_port_factory()
        if not context.settings.monitoring_only and self._action_port_factory is default_action_port and hasattr(feed, "motion_rpc"):
            from app.robots.booster_t2.actions import load_action_package
            actions = load_action_package().create_port(rpc_call=feed.motion_rpc, physical_enabled=True)
        self._paths = RobotPaths(
            telemetry=status,
            teleop=None if context.settings.monitoring_only else TeleopService(context.settings, feed, context.logs, context.active),
            motions=MotionService(status, context.logs, context.active, actions=actions, physical=context.physical),
            runtime=feed,
        )
        return self._paths

    @property
    def execution_mode(self):
        from app.models.common import ExecutionMode
        actions = getattr(self._paths.motions, "_actions", None)
        if actions is not None and actions.facts().physical_enabled:
            return ExecutionMode.PHYSICAL
        return super().execution_mode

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
            physical_commands_enabled=bool(self._paths.motions and self._paths.motions.execution().physical_execution),
            detail=f"Booster T2 {source.value} feed attached; motion execution availability is reported by the action port",
            releasable=False,
            release_detail=RELEASE_DETAIL,
        )

    def runtime_evidence(self) -> RuntimeEvidence:
        """Connection, freshness and issues from the attached feed's snapshot."""
        telemetry = self._paths.telemetry
        if telemetry is None:
            return super().runtime_evidence()
        from app.robots.booster_t2.evidence import booster_evidence

        return booster_evidence(telemetry.snapshot())

    def _camera_store(self) -> Any:
        # Only the ROS feed has cameras; the mock feed never fakes images.
        return getattr(self._paths.runtime, "cameras", None)

    def camera_streams(self) -> CameraList:
        """Every camera stream discovered on the ROS 2 graph (head, waist; colour, depth), as received by the ROS feed; reads only."""
        store = self._camera_store()
        if store is None:
            source = self.data_source
            detail = ("Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)"
                      if source is not None else "Booster T2 feed not attached in this backend")
            return CameraList(robot_id=self.robot_id, available=False, detail=detail)
        return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/cameras")

    def camera_frame(self, key: str) -> Any:
        store = self._camera_store()
        return store.frame(key) if store is not None else None

    def audio_source(self) -> Any:
        # Only the ROS feed reaches the robot's audio service; the mock feed never fakes sound.
        return getattr(self._paths.runtime, "audio", None)

    def audio_status(self, monitor: bool = False) -> AudioStatus:
        """The robot's microphone through its audio service (SDK capture protocol, on demand); reads only."""
        store = self.audio_source()
        if store is None:
            detail = ("Mock mode: no microphone (start the dashboard with --ros to hear the robot)"
                      if self.data_source is not None else "Booster T2 feed not attached in this backend")
            return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=detail)
        if monitor:
            store.touch()
        return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/audio")

    def mapping_source(self) -> Any:
        # Only the ROS feed sees the robot's head camera and IMU; the mock feed never fakes a map.
        return getattr(self._paths.runtime, "mapping", None)

    def mapping_detail(self) -> str:
        if self.data_source is None:
            return "Booster T2 feed not attached in this backend"
        return "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)"

    def sensor_snapshot(self) -> SensorSnapshot:
        """The attached feed's sensor data in the common model (Stage 23); reads only."""
        from app.robots.booster_t2.sensors import booster_sensor_snapshot

        telemetry = self._paths.telemetry
        snap = telemetry.snapshot() if telemetry is not None else None
        if snap is None:
            return booster_sensor_snapshot(None, self.capability_support("sensors"))
        # The streams this adapter relays itself (Teleop cameras, Perception, microphone); reads only, no capture session.
        return booster_sensor_snapshot(snap, self.capability_support("sensors"), cameras=self.camera_streams(), audio=self.audio_status())

    def safety_facts(self) -> list[SafetyFact]:
        """What the robot and its application report about safety (Stage 24); reads only."""
        from app.robots.booster_t2.safety import booster_safety_facts

        telemetry = self._paths.telemetry
        return booster_safety_facts(telemetry.snapshot() if telemetry is not None else None)

    def perception_snapshot(self) -> PerceptionSnapshot:
        """Perception outputs in the common model (Stage 25); not reported without a source."""
        from app.robots.booster_t2.perception import booster_perception_snapshot

        return booster_perception_snapshot(self._perception_source, self.capability_support("perception"))

    def navigation_snapshot(self) -> NavigationSnapshot:
        """No Booster navigation interface (Stage 26): commands refused; the odometry pose is shown."""
        if self.availability("navigation").available:
            return super().navigation_snapshot()
        from app.robots.booster_t2.navigation import booster_navigation_snapshot

        telemetry = self._paths.telemetry
        return booster_navigation_snapshot(telemetry.snapshot() if telemetry is not None else None, self.capability_support("navigation"))

    def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
        """Booster SDK end-effector actions and arm joint state in the common model (Stage 27); reads only."""
        from app.robots.booster_t2.manipulation import booster_manipulation_snapshot

        motions = self._paths.motions if self.availability("motions").available else None
        return booster_manipulation_snapshot(
            self.sensor_snapshot(),
            motions.catalog() if motions is not None else None,
            self.capability_support("manipulation"),
            perception if perception is not None else self.perception_snapshot(),
        )

    def replay_sources(self) -> list[ReplaySource]:
        """The Booster core's Section 30 telemetry JSONL directory (read-only; Stage 29)."""
        from app.robots.booster_t2.replay import section30_frame

        root = self._replay_root or Path(self.descriptor.workspace) / "logs" / "telemetry"
        return [ReplaySource(name="Booster T2 telemetry (Section 30 JSONL)", root=root, pattern="*.jsonl",
                             source_type="booster_section30", robot_id=BOOSTER_T2_ID, normalize=section30_frame,
                             session_prefix=f"{BOOSTER_T2_ID}-")]

    def config_fields(self) -> list[FieldSpec]:
        """Booster-only configuration (Stage 31): its topics, thresholds, teleop defaults and limits."""
        from app.robots.booster_t2.config import booster_config_fields

        source = self.replay_sources()[0]
        return booster_config_fields(self.descriptor.workspace, str(source.root))
