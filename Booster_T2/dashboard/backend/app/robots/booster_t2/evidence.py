"""Booster T2 runtime evidence (Stages 10–11): the Booster snapshot in the common model.

Maps what ``StatusService.snapshot()`` already derives (links, per-topic
``Freshness``, ``derive_health`` subsystems, alerts) onto the robot-neutral
``RuntimeEvidence``. No second stale calculation: staleness is the
translators' ``Freshness.stale`` with the configured thresholds.

Hops (Stage 01 section 11): backend <-> ROS 2 (graph + bridge/teleop status
freshness) and ROS 2 <-> robot (robot topic freshness). In mock mode there is
one hop: the mock feed.
"""

from __future__ import annotations

from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection
from app.models.status import DashboardSnapshot, DataSource, Freshness, LinkState, Severity

# Stage 01 section 11 mapping. UNKNOWN on the ROS hop means "discovering the graph".
_LINK = {
    LinkState.CONNECTED: ConnectionState.CONNECTED,
    LinkState.DEGRADED: ConnectionState.DEGRADED,
    LinkState.DISCONNECTED: ConnectionState.OFFLINE,
    LinkState.ERROR: ConnectionState.ERROR,
    LinkState.UNKNOWN: ConnectionState.CONNECTING,
    LinkState.MOCK: ConnectionState.CONNECTED,
}

# Stable issue code per alert subsystem (alerts carry no code of their own).
_ALERT_CODES = {
    "dashboard": "DATA_SIMULATED",
    "ros": "ROS_TRANSPORT",
    "application": "APPLICATION_STATE",
    "teleop": "TELEOP_STATE",
    "robot": "ROBOT_STATE",
}


def _low_state(snap: DashboardSnapshot) -> Freshness | None:
    topic = next((t for t in snap.robot_state.topics if t.key == "low_state"), None)
    return topic.freshness if topic is not None else None


def _ros_hop(snap: DashboardSnapshot) -> ConnectionHop:
    link = snap.connections.backend_ros
    state = _LINK[link.state]
    detail = link.detail
    if state in (ConnectionState.CONNECTED, ConnectionState.DEGRADED):
        stale = [
            name
            for name, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness))
            if fresh.received and fresh.stale
        ]
        if stale:
            state, detail = ConnectionState.STALE, f"{', '.join(stale)} stale"
    return ConnectionHop(key="ros", label="ROS 2", state=state, detail=detail)


def _robot_hop(snap: DashboardSnapshot) -> ConnectionHop:
    link = snap.robot_state.link
    state = _LINK[link.state]
    low = _low_state(snap)
    # The robot translator reports DISCONNECTED both before any data and after
    # data stopped; the second is STALE (Stage 01: Freshness.stale -> STALE).
    if link.state == LinkState.DISCONNECTED and low is not None and low.received:
        state = ConnectionState.STALE
    # Robot telemetry is observation, not proof that an SDK request can be
    # published. Keep its health visible without blocking the local teleop path.
    return ConnectionHop(key="robot", label="Robot", state=state, detail=link.detail, command_path=False)


def booster_evidence(snap: DashboardSnapshot) -> RuntimeEvidence:
    mock = snap.source == DataSource.MOCK
    if mock:
        hops = [
            ConnectionHop(
                key="feed",
                label="Mock feed",
                state=ConnectionState.CONNECTED,
                detail="Simulated bridge and robot topics; ROS 2 and the robot are not used",
            )
        ]
    else:
        hops = [_ros_hop(snap), _robot_hop(snap)]
    connection = worst_connection(h.state for h in hops)
    worst = next(h for h in hops if h.state == connection)
    ros_link = snap.connections.backend_ros.state
    issues = [
        RobotIssue(
            code=_ALERT_CODES.get(alert.subsystem, "ROBOT_ALERT"),
            severity=alert.severity,
            message=alert.message,
            subsystem=alert.subsystem,
            # Link and freshness warnings clear by themselves when data returns.
            retryable=alert.severity == Severity.WARN and alert.subsystem in {"ros", "robot"},
            timestamp=snap.server_time,
        )
        for alert in snap.alerts
    ]
    return RuntimeEvidence(
        connection=connection,
        detail="Mock feed: simulated robot data" if mock else f"{worst.label}: {worst.detail}",
        hops=hops,
        telemetry=_low_state(snap),
        transport_initialized=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED),
        state_reception_started=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED),
        issues=issues,
        extensions={
            # Existing Booster subsystem health (Overview tiles), unchanged.
            "subsystems": [h.model_dump(mode="json") for h in snap.health],
            "application_state": snap.robot.application_state.value,
            "execution": snap.robot.execution.value,
        },
    )
