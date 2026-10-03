"""Booster T2 navigation in the common model (Stage 26).

This project has no Booster navigation interface: no SLAM / map server, no
localization, no planner and no goal or cancel interface (no navigation ROS
action or topic in the Booster application). Navigation is unsupported and
every navigation command is refused; the teleop STOP is not a navigation stop.

The one navigation-relevant read that exists is the robot's odometry pose
(``/odometer_state`` via ``StatusService``, frame ``odom``, Stage 11
freshness). It is shown as a pose, never as localization.
"""

from __future__ import annotations

from typing import Optional

from app.models.navigation import Pose, NavigationSnapshot
from app.models.robots import CapabilitySupport
from app.models.sensors import SensorOrigin, SensorSource, SensorState
from app.models.status import DashboardSnapshot, DataSource
from app.robots.navigation import nav_section, no_navigation_snapshot
from app.robots.sensors import number, state_from

BOOSTER_T2_ID = "booster_t2"
NO_NAVIGATION = "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)"


def booster_navigation_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport) -> NavigationSnapshot:
    if snap is None:
        pose = nav_section("pose", SensorState.UNAVAILABLE, reason="Booster T2 feed not attached in this backend")
        return no_navigation_snapshot(BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose})
    origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT
    topic = next(t for t in snap.robot_state.topics if t.key == "odometer")
    o = snap.robot_state.odometry
    x, y = (number(o.x), number(o.y)) if o is not None else (None, None)
    values = Pose(frame="odom", x=x, y=y, yaw=number(o.theta)) if o is not None and x is not None and y is not None else None
    state = state_from(topic.freshness, topic.error)
    reason = {
        SensorState.ERROR: f"{topic.topic}: {topic.error}",
        SensorState.NO_DATA: f"No data on {topic.topic}",
        SensorState.STALE: f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)",
    }.get(state, "Odometry pose (frame odom); not localization")
    pose = nav_section("pose", state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason)
    return no_navigation_snapshot(
        BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose}, origin=origin,
        sources=[SensorSource(key="odometer", name=topic.topic, state=state, rate_hz=topic.rate_hz, freshness=topic.freshness, error=topic.error)],
    )
