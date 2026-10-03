"""Stage 10: RobotRuntimeManager (runtime / connection lifecycle).

Booster runs through the real container and lifespan. Unitree uses the real
UnitreeR1Adapter and factory with the real R1Robot signature (Stage 09
contract stand-in) plus the real read-path members: R1Robot.start() is a
locomotion command and fails the test if anything calls it.
"""

from __future__ import annotations

import asyncio
import json
import threading

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.runtime import ConnectionState, RuntimeState, worst_connection
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.status_service import StatusService
from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from app.services.log_service import LogService
from app.services.runtime_manager import RobotRuntimeManager, RuntimeOwnershipConflict
from tests.conftest import LOCAL, FakeRosFeed, robot_variant
from tests.test_robot_state import SETTINGS, conv, low_state
from tests.unitree_contract import RecordingLoader, contract_robot_class, find_class, find_method, parse

TEST_INTERFACE = "r1test0"


def reader_robot_class():
    """Real-signature R1Robot stand-in with the real read-path members."""
    base = contract_robot_class()

    class ReaderR1Robot(base):  # type: ignore[misc, valid-type]
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.initialize_dds = bool(self.arguments["initialize_dds"])
            self.state_started = False
            self.reader_starts = 0
            self.streams = {"lowstate": "WAITING", "secondary_imu": "WAITING"}

        def start_state_reader(self):
            if self.state_started:
                return
            self.reader_starts += 1
            self.state_started = True

        def get_stream_health(self):
            return {
                key: {"topic": key, "count": 0 if status == "WAITING" else 10, "status": status,
                      "age_sec": None if status == "WAITING" else (0.2 if status == "OK" else 3.0),
                      "timeout_sec": 1.0, "average_hz": 0.0, "rolling_hz": 0.0}
                for key, status in self.streams.items()
            }

        def start(self):  # R1Robot.start() is a locomotion command
            raise AssertionError("R1Robot.start() must never be called by the dashboard")

    return ReaderR1Robot


def unitree(loader, *, interface=TEST_INTERFACE, dds=True):
    config = UnitreeR1RuntimeConfig(network_interface=interface, initialize_dds=dds)
    return UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=config, robot_class_loader=loader))


def unitree_manager(loader, **config):
    """A process whose runtime slot is free (no Booster loaded)."""
    adapter = unitree(loader, **config)
    registry = RobotRegistry([BoosterT2Adapter(), adapter])
    return RobotRuntimeManager(registry, Settings(), LogService(100)), adapter


def run(coro):
    return asyncio.run(coro)


# ---- model ------------------------------------------------------------------------------------


def test_connection_precedence_is_the_stage01_order():
    C = ConnectionState
    assert worst_connection([C.CONNECTED, C.STALE, C.DEGRADED]) == C.STALE
    assert worst_connection([C.CONNECTING, C.OFFLINE]) == C.OFFLINE
    assert worst_connection([C.OFFLINE, C.ERROR]) == C.ERROR
    assert worst_connection([]) == C.OFFLINE


# ---- initial state and Booster lifecycle -------------------------------------------------------


def test_initial_state_before_any_load():
    manager = RobotRuntimeManager(RobotRegistry(), Settings(), LogService(10))
    assert manager.owner_robot_id is None
    assert manager.state("booster_t2") == RuntimeState.UNLOADED
    snap = manager.snapshot("booster_t2")
    assert (snap.runtime_state, snap.connection_state, snap.runtime_loaded) == (RuntimeState.UNLOADED, ConnectionState.OFFLINE, False)
    assert snap.last_transition is None and snap.error is None


def test_booster_lifecycle_loaded_running_loaded():
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    manager = app.state.services.runtime_manager
    assert manager.owner_robot_id == "booster_t2"
    assert manager.state("booster_t2") == RuntimeState.LOADED  # building the app starts nothing
    with TestClient(app, **LOCAL) as client:
        snap = client.get("/api/robots/booster_t2/runtime").json()
        assert snap["runtime_state"] == "RUNNING" and snap["connection_state"] == "CONNECTED"
        assert snap["runtime_owner"] and snap["adapter_attached"] and snap["runtime_loaded"]
        assert snap["data_source"] == "MOCK" and snap["execution_mode"] == "MOCK"
        assert snap["transport_initialized"] is None  # mock feed: no transport
        assert snap["commands_enabled"] is True and snap["physical_commands_enabled"] is False
        assert snap["telemetry"]["received"] and not snap["telemetry"]["stale"]
        assert snap["last_transition"] is not None
    assert manager.state("booster_t2") == RuntimeState.LOADED
    messages = [e.message for e in app.state.services.logs.query(limit=50) if e.subsystem == "runtime"]
    assert messages == [
        "booster_t2 runtime: UNLOADED -> LOADING",
        "booster_t2 runtime: LOADING -> LOADED",
        "booster_t2 runtime: LOADED -> STARTING",
        "booster_t2 runtime: STARTING -> RUNNING",
        "booster_t2 runtime: RUNNING -> STOPPING",
        "booster_t2 runtime: STOPPING -> LOADED",
    ]


def test_a_failed_start_is_reported_not_fatal():
    class BrokenFeed(FakeRosFeed):
        async def start(self):
            raise OSError("socket exploded")

    app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
    with TestClient(app, **LOCAL) as client:
        snap = client.get("/api/robots/booster_t2/runtime").json()
        assert snap["runtime_state"] == "FAILED" and snap["connection_state"] == "ERROR"
        assert snap["error"] == "start failed (OSError); see the backend log"  # no raw exception text
        response = client.post("/api/robots/booster_t2/teleop/stop")
        assert response.status_code == 503
        assert response.json()["detail"]["details"] == {"reason": "runtime_state", "runtime_state": "FAILED"}


def test_a_failed_load_frees_the_slot_and_hides_the_exception():
    class Exploding(BoosterT2Adapter):
        def load_runtime(self, context):
            raise ValueError("secret internal detail")

    registry = RobotRegistry([Exploding(), UnitreeR1Adapter()])
    manager = RobotRuntimeManager(registry, Settings(), LogService(10))
    with pytest.raises(ValueError):
        manager.load("booster_t2")
    snap = manager.snapshot("booster_t2")
    assert snap.runtime_state == RuntimeState.FAILED and manager.owner_robot_id is None
    assert "secret" not in snap.error and snap.error == "load failed (ValueError); see the backend log"


# ---- Unitree: metadata, missing interface, laziness, policy -------------------------------------


def test_unitree_metadata_state_without_a_runtime():
    loader = RecordingLoader()
    registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        snap = client.get("/api/robots/unitree_r1/runtime").json()
        client.get("/api/robots/unitree_r1/health")
        client.get("/api/health")
        client.get("/api/robots/unitree_r1/status")
    assert loader.calls == []
    assert snap["runtime_state"] == "UNLOADED" and snap["connection_state"] == "OFFLINE"
    assert snap["runtime_owner"] is False and snap["transport_initialized"] is False
    assert snap["commands_enabled"] is False and snap["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH"  # not active
    assert snap["detail"].startswith("Metadata only: this backend process owns the booster_t2 runtime")


def test_missing_interface_is_a_clean_unavailable_state():
    loader = RecordingLoader(reader_robot_class())
    manager, adapter = unitree_manager(loader, interface=None)
    assert manager.snapshot("unitree_r1").runtime_state == RuntimeState.UNAVAILABLE  # before any attempt
    with pytest.raises(RuntimeUnavailable, match="no network interface configured"):
        manager.load("unitree_r1")
    snap = manager.snapshot("unitree_r1")
    assert snap.runtime_state == RuntimeState.UNAVAILABLE and snap.connection_state == ConnectionState.OFFLINE
    assert manager.owner_robot_id is None and loader.calls == [] and not adapter.runtime_loaded


def test_one_runtime_per_process_refuses_a_second_robot():
    loader = RecordingLoader(reader_robot_class())
    registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
    manager = app.state.services.runtime_manager
    with pytest.raises(RuntimeOwnershipConflict, match="owns the booster_t2 runtime"):
        manager.load("unitree_r1")
    assert loader.calls == [] and manager.owner_robot_id == "booster_t2"
    assert manager.state("unitree_r1") == RuntimeState.UNLOADED
    assert "owns the booster_t2 runtime" in manager.snapshot("unitree_r1").error


def test_one_unitree_runtime_construction_at_most():
    robot_class = reader_robot_class()
    loader = RecordingLoader(robot_class)
    manager, adapter = unitree_manager(loader)
    threads = [threading.Thread(target=manager.load, args=("unitree_r1",)) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    manager.load("unitree_r1")
    assert len(robot_class.instances) == 1 and len(loader.calls) == 1
    assert manager.owner_robot_id == "unitree_r1" and manager.state("unitree_r1") == RuntimeState.LOADED
    assert robot_class.instances[0].arguments == {
        "network_interface": TEST_INTERFACE, "enable_commands": False, "initialize_dds": True, "audit_enabled": True,
    }


# ---- Unitree: state reader boundary, start() never called, no shutdown ---------------------------


def test_state_reader_starts_only_with_dds_ownership_and_start_is_never_called():
    loader = RecordingLoader(reader_robot_class())
    manager, adapter = unitree_manager(loader, dds=False)
    manager.load("unitree_r1")
    robot = adapter.get_runtime()
    assert robot.reader_starts == 0  # loading never starts reception
    assert run(manager.start("unitree_r1")) == RuntimeState.LOADED
    assert robot.reader_starts == 0
    assert "DDS owned by this process" in manager.snapshot("unitree_r1").error


def test_state_reader_starts_once_at_the_manager_boundary():
    loader = RecordingLoader(reader_robot_class())
    manager, adapter = unitree_manager(loader, dds=True)
    manager.load("unitree_r1")
    robot = adapter.get_runtime()
    adapter.runtime_status(), adapter.runtime_evidence(), manager.snapshot("unitree_r1")
    assert robot.reader_starts == 0  # status and evidence never start it
    assert run(manager.start("unitree_r1")) == RuntimeState.RUNNING
    run(manager.start("unitree_r1"))
    assert robot.reader_starts == 1
    snap = manager.snapshot("unitree_r1")
    assert snap.state_reception_started is True and snap.transport_initialized is True
    assert snap.connection_state == ConnectionState.CONNECTING  # streams WAITING: no evidence yet
    robot.streams = {"lowstate": "OK", "secondary_imu": "OK"}
    snap = manager.snapshot("unitree_r1")
    assert snap.connection_state == ConnectionState.CONNECTED and snap.telemetry.age_ms == 200
    robot.streams = {"lowstate": "STALE", "secondary_imu": "OK"}
    assert manager.snapshot("unitree_r1").connection_state == ConnectionState.STALE


def test_the_lifecycle_code_never_calls_r1robot_start():
    """AST: only start_state_reader() is called on the runtime; never start()."""
    import ast
    from pathlib import Path

    package = Path(__file__).resolve().parents[1] / "app"
    for relative in ("robots/unitree_r1/lifecycle.py", "robots/unitree_r1/adapter.py", "services/runtime_manager.py"):
        tree = ast.parse((package / relative).read_text(encoding="utf-8"))
        calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
        if relative.startswith("robots/unitree_r1"):
            assert "start" not in calls, relative
    lifecycle = ast.parse((package / "robots/unitree_r1/lifecycle.py").read_text(encoding="utf-8"))
    runtime_calls = [n.func.attr for n in ast.walk(lifecycle)
                     if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                     and isinstance(n.func.value, ast.Attribute) and n.func.value.attr == "_runtime"]
    assert runtime_calls == ["start_state_reader"]
    # The real runtime still documents start() as a locomotion command and has no shutdown.
    robot = find_class(parse("robot"), "R1Robot")
    assert find_method(robot, "start_state_reader")
    assert not {"stop", "close", "shutdown", "stop_state_reader"} & {n.name for n in robot.body if hasattr(n, "name")}


def test_unitree_no_shutdown_is_represented_not_hidden():
    loader = RecordingLoader(reader_robot_class())
    manager, adapter = unitree_manager(loader, dds=True)
    manager.load("unitree_r1")
    run(manager.start("unitree_r1"))
    assert run(manager.stop("unitree_r1")) == RuntimeState.RUNNING  # nothing pretends it stopped
    snap = manager.snapshot("unitree_r1")
    assert snap.releasable is False and "process-global" in snap.release_detail
    assert "Held until process exit" in snap.detail
    with pytest.raises(RuntimeNotReleasable):
        run(manager.release("unitree_r1"))
    assert manager.owner_robot_id == "unitree_r1" and adapter.runtime_loaded


def test_unitree_without_dds_can_be_released_before_reception():
    loader = RecordingLoader(reader_robot_class())
    manager, adapter = unitree_manager(loader, dds=False)
    manager.load("unitree_r1")
    assert manager.snapshot("unitree_r1").releasable is True
    run(manager.release("unitree_r1"))
    assert manager.owner_robot_id is None and not adapter.runtime_loaded
    assert manager.state("unitree_r1") == RuntimeState.UNLOADED


# ---- switching ------------------------------------------------------------------------------------


@pytest.fixture
def switch_app():
    """Booster owns the runtime; a test-only selectable second robot."""
    feed = FakeRosFeed()
    registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")])
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        yield client, feed


def test_switching_moves_selection_not_runtime_and_sends_nothing(switch_app):
    client, feed = switch_app
    manager = client.app.state.services.runtime_manager
    assert client.post("/api/robots/active/unitree_r1").json()["robot"]["id"] == "unitree_r1"
    assert feed.published == []  # no STOP or release sent on the switch
    assert manager.owner_robot_id == "booster_t2" and manager.state("booster_t2") == RuntimeState.RUNNING
    other = client.get("/api/robots/unitree_r1/runtime").json()
    assert other["selected"] and other["runtime_state"] == "UNLOADED" and not other["commands_enabled"]
    assert other["error"] is None and other["last_transition"] is None  # no load was even attempted
    runtime_log = [e.message for e in client.app.state.services.logs.query(limit=100) if e.subsystem == "runtime"]
    assert runtime_log[-1].startswith("Active robot: booster_t2 -> unitree_r1")
    assert not any(m.startswith("unitree_r1 runtime") for m in runtime_log)
    booster = client.get("/api/robots/booster_t2/runtime").json()
    assert not booster["selected"] and booster["command_block_code"] == "ROBOT_COMMAND_TARGET_MISMATCH"
    # A STOP addressed to the previous robot is refused, never redirected (G29 stays explicit).
    assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 409
    assert feed.published == []
    assert client.post("/api/robots/active/booster_t2").status_code == 200
    assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200


def test_switching_failure_keeps_the_previous_robot(switch_app, monkeypatch):
    client, feed = switch_app
    registry = client.app.state.services.registry

    def broken(robot_id):
        raise RuntimeError("registry write failed")

    monkeypatch.setattr(registry, "select", broken)
    response = client.post("/api/robots/active/unitree_r1")
    assert response.status_code == 503 and response.json()["detail"]["code"] == "ROBOT_UNAVAILABLE"
    assert registry.active().id == "booster_t2"
    assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200  # no switch left open
    assert "selection failed" in client.get("/api/robots/unitree_r1/runtime").json()["error"]


def test_commands_are_refused_while_switching(switch_app, monkeypatch):
    client, feed = switch_app
    registry = client.app.state.services.registry
    entered, release = threading.Event(), threading.Event()
    original = registry.select

    def held_select(robot_id):
        entered.set()
        assert release.wait(5)
        return original(robot_id)

    monkeypatch.setattr(registry, "select", held_select)
    switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",))
    switcher.start()
    assert entered.wait(5)
    try:
        for path, body in (("teleop/stop", None), ("teleop/cmd-vel", {"vx": 0.1}), ("motions/damping/request", {"mode": "dry_run"})):
            response = client.post(f"/api/robots/booster_t2/{path}", json=body)
            assert response.status_code == 503, path
            detail = response.json()["detail"]
            assert detail["code"] == "RUNTIME_UNAVAILABLE" and detail["details"]["reason"] == "switching", path
        assert client.post("/api/robots/active/booster_t2").status_code == 200  # no-op: still active
    finally:
        release.set()
        switcher.join()
    assert feed.published == []
    assert registry.active().id == "unitree_r1"


# ---- command isolation by lifecycle and connection --------------------------------------------------


def test_commands_are_refused_before_the_runtime_runs():
    feed = FakeRosFeed()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
    client = TestClient(app, **LOCAL)  # no lifespan: the runtime is LOADED, not RUNNING
    response = client.post("/api/robots/booster_t2/teleop/stop")
    assert response.status_code == 503
    assert response.json()["detail"]["details"] == {"reason": "runtime_state", "runtime_state": "LOADED"}
    assert feed.published == []


def _robot_topics_live(feed):
    for topic, data in (
        (SETTINGS.robot_topics.low_state, {**conv.low_state_to_dict(low_state()), "rx_rate_hz": 480.0}),
        (SETTINGS.robot_topics.robot_states, {"current_mode": 1, "current_body_control": 2, "current_actions": []}),
    ):
        feed.cache.put(topic, json.dumps(data))


def test_only_stop_passes_while_connecting(ros_client, ros_feed):
    _robot_topics_live(ros_feed)  # robot hop CONNECTED; the ROS hop is still discovering
    ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
    refused = ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1})
    assert refused.status_code == 503
    assert refused.json()["detail"]["details"] == {"reason": "connection", "connection_state": "CONNECTING"}
    assert ros_client.post("/api/robots/booster_t2/teleop/stop").status_code == 200
    assert ros_feed.published[0] == ("cmd_vel", 0.0, 0.0, 0.0)  # STOP only, nothing else


def test_booster_commands_unchanged_when_running_and_connected(ros_client, ros_feed):
    assert ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200
    assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]


# ---- isolation between robots -----------------------------------------------------------------


def test_unitree_reads_never_touch_the_booster_runtime(mock_client, monkeypatch):
    calls = []
    original = StatusService.snapshot
    monkeypatch.setattr(StatusService, "snapshot", lambda self: calls.append(1) or original(self))
    for url in ("/api/robots/unitree_r1/runtime", "/api/robots/unitree_r1/health", "/api/robots/unitree_r1/status"):
        assert mock_client.get(url).status_code == 200, url
    assert calls == []


def test_booster_requests_never_build_a_unitree_runtime():
    loader = RecordingLoader()
    registry = RobotRegistry([BoosterT2Adapter(), unitree(loader)])
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        for url in ("/api/robots/booster_t2/runtime", "/api/robots/booster_t2/health", "/api/health", "/api/status"):
            assert client.get(url).status_code == 200, url
        client.post("/api/robots/booster_t2/teleop/stop")
        client.post("/api/robots/active/booster_t2")
    assert loader.calls == []


def test_no_environment_setting_enables_physical_commands(monkeypatch):
    for name in ("DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_INITIALIZE_DDS"):
        monkeypatch.setenv(name, "eth9" if name.endswith("INTERFACE") else "true")
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    with TestClient(app, **LOCAL) as client:
        for robot_id in ("booster_t2", "unitree_r1"):
            assert client.get(f"/api/robots/{robot_id}/runtime").json()["physical_commands_enabled"] is False
        assert client.app.state.services.registry.adapter("unitree_r1").command_execution_enabled is False
        assert client.app.state.services.registry.adapter("unitree_r1").runtime_loaded is False
