"""Unitree R1 mock runtime: simulated R1 data for the dashboard's mock mode.

In mock mode (``DASHBOARD_MOCK_MODE`` and ``DASHBOARD_UNITREE_R1_MOCK``) the
backend hosts this simulation next to the Booster mock feed, so selecting the
R1 shows R1-shaped data. Nothing here is connected to a robot:

* ``SimulatedR1Robot`` answers the read-only part of ``R1Robot``'s interface
  (``start_state_reader``, ``get_stream_health``, ``get_joint_states``,
  ``get_imu_state``, ``get_diagnostics``, ``get_command_status``,
  ``get_system_status``) in the real reader's formats, so the existing R1
  mapping code (sensors, safety, motions facts) runs unchanged on it. Joint
  names come from the R1 project's ``config/r1_joint_mapping.json`` (read-only).
  It imports no Unitree module or SDK, initializes no DDS and writes nothing.
* ``UnitreeMockTelemetry`` turns it into the common ``DashboardSnapshot``
  (``source = MOCK``). The R1 has no bridge and no dashboard teleop path:
  those blocks say so (no stream, teleop UNAVAILABLE, zero velocity limits).
* Its runtime evidence (one "Mock feed" hop) is ``lifecycle.unitree_mock_evidence``.

Every snapshot, sensor group and evidence item is labelled MOCK; physical
execution stays disabled (the command session is never enabled or armed).
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
from typing import Any, Callable, Optional

from app import __version__
from app.models.ai import AiState
from app.models.robots import CAPABILITY_KEYS
from app.models.status import (
    Alert,
    ApplicationState,
    BackendInfo,
    BridgeStatus,
    CapabilityState,
    CapabilityStatus,
    Connections,
    DashboardSnapshot,
    DataSource,
    ExecutionState,
    Freshness,
    ImuSummary,
    JointState,
    Link,
    LinkState,
    LocomotionLimitsModel,
    MotorSummary,
    RobotLiveState,
    RobotStatus,
    RobotTopicStatus,
    Severity,
    SubsystemState,
    SystemHealth,
    TeleopState,
    TeleopStatus,
)
from app.robots.unitree_r1.lifecycle import stream_freshness

UNITREE_R1_ID = "unitree_r1"
JOINT_MAPPING = Path("config") / "r1_joint_mapping.json"
JOINT_LAYOUT = "R1 (config/r1_joint_mapping.json)"
MAX_MAPPING_BYTES = 64 * 1024
# Rates of the simulated streams (display only).
LOWSTATE_HZ = 500.0
IMU_HZ = 200.0
STREAM_TIMEOUT_S = 1.0
SIMULATED = "simulated by the dashboard's mock mode; no DDS, no robot"
# "No such stream for this robot" (the R1 has no bridge / dashboard teleop status).
NO_STREAM = Freshness(received=False, stale=True, stale_after_ms=0)


def load_joint_mapping(workspace: Path) -> list[dict[str, Any]]:
    """The R1 joint layout from the R1 project (read-only), or 26 generic joints without it."""
    path = workspace / JOINT_MAPPING
    try:
        if path.is_file() and path.stat().st_size <= MAX_MAPPING_BYTES:
            items = json.loads(path.read_text(encoding="utf-8"))
            mapping = [
                {"logical_index": int(i["logical_index"]), "idl_index": int(i["idl_index"]), "name": str(i["name"])}
                for i in items
                if isinstance(i, dict) and {"logical_index", "idl_index", "name"} <= set(i)
            ]
            if mapping:
                return mapping
    except (OSError, ValueError, TypeError):
        pass
    return [{"logical_index": i, "idl_index": i, "name": f"joint_{i:02d}"} for i in range(26)]


class SimulatedR1Robot:
    """The read-only surface of ``R1Robot`` with simulated values (mock mode only)."""

    network_interface = "simulation"
    initialize_dds = False
    simulated = True

    def __init__(self, joints: list[dict[str, Any]], clock: Callable[[], float] = time.monotonic) -> None:
        self._joints = joints
        self._clock = clock
        self._started_at: Optional[float] = None
        self.state_started = False

    def start_state_reader(self) -> None:
        if not self.state_started:
            self._started_at = self._clock()
            self.state_started = True

    def _t(self) -> float:
        return 0.0 if self._started_at is None else self._clock() - self._started_at

    def _stream(self, topic: str, rate_hz: float) -> dict[str, Any]:
        if not self.state_started:
            return {"topic": topic, "count": 0, "status": "WAITING", "age_sec": None, "timeout_sec": STREAM_TIMEOUT_S,
                    "average_hz": 0.0, "rolling_hz": 0.0}
        return {"topic": topic, "count": max(1, int(self._t() * rate_hz)), "status": "OK", "age_sec": 1.0 / rate_hz,
                "timeout_sec": STREAM_TIMEOUT_S, "average_hz": rate_hz, "rolling_hz": rate_hz}

    def get_stream_health(self) -> dict[str, Any]:
        return {"lowstate": self._stream("rt/lowstate", LOWSTATE_HZ), "secondary_imu": self._stream("rt/secondary_imu", IMU_HZ)}

    def get_joint_states(self) -> list[dict[str, Any]]:
        if not self.state_started:
            return []
        t = self._t()
        joints = []
        for item in self._joints:
            i = item["logical_index"]
            phase = 0.6 * t + 0.45 * i
            joints.append({
                **item,
                "available": True,
                "mode": 1,
                "q": round(0.12 * math.sin(phase), 4),
                "dq": round(0.072 * math.cos(phase), 4),
                "tau_est": round(0.9 * math.sin(phase + 0.7), 3),
                "temperature": [34 + i % 6 + round(math.sin(0.02 * t + i), 1), 33 + i % 5],
            })
        return joints

    def get_imu_state(self) -> dict[str, Any]:
        if not self.state_started:
            return {"available": False, "quaternion": [], "gyroscope": [], "accelerometer": [], "rpy": []}
        t = self._t()
        roll, pitch, yaw = 0.02 * math.sin(0.8 * t), 0.015 * math.cos(0.5 * t), 0.2 * math.sin(0.05 * t)
        cr, sr, cp, sp, cy, sy = (math.cos(roll / 2), math.sin(roll / 2), math.cos(pitch / 2), math.sin(pitch / 2),
                                  math.cos(yaw / 2), math.sin(yaw / 2))
        return {
            "available": True,
            "quaternion": [round(v, 5) for v in (cr * cp * cy + sr * sp * sy, sr * cp * cy - cr * sp * sy,
                                                 cr * sp * cy + sr * cp * sy, cr * cp * sy - sr * sp * cy)],
            "gyroscope": [round(0.016 * math.cos(0.8 * t), 4), round(-0.0075 * math.sin(0.5 * t), 4), round(0.01 * math.cos(0.05 * t), 4)],
            "accelerometer": [round(0.05 * math.sin(0.3 * t), 3), round(0.04 * math.cos(0.4 * t), 3), 9.81],
            "rpy": [round(roll, 5), round(pitch, 5), round(yaw, 5)],
        }

    def get_diagnostics(self) -> dict[str, Any]:
        joints = self.get_joint_states()
        available = sum(1 for j in joints if j["available"])
        return {
            "overall_status": "OK" if self.state_started else "WAITING",
            "streams": self.get_stream_health(),
            "joint_state": {"expected_joint_count": len(self._joints), "available_joint_count": available,
                            "all_available": available == len(self._joints), "decoder_ok": True, "decoder_error": None},
            "imu_state": {"available": self.state_started},
            "safety": {"read_only": True, "publisher": False, "lowcmd_used": False, "robot_command_sent": False},
        }

    def get_command_status(self) -> dict[str, Any]:
        # The simulated session is never enabled, initialized or armed: physical execution stays disabled.
        return {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "UNKNOWN",
                "last_command": None, "last_result": None, "last_error": None, "audit_enabled": False, "audit_log_path": None}

    def get_system_status(self) -> dict[str, Any]:
        return {"network_interface": self.network_interface, "state_reader_started": self.state_started,
                "command": self.get_command_status(), "simulated": True}


class UnitreeMockReception:
    """RuntimeHandle of the mock runtime: starts the simulated reader; stopping holds nothing."""

    def __init__(self, runtime: SimulatedR1Robot) -> None:
        self._runtime = runtime

    async def start(self) -> None:
        self._runtime.start_state_reader()

    async def stop(self) -> None:
        return None


_CAPABILITY_STATE = {
    "supported": (CapabilityState.AVAILABLE, "Simulated (mock mode)"),
    "test_later": (CapabilityState.TEST_LATER, "Implemented; hardware test later"),
    "integration_pending": (CapabilityState.UNAVAILABLE, "Integration pending"),
    "unsupported": (CapabilityState.UNAVAILABLE, "Not supported"),
}


class UnitreeMockTelemetry:
    """TelemetryPath for the mock R1: the common snapshot from ``SimulatedR1Robot``."""

    robot_id = UNITREE_R1_ID

    def __init__(self, runtime: SimulatedR1Robot, support: Callable[[str], str], started: Optional[float] = None) -> None:
        self._runtime = runtime
        self._support = support
        self._started = time.monotonic() if started is None else started

    @property
    def source(self) -> DataSource:
        return DataSource.MOCK

    def ai_state(self, limit: int = 100) -> AiState:
        return AiState(robot_id=UNITREE_R1_ID, source=DataSource.MOCK, subtitle_topic="", messages=0, entries=[],
                       control_available=False, control_detail="The R1 runtime has no AI conversation interface")

    def snapshot(self) -> DashboardSnapshot:
        uptime = time.monotonic() - self._started
        streams = self._runtime.get_stream_health()
        low, imu_fresh = stream_freshness(streams["lowstate"]), stream_freshness(streams["secondary_imu"])
        raw = [j for j in self._runtime.get_joint_states() if j.get("available")]
        joints = [JointState(index=j["logical_index"], name=j["name"], q=j["q"], dq=j["dq"], tau=j["tau_est"],
                             temp_c=max(j["temperature"])) for j in raw]
        motors = None
        if joints:
            hottest = max(joints, key=lambda j: j.temp_c or 0.0)
            motors = MotorSummary(count=len(joints), max_temp_c=hottest.temp_c,
                                  mean_temp_c=round(sum(j.temp_c or 0.0 for j in joints) / len(joints), 2),
                                  hottest_index=hottest.index)
        imu = self._runtime.get_imu_state()
        imu_summary = None
        if imu["available"]:
            roll, pitch, yaw = imu["rpy"]
            imu_summary = ImuSummary(roll=roll, pitch=pitch, yaw=yaw, gyro=imu["gyroscope"], acc=imu["accelerometer"])
        mock_link = Link(state=LinkState.MOCK, detail=f"R1 data {SIMULATED}")
        capabilities = []
        for key in CAPABILITY_KEYS:
            state, detail = _CAPABILITY_STATE.get(self._support(key), (CapabilityState.UNAVAILABLE, ""))
            capabilities.append(CapabilityStatus(key=key, label=key.capitalize(), state=state, detail=detail))
        return DashboardSnapshot(
            robot_id=UNITREE_R1_ID,
            source=DataSource.MOCK,
            server_time=time.time() * 1000.0,
            backend=BackendInfo(version=__version__, uptime_s=uptime, mode=DataSource.MOCK),
            connections=Connections(backend_ros=Link(state=LinkState.MOCK, detail="Mock feed: no DDS participant"), ros_robot=mock_link),
            robot=RobotStatus(link=mock_link, sdk=SubsystemState.MOCK, sdk_detail="Unitree SDK not used (mock mode)",
                              application_state=ApplicationState.UNKNOWN, robot_mode=None,
                              execution=ExecutionState.DRY_RUN, uptime_s=uptime),
            # The R1 has no dashboard bridge and no dashboard teleop path: no such streams.
            bridge=BridgeStatus(freshness=NO_STREAM),
            teleop=TeleopStatus(state=TeleopState.UNAVAILABLE, reason="R1 teleop integration pending", freshness=NO_STREAM),
            robot_state=RobotLiveState(
                link=mock_link,
                imu=imu_summary,
                motors=motors,
                joints=joints,
                joint_layout=JOINT_LAYOUT,
                topics=[
                    RobotTopicStatus(key="lowstate", topic="rt/lowstate (simulated)", rate_hz=streams["lowstate"]["rolling_hz"], freshness=low),
                    RobotTopicStatus(key="secondary_imu", topic="rt/secondary_imu (simulated)",
                                     rate_hz=streams["secondary_imu"]["rolling_hz"], freshness=imu_fresh),
                ],
            ),
            capabilities=capabilities,
            health=[
                SystemHealth(key="runtime", label="R1 runtime", state=SubsystemState.MOCK, detail="Simulated R1 runtime"),
                SystemHealth(key="state_reader", label="R1 state reader", state=SubsystemState.MOCK,
                             detail="rt/lowstate, rt/secondary_imu simulated"),
            ],
            alerts=[Alert(severity=Severity.INFO, subsystem="dashboard", message="Mock mode: all R1 data is simulated (no DDS, no robot)")],
            # No dashboard teleop path for the R1: no velocity is accepted.
            limits=LocomotionLimitsModel(vx_max=0.0, vy_max=0.0, vyaw_max=0.0),
        )

