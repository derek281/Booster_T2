"""Dual-robot mock mode: a simulated Unitree R1 beside the Booster mock feed.

Selecting a robot makes the live stream that robot's data; every R1 value is
simulated and labelled MOCK; nothing reaches DDS, the Unitree SDK or a robot;
ROS mode and real runtimes keep the one-runtime-per-process policy.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.status import DataSource
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1.adapter import UnitreeR1Adapter
from app.robots.unitree_r1.mock_runtime import SimulatedR1Robot, load_joint_mapping
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from app.services.container import build_services
from app.services.log_service import LogService
from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict
from tests.conftest import LOCAL, FakeRosFeed

BACKEND = Path(__file__).resolve().parents[1]
DUAL = Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=True)
WS = "ws://127.0.0.1:8000/ws/telemetry"


@pytest.fixture
def dual():
    app = create_app(DUAL, run_background=False)
    with TestClient(app, **LOCAL) as client:
        yield client


def _streamed(client: TestClient) -> dict:
    """The snapshot the live stream sends now (after one hub tick)."""
    client.app.state.services.hub.tick()
    with client.websocket_connect(WS) as ws:
        for _ in range(5):
            message = ws.receive_json()
            if message["type"] == "snapshot":
                return message["data"]
    raise AssertionError("no snapshot streamed")


# ---- hosting ---------------------------------------------------------------------------------


def test_mock_mode_hosts_both_robots_and_both_run(dual):
    manager = dual.app.state.services.runtime_manager
    assert manager.hosted_robot_ids == ("booster_t2", "unitree_r1")
    assert manager.owner_robot_id == "booster_t2"
    unitree = dual.get("/api/robots/unitree_r1/runtime").json()
    assert unitree["runtime_state"] == "RUNNING" and unitree["runtime_owner"] is True
    assert unitree["data_source"] == "MOCK" and unitree["execution_mode"] == "MOCK"
    assert unitree["releasable"] is True
    assert [h["label"] for h in unitree["hops"]] == ["Mock feed"]


def test_the_live_stream_follows_the_selected_robot(dual):
    assert _streamed(dual)["robot_id"] == "booster_t2"
    assert dual.post("/api/robots/active/unitree_r1").status_code == 200
    snap = _streamed(dual)
    assert snap["robot_id"] == "unitree_r1" and snap["source"] == "MOCK"
    assert len(snap["robot_state"]["joints"]) == 26
    assert dual.post("/api/robots/active/booster_t2").status_code == 200
    assert _streamed(dual)["robot_id"] == "booster_t2"


def test_r1_snapshot_is_labelled_mock_and_claims_no_teleop_or_bridge(dual):
    snap = dual.get("/api/robots/unitree_r1/telemetry").json()
    assert snap["source"] == "MOCK" and snap["backend"]["mode"] == "MOCK"
    assert snap["robot"]["link"]["state"] == "MOCK" and snap["robot"]["sdk"] == "MOCK"
    assert snap["teleop"]["state"] == "UNAVAILABLE" and snap["teleop"]["freshness"]["received"] is False
    assert snap["bridge"]["freshness"]["received"] is False
    assert snap["limits"] == {"vx_max": 0.0, "vy_max": 0.0, "vyaw_max": 0.0}
    assert any("simulated" in a["message"] for a in snap["alerts"])


def test_r1_joint_names_come_from_the_r1_project_mapping(dual):
    snap = dual.get("/api/robots/unitree_r1/telemetry").json()
    workspace = Path(dual.app.state.services.registry.adapter("unitree_r1").descriptor.workspace)
    mapping = workspace / "config" / "r1_joint_mapping.json"
    if not mapping.is_file():
        pytest.skip("Unitree R1 project not found")
    expected = [item["name"] for item in json.loads(mapping.read_text())]
    assert [j["name"] for j in snap["robot_state"]["joints"]] == expected


def test_r1_sensors_are_live_mock_data_and_unreported_groups_stay_unreported(dual):
    snap = dual.get("/api/robots/unitree_r1/sensors").json()
    assert snap["origin"] == "MOCK" and "simulated" in snap["detail"]
    for key in ("joints", "imu", "temperatures"):
        assert snap[key]["state"] == "LIVE", key
    assert len(snap["joints"]["values"]["joints"]) == 26
    for key in ("battery", "odometry", "cameras", "lidar"):
        assert snap[key]["state"] == "NOT_REPORTED", key


def test_r1_teleop_stays_integration_pending_and_physical_stays_denied(dual):
    dual.post("/api/robots/active/unitree_r1")
    refused = dual.post("/api/robots/unitree_r1/teleop/cmd-vel", json={"vx": 0.1, "vy": 0.0, "vyaw": 0.0})
    assert refused.status_code == 409 and refused.json()["detail"]["code"] == "ROBOT_INTEGRATION_PENDING"
    safety = dual.get("/api/robots/unitree_r1/safety").json()
    assert safety["summary"]["physical_execution"] == "DENIED"
    status = dual.app.state.services.registry.adapter("unitree_r1").get_runtime_status()
    assert status["command_execution_enabled"] is False
    assert status["system"]["command"]["armed"] is False and status["system"]["simulated"] is True


def test_health_reports_the_r1_as_connected_mock(dual):
    robots = {r["robot_id"]: r for r in dual.get("/api/health").json()["robots"]}
    assert robots["unitree_r1"]["status"] == "CONNECTED"
    assert robots["unitree_r1"]["detail"] == "Mock feed: simulated R1 data"
    assert robots["booster_t2"]["status"] == "CONNECTED"


def test_transitions_are_logged_per_robot_and_the_r1_has_no_bridge_topic(dual):
    dual.app.state.services.hub.tick()
    entries = dual.get("/api/logs", params={"robot_id": "unitree_r1", "limit": 200}).json()
    assert any(e["code"] == "state_transition" for e in entries)
    assert not any("bridge status" in e["message"] or "teleop status" in e["message"] for e in entries)


def test_mock_mode_imports_no_vendor_stack():
    code = (
        "import sys; sys.path.insert(0, '.');"
        "from fastapi.testclient import TestClient;"
        "from app.config.settings import Settings; from app.main import create_app;"
        "app = create_app(Settings(mock_mode=True, mock_scenario='idle', unitree_r1_mock=True), run_background=False);"
        "c = TestClient(app, base_url='http://127.0.0.1:8000', client=('127.0.0.1', 50000)).__enter__();"
        "c.post('/api/robots/active/unitree_r1'); c.get('/api/robots/unitree_r1/sensors'); app.state.services.hub.tick();"
        "import json; print(json.dumps(sorted(m for m in sys.modules if m.split('.')[0] in "
        "('unitree_sdk2py', 'cyclonedds', 'rclpy', 'unitree_r1'))))"
    )
    out = subprocess.run([sys.executable, "-c", code], cwd=BACKEND, capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr[-2000:]
    assert json.loads(out.stdout.strip().splitlines()[-1]) == []


# ---- policy: only simulations co-host, only beside a mock owner ------------------------------


def test_switch_off_keeps_the_single_robot_backend():
    services = build_services(Settings(mock_mode=True, mock_scenario="idle", unitree_r1_mock=False))
    assert services.runtime_manager.hosted_robot_ids == ("booster_t2",)


def test_ros_mode_never_builds_the_r1_simulation():
    services = build_services(Settings(mock_mode=False, unitree_r1_mock=True), feed=FakeRosFeed())
    assert services.runtime_manager.hosted_robot_ids == ("booster_t2",)
    assert services.registry.adapter("unitree_r1").mock_active is False


def test_a_real_r1_runtime_is_never_co_hosted_beside_the_mock_owner():
    """An adapter around a runtime factory builds the real R1Robot: refused, nothing built."""
    built = []

    def loader(config):
        built.append(config)
        raise AssertionError("R1Robot must not be built")

    factory = UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True),
                                      robot_class_loader=loader)
    registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)])
    manager = RobotRuntimeManager(registry, DUAL, LogService(100))
    manager.load("booster_t2")
    with pytest.raises(RuntimeOwnershipConflict):
        manager.load("unitree_r1")
    assert built == [] and manager.hosted_robot_ids == ("booster_t2",)


def test_the_simulation_needs_a_mock_owner():
    registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter()])
    manager = RobotRuntimeManager(registry, Settings(mock_mode=False, unitree_r1_mock=True), LogService(100))
    manager.load("booster_t2", feed=FakeRosFeed())
    with pytest.raises(RuntimeOwnershipConflict):
        manager.load("unitree_r1")


def test_the_r1_simulation_can_be_released():
    services = build_services(DUAL)
    manager = services.runtime_manager
    asyncio.run(manager.start_all())
    asyncio.run(manager.release("unitree_r1"))
    assert manager.hosted_robot_ids == ("booster_t2",)
    assert services.registry.adapter("unitree_r1").mock_active is False


# ---- the simulation itself -------------------------------------------------------------------


def test_joint_mapping_falls_back_to_26_generic_joints(tmp_path):
    joints = load_joint_mapping(tmp_path)
    assert len(joints) == 26 and joints[0]["name"] == "joint_00"
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "r1_joint_mapping.json").write_text('[{"logical_index": 0, "idl_index": 3, "name": "Hip"}]')
    assert load_joint_mapping(tmp_path) == [{"logical_index": 0, "idl_index": 3, "name": "Hip"}]
    (tmp_path / "config" / "r1_joint_mapping.json").write_text("not json")
    assert len(load_joint_mapping(tmp_path)) == 26


def test_simulated_reader_waits_until_started_and_never_arms():
    now = [100.0]
    robot = SimulatedR1Robot(load_joint_mapping(Path("/nonexistent")), clock=lambda: now[0])
    assert robot.get_stream_health()["lowstate"]["status"] == "WAITING"
    assert robot.get_joint_states() == [] and robot.get_imu_state()["available"] is False
    robot.start_state_reader()
    now[0] += 2.0
    health = robot.get_stream_health()
    assert health["lowstate"]["status"] == "OK" and health["lowstate"]["count"] == 1000
    assert all(j["available"] for j in robot.get_joint_states())
    status = robot.get_command_status()
    assert (status["enable_commands"], status["initialized"], status["armed"]) == (False, False, False)
    assert robot.initialize_dds is False


def test_r1_telemetry_path_serves_only_its_robot(dual):
    adapter = dual.app.state.services.registry.adapter("unitree_r1")
    assert adapter.paths.telemetry.robot_id == "unitree_r1"
    assert adapter.paths.telemetry.source == DataSource.MOCK
    assert adapter.availability("telemetry").available is True
    assert adapter.availability("teleop").available is False
