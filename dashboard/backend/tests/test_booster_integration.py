"""Stage 08 Booster T2 adapter integration.

Booster's dashboard runtime (feed, status, teleop, motions, ROS bridges) is
owned by ``BoosterT2Adapter`` and its package; the common backend reaches it
only through the adapter contract; it is attached once per app; ROS loads
only in ROS mode; and nothing of it can serve or be reached by Unitree R1.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import app.robots.booster_t2.adapter as booster_adapter_module
import app.robots.booster_t2.motion_service as motion_service_module
import app.robots.booster_t2.status_service as status_service_module
import app.robots.booster_t2.teleop_service as teleop_service_module
from app.config.settings import Settings
from app.main import create_app
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.paths import PATH_KEYS
from app.robots.unitree_r1 import UnitreeR1Adapter, UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry, robot_variant
from tests.unitree_contract import RecordingLoader

BACKEND = Path(__file__).resolve().parents[1]
APP_DIR = BACKEND / "app"
BOOSTER_PACKAGE = APP_DIR / "robots" / "booster_t2"

# Import blocker for the subprocess checks: ROS, ROS messages and vendor SDKs.
BLOCKER = '''
import importlib.abc, json, sys
BLOCKED = ("rclpy", "booster_interface", "geometry_msgs", "std_msgs", "booster_robotics_sdk", "unitree_sdk2py")
class Block(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0].startswith(BLOCKED):
            raise ImportError(f"blocked for this test: {name}")
        return None
sys.meta_path.insert(0, Block())
'''


def _run(script: str) -> dict:
    """Run a script in a fresh interpreter (clean sys.modules); it prints one JSON line."""
    env = {**os.environ, "PYTHONPATH": str(BACKEND), "DASHBOARD_MOCK_MODE": "true"}
    result = subprocess.run(
        [sys.executable, "-c", BLOCKER + script], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr[-3000:]
    return json.loads(result.stdout.strip().splitlines()[-1])


def _modules(tree: ast.AST) -> set[str]:
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module)
        elif isinstance(node, ast.Import):
            found.update(alias.name for alias in node.names)
    return found


class Spy:
    """Wraps one method of one path object and counts calls."""

    def __init__(self, monkeypatch, target, name):
        self.calls = 0
        original = getattr(target, name)

        def wrapper(*args, **kwargs):
            self.calls += 1
            return original(*args, **kwargs)

        monkeypatch.setattr(target, name, wrapper)


def _booster(client):
    return client.app.state.services.registry.adapter("booster_t2")


# ---- ownership: Booster lives in its package, common code is Booster-neutral ---------------------


def test_common_modules_do_not_import_the_booster_package():
    """Only the registry (composition of the adapter list) may name the Booster package."""
    offenders = []
    for path in sorted(APP_DIR.rglob("*.py")):
        if BOOSTER_PACKAGE in path.parents or path == APP_DIR / "robots" / "registry.py":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        if any(m.startswith("app.robots.booster_t2") for m in _modules(tree)):
            offenders.append(path.relative_to(APP_DIR).as_posix())
    assert offenders == []


def test_booster_and_unitree_packages_do_not_import_each_other():
    for path in sorted(BOOSTER_PACKAGE.rglob("*.py")):
        imported = _modules(ast.parse(path.read_text(encoding="utf-8")))
        assert not any(m.startswith(("app.robots.unitree_r1", "unitree")) for m in imported), path
    for path in sorted((APP_DIR / "robots" / "unitree_r1").rglob("*.py")):
        unitree = _modules(ast.parse(path.read_text(encoding="utf-8")))
        assert not any(m.startswith("app.robots.booster_t2") for m in unitree), path


def test_booster_paths_are_booster_services_that_name_booster(ros_client):
    paths = _booster(ros_client).paths
    assert isinstance(paths.telemetry, status_service_module.StatusService)
    assert isinstance(paths.teleop, teleop_service_module.TeleopService)
    assert isinstance(paths.motions, motion_service_module.MotionService)
    assert ros_client.app.state.services.runtime_manager.owner_robot_id == "booster_t2"
    assert paths.runtime is not None
    for key in PATH_KEYS:
        if key == "navigation":  # Stage 26: Booster has no navigation interface
            assert paths.get(key) is None
            continue
        assert paths.get(key).robot_id == "booster_t2"
    # The typed members the Stage 06 API uses.
    for name in ("snapshot", "ai_state", "source"):
        assert hasattr(paths.telemetry, name)
    for name in ("cmd_vel", "deadman", "execute_request", "stop", "enforce_deadman_lease"):
        assert callable(getattr(paths.teleop, name))
    for name in ("catalog", "log", "request"):
        assert callable(getattr(paths.motions, name))


def test_every_supported_path_capability_has_a_booster_path(ros_client):
    booster = _booster(ros_client)
    for key in PATH_KEYS:
        supported = booster.capability_support(key) != "unsupported"
        assert supported is booster.availability(key).available, key


# ---- one attachment per app ----------------------------------------------------------------------


def test_one_booster_attachment_feed_and_service_set_per_app(monkeypatch):
    counts = {"attach": 0, "feed": 0, "StatusService": 0, "TeleopService": 0, "MotionService": 0, "unitree_attach": 0}

    def counting(key, original):
        def wrapper(*args, **kwargs):
            counts[key] += 1
            return original(*args, **kwargs)
        return wrapper

    monkeypatch.setattr(BoosterT2Adapter, "attach", counting("attach", BoosterT2Adapter.attach))
    monkeypatch.setattr(UnitreeR1Adapter, "attach", counting("unitree_attach", UnitreeR1Adapter.attach))
    monkeypatch.setattr(booster_adapter_module, "create_booster_feed", counting("feed", booster_adapter_module.create_booster_feed))
    for module, name in ((status_service_module, "StatusService"), (teleop_service_module, "TeleopService"),
                         (motion_service_module, "MotionService")):
        monkeypatch.setattr(module, name, counting(name, getattr(module, name)))

    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
    with TestClient(app, **LOCAL) as client:
        for url in ("/api/status", "/api/robots/booster_t2/telemetry", "/api/robots/booster_t2/status",
                    "/api/motions/catalog", "/api/ai/state", "/api/health", "/api/config"):
            assert client.get(url).status_code == 200, url
        assert client.post("/api/robots/booster_t2/teleop/stop").status_code == 200
    assert counts == {"attach": 1, "feed": 1, "StatusService": 1, "TeleopService": 1, "MotionService": 1, "unitree_attach": 0}


class CountingFeed(FakeRosFeed):
    def __init__(self):
        super().__init__()
        self.starts = self.stops = 0

    async def start(self):
        self.starts += 1

    async def stop(self):
        self.stops += 1


def test_lifespan_starts_and_stops_the_attached_runtime_once():
    feed = CountingFeed()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
    assert (feed.starts, feed.stops) == (0, 0)  # building the app starts nothing
    with TestClient(app, **LOCAL) as client:
        client.get("/api/health")
        assert (feed.starts, feed.stops) == (1, 0)
    assert (feed.starts, feed.stops) == (1, 1)


def test_booster_attach_leaves_unitree_untouched():
    loader = RecordingLoader()  # configured interface, spied loader: nothing may be built
    unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(
        config=UnitreeR1RuntimeConfig(network_interface="r1test0", initialize_dds=True), robot_class_loader=loader))
    registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree])
    app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        client.get("/api/robots/unitree_r1/status")
        client.post("/api/robots/unitree_r1/teleop/stop")
    assert loader.calls == [] and unitree.runtime_loaded is False and unitree.paths.runtime is None
    assert unitree.command_execution_enabled is False


# ---- cross-robot isolation (Stage 08 step 17) ---------------------------------------------------


def test_telemetry_reaches_only_the_booster_path(ros_client, monkeypatch):
    spy = Spy(monkeypatch, _booster(ros_client).paths.telemetry, "snapshot")
    assert ros_client.get("/api/robots/booster_t2/telemetry").json()["robot_id"] == "booster_t2"
    assert spy.calls == 1
    assert ros_client.get("/api/robots/unitree_r1/telemetry").status_code == 409
    assert spy.calls == 1  # Booster path not called for Unitree


def test_teleop_reaches_only_the_booster_path(live_ros_client, ros_feed, monkeypatch):
    spy = Spy(monkeypatch, _booster(live_ros_client).paths.teleop, "cmd_vel")
    assert live_ros_client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1}).status_code == 200
    assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]
    for suffix, body in (("cmd-vel", {"vx": 0.1}), ("deadman", {"held": True}), ("execute-request", {"requested": True})):
        assert live_ros_client.post(f"/api/robots/unitree_r1/teleop/{suffix}", json=body).status_code == 409
    assert live_ros_client.post("/api/robots/unitree_r1/teleop/stop").status_code == 409
    assert spy.calls == 1 and ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0)]  # Booster publisher unchanged


def test_motion_requests_reach_only_the_booster_path(ros_client, monkeypatch):
    spy = Spy(monkeypatch, _booster(ros_client).paths.motions, "request")
    record = ros_client.post("/api/robots/booster_t2/motions/wave_hand/request").json()
    assert spy.calls == 1 and record["robot_id"] == "booster_t2"
    log = ros_client.get("/api/robots/booster_t2/motions/log").json()
    assert ros_client.post("/api/robots/unitree_r1/motions/wave_hand/request").status_code == 409
    assert spy.calls == 1
    assert ros_client.get("/api/robots/booster_t2/motions/log").json() == log  # Booster motion log unchanged


def test_booster_paths_cannot_be_reused_by_unitree(monkeypatch):
    """Even if a bug handed Booster's paths to an integrated Unitree adapter, they stay refused."""
    unitree = robot_variant("unitree_r1", integration_state="available")
    registry = FixedActiveRegistry("booster_t2", adapters=[BoosterT2Adapter(), unitree])
    feed = FakeRosFeed()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        booster_paths = _booster(client).paths
        unitree._paths = booster_paths
        spy = Spy(monkeypatch, booster_paths.telemetry, "snapshot")
        for key in PATH_KEYS:
            unsupported = unitree.capability_support(key) == "unsupported"
            assert unitree.availability(key).error_code == ("CAPABILITY_UNSUPPORTED" if unsupported else "CAPABILITY_UNAVAILABLE")
        assert client.get("/api/robots/unitree_r1/telemetry").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
        assert client.post("/api/robots/unitree_r1/teleop/stop").json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
        assert spy.calls == 0
    assert feed.published == []


# ---- legacy and canonical routes share one adapter path ---------------------------------------


@pytest.mark.parametrize(
    "path_key,method,legacy,canonical,body",
    [
        ("telemetry", "snapshot", ("GET", "/api/status"), ("GET", "/api/robots/booster_t2/telemetry"), None),
        ("telemetry", "ai_state", ("GET", "/api/ai/state"), None, None),
        ("teleop", "stop", ("POST", "/api/teleop/stop"), ("POST", "/api/robots/booster_t2/teleop/stop"), None),
        ("teleop", "cmd_vel", ("POST", "/api/teleop/cmd-vel"), ("POST", "/api/robots/booster_t2/teleop/cmd-vel"), {"vx": 0.1}),
        ("motions", "catalog", ("GET", "/api/motions/catalog"), ("GET", "/api/robots/booster_t2/motions/catalog"), None),
        ("motions", "request", ("POST", "/api/motions/wave_hand/request"), ("POST", "/api/robots/booster_t2/motions/wave_hand/request"), None),
    ],
)
def test_legacy_and_canonical_routes_call_the_same_booster_path(live_ros_client, monkeypatch, path_key, method, legacy, canonical, body):
    spy = Spy(monkeypatch, _booster(live_ros_client).paths.get(path_key), method)
    for route in (legacy, canonical):
        if route is None:
            continue
        before = spy.calls
        assert live_ros_client.request(route[0], route[1], json=body).status_code == 200, route
        assert spy.calls == before + 1, route


def test_ai_state_and_config_come_through_the_adapter(ros_client):
    booster = _booster(ros_client)
    assert ros_client.get("/api/ai/state").json() == booster.paths.telemetry.ai_state(100).model_dump(mode="json")
    execution = ros_client.get("/api/config").json()["execution"]
    catalog = booster.paths.motions.catalog()
    assert execution == {
        "physical_execution_enabled": False,
        "motion_execution_path": catalog.execution.software_execution,
        "detail": catalog.execution.detail,
    }


# ---- ROS laziness and hardware independence (fresh interpreters) ------------------------------


def test_metadata_and_capability_reads_load_no_booster_runtime_module():
    loaded = _run('''
from app.robots.registry import RobotRegistry
registry = RobotRegistry()
for robot_id in ("booster_t2", "unitree_r1"):
    adapter = registry.adapter(robot_id)
    adapter.descriptor, adapter.capabilities(), adapter.runtime_status()
    [adapter.availability(key) for key in ("telemetry", "teleop", "motions")]
print(json.dumps(sorted(m for m in sys.modules if m.startswith(("app.robots.booster_t2", "unitree", "rclpy")))))
''')
    assert loaded == ["app.robots.booster_t2", "app.robots.booster_t2.adapter"]


def test_mock_mode_runs_without_ros():
    result = _run('''
from fastapi.testclient import TestClient
from app.config.settings import Settings
from app.main import create_app
app = create_app(Settings(mock_mode=True, mock_scenario="idle"), run_background=False)
with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
    codes = [c.get(u).status_code for u in ("/api/health", "/api/robots/booster_t2/telemetry", "/api/ai/state")]
    codes.append(c.post("/api/robots/booster_t2/teleop/stop").status_code)
print(json.dumps({"codes": codes, "modules": sorted(m for m in sys.modules if m.startswith(("rclpy", "app.robots.booster_t2.ros.")))}))
''')
    assert result["codes"] == [200, 200, 200, 200]
    # Only the plain-Python cache and converters; no ROS manager, bridge or rclpy.
    assert set(result["modules"]) <= {"app.robots.booster_t2.ros.topic_cache", "app.robots.booster_t2.ros.robot_msg_convert"}


def test_ros_mode_without_rclpy_degrades_to_common_errors():
    result = _run('''
from fastapi.testclient import TestClient
from app.config.settings import Settings
from app.main import create_app
app = create_app(Settings(mock_mode=False), run_background=False)
with TestClient(app, base_url="http://127.0.0.1:8000", client=("127.0.0.1", 50000)) as c:
    health = c.get("/api/health").json()
    stop = c.post("/api/robots/booster_t2/teleop/stop")
    status = c.get("/api/robots/booster_t2/status").json()
print(json.dumps({"health": health, "stop": [stop.status_code, stop.json()], "status": status}))
''')
    assert result["health"]["status"] == "ok" and result["health"]["mode"] == "ROS"
    assert result["health"]["ros_link"] == "ERROR"
    code, body = result["stop"]
    assert code == 503 and body["detail"]["code"] == "RUNTIME_UNAVAILABLE" and body["detail"]["robot_id"] == "booster_t2"
    assert set(body["detail"]) == {"code", "message", "robot_id", "retryable", "details"}
    assert result["status"]["execution_mode"] == "DRY_RUN"
    assert result["status"]["runtime"]["physical_commands_enabled"] is False
