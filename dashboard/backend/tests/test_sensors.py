"""Stage 23: robot-neutral sensor snapshot, Booster and Unitree normalization, isolation."""

from __future__ import annotations

import ast
import asyncio
import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config.settings import Settings
from app.main import create_app
from app.models.sensors import (
    GROUP_MODELS,
    BatteryValues,
    SensorOrigin,
    SensorSnapshot,
    SensorState,
)
from app.models.status import DataSource
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.ros import robot_msg_convert as conv
from app.robots.booster_t2.sensors import booster_sensor_snapshot
from app.robots.registry import RobotRegistry
from app.robots.sensors import component, group, number, placeholder_snapshot
from app.robots.unitree_r1 import UnitreeR1Adapter
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from app.services.log_service import LogService
from app.services.runtime_manager import RobotRuntimeManager
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant
from tests.test_robot_state import SETTINGS, T, full_cache, low_state, put
from tests.test_runtime_manager import TEST_INTERFACE, reader_robot_class

APP = Path(__file__).resolve().parents[1] / "app"
UNITREE_SRC = Path.home() / "robot_project" / "unitree_r1" / "src"
GROUPS = tuple(GROUP_MODELS)
NOT_REPORTED_BOTH = {"battery", "compute", "contact", "cameras", "depth", "lidar", "audio"}
# Booster T2 (2026-10-07): battery bridged, cameras / depth / microphone from the relayed streams; compute is the
# dashboard computer when host sampling is on (off in tests).
NOT_REPORTED_BOOSTER = {"compute", "contact", "lidar"}


def client_for(feed, registry=None, settings=None):
    app = create_app(settings or Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
    return TestClient(app, **LOCAL)


def booster_snapshot(cache, source=DataSource.ROS):
    feed = FakeRosFeed()
    feed.cache = cache
    feed.source = source
    with client_for(feed) as c:
        return SensorSnapshot.model_validate(c.get("/api/robots/booster_t2/sensors").json())


# ---- R1 runtime stand-in: real R1Robot signature, the real state-reader output shapes ----------


def r1_joint(i, name, *, available=True, temperature=(30, 34), tau=0.25):
    return {
        "logical_index": i, "idl_index": i, "name": name, "available": available,
        "mode": 1 if available else None, "q": 0.1 * i if available else None, "dq": 0.0 if available else None,
        "tau_est": tau if available else None, "temperature": list(temperature) if available else None,
    }


R1_NAMES = [f"R1Joint{i}" for i in range(26)]


def r1_robot_class(**state):
    base = reader_robot_class()

    class SensorR1Robot(base):  # type: ignore[misc, valid-type]
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.streams = dict(state.get("streams", {"lowstate": "OK", "secondary_imu": "OK"}))
            self.joints = state.get("joints", [r1_joint(i, n) for i, n in enumerate(R1_NAMES)])
            self.imu = state.get("imu", {"available": True, "quaternion": [1.0, 0.0, 0.0, 0.0], "gyroscope": [0.01, 0.02, 0.03],
                                         "accelerometer": [0.0, 0.1, 9.81], "rpy": [0.1, -0.05, 1.5]})
            self.decoder = state.get("decoder", {"expected_joint_count": 26, "decoder_ok": True, "decoder_error": None})
            self.reads = 0

        def get_joint_states(self):
            self.reads += 1
            return self.joints

        def get_imu_state(self):
            return self.imu

        def get_diagnostics(self):
            return {"joint_state": self.decoder}

    return SensorR1Robot


def loaded_unitree(**state):
    """A Unitree adapter whose runtime the manager loaded and started (state reception only)."""
    config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True)
    adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class(**state)))
    manager = RobotRuntimeManager(RobotRegistry([BoosterT2Adapter(), adapter]), Settings(), LogService(100))
    manager.load("unitree_r1")
    asyncio.run(manager.start("unitree_r1"))
    return adapter


class SpyFactory(UnitreeR1RuntimeFactory):
    def __init__(self):
        super().__init__(config=UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True))
        self.calls = 0

    def __call__(self, *, enable_commands):
        self.calls += 1
        raise AssertionError("a sensor read must never build R1Robot")


# ---- model -----------------------------------------------------------------------------------


def test_every_group_is_present_and_typed_for_any_robot():
    snap = placeholder_snapshot("unitree_r1", "integration_pending", "pending")
    assert [g.key for g in snap.groups()] == list(GROUPS)
    assert all(g.state == SensorState.INTEGRATION_PENDING and not g.supported and g.values is None for g in snap.groups())


@pytest.mark.parametrize(
    "fields",
    [
        {"state": SensorState.NOT_REPORTED, "supported": False, "values": BatteryValues(percent=0.0)},  # fake battery
        {"state": SensorState.LIVE, "supported": True, "available": True},  # live without values
        {"state": SensorState.LIVE, "supported": True, "available": False, "values": BatteryValues(percent=50.0)},
        {"state": SensorState.UNAVAILABLE, "supported": False},
        {"state": SensorState.NOT_REPORTED, "supported": True},
    ],
)
def test_a_group_cannot_carry_made_up_values(fields):
    with pytest.raises(ValidationError):
        GROUP_MODELS["battery"](key="battery", label="Battery", **fields)


def test_missing_components_are_none_never_zero():
    assert component([1.0], 2) is None and component(None, 0) is None
    assert number(True) is None and number(float("nan")) is None and number("3") is None and number(0) == 0.0
    g = group("battery", SensorState.LIVE)  # a live source without values is NO_DATA, not zeros
    assert g.state == SensorState.NO_DATA and g.values is None and g.reason


# ---- Booster ---------------------------------------------------------------------------------


def test_booster_mock_groups_are_labelled_simulated(mock_client):
    snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json())
    assert snap.robot_id == "booster_t2" and snap.origin == SensorOrigin.MOCK and snap.capability == "supported"
    for key in ("joints", "imu", "temperatures", "odometry", "network"):
        g = getattr(snap, key)
        assert g.state == SensorState.LIVE and g.origin == SensorOrigin.MOCK, key
    assert snap.robot_specific[0].key == "fall_detection" and snap.robot_specific[0].origin == SensorOrigin.MOCK


def test_booster_ros_normalization_keeps_detail():
    snap = booster_snapshot(full_cache())
    assert snap.origin == SensorOrigin.ROBOT
    joints = snap.joints.values
    assert joints is not None and snap.joints.state == SensorState.LIVE and snap.joints.source == T.low_state
    assert len(joints.joints) == 3 and joints.layout is None and joints.expected_count is None  # 3 motors: layout unknown
    assert joints.units == {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"}
    assert joints.joints[0].extensions == {"lost": 1}  # Booster detail kept under extensions
    imu = snap.imu.values
    assert imu.orientation.roll == pytest.approx(0.1) and imu.orientation.yaw is None  # NaN from the robot -> not reported
    assert imu.angular_velocity.unit == "rad/s" and imu.linear_acceleration.z == pytest.approx(9.8) and imu.quaternion is None
    assert snap.temperatures.values.max_c == 45.0 and snap.temperatures.values.hottest == "joint 1"
    assert snap.odometry.values.x == 1.0 and snap.odometry.values.yaw == 0.5 and snap.odometry.source == T.odometer
    assert snap.robot_specific[0].value == "IS_READY"
    assert {s.name for s in snap.sources} == {T.low_state, T.robot_states, T.odometer, T.fall_down, T.battery}
    assert snap.extensions["booster_t2"]["motors"]["count"] == 3
    assert set(snap.extensions) == {"booster_t2"}
    # Freshness is the Stage 11 topic freshness (same threshold), not a new timer.
    assert snap.joints.freshness.stale_after_ms == SETTINGS.robot_stale_ms


def test_booster_t2_layout_names_and_body_groups_only_when_recognised():
    cache = full_cache()
    put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * len(conv.T2_JOINT_NAMES))))
    joints = booster_snapshot(cache).joints.values
    assert joints.layout and joints.expected_count == len(conv.T2_JOINT_NAMES)
    assert joints.joints[0].name == conv.T2_JOINT_NAMES[0] and joints.joints[0].group == "Head"
    assert joints.joints[-1].group == "Right Leg"

    put(cache, T.low_state, conv.low_state_to_dict(low_state(temps=[40] * 31)))  # unknown layout: not T2-shaped
    joints = booster_snapshot(cache).joints.values
    assert len(joints.joints) == 31 and joints.layout is None and joints.expected_count is None
    assert joints.joints[30].name == "joint 30" and all(j.group is None for j in joints.joints)


def test_booster_missing_velocity_and_effort_stay_missing():
    cache = full_cache()
    data = conv.low_state_to_dict(low_state())
    for joint in data["joints"]:
        joint.pop("dq", None)
        joint["tau"] = None
    put(cache, T.low_state, data)
    j = booster_snapshot(cache).joints.values.joints[0]
    assert j.velocity is None and j.effort is None and j.position == 0.0


def test_booster_stale_imu_keeps_values_marked_stale():
    snap = booster_snapshot(full_cache(age_s=5.0))
    assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale
    assert "stale after" in snap.imu.reason
    assert next(s for s in snap.sources if s.key == "low_state").rate_hz is None  # no current rate when stale


def test_booster_without_robot_data_has_no_values():
    snap = booster_snapshot(FakeRosFeed().cache)
    for key in ("joints", "imu", "temperatures", "odometry"):
        g = getattr(snap, key)
        assert g.state == SensorState.NO_DATA and g.values is None and g.supported, key
    assert snap.robot_specific[0].value is None


def test_booster_malformed_low_state_is_an_error():
    cache = full_cache()
    cache._entries[T.low_state] = cache._entries[T.low_state].__class__(
        raw="{bad", received_mono=cache._entries[T.low_state].received_mono, received_wall_ms=1.0, count=1, rate_hz=None
    )
    snap = booster_snapshot(cache)
    assert snap.joints.state == SensorState.ERROR and snap.joints.values is None and "invalid JSON" in snap.joints.reason


def test_booster_without_feed_reports_unavailable():
    snap = BoosterT2Adapter().sensor_snapshot()
    assert snap.origin == SensorOrigin.NONE
    assert snap.joints.state == SensorState.UNAVAILABLE and snap.joints.supported and "not attached" in snap.joints.reason
    assert snap.cameras.devices == ["Head stereo camera", "Waist stereo camera"]


def test_booster_mapping_refuses_another_robots_snapshot(mock_client):
    snap = mock_client.app.state.services.status.snapshot().model_copy(update={"robot_id": "unitree_r1"})
    with pytest.raises(ValueError):
        booster_sensor_snapshot(snap, "supported")


def test_no_battery_is_not_reported_never_zero():
    snap = loaded_unitree().sensor_snapshot()
    battery = snap.battery
    assert battery.state == SensorState.NOT_REPORTED and battery.values is None and not battery.supported and not battery.available
    assert battery.reason
    assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOTH | {"odometry"}


def test_booster_mock_battery_is_labelled_mock(mock_client):
    snap = SensorSnapshot.model_validate(mock_client.get("/api/robots/booster_t2/sensors").json())
    battery = snap.battery
    assert battery.state == SensorState.LIVE and battery.origin == SensorOrigin.MOCK and battery.source == T.battery
    assert 0 < battery.values.percent <= 100 and battery.values.voltage_v > 0 and battery.values.charging is False
    assert {g.key for g in snap.groups() if g.state == SensorState.NOT_REPORTED} == NOT_REPORTED_BOOSTER
    # Mock mode relays no camera image and no sound: unavailable, with the reason (never simulated).
    for key in ("cameras", "depth", "audio"):
        g = getattr(snap, key)
        assert g.state == SensorState.UNAVAILABLE and g.values is None and "Mock mode" in g.reason, key


# ---- Unitree ---------------------------------------------------------------------------------


def test_unitree_normalization_from_the_state_reader():
    snap = loaded_unitree().sensor_snapshot()
    assert snap.robot_id == "unitree_r1" and snap.origin == SensorOrigin.ROBOT and snap.capability == "test_later"
    joints = snap.joints.values
    assert snap.joints.state == SensorState.LIVE and snap.joints.source == "rt/lowstate"
    assert len(joints.joints) == 26 and joints.expected_count == 26 and joints.layout.startswith("R1")
    j = joints.joints[3]
    assert (j.name, j.index, j.group) == ("R1Joint3", 3, None)  # R1 names; no Booster body groups
    assert j.effort == 0.25 and j.temperature_c == 34.0  # tau_est; higher of temperature[2]
    assert j.extensions["temperature_raw"] == [30, 34] and j.extensions["idl_index"] == 3
    imu = snap.imu.values
    assert snap.imu.source == "rt/secondary_imu"
    assert (imu.quaternion.w, imu.quaternion.z) == (1.0, 0.0) and imu.orientation.yaw == 1.5
    assert imu.linear_acceleration.unit == "m/s²" and imu.angular_velocity.z == 0.03
    assert snap.temperatures.values.max_c == 34.0
    assert snap.network.values.transport == "DDS" and snap.network.values.link == "CONNECTED"
    assert snap.odometry.state == SensorState.NOT_REPORTED  # the R1 runtime reads no odometry
    assert snap.extensions == {"unitree_r1": {"hardware_tested": False, "state_reception": "test_later", "available_joint_count": 26}}
    assert snap.robot_specific == []


def test_unitree_stale_imu_with_fresh_joints():
    snap = loaded_unitree(streams={"lowstate": "OK", "secondary_imu": "STALE"}).sensor_snapshot()
    assert snap.joints.state == SensorState.LIVE and not snap.joints.freshness.stale
    assert snap.imu.state == SensorState.STALE and snap.imu.available and snap.imu.freshness.stale
    assert {s.key: s.rate_hz is None for s in snap.sources}["secondary_imu"]


def test_unitree_missing_joints_effort_and_waiting_streams():
    joints = [r1_joint(i, n, available=i < 20, tau=None) for i, n in enumerate(R1_NAMES)]
    snap = loaded_unitree(joints=joints).sensor_snapshot()
    rows = snap.joints.values.joints
    assert all(j.effort is None for j in rows)
    assert not rows[25].reported and rows[25].position is None and rows[25].temperature_c is None
    assert snap.extensions["unitree_r1"]["available_joint_count"] == 20

    waiting = loaded_unitree(streams={"lowstate": "WAITING", "secondary_imu": "WAITING"}, imu={"available": False}).sensor_snapshot()
    assert waiting.joints.state == SensorState.NO_DATA and waiting.imu.state == SensorState.NO_DATA
    assert waiting.joints.values is None and waiting.imu.values is None


def test_unitree_decoder_error_and_reader_failure_are_errors():
    snap = loaded_unitree(decoder={"decoder_ok": False, "decoder_error": "TypeError: bad"}).sensor_snapshot()
    assert snap.joints.state == SensorState.ERROR and "bad" in snap.joints.reason and snap.joints.values is None

    adapter = loaded_unitree()
    adapter._runtime.get_joint_states = lambda: (_ for _ in ()).throw(RuntimeError("reader down"))
    snap = adapter.sensor_snapshot()
    assert snap.joints.state == SensorState.ERROR and "reader down" in snap.joints.reason


def test_unitree_without_runtime_is_unavailable_and_builds_nothing():
    factory = SpyFactory()
    adapter = UnitreeR1Adapter(runtime_factory=factory)
    snap = adapter.sensor_snapshot()
    assert factory.calls == 0 and not adapter.runtime_loaded
    for key in ("joints", "imu", "temperatures", "network"):
        g = getattr(snap, key)
        assert g.state == SensorState.UNAVAILABLE and g.supported and g.values is None and "not loaded" in g.reason


def test_unitree_loaded_but_reader_not_started_is_unavailable():
    config = UnitreeR1RuntimeConfig(network_interface=TEST_INTERFACE, initialize_dds=True)
    adapter = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=lambda c: r1_robot_class()))
    adapter.get_runtime()
    snap = adapter.sensor_snapshot()
    assert snap.joints.state == SensorState.UNAVAILABLE and "not started" in snap.joints.reason
    assert adapter._runtime.reader_starts == 0 and adapter._runtime.reads == 0  # nothing started, nothing read


def test_unitree_sensor_route_never_builds_a_runtime():
    factory = SpyFactory()
    registry = RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)])
    with client_for(FakeRosFeed(), registry) as c:
        for robot in ("unitree_r1", "active"):
            assert c.get(f"/api/robots/{robot}/sensors").status_code == 200
        assert c.post("/api/robots/active/unitree_r1").status_code == 200
        body = c.get("/api/robots/active/sensors").json()
    assert body["robot_id"] == "unitree_r1" and factory.calls == 0


@pytest.mark.skipif(not (UNITREE_SRC / "unitree_r1" / "state_reader.py").is_file(), reason="Unitree R1 project not found")
def test_unitree_mapping_against_the_real_state_reader():
    """The real R1StateReader (no DDS: initialize_dds False, never started) fed with decoded messages."""
    script = textwrap.dedent(
        f"""
        import json, sys
        from types import SimpleNamespace as NS
        sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})
        sys.path.insert(0, {str(UNITREE_SRC)!r})
        try:
            import unitree_r1.state_reader as sr
        except ImportError as exc:
            print(json.dumps({{"skip": str(exc)}})); raise SystemExit(0)
        def no_dds(*a, **k):
            raise AssertionError("DDS must not be initialized")
        sr.ChannelFactoryInitialize = no_dds
        reader = sr.R1StateReader("lo", initialize_dds=False)
        motor = lambda i: NS(mode=1, q=0.01 * i, dq=0.0, tau_est=0.5, temperature=[31, 36])
        reader._lowstate_handler(NS(motor_state=[motor(i) for i in range(35)]))
        reader._imu_handler(NS(quaternion=[1.0, 0.0, 0.0, 0.0], gyroscope=[0.0, 0.0, 0.1], accelerometer=[0.0, 0.0, 9.8], rpy=[0.0, 0.1, 0.2]))
        class Runtime:
            state_started = True
            get_stream_health = staticmethod(reader.get_stream_health)
            get_joint_states = staticmethod(reader.get_joint_states)
            get_imu_state = staticmethod(reader.get_imu_state)
            get_diagnostics = staticmethod(reader.get_diagnostics)
        from app.robots.unitree_r1.sensors import unitree_sensor_snapshot
        snap = unitree_sensor_snapshot(Runtime(), "test_later")
        print(json.dumps({{"snap": snap.model_dump(mode="json"), "subscribed": reader.lowstate_subscriber is not None,
                           "expected": len(sr.JOINT_MAPPING)}}))
        """
    )
    out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr[-2000:]
    result = json.loads(out.stdout.strip().splitlines()[-1])
    if "skip" in result:
        pytest.skip(f"Unitree SDK not importable: {result['skip']}")
    snap = SensorSnapshot.model_validate(result["snap"])
    assert not result["subscribed"]  # never started
    assert snap.joints.state == SensorState.LIVE and len(snap.joints.values.joints) == result["expected"]
    assert snap.joints.values.expected_count == result["expected"]
    assert snap.joints.values.joints[0].temperature_c == 36.0 and snap.joints.values.joints[0].effort == 0.5
    assert snap.imu.state == SensorState.LIVE and snap.imu.values.orientation.yaw == pytest.approx(0.2)


def test_unitree_sensor_metadata_imports_no_sdk_and_starts_no_dds():
    """A fresh process: the sensor route for Unitree imports neither the R1 runtime nor its SDK."""
    script = textwrap.dedent(
        f"""
        import json, sys
        sys.path.insert(0, {str(Path(__file__).resolve().parents[1])!r})
        from fastapi.testclient import TestClient
        from app.config.settings import Settings
        from app.main import create_app
        app = create_app(Settings(mock_mode=True), run_background=False)
        with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
            body = c.get("/api/robots/unitree_r1/sensors").json()
        loaded = sorted(m for m in sys.modules if m.startswith(("unitree_sdk2py", "unitree_r1", "cyclonedds")))
        print(json.dumps({{"state": body["joints"]["state"], "loaded": loaded}}))
        """
    )
    out = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr[-2000:]
    result = json.loads(out.stdout.strip().splitlines()[-1])
    assert result == {"state": "UNAVAILABLE", "loaded": []}


# ---- isolation ---------------------------------------------------------------------------------


def test_active_unitree_shows_no_booster_data():
    feed = FakeRosFeed().robot_live()
    with client_for(feed, FixedActiveRegistry("unitree_r1")) as c:
        booster = c.get("/api/robots/booster_t2/sensors").json()
        active = c.get("/api/robots/active/sensors").json()
    assert booster["joints"]["state"] == "LIVE"
    assert active["robot_id"] == "unitree_r1" and active["joints"]["values"] is None
    assert "booster_t2" not in active["extensions"] and "/low_state" not in json.dumps(active)


def test_a_robot_read_never_touches_the_other_adapter():
    class Untouchable(UnitreeR1Adapter):
        def sensor_snapshot(self):
            raise AssertionError("Unitree sensors read for a Booster request")

    with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c:
        assert c.get("/api/robots/booster_t2/sensors").json()["robot_id"] == "booster_t2"


def test_a_snapshot_naming_another_robot_is_refused():
    class Leaky(UnitreeR1Adapter):
        def sensor_snapshot(self):
            return placeholder_snapshot("booster_t2", "supported", "leak")

    with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), Leaky()])) as c:
        r = c.get("/api/robots/unitree_r1/sensors")
    assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"


def test_unknown_robot_and_unsupported_sensors():
    with client_for(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", capabilities={"sensors": False})])) as c:
        assert c.get("/api/robots/nao/sensors").json()["detail"]["code"] == "ROBOT_NOT_FOUND"
        body = c.get("/api/robots/unitree_r1/sensors").json()
    assert body["capability"] == "unsupported" and {body[k]["state"] for k in GROUPS} == {"UNSUPPORTED"}


# ---- architecture --------------------------------------------------------------------------------


COMMON_SENSOR_MODULES = ("models/sensors.py", "robots/sensors.py", "services/sensor_service.py", "robots/base.py")
ROBOT_SPECIFIC = ("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree_sdk2py", "unitree_r1", "booster_interface", "cyclonedds")


def imported(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


@pytest.mark.parametrize("module", COMMON_SENSOR_MODULES)
def test_common_sensor_code_imports_nothing_robot_specific(module):
    bad = {n for n in imported(APP / module) if n.startswith(ROBOT_SPECIFIC)}
    assert not bad, f"{module} imports {bad}"


def test_unitree_sensor_mapping_never_builds_or_starts_a_runtime():
    tree = ast.parse((APP / "robots/unitree_r1/sensors.py").read_text(encoding="utf-8"))
    called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert not called & {"get_runtime", "start_state_reader", "load_runtime", "start", "initialize_commands", "arm", "execute"}
    assert not {n for n in imported(APP / "robots/unitree_r1/sensors.py") if n.startswith(("unitree_sdk2py", "unitree_r1."))}


@pytest.mark.parametrize("module", ["robots/booster_t2/sensors.py", "robots/unitree_r1/sensors.py"])
def test_robot_sensor_mappings_keep_no_timer_of_their_own(module):
    assert "time" not in imported(APP / module)  # freshness comes from the Stage 11 sources
