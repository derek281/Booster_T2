"""Booster T2 sensors in the common model (Stage 23).

Translates what ``StatusService.snapshot()`` already reads from the robot's
ROS 2 topics (``robot_translator``: /low_state, /odometer, /fall_down and the
battery republished by booster_t2_actions_node, with their Stage 11
freshness) into the robot-neutral ``SensorSnapshot``; cameras, depth and the
microphone come from the streams the adapter already relays (Teleop,
Perception). No second stale calculation, no value invented: groups the
Booster interfaces do not carry are NOT_REPORTED with the reason. Compute is
filled in by the sensor service with the dashboard computer's own load.

Booster-only detail stays Booster's: the T2 joint layout and body groups,
per-joint lost-packet counters (joint ``extensions``), the motor summary
(``extensions["booster_t2"]``) and the fall detector (``robot_specific``).
"""

from __future__ import annotations

from typing import Optional

from app.models.audio import AudioStatus
from app.models.cameras import CameraList
from app.models.robots import CapabilitySupport
from app.models.sensors import (
    BatteryValues,
    ImuValues,
    JointReading,
    JointValues,
    NetworkValues,
    OdometryValues,
    Orientation,
    RobotSensor,
    SensorGroup,
    SensorOrigin,
    SensorSnapshot,
    SensorSource,
    SensorState,
    TemperatureReading,
    TemperatureValues,
    Vector3,
)
from app.models.status import DashboardSnapshot, DataSource, Freshness, JointState, RobotTopicStatus, SubsystemState
from app.robots.sensors import audio_group, camera_groups, component, group, not_reported, number, snapshot, state_from

BOOSTER_T2_ID = "booster_t2"

# Body parts by index in the SDK T2 layout (JointIndexWith7DofArm); only used when that layout is recognised.
T2_BODY_GROUPS: tuple[tuple[str, int, int], ...] = (
    ("Head", 0, 1),
    ("Left Arm", 2, 8),
    ("Right Arm", 9, 15),
    ("Waist", 16, 16),
    ("Left Leg", 17, 22),
    ("Right Leg", 23, 28),
)

NOT_REPORTED = {
    "compute": "the Booster SDK publishes no CPU / GPU load or temperature",
    "contact": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface",
    "lidar": "No LiDAR configured (optional equipment)",
}
# Streams the adapter relays itself; read when it passes them in.
NOT_READ = {
    "cameras": "Camera streams were not read for this snapshot",
    "depth": "Camera streams were not read for this snapshot",
    "audio": "The microphone status was not read for this snapshot",
}
BATTERY_HELP = "start booster_t2_actions_node (it republishes the SDK's rt/battery_state)"
CAMERAS = ("Head stereo camera", "Waist stereo camera")

# Booster's network subsystem health (derive_health) -> sensor state.
_NETWORK = {
    SubsystemState.OK: SensorState.LIVE,
    SubsystemState.MOCK: SensorState.LIVE,
    SubsystemState.DEGRADED: SensorState.LIVE,
    SubsystemState.STALE: SensorState.STALE,
    SubsystemState.ERROR: SensorState.ERROR,
}


def _body_group(index: int) -> Optional[str]:
    return next((name for name, first, last in T2_BODY_GROUPS if first <= index <= last), None)


def _reason(state: SensorState, topic: RobotTopicStatus) -> str:
    if state == SensorState.ERROR:
        return f"{topic.topic}: {topic.error}"
    if state == SensorState.NO_DATA:
        return f"No data on {topic.topic}"
    if state == SensorState.STALE:
        return f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)"
    return ""


def _joint(j: JointState, named: bool) -> JointReading:
    return JointReading(
        name=j.name if j.name else f"joint {j.index}",
        index=j.index,
        group=_body_group(j.index) if named else None,
        position=number(j.q),
        velocity=number(j.dq),
        effort=number(j.tau),
        temperature_c=number(j.temp_c),
        extensions={"lost": j.lost} if j.lost is not None else {},
    )


def _temperatures(joints: list[JointReading]) -> Optional[TemperatureValues]:
    readings = [
        TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor", group=j.group)
        for j in joints
        if j.temperature_c is not None
    ]
    if not readings:
        return None
    hottest = max(readings, key=lambda r: r.celsius)
    return TemperatureValues(
        readings=readings,
        max_c=hottest.celsius,
        mean_c=round(sum(r.celsius for r in readings) / len(readings), 2),
        hottest=hottest.name,
    )


def _devices(cameras: Optional[CameraList], audio: Optional[AudioStatus], origin: SensorOrigin) -> dict[str, SensorGroup]:
    out = {key: group(key, SensorState.UNAVAILABLE, reason=reason, devices=CAMERAS if key == "cameras" else ())
           for key, reason in NOT_READ.items()}
    if cameras is not None:
        out.update(camera_groups(cameras, origin, hardware=CAMERAS))
    if audio is not None:
        out["audio"] = audio_group(audio, origin)
    return out


def _not_attached(capability: CapabilitySupport) -> SensorSnapshot:
    why = "Booster T2 feed not attached in this backend: no robot topics are read"
    unavailable = {key: group(key, SensorState.UNAVAILABLE, reason=why, devices=CAMERAS if key == "cameras" else ())
                   for key in ("joints", "imu", "temperatures", "network", "odometry", "battery", "cameras", "depth", "audio")}
    return snapshot(
        BOOSTER_T2_ID,
        capability,
        SensorOrigin.NONE,
        {**unavailable, **{key: not_reported(key, reason, CAMERAS if key == "cameras" else ()) for key, reason in NOT_REPORTED.items()}},
        detail=why,
        robot_specific=[RobotSensor(key="fall_detection", label="Fall detection", state=SensorState.UNAVAILABLE, detail=why)],
    )


def booster_sensor_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport,
                            cameras: Optional[CameraList] = None, audio: Optional[AudioStatus] = None) -> SensorSnapshot:
    """The common sensor snapshot from Booster's own snapshot; None = no feed attached.

    ``cameras`` / ``audio`` are the adapter's own camera list and microphone status (not monitored).
    """
    if snap is None:
        return _not_attached(capability)
    if snap.robot_id != BOOSTER_T2_ID:
        raise ValueError(f"Booster sensor mapping got a snapshot of {snap.robot_id}")
    origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT
    rs = snap.robot_state
    topics = {t.key: t for t in rs.topics}
    low = topics["low_state"]
    low_state = state_from(low.freshness, low.error)

    def from_topic(key: str, topic: RobotTopicStatus, values, empty: str) -> SensorGroup:  # type: ignore[no-untyped-def]
        state = state_from(topic.freshness, topic.error)
        reason = _reason(state, topic)
        if state in (SensorState.LIVE, SensorState.STALE) and values is None:
            state, reason = SensorState.NO_DATA, empty
        return group(key, state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason)

    named = rs.joint_layout is not None
    joints = [_joint(j, named) for j in rs.joints]
    joint_values = (
        JointValues(joints=joints, layout=rs.joint_layout, expected_count=len(joints) if named else None) if joints else None
    )

    imu = rs.imu
    imu_values = (
        ImuValues(
            orientation=Orientation(roll=number(imu.roll), pitch=number(imu.pitch), yaw=number(imu.yaw)),
            angular_velocity=Vector3(x=component(imu.gyro, 0), y=component(imu.gyro, 1), z=component(imu.gyro, 2), unit="rad/s")
            if imu.gyro else None,
            linear_acceleration=Vector3(x=component(imu.acc, 0), y=component(imu.acc, 1), z=component(imu.acc, 2), unit="m/s²")
            if imu.acc else None,
            frame="body",
        )
        if imu is not None
        else None
    )

    odo = rs.odometry
    odo_topic = topics["odometer"]
    odometry_values = OdometryValues(x=number(odo.x), y=number(odo.y), yaw=number(odo.theta), frame="odom") if odo is not None else None

    network = next((h for h in snap.health if h.key == "network"), None)
    net_state = _NETWORK.get(network.state, SensorState.NO_DATA) if network is not None else SensorState.NO_DATA
    network_group = group(
        "network",
        net_state,
        values=NetworkValues(
            transport="mock feed" if origin == SensorOrigin.MOCK else "ROS 2 / DDS",
            link=rs.link.state.value,
            detail=network.detail if network is not None else rs.link.detail,
        ),
        freshness=low.freshness,
        source="robot DDS traffic",
        origin=origin,
        reason="" if net_state == SensorState.LIVE else (network.detail if network is not None else "No network health"),
    )

    battery_topic = topics.get("battery")
    bat = rs.battery
    battery_values = (
        BatteryValues(percent=number(bat.percent), voltage_v=number(bat.voltage_v), current_a=number(bat.current_a),
                      temperature_c=number(bat.temperature_c), charging=bat.charging)
        if bat is not None else None
    )
    if battery_topic is not None:
        battery_group = from_topic("battery", battery_topic, battery_values, f"{battery_topic.topic} carries no battery values")
        if battery_group.state == SensorState.NO_DATA and origin == SensorOrigin.ROBOT:
            battery_group = battery_group.model_copy(update={"reason": f"{battery_group.reason}: {BATTERY_HELP}"})
    else:
        battery_group = group("battery", SensorState.UNAVAILABLE, reason="The battery topic is not read by this feed")

    fall = topics["fall_down"]
    fall_state = state_from(fall.freshness, fall.error)
    if fall_state in (SensorState.LIVE, SensorState.STALE) and rs.fall_state is None:
        fall_state = SensorState.NO_DATA
    recovery = {True: "recovery available", False: "no recovery available"}.get(rs.recovery_available, "")  # type: ignore[arg-type]

    return snapshot(
        BOOSTER_T2_ID,
        capability,
        origin,
        {
            "joints": from_topic("joints", low, joint_values, f"{low.topic} carries no joints"),
            "imu": from_topic("imu", low, imu_values, f"{low.topic} carries no IMU"),
            "temperatures": from_topic("temperatures", low, _temperatures(joints), f"{low.topic} carries no motor temperatures"),
            "odometry": from_topic("odometry", odo_topic, odometry_values, f"{odo_topic.topic} carries no pose"),
            "network": network_group,
            "battery": battery_group,
            **_devices(cameras, audio, origin),
            **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
        },
        detail="Mock feed: simulated robot topics" if origin == SensorOrigin.MOCK else f"Booster T2 ROS 2 topics ({low_state.value.lower()})",
        robot_specific=[
            RobotSensor(
                key="fall_detection",
                label="Fall detection",
                state=fall_state,
                value=rs.fall_state if fall_state in (SensorState.LIVE, SensorState.STALE) else None,
                detail=recovery if fall_state in (SensorState.LIVE, SensorState.STALE) else _reason(fall_state, fall),
                freshness=fall.freshness,
                source=fall.topic,
                origin=origin,
            )
        ],
        sources=[_source(t) for t in rs.topics],
        extensions={
            BOOSTER_T2_ID: {
                "joint_layout": rs.joint_layout,
                "motors": rs.motors.model_dump(mode="json") if rs.motors is not None else None,
            }
        },
    )


def _source(topic: RobotTopicStatus) -> SensorSource:
    fresh: Freshness = topic.freshness
    return SensorSource(
        key=topic.key,
        name=topic.topic,
        state=state_from(fresh, topic.error),
        rate_hz=topic.rate_hz,
        freshness=fresh,
        error=topic.error,
    )
