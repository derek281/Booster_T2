"""Unitree R1 sensors in the common model (Stage 23).

Source: the R1 runtime's own state reader (``R1Robot`` → ``R1StateReader``,
``~/robot_project/unitree_r1``), read from an ALREADY loaded runtime whose
state reader is already started:

    get_stream_health()   rt/lowstate, rt/secondary_imu: count, status, age, timeout, rate
    get_joint_states()    26 joints from config/r1_joint_mapping.json: q, dq, tau_est, temperature[2]
    get_imu_state()       rt/secondary_imu: quaternion (w, x, y, z), gyroscope, accelerometer, rpy
    get_diagnostics()     joint decoder status

Nothing here builds ``R1Robot``, starts the state reader, initializes DDS or
imports the Unitree SDK: without a running reader the groups are UNAVAILABLE
with the reason. Freshness is the runtime's own stream health (Stage 11
``stream_freshness``). The R1 runtime reads no battery, odometry, contact,
compute, camera, depth, LiDAR or audio data: those are NOT_REPORTED.

Real R1 observations (values, rates, temperature semantics) are
``[IMPLEMENTED — TEST LATER]``.
"""

from __future__ import annotations

from typing import Any, Optional

from app.models.robots import CapabilitySupport
from app.models.sensors import (
    ImuValues,
    JointReading,
    JointValues,
    NetworkValues,
    Orientation,
    Quaternion,
    SensorOrigin,
    SensorSnapshot,
    SensorSource,
    SensorState,
    TemperatureReading,
    TemperatureValues,
    Vector3,
)
from app.models.status import Freshness
from app.robots.sensors import component, group, not_reported, number, snapshot, state_from
from app.robots.unitree_r1.lifecycle import stream_freshness

UNITREE_R1_ID = "unitree_r1"

STREAMS = {"lowstate": "rt/lowstate", "secondary_imu": "rt/secondary_imu"}
LIVE_GROUPS = ("joints", "imu", "temperatures", "network")

NOT_REPORTED = {
    "battery": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",
    "compute": "The R1 runtime reads no compute state",
    "odometry": "The R1 runtime reads no odometry",
    "contact": "The R1 runtime reads no contact or pressure sensors",
    "cameras": "The R1 runtime has no camera source",
    "depth": "The R1 runtime has no depth source",
    "lidar": "The R1 runtime has no LiDAR source",
    "audio": "The R1 runtime has no audio source",
}

NOT_LOADED = (
    "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the "
    "R1 runtime and DDS (G48)"
)
NOT_STARTED = "R1 state reader not started in this backend process: no robot data"


def _temperature(raw: Any) -> Optional[float]:
    """unitree_hg MotorState.temperature is two values; the common reading is the higher one."""
    if isinstance(raw, (list, tuple)):
        values = [v for v in (number(x) for x in raw) if v is not None]
        return max(values) if values else None
    return number(raw)


def _joint(item: dict[str, Any]) -> JointReading:
    reported = item.get("available") is True
    index = item.get("logical_index")
    raw_temperature = item.get("temperature")
    return JointReading(
        name=str(item.get("name") or f"joint {index}"),
        index=index if isinstance(index, int) else None,
        reported=reported,
        position=number(item.get("q")) if reported else None,
        velocity=number(item.get("dq")) if reported else None,
        effort=number(item.get("tau_est")) if reported else None,
        temperature_c=_temperature(raw_temperature) if reported else None,
        extensions={
            "idl_index": item.get("idl_index"),
            "mode": item.get("mode") if reported else None,
            "temperature_raw": list(raw_temperature) if reported and isinstance(raw_temperature, (list, tuple)) else None,
        },
    )


def _reason(state: SensorState, name: str, fresh: Freshness) -> str:
    if state == SensorState.NO_DATA:
        return f"No data on {name} yet"
    if state == SensorState.STALE:
        return f"{name}: last update {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)"
    return ""


def _without_reader(capability: CapabilitySupport, why: str, state: SensorState = SensorState.UNAVAILABLE) -> SensorSnapshot:
    return snapshot(
        UNITREE_R1_ID,
        capability,
        SensorOrigin.NONE,
        {
            **{key: group(key, state, reason=why) for key in LIVE_GROUPS},
            **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
        },
        detail=why,
        extensions={UNITREE_R1_ID: {"hardware_tested": False, "state_reception": "test_later"}},
    )


def unitree_sensor_snapshot(runtime: Optional[Any], capability: CapabilitySupport,
                            origin: SensorOrigin = SensorOrigin.ROBOT) -> SensorSnapshot:
    """The common sensor snapshot from a loaded R1 runtime; ``runtime`` None = not loaded.

    ``origin`` MOCK for the dashboard's simulated R1 (mock mode, ``mock_runtime``).
    """
    if runtime is None:
        return _without_reader(capability, NOT_LOADED)
    if not getattr(runtime, "state_started", False):
        return _without_reader(capability, NOT_STARTED)
    try:
        streams = runtime.get_stream_health() or {}
        joints_raw = runtime.get_joint_states() or []
        imu_raw = runtime.get_imu_state() or {}
        decoder = (runtime.get_diagnostics() or {}).get("joint_state") or {}
    except Exception as exc:  # noqa: BLE001 - a failing reader is an error, never a reading
        return _without_reader(capability, f"R1 state reader failed: {type(exc).__name__}: {exc}", SensorState.ERROR)

    fresh = {key: stream_freshness(streams.get(key) or {}) for key in STREAMS}
    low, imu_fresh = fresh["lowstate"], fresh["secondary_imu"]
    low_state, imu_state = state_from(low), state_from(imu_fresh)

    joints = [_joint(j) for j in joints_raw if isinstance(j, dict)]
    reported = [j for j in joints if j.reported]
    if decoder.get("decoder_ok") is False:
        joint_state, joint_reason = SensorState.ERROR, f"R1 joint decoder: {decoder.get('decoder_error')}"
    elif low_state in (SensorState.LIVE, SensorState.STALE) and not reported:
        joint_state, joint_reason = SensorState.NO_DATA, "rt/lowstate carries no mapped joint"
    else:
        joint_state, joint_reason = low_state, _reason(low_state, STREAMS["lowstate"], low)
    expected = decoder.get("expected_joint_count")
    joint_values = JointValues(
        joints=joints,
        layout="R1 (config/r1_joint_mapping.json)",
        expected_count=expected if isinstance(expected, int) else len(joints),
    ) if reported else None

    readings = [TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor") for j in reported if j.temperature_c is not None]
    temperature_values = None
    if readings:
        hottest = max(readings, key=lambda r: r.celsius)
        temperature_values = TemperatureValues(
            readings=readings,
            max_c=hottest.celsius,
            mean_c=round(sum(r.celsius for r in readings) / len(readings), 2),
            hottest=hottest.name,
        )
    temperature_state = joint_state
    if joint_state in (SensorState.LIVE, SensorState.STALE) and temperature_values is None:
        temperature_state = SensorState.NO_DATA

    imu_values = None
    if imu_raw.get("available") is True:
        rpy, quat = imu_raw.get("rpy") or [], imu_raw.get("quaternion") or []
        gyro, acc = imu_raw.get("gyroscope") or [], imu_raw.get("accelerometer") or []
        imu_values = ImuValues(
            orientation=Orientation(roll=component(rpy, 0), pitch=component(rpy, 1), yaw=component(rpy, 2)) if rpy else None,
            quaternion=Quaternion(w=component(quat, 0), x=component(quat, 1), y=component(quat, 2), z=component(quat, 3)) if quat else None,
            angular_velocity=Vector3(x=component(gyro, 0), y=component(gyro, 1), z=component(gyro, 2), unit="rad/s") if gyro else None,
            linear_acceleration=Vector3(x=component(acc, 0), y=component(acc, 1), z=component(acc, 2), unit="m/s²") if acc else None,
            frame="secondary IMU",
        )

    link = {SensorState.LIVE: "CONNECTED", SensorState.STALE: "STALE"}.get(low_state, "WAITING")
    return snapshot(
        UNITREE_R1_ID,
        capability,
        origin,
        {
            "joints": group("joints", joint_state, values=joint_values, freshness=low, source=STREAMS["lowstate"],
                            origin=origin, reason=joint_reason),
            "imu": group("imu", imu_state, values=imu_values, freshness=imu_fresh, source=STREAMS["secondary_imu"],
                         origin=origin, reason=_reason(imu_state, STREAMS["secondary_imu"], imu_fresh)),
            "temperatures": group("temperatures", temperature_state, values=temperature_values, freshness=low,
                                  source=STREAMS["lowstate"], origin=origin,
                                  reason=joint_reason if temperature_state == joint_state else "rt/lowstate carries no motor temperature"),
            "network": group("network", low_state, values=NetworkValues(transport="DDS", link=link, detail="rt/lowstate, rt/secondary_imu"),
                             freshness=low, source="R1 DDS streams", origin=origin,
                             reason=_reason(low_state, STREAMS["lowstate"], low)),
            **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
        },
        detail="R1 state reader (rt/lowstate, rt/secondary_imu)" + (" (simulated: mock mode)" if origin == SensorOrigin.MOCK else ""),
        sources=[
            SensorSource(
                key=key,
                name=name,
                state=state_from(fresh[key]),
                # A stream that is not OK has no current rate.
                rate_hz=number((streams.get(key) or {}).get("rolling_hz")) if state_from(fresh[key]) == SensorState.LIVE else None,
                freshness=fresh[key],
            )
            for key, name in STREAMS.items()
        ],
        extensions={
            UNITREE_R1_ID: {
                "hardware_tested": False,
                "state_reception": "test_later",
                "available_joint_count": len(reported),
            }
        },
    )
