"""Stage 26: robot-neutral navigation state, robot-scoped commands through the Stage 21/22 guards."""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.navigation import NavigationSnapshot, NavigationState
from app.models.sensors import SensorOrigin, SensorState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed
from tests.navigation_fakes import FakeNavigationPath, NavigatingBooster
from tests.test_robot_state import T, full_cache
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"
GOAL = {"pose": {"frame": "map", "x": 1.0, "y": 2.0, "yaw": 0.5}}


def client(feed=None, navigation=None, unitree=None, live=True):
    feed = feed if feed is not None else (FakeRosFeed().robot_live() if live else FakeRosFeed())
    booster = NavigatingBooster(navigation) if navigation is not None else BoosterT2Adapter()
    registry = RobotRegistry([booster, unitree or UnitreeR1Adapter()])
    return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed


def nav(c, robot="booster_t2") -> NavigationSnapshot:
    r = c.get(f"/api/robots/{robot}/navigation")
    assert r.status_code == 200, r.text
    return NavigationSnapshot.model_validate(r.json())


def code(response):
    return response.status_code, response.json()["detail"]["code"]


# ---- no navigation interface (both robots today) ---------------------------------------------------


def test_booster_has_no_navigation_but_shows_its_odometry_pose():
    c, feed = client()
    feed.cache = full_cache()
    with c:
        snap = nav(c)
    assert (snap.supported, snap.available, snap.state, snap.capability) == (False, False, NavigationState.UNSUPPORTED, "unsupported")
    assert snap.pose.state == SensorState.LIVE and snap.pose.values.frame == "odom" and snap.pose.source == T.odometer
    assert (snap.pose.values.x, snap.pose.values.y, snap.pose.values.yaw) == (1.0, 2.0, 0.5)
    assert "not localization" in snap.pose.reason
    for s in (snap.map, snap.localization, snap.path):
        assert s.state == SensorState.UNSUPPORTED and s.values is None
    assert not snap.commands.goal.supported and not snap.commands.cancel.supported
    assert "teleop STOP is not a navigation stop" in snap.commands.cancel.detail


def test_stale_odometry_pose_is_stale():
    c, feed = client()
    feed.cache = full_cache(age_s=5.0)
    with c:
        snap = nav(c)
    assert snap.pose.state == SensorState.STALE and snap.pose.available and snap.pose.freshness.stale


def test_no_navigation_commands_and_no_teleop_fallback():
    c, feed = client()
    with c:
        assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED")
        for body in (None, {"goal_id": "x"}):
            r = c.post("/api/robots/booster_t2/navigation/cancel", json=body) if body else c.post("/api/robots/booster_t2/navigation/cancel")
            assert code(r) == (501, "CAPABILITY_UNSUPPORTED")
    assert feed.published == []  # navigation STOP never became a teleop STOP


def test_unitree_has_no_navigation_and_builds_nothing():
    factory = SpyFactory()
    c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory))
    with c:
        snap = nav(c, "unitree_r1")
        assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED} and snap.state == NavigationState.UNSUPPORTED
        assert code(c.post("/api/robots/unitree_r1/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED")
        assert code(c.post("/api/robots/unitree_r1/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED")
    assert factory.calls == 0 and feed.published == []


# ---- with a navigation interface (adapter double) -----------------------------------------------


def test_valid_simulated_pose_map_and_goal_state():
    fake = FakeNavigationPath()
    c, _ = client(navigation=fake)
    with c:
        snap = nav(c)
        assert snap.supported and snap.available and snap.state == NavigationState.IDLE and snap.origin == SensorOrigin.MOCK
        assert snap.pose.values.frame == "map" and snap.map.state == SensorState.LIVE and snap.path.state == SensorState.NO_DATA
        r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate", "request_id": "web-1"})
        assert r.status_code == 200 and r.json()["state"] == "ACCEPTED" and r.json()["robot_id"] == "booster_t2"
        snap = nav(c)
    assert snap.state == NavigationState.ACTIVE and snap.goal.request_id == "web-1" and snap.path.values.waypoints == 5


def test_map_unavailable_and_stale_pose_from_the_interface():
    c, _ = client(navigation=FakeNavigationPath(map_state=SensorState.UNAVAILABLE, pose_age_s=3.0))
    with c:
        snap = nav(c)
    assert snap.map.state == SensorState.UNAVAILABLE and snap.map.values is None and snap.map.reason
    assert snap.pose.state == SensorState.STALE and snap.pose.freshness.stale


def test_active_is_never_a_command_target():
    fake = FakeNavigationPath()
    c, _ = client(navigation=fake)
    with c:
        assert c.get("/api/robots/active/navigation").json()["robot_id"] == "booster_t2"  # reads may use it
        assert code(c.post("/api/robots/active/navigation/goal", json=GOAL)) == (400, "EXPLICIT_ROBOT_REQUIRED")
        assert code(c.post("/api/robots/active/navigation/cancel")) == (400, "EXPLICIT_ROBOT_REQUIRED")
    assert fake.goals == [] and fake.cancels == []


@pytest.mark.parametrize("body", [{"pose": {"frame": "map", "x": "nan", "y": 0}}, {"pose": {"frame": "", "x": 0, "y": 0}},
                                  {"pose": {"frame": "map", "x": 0}}, {**GOAL, "robot_id": "unitree_r1"}, {**GOAL, "mode": "teleop"}])
def test_invalid_goals_are_refused(body):
    fake = FakeNavigationPath()
    c, _ = client(navigation=fake)
    with c:
        assert c.post("/api/robots/booster_t2/navigation/goal", json=body).status_code == 422
    assert fake.goals == []


def test_offline_robot_movement_goal_blocked_software_allowed():
    fake = FakeNavigationPath()
    c, _ = client(navigation=fake, live=False)  # robot sends nothing: OFFLINE
    with c:
        r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"})
        assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline"
        assert c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "dry_run"}).status_code == 200  # software kind
        assert c.post("/api/robots/booster_t2/navigation/cancel").status_code == 200  # stop kind: any link state (Stage 21)
    assert [g.mode.value for g in fake.goals if g.state.value != "CANCELED"] == ["dry_run"]


def test_physical_navigation_is_refused_by_the_physical_policy():
    fake = FakeNavigationPath(modes=["dry_run", "simulate", "physical"])
    c, _ = client(navigation=fake)
    with c:
        r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"})
    assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "physical_execution_disabled"
    assert "hardware_accepted" in r.json()["detail"]["details"]["missing"]
    assert fake.goals == []


def test_simulation_only_when_the_robot_offers_a_software_path():
    fake = FakeNavigationPath(modes=["dry_run"])
    c, _ = client(navigation=fake)
    with c:
        r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"})
        assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered"
        ok = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)
    assert ok.json()["state"] == "VALIDATED" and ok.json()["backend"] == "validation" and len(fake.goals) == 1


def test_navigation_stop_is_capability_aware_and_never_teleop():
    fake = FakeNavigationPath(can_cancel=False)
    c, feed = client(navigation=fake)
    with c:
        c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"})
        assert code(c.post("/api/robots/booster_t2/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED")
    assert fake.cancels == [] and feed.published == []

    fake = FakeNavigationPath()
    c, feed = client(navigation=fake)
    with c:
        goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json()
        r = c.post("/api/robots/booster_t2/navigation/cancel", json={"goal_id": goal["goal_id"]})
    assert r.json()["state"] == "CANCELED" and fake.cancels == [goal["goal_id"]] and feed.published == []


# ---- cross-robot isolation --------------------------------------------------------------------------


def test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot():
    fake = FakeNavigationPath()
    c, _ = client(navigation=fake, unitree=None)
    with c:
        goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json()
        assert c.post("/api/robots/active/unitree_r1").status_code == 200
        assert fake.cancels == []  # switching sends no implicit cancel
        assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH")
        unitree = nav(c, "active")
        booster = nav(c, "booster_t2")
    assert unitree.robot_id == "unitree_r1" and unitree.goal is None and unitree.pose.values is None
    assert booster.goal.goal_id == goal["goal_id"] and booster.goal.robot_id == "booster_t2"
    assert "booster" not in json.dumps(unitree.model_dump(mode="json")).replace("booster_t2", "")  # no Booster data on Unitree


def test_a_result_naming_another_robot_is_refused():
    fake = FakeNavigationPath()
    fake.report_robot = "unitree_r1"
    c, _ = client(navigation=fake)
    with c:
        r = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)
    assert code(r) == (503, "CAPABILITY_UNAVAILABLE")


# ---- architecture ---------------------------------------------------------------------------------


def imported(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
        a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
    }


@pytest.mark.parametrize("module", ["models/navigation.py", "robots/navigation.py", "services/navigation_service.py"])
def test_common_navigation_code_is_robot_neutral_and_has_no_teleop(module):
    names = imported(APP / module)
    assert not {n for n in names if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "nav2", "unitree"))}
    assert "teleop" not in (APP / module).read_text().replace("teleop STOP", "").lower().replace("not the teleop", "")


def test_service_runs_the_guard_and_physical_policy_before_the_path():
    tree = ast.parse((APP / "services/navigation_service.py").read_text())
    for name, first, then in (("goal", "ensure_command_target", "goal"), ("cancel", "ensure_command_target", "cancel")):
        fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)
        calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call)]
        line = lambda attr: min(c.lineno for c in calls if (getattr(c.func, "attr", None) or getattr(c.func, "id", None)) == attr)  # noqa: E731
        assert line(first) < max(c.lineno for c in calls if getattr(c.func, "attr", None) == then and ast.unparse(c.func).startswith("path."))
    goal = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "goal"))
    assert "self._physical.require(" in goal and "command_kind(body.mode)" in goal
    cancel = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "cancel"))
    assert "CommandKind.STOP" in cancel


def test_no_navigation_controller_in_the_dashboard():
    words = ("planner", "path_follow", "local_planner", "slam", "pure_pursuit", "pid", "cmd_vel", "velocity_controller")
    for module in ("models/navigation.py", "robots/navigation.py", "services/navigation_service.py", "robots/booster_t2/navigation.py"):
        tree = ast.parse((APP / module).read_text())
        defined = {n.name.lower() for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        assert not {d for d in defined if any(w in d for w in words)}, module
        calls = {getattr(n.func, "attr", "") for n in ast.walk(tree) if isinstance(n, ast.Call)}
        assert not calls & {"cmd_vel", "publish_cmd_vel", "stop", "execute_command", "set_velocity", "move"}, module
