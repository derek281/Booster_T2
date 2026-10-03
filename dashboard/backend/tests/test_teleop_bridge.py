"""Stage 14: teleop backend bridge.

Every teleop command goes through ``/api/robots/{robot_id}/teleop/...``:
explicit robot id -> RobotScope -> the robot's adapter -> its own teleop path
(Booster: the existing TeleopService). The deprecated ``/api/teleop/*``
aliases delegate to the same handlers. Guards (command target, Stage 10
lifecycle) and command semantics are unchanged.
"""

from __future__ import annotations

import ast
import threading
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.api import robot_scoped
from app.config.settings import Settings
from app.main import create_app
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.teleop_service import TeleopService
from app.robots.registry import RobotRegistry
from tests.conftest import LOCAL, FakeRosFeed, robot_variant
from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime, _post
from tests.test_runtime_manager import _robot_topics_live, unitree
from tests.unitree_contract import RecordingLoader

API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"

TELEOP = [
    ("cmd-vel", {"vx": 0.1}),
    ("deadman", {"held": True}),
    ("execute-request", {"requested": True}),
    ("stop", None),
]
MOTION = [c for c in TELEOP if c[0] != "stop"]
STOP_PUBLISHED = [("cmd_vel", 0.0, 0.0, 0.0), ("deadman", False), ("execute", False)]


def url(robot_id: str, command: str) -> str:
    return f"/api/robots/{robot_id}/teleop/{command}"


# ---- explicit robot id -------------------------------------------------------------------------


def test_explicit_booster_commands_reach_the_existing_booster_teleop_service(ros_client, ros_feed, monkeypatch):
    services = ros_client.app.state.services
    path = services.robots.teleop("booster_t2")
    assert isinstance(path, TeleopService)  # the existing Booster path, not a second implementation
    assert path is services.registry.adapter("booster_t2").paths.teleop
    calls = []
    for name in ("cmd_vel", "deadman", "execute_request", "stop"):
        original = getattr(TeleopService, name)
        monkeypatch.setattr(TeleopService, name, lambda self, *a, _n=name, _o=original: calls.append(_n) or _o(self, *a))

    for command, body in TELEOP:
        result = _post(ros_client, url("booster_t2", command), {**(body or {}), "request_id": f"op-{command}"})
        assert result.status_code == 200, command
        data = result.json()
        assert data["robot_id"] == "booster_t2" and data["request_id"] == f"op-{command}"
        assert data["execution_mode"] == "DRY_RUN" and data["forwarded"] is True
    assert calls == ["cmd_vel", "deadman", "execute_request", "stop"]
    assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED]


@pytest.mark.parametrize("command,body", TELEOP)
def test_active_is_never_a_command_target(ros_client, ros_feed, command, body):
    detail = _error(_post(ros_client, url("active", command), body), "EXPLICIT_ROBOT_REQUIRED")
    assert detail["details"] == {"robot_id": "active"}
    assert ros_feed.published == []
    assert ros_client.get("/api/robots/active/teleop/status").json()["robot_id"] == "booster_t2"  # reads may


@pytest.mark.parametrize("command,body", TELEOP)
def test_unknown_robot_is_a_common_404(ros_client, ros_feed, command, body):
    _error(_post(ros_client, url("robot_x", command), body), "ROBOT_NOT_FOUND")
    assert ros_feed.published == []


# ---- capability and integration ------------------------------------------------------------------


def test_unitree_teleop_is_integration_pending_without_building_a_runtime():
    loader = RecordingLoader()  # fails the test if R1Robot is loaded
    adapter = unitree(loader)
    feed = FakeRosFeed()
    with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client:
        for command, body in TELEOP:
            detail = _error(_post(client, url("unitree_r1", command), body), "ROBOT_INTEGRATION_PENDING")
            assert detail["robot_id"] == "unitree_r1"
            assert detail["details"] == {"capability": "teleop", "integration_state": "integration_pending"}
        _error(client.get("/api/robots/unitree_r1/teleop/status"), "ROBOT_INTEGRATION_PENDING")
        _no_unitree_runtime(client)
    assert loader.calls == [] and adapter.runtime_loaded is False
    assert feed.published == []  # never served by the Booster path


def test_unsupported_teleop_capability_is_a_common_501():
    feed = FakeRosFeed()
    with _client(feed, _available_unitree(teleop=False)) as client:
        for command, body in TELEOP:
            detail = _error(_post(client, url("unitree_r1", command), body), "CAPABILITY_UNSUPPORTED")
            assert detail["details"] == {"capability": "teleop"}
    assert feed.published == []


# ---- Stage 10 lifecycle guard (unchanged) --------------------------------------------------------


@pytest.mark.parametrize("command,body", MOTION)
def test_connecting_refuses_motion_but_passes_stop(ros_client, ros_feed, command, body):
    _robot_topics_live(ros_feed)  # robot hop live; the ROS graph is still being discovered
    ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
    detail = _error(_post(ros_client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
    assert detail["details"] == {"reason": "connection", "connection_state": "CONNECTING"}
    assert ros_feed.published == []
    assert ros_client.post(url("booster_t2", "stop")).status_code == 200
    assert ros_feed.published == STOP_PUBLISHED


def test_failed_runtime_refuses_every_teleop_command_including_stop():
    class BrokenFeed(FakeRosFeed):
        async def start(self):
            raise OSError("socket exploded")

    feed = BrokenFeed()
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False)
    with TestClient(app, **LOCAL) as client:
        for command, body in TELEOP:
            detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
            assert detail["details"] == {"reason": "runtime_state", "runtime_state": "FAILED"}
    assert feed.published == []


@pytest.fixture
def two_robots():
    """Booster owns the runtime; a test-only selectable Unitree without a teleop path."""
    feed = FakeRosFeed()
    registry = RobotRegistry([BoosterT2Adapter(), robot_variant("unitree_r1", integration_state="available")])
    app = create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        yield client, feed


def test_switching_refuses_teleop_commands(two_robots, monkeypatch):
    client, feed = two_robots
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
        for command, body in TELEOP:
            detail = _error(_post(client, url("booster_t2", command), body), "RUNTIME_UNAVAILABLE")
            assert detail["details"]["reason"] == "switching", command
    finally:
        release.set()
        switcher.join()
    assert feed.published == []


# ---- cross-robot isolation -----------------------------------------------------------------------


def test_a_request_for_one_robot_never_executes_on_another(two_robots):
    client, feed = two_robots
    assert client.post("/api/robots/active/unitree_r1").status_code == 200
    for command, body in TELEOP:
        # Built for Booster before the switch: refused, never redirected to the new robot.
        detail = _error(_post(client, url("booster_t2", command), body), "ROBOT_COMMAND_TARGET_MISMATCH")
        assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1"
        # Addressed to the new robot: it has no teleop path; the Booster path never serves it.
        response = _post(client, url("unitree_r1", command), body)
        _error(response, "CAPABILITY_UNAVAILABLE")
        assert "booster_t2" not in response.text
    assert feed.published == []
    assert client.post("/api/robots/active/booster_t2").status_code == 200
    assert client.post(url("booster_t2", "stop")).json()["robot_id"] == "booster_t2"


# ---- legacy aliases ------------------------------------------------------------------------------


def test_legacy_aliases_delegate_to_the_canonical_handlers(ros_client, ros_feed, monkeypatch):
    calls = []
    for name in ("robot_cmd_vel", "robot_deadman", "robot_execute_request", "robot_stop", "robot_teleop_status"):
        original = getattr(robot_scoped, name)
        monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a))

    for command, body in TELEOP:
        assert _post(ros_client, f"/api/teleop/{command}", body).json()["robot_id"] == "booster_t2"
    assert ros_client.get("/api/teleop/status").json()["robot_id"] == "booster_t2"
    assert calls == [
        ("robot_cmd_vel", "booster_t2"),
        ("robot_deadman", "booster_t2"),
        ("robot_execute_request", "booster_t2"),
        ("robot_stop", "booster_t2"),
        ("robot_teleop_status", "booster_t2"),
    ]
    assert ros_feed.published == [("cmd_vel", 0.1, 0.0, 0.0), ("deadman", True), ("execute", True), *STOP_PUBLISHED]


def test_legacy_alias_module_has_no_command_logic_of_its_own():
    tree = ast.parse((API_DIR / "teleop.py").read_text(encoding="utf-8"))
    handlers = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    assert len(handlers) == 5
    for handler in handlers:
        assert len(handler.body) == 1 and isinstance(handler.body[0], ast.Return), handler.name
        call = handler.body[0].value
        assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), handler.name
        assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", handler.name
    # No robot lookup or teleop path access outside the canonical handlers.
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"]


# ---- architecture --------------------------------------------------------------------------------

ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "TeleopService", "R1Robot", "RosManager")


@pytest.mark.parametrize("module", ["robot_scoped.py", "teleop.py"])
def test_teleop_routes_know_no_robot_implementation(module):
    tree = ast.parse((API_DIR / module).read_text(encoding="utf-8"))
    offenders = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = ([node.module or ""] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names]
            offenders += [f"{node.lineno}: imports {n}" for n in names
                          if n.startswith("app.robots") or any(s.lower() in n.lower() for s in ROBOT_SPECIFIC)]
        if isinstance(node, (ast.Name, ast.Attribute)):
            ident = node.id if isinstance(node, ast.Name) else node.attr
            offenders += [f"{node.lineno}: uses {ident}" for s in ROBOT_SPECIFIC if s.lower() in ident.lower()]
    assert offenders == []
