"""Builds the DashboardSnapshot from the active telemetry feed.

Everything shown on the dashboard is derived here from translated topic data
plus link state. The derivations only *describe* what the core reports; the
dashboard never decides that motion is authorized.
"""

from __future__ import annotations

import time
from typing import Optional

from app import __version__
from app.config.settings import Settings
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
    RobotStatus,
    Severity,
    SubsystemState,
    SystemHealth,
    TeleopState,
    TeleopStatus,
)
from app.services.feed import TelemetryFeed
from app.services.translator import (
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


def derive_health(
    source: DataSource,
    backend_ros: Link,
    ros_robot: Link,
    bridge: BridgeStatus,
    teleop: TeleopStatus,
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

    if mock:
        robot_state, robot_detail = SubsystemState.MOCK, "No robot connected"
    elif ros_robot.state == LinkState.CONNECTED:
        robot_state, robot_detail = SubsystemState.OK, ros_robot.detail
    else:
        robot_state, robot_detail = SubsystemState.UNKNOWN, ros_robot.detail

    not_configured = "Not integrated yet"
    return [
        SystemHealth(key="robot", label="Robot", state=robot_state, detail=robot_detail),
        SystemHealth(key="ros", label="ROS 2", state=ros_state, detail=ros_detail),
        SystemHealth(key="backend", label="Backend", state=SubsystemState.OK, detail="Serving API"),
        SystemHealth(
            key="network", label="Network",
            state=SubsystemState.MOCK if mock else SubsystemState.UNKNOWN,
            detail="Simulated" if mock else "Robot network not monitored yet",
        ),
        SystemHealth(key="sensors", label="Sensors", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
        SystemHealth(key="perception", label="Perception", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
        SystemHealth(key="navigation", label="Navigation", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
        SystemHealth(key="ai", label="AI", state=SubsystemState.NOT_CONFIGURED, detail=not_configured),
    ]


def derive_alerts(
    source: DataSource,
    backend_ros: Link,
    bridge: BridgeStatus,
    teleop: TeleopStatus,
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

    if teleop.state == TeleopState.STOP_REQUIRED and teleop.reason in WARN_TELEOP_REASONS:
        alerts.append(Alert(severity=Severity.WARN, subsystem="teleop",
                            message=f"Stop required: {teleop.reason}"))
    if teleop.reason and teleop.reason.startswith("WRAPPER_REJECTED"):
        alerts.append(Alert(severity=Severity.WARN, subsystem="teleop", message=teleop.reason))
    return alerts


class StatusService:
    def __init__(self, settings: Settings, feed: TelemetryFeed) -> None:
        self._settings = settings
        self._feed = feed
        self._started_mono = time.monotonic()

    @property
    def uptime_s(self) -> float:
        return time.monotonic() - self._started_mono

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
        ros_robot = self._feed.ros_robot_link()
        source = self._feed.source

        if source == DataSource.MOCK:
            sdk, sdk_detail = SubsystemState.MOCK, "Booster SDK not used in mock mode"
        else:
            sdk, sdk_detail = SubsystemState.UNKNOWN, "SDK status not published by the bridge yet"

        robot = RobotStatus(
            link=ros_robot,
            sdk=sdk,
            sdk_detail=sdk_detail,
            application_state=(
                bridge.application_state
                if bridge.freshness.received and not bridge.freshness.stale
                else ApplicationState.UNKNOWN
            ),
            robot_mode="MOCK" if source == DataSource.MOCK else None,
            execution=derive_execution(bridge, teleop),
            uptime_s=None,
        )
        return DashboardSnapshot(
            source=source,
            server_time=time.time() * 1000.0,
            backend=BackendInfo(version=__version__, uptime_s=round(self.uptime_s, 1), mode=source),
            connections=Connections(backend_ros=backend_ros, ros_robot=ros_robot),
            robot=robot,
            bridge=bridge,
            teleop=teleop,
            capabilities=capabilities,
            health=derive_health(source, backend_ros, ros_robot, bridge, teleop),
            alerts=derive_alerts(source, backend_ros, bridge, teleop),
            limits=LocomotionLimitsModel(
                vx_max=s.limits.vx_max, vy_max=s.limits.vy_max, vyaw_max=s.limits.vyaw_max
            ),
        )
