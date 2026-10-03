"""Stage 24: robot-neutral safety status — observation and policy presentation only."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config.settings import Settings
from app.main import create_app
from app.models.safety import FactSource, FactStatus, SafetyFact, SafetySnapshot
from app.models.status import Link, LinkState
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
from tests.test_robot_state import T, full_cache
from tests.test_sensors import loaded_unitree

APP = Path(__file__).resolve().parents[1] / "app"


def safety(client, robot="booster_t2") -> SafetySnapshot:
    r = client.get(f"/api/robots/{robot}/safety")
    assert r.status_code == 200, r.text
    return SafetySnapshot.model_validate(r.json())


def fact(snap: SafetySnapshot, key: str) -> SafetyFact:
    return next(f for f in snap.facts() if f.key == key)


def client_for(feed=None, registry=None, settings=None):
    settings = settings or Settings(mock_mode=feed is None)
    return TestClient(create_app(settings, feed=feed, run_background=False, registry=registry), **LOCAL)


def unitree_with_session(**status):
    """A Unitree adapter with an R1 runtime loaded (contract stand-in) reporting this command status."""
    adapter = loaded_unitree()
    session = {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "damp",
               "last_command": None, "last_result": None, "last_error": None, **status}
    adapter._runtime.get_command_status = lambda: dict(session)
    return adapter


# ---- model -----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "fields",
    [
        {"source": FactSource.UNAVAILABLE, "status": FactStatus.OK},  # unknown shown as fine
        {"source": FactSource.UNAVAILABLE, "status": FactStatus.MET},
        {"source": FactSource.ROBOT, "status": FactStatus.UNKNOWN},
        {"source": FactSource.UNAVAILABLE, "status": FactStatus.UNKNOWN, "value": "armed"},
    ],
)
def test_unknown_cannot_be_presented_as_known(fields):
    with pytest.raises(ValidationError):
        SafetyFact(key="x", label="X", **fields)


def test_there_is_no_combined_safe_value(mock_client):
    body = mock_client.get("/api/robots/booster_t2/safety").json()
    text = json.dumps(body).lower()
    assert '"safe"' not in text and '"is_safe"' not in text and '"overall"' not in text
    assert body["observation_only"] is True and "not a safety system" in body["summary"]["statement"]
    assert set(body["summary"]) == {"movement_commands", "stop_command", "physical_execution", "hardware_acceptance",
                                    "unknown_facts", "warnings", "faults", "statement"}


# ---- link states (Stage 21 permissions presented, not changed) ----------------------------------


def test_connected_booster():
    with client_for(FakeRosFeed().robot_live()) as c:
        snap = safety(c)
    assert fact(snap, "connection").status == FactStatus.OK and fact(snap, "connection").source == FactSource.RUNTIME
    assert snap.summary.movement_commands == FactStatus.ALLOWED and fact(snap, "command_movement").source == FactSource.POLICY
    assert snap.summary.physical_execution == FactStatus.DENIED  # connected and running: still denied


def test_offline_booster():
    with client_for(FakeRosFeed()) as c:
        snap = safety(c)
    assert (fact(snap, "connection").value, fact(snap, "connection").status) == ("OFFLINE", FactStatus.WARNING)
    movement = fact(snap, "command_movement")
    assert movement.status == FactStatus.DENIED and movement.value == "robot_offline"
    assert snap.summary.stop_command == FactStatus.ALLOWED  # Stage 21 STOP rule unchanged
    assert fact(snap, "link_connected").status == FactStatus.NOT_MET


def test_stale_booster():
    feed = FakeRosFeed()
    feed.cache = full_cache(age_s=5.0)
    with client_for(feed) as c:
        snap = safety(c)
    assert fact(snap, "connection").value == "STALE" and fact(snap, "connection").status == FactStatus.WARNING
    assert fact(snap, "telemetry").value == "STALE" and fact(snap, "telemetry").status == FactStatus.WARNING
    assert fact(snap, "command_movement").value == "telemetry_stale"
    # The stale link is not known to be connected: not evaluated, never shown met.
    assert fact(snap, "telemetry_fresh").status == FactStatus.NOT_MET
    assert fact(snap, "link_connected").status == FactStatus.UNKNOWN


def test_error_booster():
    feed = FakeRosFeed().robot_live()
    feed.link = Link(state=LinkState.ERROR, detail="rclpy init failed")
    with client_for(feed) as c:
        snap = safety(c)
    assert fact(snap, "connection").status == FactStatus.FAULT and snap.summary.faults >= 1
    assert fact(snap, "command_movement").value == "connection_error"


def test_fallen_robot_is_a_reported_fault():
    feed = FakeRosFeed().robot_live()
    feed.cache.put(T.fall_down, json.dumps({"fall_down_state": 2, "is_recovery_available": True}))
    with client_for(feed) as c:
        snap = safety(c)
    fall = fact(snap, "fall_state")
    assert (fall.source, fall.status, fall.value) == (FactSource.ROBOT, FactStatus.FAULT, "HAS_FALLEN")
    assert snap.summary.faults >= 1


def test_booster_reports_only_existing_facts_and_marks_mock(mock_client):
    snap = safety(mock_client)
    keys = {f.key for f in snap.robot_reported}
    assert {"fall_state", "robot_mode", "teleop_stop_required", "teleop_watchdog", "application_state"} <= keys
    assert not any(re.search(r"e.?stop|emergency|joint.?limit", k) for k in keys)  # no invented authority
    assert all(f.simulated and f.detail.startswith("Simulated") for f in snap.robot_reported if f.source == FactSource.ROBOT)


def test_booster_without_robot_reports_is_unknown():
    with client_for(FakeRosFeed()) as c:
        snap = safety(c)
    for key in ("fall_state", "robot_mode", "teleop_core", "application_state"):
        f = fact(snap, key)
        assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None), key
    assert snap.summary.unknown_facts >= 4


# ---- physical policy and acceptance (Stage 22 presented, not changed) -----------------------------


@pytest.mark.parametrize("robot", ["booster_t2", "unitree_r1"])
def test_physical_denied_and_hardware_not_accepted(mock_client, robot):
    snap = safety(mock_client, robot)
    assert snap.physical_execution.status == FactStatus.DENIED and snap.physical_execution.source == FactSource.POLICY
    acc = snap.hardware_acceptance
    assert (acc.source, acc.status, acc.value) == (FactSource.POLICY, FactStatus.NOT_MET, "NOT_ACCEPTED")
    assert "not changeable" in acc.detail
    assert fact(snap, "policy_enabled").status == FactStatus.NOT_MET


def test_unitree_without_runtime_keeps_unknowns_unknown(mock_client):
    snap = safety(mock_client, "unitree_r1")
    for key in ("initialized", "armed"):
        f = fact(snap, key)
        assert (f.source, f.status, f.value) == (FactSource.UNAVAILABLE, FactStatus.UNKNOWN, None)
    assert (fact(snap, "commands_enabled").source, fact(snap, "commands_enabled").status) == (FactSource.POLICY, FactStatus.NOT_MET)
    assert fact(snap, "dds_owned").status == FactStatus.NOT_MET
    # The guard refused at the runtime: the link checks after it were not evaluated.
    assert fact(snap, "runtime_ready").status == FactStatus.NOT_MET
    assert fact(snap, "link_connected").status == FactStatus.UNKNOWN and fact(snap, "telemetry_fresh").status == FactStatus.UNKNOWN
    assert fact(snap, "robot_safety_state").status == FactStatus.UNKNOWN
    assert fact(snap, "telemetry").status == FactStatus.UNKNOWN


@pytest.mark.parametrize("initialized,armed", [(False, False), (True, False)])
def test_unitree_uninitialized_or_unarmed_is_never_ready(initialized, armed):
    adapter = unitree_with_session(initialized=initialized, armed=armed)
    with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c:
        snap = safety(c, "unitree_r1")
    assert fact(snap, "initialized").status == (FactStatus.MET if initialized else FactStatus.NOT_MET)
    assert fact(snap, "armed").status == FactStatus.NOT_MET and fact(snap, "armed").source == FactSource.RUNTIME
    assert fact(snap, "robot_prerequisites_met").status == FactStatus.NOT_MET
    assert snap.physical_execution.status == FactStatus.DENIED
    assert fact(snap, "r1_posture").value == "damp" and "not physically confirmed" in fact(snap, "r1_posture").detail


def test_unitree_session_error_is_a_warning():
    adapter = unitree_with_session(last_error="RPC timeout", last_command="stance")
    with client_for(registry=RobotRegistry([BoosterT2Adapter(), adapter])) as c:
        snap = safety(c, "unitree_r1")
    assert fact(snap, "r1_last_error").status == FactStatus.WARNING and snap.summary.warnings >= 1


# ---- hazardous actions --------------------------------------------------------------------------


def test_hazardous_actions_stay_protected(mock_client):
    booster = {h.action_id: h for h in safety(mock_client).hazardous_actions}
    unitree = {h.action_id: h for h in safety(mock_client, "unitree_r1").hazardous_actions}
    for actions, protected in ((booster, {"mode_damping", "lie_down"}), (unitree, {"zero_torque", "damp", "stand_to_lie"})):
        assert {a for a, h in actions.items() if h.protected} == protected
        for a in protected:
            assert actions[a].modes == ["dry_run"] and actions[a].detail.startswith("Protected")
    for robot, action in (("booster_t2", "mode_damping"), ("unitree_r1", "zero_torque")):
        if robot == "unitree_r1":
            mock_client.post("/api/robots/active/unitree_r1")
        for mode in ("simulate", "physical"):
            r = mock_client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode})
            assert r.status_code >= 400, (robot, action, mode)


def test_catalog_protection_flag_matches_the_robots_classification(mock_client):
    for robot in ("booster_t2", "unitree_r1"):
        for a in mock_client.get(f"/api/robots/{robot}/motions/catalog").json()["actions"]:
            assert a["protected"] == (a["mode_detail"] or "").startswith("Protected"), a["id"]


# ---- no bypass, STOP wording ------------------------------------------------------------------------


def test_safety_is_read_only_and_nothing_enables_hardware(mock_client):
    for method in ("post", "put", "patch", "delete"):
        assert getattr(mock_client, method)("/api/robots/booster_t2/safety").status_code == 405
    # Every API operation (OpenAPI: included routers are nested, app.routes does not list them).
    operations = {(path, method.upper()) for path, item in mock_client.app.openapi()["paths"].items() for method in item}
    assert ("/api/robots/{robot_id}/safety", "GET") in operations  # the scan sees the API
    writes = sorted(
        (path, method) for path, method in operations
        if method != "GET" and re.search(r"safety|accept|arm|physical|policy|enable|bypass", path)
    )
    assert writes == []


def test_stop_is_teleop_stop_never_an_emergency_stop(mock_client):
    for robot in ("booster_t2", "unitree_r1"):
        snap = safety(mock_client, robot)
        assert snap.stop.label == "STOP semantics" and snap.stop.value == "teleop stop" and snap.stop.status == FactStatus.INFO
        assert "not an emergency stop" in snap.stop.detail
        text = mock_client.get(f"/api/robots/{robot}/safety").text
        assert not re.search(r"e-?stop", text, re.IGNORECASE)


# ---- isolation --------------------------------------------------------------------------------


def test_robot_reads_never_touch_the_other_adapter():
    class Untouchable(UnitreeR1Adapter):
        def safety_facts(self):
            raise AssertionError("Unitree facts read for a Booster request")

    with client_for(FakeRosFeed().robot_live(), RobotRegistry([BoosterT2Adapter(), Untouchable()])) as c:
        assert safety(c).robot_id == "booster_t2"


def test_active_unitree_shows_no_booster_facts():
    with client_for(FakeRosFeed().robot_live(), FixedActiveRegistry("unitree_r1")) as c:
        snap = safety(c, "active")
        text = c.get("/api/robots/active/safety").text
    assert snap.robot_id == "unitree_r1" and snap.name == "Unitree R1"
    assert not {"fall_state", "teleop_watchdog", "port_physical_gate"} & {f.key for f in snap.facts()}
    assert "/fall_down" not in text and "Booster" not in text


def test_unknown_robot(mock_client):
    assert mock_client.get("/api/robots/nao/safety").json()["detail"]["code"] == "ROBOT_NOT_FOUND"


# ---- architecture -------------------------------------------------------------------------------------


def imported(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
        a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
    }


@pytest.mark.parametrize("module", ["models/safety.py", "services/safety_service.py"])
def test_common_safety_code_is_robot_neutral(module):
    assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree"))}


def test_safety_service_only_reads():
    from app.services.safety_service import SafetyService

    public = {n for n in dir(SafetyService) if not n.startswith("_")}
    assert public == {"snapshot"}
    tree = ast.parse((APP / "services/safety_service.py").read_text(encoding="utf-8"))
    calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert not calls & {"require", "select", "load", "start", "stop", "release", "request", "cmd_vel", "execute_command"}


def test_unitree_safety_facts_never_build_or_command():
    tree = ast.parse((APP / "robots/unitree_r1/safety.py").read_text(encoding="utf-8"))
    calls = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    assert calls <= {"get_command_status", "get", "append"}  # reads the session status; builds, starts, arms nothing
