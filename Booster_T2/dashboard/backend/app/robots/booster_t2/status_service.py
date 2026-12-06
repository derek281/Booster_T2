"""Builds the DashboardSnapshot from the active telemetry feed.

Everything shown on the dashboard is derived here from translated topic data
plus link state. The derivations only *describe* what the core reports; the
dashboard never decides that motion is authorized.
"""

from __future__ import annotations

import time
from dataclasses import asdict
from typing import Optional

from app import __version__
from app.config.settings import Settings
from app.models.ai import AiState, SubtitleEntryModel
from app.models.robots import RobotId
from app.models.status import (
    Alert,
    ApplicationState,
    BackendInfo,
    BridgeStatus,
    Connections,
    DashboardSnapshot,
    DataSource,
    ExecutionState,
    Link,
    LinkState,
    LocomotionLimitsModel,
    RobotLiveState,
    RobotStatus,
    Severity,
    SubsystemState,
    SystemHealth,
    TeleopState,
    TeleopStatus,
)
from app.robots.identity import source_robot_id
from app.robots.booster_t2.feed import TelemetryFeed
from app.robots.booster_t2.robot_translator import translate_robot_state
from app.robots.booster_t2.translator import (
    translate_bridge_status,
    translate_capabilities,
    translate_teleop_status,
)

# Teleop reasons that indicate a rejected or interrupted operator command.
WARN_TELEOP_REASONS = {
    "WATCHDOG_TIMEOUT",
    "COMPONENT_LIMIT_REJECTED",
    "NON_FINITE_COMMAND",
    "DEADMAN_NOT_HELD",
}


def derive_execution(bridge: BridgeStatus, teleop: TeleopStatus) -> ExecutionState:
    """Physical execution as reported by the core.

    EXECUTING is only reported when the bridge says execution is enabled AND
    the teleop core says it is not dry-run, both from fresh data.
    """
    if bridge.error and bridge.execution_enabled is None:
        return ExecutionState.ERROR
    if not bridge.freshness.received:
        return ExecutionState.UNAVAILABLE
    if bridge.freshness.stale:
        return ExecutionState.STALE
    teleop_live = teleop.freshness.received and not teleop.freshness.stale
    if (
        bridge.execution_enabled is True
        and teleop_live
        and teleop.dry_run_only is False
    ):
        return ExecutionState.EXECUTING
    if teleop_live and teleop.execute_requested:
        return ExecutionState.EXEC_REQUESTED
    return ExecutionState.DRY_RUN


def _topic_health(
    label: str, received: bool, stale: bool, error: Optional[str]
) -> tuple[SubsystemState, str]:
    if error:
        return SubsystemState.ERROR, f"{label}: {error}"
    if not received:
        return SubsystemState.OFFLINE, f"{label}: no data"
    if stale:
        return SubsystemState.STALE, f"{label}: stale"
    return SubsystemState.OK, ""


def _robot_topic(robot: RobotLiveState, key: str):
    return next(t for t in robot.topics if t.key == key)


def derive_health(
    source: DataSource,
    backend_ros: Link,
    ros_robot: Link,
    bridge: BridgeStatus,
    teleop: TeleopStatus,
    robot: RobotLiveState,
) -> list[SystemHealth]:
    mock = source == DataSource.MOCK

    # ROS health combines graph link + topic freshness.
    if mock:
        ros_state, ros_detail = SubsystemState.MOCK, "Simulated topics"
    elif backend_ros.state in (LinkState.ERROR, LinkState.DISCONNECTED):
        ros_state = (
            SubsystemState.ERROR
            if backend_ros.state == LinkState.ERROR
            else SubsystemState.OFFLINE
        )
        ros_detail = backend_ros.detail
    else:
        problems = [
            _topic_health("bridge", bridge.freshness.received, bridge.freshness.stale, bridge.error),
            _topic_health("teleop", teleop.freshness.received, teleop.freshness.stale, teleop.error),
        ]
        worst = [p for p in problems if p[0] != SubsystemState.OK]
        if not worst:
            ros_state, ros_detail = SubsystemState.OK, "All status topics fresh"
        else:
            states = {p[0] for p in worst}
            ros_state = (
                SubsystemState.ERROR
                if SubsystemState.ERROR in states
                else SubsystemState.DEGRADED
            )
            ros_detail = "; ".join(p[1] for p in worst)

    low = _robot_topic(robot, "low_state")
    low_live = low.freshness.received and not low.freshness.stale
    if mock:
        robot_state, robot_detail = SubsystemState.MOCK, "Simulated robot topics"
    elif robot.fall_state in ("IS_FALLING", "HAS_FALLEN"):
        robot_state, robot_detail = SubsystemState.ERROR, f"Fall state {robot.fall_state}"
    elif ros_robot.state == LinkState.CONNECTED:
        robot_state, robot_detail = SubsystemState.OK, ros_robot.detail
    elif ros_robot.state == LinkState.DEGRADED:
        robot_state, robot_detail = SubsystemState.DEGRADED, ros_robot.detail
    elif ros_robot.state == LinkState.ERROR:
        robot_state, robot_detail = SubsystemState.ERROR, ros_robot.detail
    else:
        robot_state, robot_detail = SubsystemState.OFFLINE, ros_robot.detail

    # Network: whether robot DDS traffic reaches this workstation at all.
    if mock:
        net_state, net_detail = SubsystemState.MOCK, "Simulated"
    elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED):
        net_state, net_detail = SubsystemState.OK, "Robot DDS traffic received"
    elif low.freshness.received:
        net_state, net_detail = SubsystemState.STALE, ros_robot.detail
    else:
        net_state, net_detail = SubsystemState.OFFLINE, "No robot DDS traffic on this network"

    # Sensors: IMU + joint telemetry carried by /low_state.
    if low.error:
        sens_state, sens_detail = SubsystemState.ERROR, low.error
    elif mock:
        sens_state, sens_detail = SubsystemState.MOCK, "Simulated IMU and joints"
    elif low_live:
        count = robot.motors.count if robot.motors else 0
        sens_state, sens_detail = SubsystemState.OK, f"IMU + {count} joints via {low.topic}"
    elif low.freshness.received:
        sens_state, sens_detail = SubsystemState.STALE, f"{low.topic} stale"
    else:
        sens_state, sens_detail = SubsystemState.OFFLINE, f"No {low.topic}"

    not_configured = "Not integrated yet"
    return [
        SystemHealth(key="robot", label="Robot", state=robot_state, detail=robot_detail),
        SystemHealth(key="ros", label="ROS 2", state=ros_state, detail=ros_detail),
        SystemHealth(key="backend", label="Backend", state=SubsystemState.OK, detail="Serving API"),
        SystemHealth(key="network", label="Network", state=net_state, detail=net_detail),
        SystemHealth(key="sensors", label="Sensors", state=sens_state, detail=sens_detail),
        SystemHealth(key="perception", label="Perception", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
        SystemHealth(key="navigation", label="Navigation", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
        SystemHealth(key="ai", label="AI", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
    ]


def derive_alerts(
    source: DataSource,
    backend_ros: Link,
    bridge: BridgeStatus,
    teleop: TeleopStatus,
    robot: RobotLiveState,
) -> list[Alert]:
    alerts: list[Alert] = []
    if source == DataSource.MOCK:
        alerts.append(
            Alert(severity=Severity.INFO, subsystem="dashboard",
                  message="Mock mode: all robot data is simulated")
        )
    if backend_ros.state == LinkState.ERROR:
        alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=backend_ros.detail))
    elif backend_ros.state in (LinkState.DISCONNECTED, LinkState.DEGRADED):
        alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=backend_ros.detail))

    for name, fresh, error in (
        ("bridge status", bridge.freshness, bridge.error),
        ("teleop status", teleop.freshness, teleop.error),
    ):
        if error:
            alerts.append(Alert(severity=Severity.ERROR, subsystem="ros", message=f"{name}: {error}"))
        elif not fresh.received:
            alerts.append(Alert(severity=Severity.WARN, subsystem="ros", message=f"No {name} received"))
        elif fresh.stale:
            alerts.append(
                Alert(severity=Severity.WARN, subsystem="ros",
                      message=f"{name} stale ({fresh.age_ms} ms old)")
            )

    if bridge.freshness.received and not bridge.freshness.stale:
        if bridge.application_state == ApplicationState.ERROR:
            alerts.append(Alert(severity=Severity.ERROR, subsystem="application",
                                message="Application state machine in ERROR"))
        elif bridge.application_state == ApplicationState.SHUTDOWN:
            alerts.append(Alert(severity=Severity.WARN, subsystem="application",
                                message="Application state machine in SHUTDOWN"))

    # A watchdog timeout only matters while the operator holds the deadman
    # (commands stopped arriving mid-operation). With the deadman released it
    # is the expected idle state, e.g. after STOP or a dashboard restart.
    benign_timeout = teleop.reason == "WATCHDOG_TIMEOUT" and teleop.deadman is False
    if (
        teleop.state == TeleopState.STOP_REQUIRED
        and teleop.reason in WARN_TELEOP_REASONS
        and not benign_timeout
    ):
        alerts.append(Alert(severity=Severity.WARN, subsystem="teleop",
                            message=f"Stop required: {teleop.reason}"))
    if teleop.reason and teleop.reason.startswith("WRAPPER_REJECTED"):
        alerts.append(Alert(severity=Severity.WARN, subsystem="teleop", message=teleop.reason))

    # Robot topics (observation only; the robot's own controllers handle safety).
    if robot.link.state == LinkState.ERROR:
        alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=robot.link.detail))
    elif source == DataSource.ROS and robot.link.state in (LinkState.DISCONNECTED, LinkState.DEGRADED):
        alerts.append(Alert(severity=Severity.WARN, subsystem="robot", message=robot.link.detail))
    for topic in robot.topics:
        if topic.error:
            alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message=f"{topic.topic}: {topic.error}"))
    if robot.fall_state == "HAS_FALLEN":
        alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports HAS_FALLEN"))
    elif robot.fall_state == "IS_FALLING":
        alerts.append(Alert(severity=Severity.ERROR, subsystem="robot", message="Robot reports IS_FALLING"))
    return alerts


# Why the AI page is read-only for Booster (moved from api/ai.py in Stage 08).
AI_CONTROL_DETAIL = (
    "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. "
    "The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles."
)


class StatusService:
    def __init__(self, settings: Settings, feed: TelemetryFeed) -> None:
        self._settings = settings
        self._feed = feed
        # Fails at startup if the feed cannot say which robot it serves.
        self._robot_id = source_robot_id(feed, "telemetry feed")
        self._started_mono = time.monotonic()

    @property
    def robot_id(self) -> RobotId:
        """The robot whose data this service reports (from the feed)."""
        return self._robot_id

    @property
    def source(self) -> DataSource:
        """Data source of the feed (MOCK or ROS)."""
        return self._feed.source

    @property
    def uptime_s(self) -> float:
        return time.monotonic() - self._started_mono

    def ai_state(self, limit: int = 100) -> AiState:
        """The robot's AI conversation from its subtitle topic (read-only)."""
        subtitles = self._feed.subtitles
        messages, age = subtitles.stats()
        entries = [
            SubtitleEntryModel(**{k: v for k, v in asdict(e).items() if k != "user_id"})
            for e in subtitles.entries(limit)
        ]
        return AiState(
            # The subtitles come from the feed's robot (source identity).
            robot_id=self._robot_id,
            source=self._feed.source,
            subtitle_topic=self._settings.robot_topics.ai_subtitle,
            messages=messages,
            last_message_age_s=round(age, 2) if age is not None else None,
            entries=entries,
            control_detail=AI_CONTROL_DETAIL,
        )

    def snapshot(self) -> DashboardSnapshot:
        s = self._settings
        now = time.monotonic()
        cache = self._feed.cache
        bridge = translate_bridge_status(cache.get(s.topics.bridge_status), s.bridge_stale_ms, now)
        teleop = translate_teleop_status(cache.get(s.topics.teleop_status), s.teleop_stale_ms, now)
        capabilities = translate_capabilities(
            cache.get(s.topics.bridge_capabilities), teleop, s.capabilities_stale_ms, now
        )
        backend_ros = self._feed.backend_ros_link()
        source = self._feed.source
        robot_live = translate_robot_state(cache, s, self._feed.ros_robot_link(), source, now)
        ros_robot = robot_live.link

        # The robot's SDK publishes its state on DDS; receiving it is the
        # evidence that the SDK side is up.
        if source == DataSource.MOCK:
            sdk, sdk_detail = SubsystemState.MOCK, "Booster SDK not used in mock mode"
        elif ros_robot.state in (LinkState.CONNECTED, LinkState.DEGRADED):
            sdk, sdk_detail = SubsystemState.OK, "Robot SDK publishing state on DDS"
        elif ros_robot.state == LinkState.ERROR:
            sdk, sdk_detail = SubsystemState.ERROR, ros_robot.detail
        else:
            sdk, sdk_detail = SubsystemState.UNKNOWN, "No robot state received"

        states_topic = _robot_topic(robot_live, "robot_states")
        mode_live = states_topic.freshness.received and not states_topic.freshness.stale

        robot = RobotStatus(
            link=ros_robot,
            sdk=sdk,
            sdk_detail=sdk_detail,
            application_state=(
                bridge.application_state
                if bridge.freshness.received and not bridge.freshness.stale
                else ApplicationState.UNKNOWN
            ),
            robot_mode=robot_live.mode if mode_live else None,
            execution=derive_execution(bridge, teleop),
            uptime_s=None,
        )
        return DashboardSnapshot(
            robot_id=self._robot_id,
            source=source,
            server_time=time.time() * 1000.0,
            backend=BackendInfo(version=__version__, uptime_s=round(self.uptime_s, 1), mode=source),
            connections=Connections(backend_ros=backend_ros, ros_robot=ros_robot),
            robot=robot,
            bridge=bridge,
            teleop=teleop,
            robot_state=robot_live,
            capabilities=capabilities,
            health=derive_health(source, backend_ros, ros_robot, bridge, teleop, robot_live),
            alerts=derive_alerts(source, backend_ros, bridge, teleop, robot_live),
            limits=LocomotionLimitsModel(
                vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max
            ),
        )
