"""Stage 15: robot-scoped motions.

Motion reads and requests go through ``/api/robots/{robot_id}/motions/...``:
robot id -> RobotScope -> the robot's adapter -> its own motion path (Booster:
the existing MotionService, dry-run only). The deprecated ``/api/motions/*``
aliases delegate to the same handlers. Guards and motion semantics unchanged.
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
from app.robots.booster_t2.motion_service import MotionService
from app.robots.registry import RobotRegistry
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime
from tests.test_runtime_manager import _robot_topics_live, unitree
from tests.unitree_contract import RecordingLoader

API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"
ACTION = "wave_hand"  # a T2-supported built-in action (dry run only)
READS = ("catalog", "log")


def url(robot_id: str, suffix: str) -> str:
    return f"/api/robots/{robot_id}/motions/{suffix}"


def request(client, robot_id: str, action: str = ACTION, body: dict | None = None):
    return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"})


# ---- explicit robot id -------------------------------------------------------------------------


def test_booster_catalog_comes_from_its_adapter_motion_path(ros_client):
    services = ros_client.app.state.services
    path = services.robots.motions("booster_t2")
    assert isinstance(path, MotionService)  # the existing Booster path, not a second implementation
    assert path is services.registry.adapter("booster_t2").paths.motions
    body = ros_client.get(url("booster_t2", "catalog")).json()
    assert body == path.catalog().model_dump(mode="json")
    assert body["robot_id"] == "booster_t2" and body["execution"]["physical_execution"] is False
    assert {a["id"] for a in body["actions"]} >= {ACTION}


def test_explicit_booster_request_reaches_the_existing_motion_service(ros_client, ros_feed, monkeypatch):
    calls = []
    original = MotionService.request
    monkeypatch.setattr(MotionService, "request", lambda self, *a, **k: calls.append((a, k)) or original(self, *a, **k))
    record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-15"}).json()
    assert calls and calls[0][0][0] == ACTION
    assert record["robot_id"] == "booster_t2" and record["request_id"] == "op-15"
    assert record["state"] == "VALIDATED" and record["execution_mode"] == "DRY_RUN"
    assert record["message"] == "Validated only. Nothing was sent to the robot."
    assert ros_client.get(url("booster_t2", "log")).json()[0]["seq"] == record["seq"]
    assert ros_feed.published == []  # a dry run publishes nothing


def test_active_is_never_a_motion_command_target(ros_client):
    detail = _error(request(ros_client, "active"), "EXPLICIT_ROBOT_REQUIRED")
    assert detail["details"] == {"robot_id": "active"}
    assert ros_client.get(url("booster_t2", "log")).json() == []
    for suffix in READS:  # reads may name the selected robot (Stage 06)
        assert ros_client.get(url("active", suffix)).status_code == 200
    assert ros_client.get(url("active", "catalog")).json()["robot_id"] == "booster_t2"


def test_unknown_robot_is_a_common_404(ros_client):
    for suffix in READS:
        _error(ros_client.get(url("robot_x", suffix)), "ROBOT_NOT_FOUND")
    _error(request(ros_client, "robot_x"), "ROBOT_NOT_FOUND")


def test_unknown_motion_and_execute_keep_their_errors_on_both_routes(live_ros_client):
    canonical = _error(request(live_ros_client, "booster_t2", "backflip"), "NOT_FOUND")
    legacy = _error(live_ros_client.post("/api/motions/backflip/request", json={"mode": "dry_run"}), "NOT_FOUND")
    assert canonical == legacy and canonical["details"] == {"action_id": "backflip"}
    _error(request(live_ros_client, "booster_t2", body={"mode": "physical"}), "COMMAND_DISABLED")
    _error(request(live_ros_client, "booster_t2", body={"mode": "fly"}), "INVALID_REQUEST")
    assert live_ros_client.get(url("booster_t2", "log")).json() == []


# ---- capability and integration ------------------------------------------------------------------


def test_unitree_motions_are_its_own_without_building_a_runtime():
    """Stage 19: the Unitree catalog comes from its own path; nothing of Booster's, no runtime."""
    loader = RecordingLoader()  # fails the test if R1Robot is loaded
    adapter = unitree(loader)
    feed = FakeRosFeed()
    with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client:
        catalog = client.get(url("unitree_r1", "catalog")).json()
        assert catalog["robot_id"] == "unitree_r1" and "wave_hand" not in {a["id"] for a in catalog["actions"]}
        assert client.get(url("unitree_r1", "log")).json() == []
        detail = _error(request(client, "unitree_r1", "stance"), "ROBOT_COMMAND_TARGET_MISMATCH")
        assert detail["robot_id"] == "unitree_r1"
        _no_unitree_runtime(client)
        assert client.get(url("booster_t2", "log")).json() == []  # never served by the Booster path
    assert loader.calls == [] and adapter.runtime_loaded is False


def test_unsupported_motions_capability_is_a_common_501():
    with _client(FakeRosFeed(), _available_unitree(motions=False)) as client:
        for response in (client.get(url("unitree_r1", "catalog")), request(client, "unitree_r1")):
            assert _error(response, "CAPABILITY_UNSUPPORTED")["details"] == {"capability": "motions"}


# ---- Stage 10 lifecycle guard (unchanged) --------------------------------------------------------


def test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads(ros_client, ros_feed):
    """Stage 21: a dry run is software-only; the robot link does not decide it."""
    _robot_topics_live(ros_feed)
    ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
    detail = _error(request(ros_client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
    assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
    assert request(ros_client, "booster_t2").json()["state"] == "VALIDATED"
    assert ros_client.get(url("booster_t2", "catalog")).status_code == 200
    assert [r["mode"] for r in ros_client.get(url("booster_t2", "log")).json()] == ["dry_run"]  # physical left no record


def test_failed_runtime_refuses_physical_requests_not_dry_runs():
    class BrokenFeed(FakeRosFeed):
        async def start(self):
            raise OSError("socket exploded")

    app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
    with TestClient(app, **LOCAL) as client:
        detail = _error(request(client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
        assert detail["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"}
        assert request(client, "booster_t2").json()["state"] == "VALIDATED"  # Stage 21: a dry run needs no runtime


def test_switching_refuses_motion_requests(two_robots, monkeypatch):
    client, _ = two_robots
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
        detail = _error(request(client, "booster_t2"), "RUNTIME_UNAVAILABLE")
        assert detail["details"]["reason"] == "switching"
    finally:
        release.set()
        switcher.join()
    assert client.get(url("booster_t2", "log")).json() == []


# ---- cross-robot isolation -----------------------------------------------------------------------


def test_a_motion_request_for_one_robot_never_runs_on_another(two_robots):
    client, _ = two_robots
    assert client.post("/api/robots/active/unitree_r1").status_code == 200
    # Built for Booster before the switch: refused, never redirected to the new robot.
    detail = _error(request(client, "booster_t2"), "ROBOT_COMMAND_TARGET_MISMATCH")
    assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1"
    # Addressed to the new robot: it has no motion path; the Booster catalog never serves it.
    for response in (request(client, "unitree_r1"), client.get(url("unitree_r1", "catalog"))):
        _error(response, "CAPABILITY_UNAVAILABLE")
        assert "booster_t2" not in response.text and ACTION not in response.text
    assert client.get(url("booster_t2", "log")).json() == []
    assert client.post("/api/robots/active/booster_t2").status_code == 200
    assert request(client, "booster_t2").json()["robot_id"] == "booster_t2"


# ---- legacy aliases ------------------------------------------------------------------------------


def test_legacy_aliases_delegate_to_the_canonical_handlers(ros_client, monkeypatch):
    calls = []
    for name in ("robot_motion_catalog", "robot_motion_request", "robot_motion_log"):
        original = getattr(robot_scoped, name)
        monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a))

    assert ros_client.get("/api/motions/catalog").json()["robot_id"] == "booster_t2"
    record = ros_client.post(f"/api/motions/{ACTION}/request", json={"request_id": "legacy-1"}).json()
    assert record["robot_id"] == "booster_t2" and record["request_id"] == "legacy-1"
    assert ros_client.post(f"/api/motions/{ACTION}/request").json()["state"] == "VALIDATED"  # body optional
    assert [r["seq"] for r in ros_client.get("/api/motions/log?limit=1").json()] == [2]
    assert calls == [
        ("robot_motion_catalog", "booster_t2"),
        ("robot_motion_request", "booster_t2"),
        ("robot_motion_request", "booster_t2"),
        ("robot_motion_log", "booster_t2"),
    ]


@pytest.mark.parametrize("module,handlers", [("motions.py", 3), ("teleop.py", 5)])
def test_legacy_alias_modules_have_no_logic_of_their_own(module, handlers):
    tree = ast.parse((API_DIR / module).read_text(encoding="utf-8"))
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    assert len(functions) == handlers
    for fn in functions:
        assert len(fn.body) == 1 and isinstance(fn.body[0], ast.Return), fn.name
        call = fn.body[0].value
        assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), fn.name
        assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", fn.name
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"]


# ---- architecture --------------------------------------------------------------------------------

ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "MotionService", "R1Robot", "R1Command")


@pytest.mark.parametrize("module", ["robot_scoped.py", "motions.py"])
def test_motion_routes_know_no_robot_implementation(module):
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
