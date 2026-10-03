"""Stage 22: physical execution policy and hardware-absent acceptance harness.

Production denies physical execution for every robot in every state. A test
can inject an accepting policy (create_app(physical_policy=...)) to prove the
remaining gates still decide and that the architecture has a complete,
explicit enable path. Nothing reaches hardware: the only "hardware" transport
used is a fake RPC callable.
"""

from __future__ import annotations

import ast
import itertools
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.motions import MotionMode, MotionRequestBody, PhysicalPrerequisite
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.booster_t2.actions import load_action_package
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from app.services.errors import ApiProblem
from app.services.physical_policy import (
    PREREQUISITE_NAMES,
    PRODUCTION_ACCEPTANCE,
    PRODUCTION_POLICY,
    HardwareAcceptance,
    PhysicalExecutionPolicy,
    PhysicalExecutionService,
    PhysicalFacts,
    PhysicalInputs,
    decide,
)
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_common_api import _error, _no_unitree_runtime
from tests.test_runtime_manager import unitree
from tests.unitree_contract import RecordingLoader

APP = Path(__file__).resolve().parents[1] / "app"
pkg = load_action_package()
ACCEPT_BOOSTER = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED", "unitree_r1": "NOT_ACCEPTED"}, policy_enabled=True)


# ---- the decision ------------------------------------------------------------------------------------


def test_truth_table_only_the_fully_valid_combination_passes():
    allowed = []
    for values in itertools.product((True, False), repeat=len(PREREQUISITE_NAMES)):
        ok, missing = decide(PhysicalInputs(*values))
        assert ok is all(values) and missing == [n for n, v in zip(PREREQUISITE_NAMES, values) if not v]
        if ok:
            allowed.append(values)
    assert allowed == [(True,) * len(PREREQUISITE_NAMES)]  # 1 of 4096


@pytest.mark.parametrize("unmet", PREREQUISITE_NAMES)
def test_every_single_unmet_prerequisite_denies_and_is_named(unmet):
    ok, missing = decide(PhysicalInputs(**{n: n != unmet for n in PREREQUISITE_NAMES}))
    assert ok is False and missing == [unmet]


def test_production_policy_denies_every_robot():
    assert dict(PRODUCTION_ACCEPTANCE) == {"booster_t2": HardwareAcceptance.NOT_ACCEPTED, "unitree_r1": HardwareAcceptance.NOT_ACCEPTED}
    assert PRODUCTION_POLICY.policy_enabled is False
    assert PRODUCTION_POLICY.acceptance("booster_t2") == PRODUCTION_POLICY.acceptance("robot_x") == HardwareAcceptance.NOT_ACCEPTED


@pytest.mark.parametrize("acceptance,enabled", [({"booster_t2": "yes"}, False), ({"booster_t2": True}, False), ({}, "true"), ({}, 1)])
def test_malformed_acceptance_data_is_refused_not_read_as_accepted(acceptance, enabled):
    with pytest.raises(ValueError):
        PhysicalExecutionPolicy(acceptance=acceptance, policy_enabled=enabled)


# ---- status for both robots (no runtime built) -----------------------------------------------------------


def _status(client, robot):
    return client.get(f"/api/robots/{robot}/motions/status").json()["physical"]


def test_booster_physical_status_is_truthful_and_denied(live_ros_client):
    physical = _status(live_ros_client, "booster_t2")
    assert (physical["software_execution_ready"], physical["physical_backend_configured"], physical["hardware_acceptance"],
            physical["physical_policy_enabled"], physical["physical_execution_allowed"]) == (True, False, "NOT_ACCEPTED", False, False)
    assert physical["reasons"] == ["backend_configured", "policy_enabled", "robot_prerequisites_met", "hardware_accepted"]
    prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]}
    assert prereq["link_connected"] is True and prereq["runtime_ready"] is True  # connected and healthy, still denied
    assert prereq["action_interface"] is True and prereq["port_physical_gate"] is False


def test_unitree_physical_status_never_builds_the_runtime():
    loader = RecordingLoader()
    adapter = unitree(loader)
    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False,
                     registry=RobotRegistry([BoosterT2Adapter(), adapter]))
    with TestClient(app, **LOCAL) as client:
        physical = _status(client, "unitree_r1")
        prereq = {p["key"]: p["ok"] for p in physical["prerequisites"]}
        assert physical["physical_execution_allowed"] is False and physical["hardware_acceptance"] == "NOT_ACCEPTED"
        # The test config names an interface and owns DDS: configured, and still denied by everything else.
        assert physical["physical_backend_configured"] is True
        assert (prereq["commands_enabled"], prereq["runtime_loaded"], prereq["dds_owned"]) == (False, False, True)
        assert prereq["initialized"] is None and prereq["armed"] is None  # unknown, never faked
        assert {"target_active", "runtime_ready"} & set(physical["reasons"])
        _no_unitree_runtime(client)
    assert loader.calls == []


# ---- the future enable path (injected acceptance, fake RPC; never hardware) ------------------------------------


def _app(policy, port_factory, robot_live=True):
    booster = BoosterT2Adapter(action_port_factory=port_factory)
    feed = FakeRosFeed()
    if robot_live:
        feed.robot_live()
    return create_app(Settings(mock_mode=False), feed=feed, run_background=False,
                      registry=RobotRegistry([booster, UnitreeR1Adapter()]), physical_policy=policy), feed


def _post(client, mode="physical", robot="booster_t2", action="wave_hand", **body):
    return client.post(f"/api/robots/{robot}/motions/{action}/request", json={"mode": mode, **body})


def test_acceptance_alone_never_enables_physical_execution():
    sent = []
    port = lambda: pkg.create_port(rpc_call=lambda api, body, t: sent.append(api) or (0, ""))  # noqa: E731 - configured backend, port gate off
    app, _ = _app(ACCEPT_BOOSTER, port)
    with TestClient(app, **LOCAL) as client:
        physical = _status(client, "booster_t2")
        assert physical["physical_backend_configured"] is True and physical["hardware_acceptance"] == "ACCEPTED"
        assert physical["reasons"] == ["robot_prerequisites_met"]  # the Booster port's own physical switch is off
        assert _error(_post(client), "COMMAND_DISABLED")["details"]["missing"] == ["robot_prerequisites_met"]
    assert sent == []


def test_the_complete_enable_path_exists_and_still_obeys_every_other_gate():
    """Hypothetical accepted robot with every gate open: the software path reaches the (fake) RPC."""
    sent = []

    def accepted_port():
        return pkg.BoosterActionPort(
            simulation=pkg.MockActionBackend(),
            hardware=pkg.RosRpcActionBackend(lambda api, body, t: sent.append((api, body)) or (0, "")),
            physical_enabled=True,
        )

    app, feed = _app(ACCEPT_BOOSTER, accepted_port)
    with TestClient(app, **LOCAL) as client:
        assert _status(client, "booster_t2")["physical_execution_allowed"] is True
        record = _post(client, request_id="hw-1").json()
        assert (record["state"], record["backend"], record["physical"]) == ("ACKNOWLEDGED", "hardware", True)
        assert sent == [(2005, '{"hand_action":0,"hand_index":1}')]
        # Every other gate still decides: offline robot, protected action, validation.
        feed.robot_live(False)
        feed.cache.clear()
        assert _error(_post(client), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "robot_offline"
        feed.robot_live()
        assert _error(_post(client, action="mode_damping"), "COMMAND_DISABLED")["details"]["reason"] == "protected"
        assert _post(client, action="dance").json()["state"] == "REJECTED"  # not supported on T2: validation
    assert len(sent) == 1


def test_an_accepted_unitree_still_needs_its_own_session_and_runtime():
    policy = PhysicalExecutionPolicy(acceptance={"unitree_r1": "ACCEPTED"}, policy_enabled=True)
    facts = PhysicalFacts(True, True, "configured", (
        PhysicalPrerequisite(key="commands_enabled", name="", ok=True),
        PhysicalPrerequisite(key="initialized", name="", ok=True),
        PhysicalPrerequisite(key="armed", name="", ok=False),
    ))

    class Active:
        def __init__(self, robot):
            self.robot = robot

        def adapter(self, robot_id):
            return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})()

        def active(self):
            return type("D", (), {"id": self.robot})()

    class Open:
        def command_block(self, *a):
            return None

    service = PhysicalExecutionService(Active("unitree_r1"), Open(), policy)
    status = service.evaluate("unitree_r1", facts)
    assert status.physical_execution_allowed is False and status.reasons == ["robot_prerequisites_met"]  # not armed
    armed = PhysicalFacts(True, True, "configured", tuple(p.model_copy(update={"ok": True}) for p in facts.robot_prerequisites))
    assert service.evaluate("unitree_r1", armed).physical_execution_allowed is True  # the theoretical path
    assert PhysicalExecutionService(Active("unitree_r1"), Open()).evaluate("unitree_r1", armed).physical_execution_allowed is False


# ---- bypass attempts -----------------------------------------------------------------------------------------------


def test_physical_cannot_be_reached_by_any_route_field_alias_or_direct_call(live_ros_client, ros_feed):
    for body in ({"physical": True}, {"hardware_acceptance": "ACCEPTED"}, {"policy_enabled": True}):
        response = _post(live_ros_client, **body)
        assert response.status_code in (409, 422), body  # refused, or an unknown field rejected
    assert _error(live_ros_client.post("/api/motions/wave_hand/request", json={"mode": "physical"}), "COMMAND_DISABLED")  # legacy
    _error(_post(live_ros_client, robot="active"), "EXPLICIT_ROBOT_REQUIRED")
    service = live_ros_client.app.state.services.motion_requests
    with pytest.raises(ApiProblem) as refused:
        service.request("booster_t2", "wave_hand", MotionRequestBody(mode=MotionMode.PHYSICAL))
    assert refused.value.details["reason"] == "physical_execution_disabled"
    for _ in range(3):  # no cached decision: evaluated again on every read
        assert _status(live_ros_client, "booster_t2")["physical_execution_allowed"] is False
    assert ros_feed.published == [] and live_ros_client.get("/api/robots/booster_t2/motions/log").json() == []


def test_switching_and_reconnecting_never_open_physical(monkeypatch, live_ros_client):
    manager = live_ros_client.app.state.services.runtime_manager
    monkeypatch.setattr(manager, "_switching", ("booster_t2", "unitree_r1"))
    assert "not_switching" in _status(live_ros_client, "booster_t2")["reasons"]
    assert _error(_post(live_ros_client), "RUNTIME_UNAVAILABLE")["details"]["reason"] == "switching"


# ---- no backdoor --------------------------------------------------------------------------------------------------


_ENV_READERS = {"get", "getenv", "_env_bool", "_env_int", "_env_float", "_env_str"}


def _env_names() -> set[str]:
    """Every environment variable the backend reads (literal names and *_ENV constants)."""
    names = set()
    for path in APP.rglob("*.py"):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                owner = ast.unparse(node.func.value) if isinstance(node.func, ast.Attribute) else ""
                if fn in _ENV_READERS and ("environ" in owner or fn != "get"):
                    names |= {a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)}
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id.endswith("_ENV") for t in node.targets):
                if isinstance(node.value, ast.Constant):
                    names.add(node.value.value)
    return names


def test_no_environment_variable_can_enable_physical_execution(monkeypatch):
    names = _env_names()
    assert {"DASHBOARD_MOCK_MODE", "DASHBOARD_UNITREE_R1_INTERFACE", "DASHBOARD_UNITREE_R1_SIM_SESSION"} <= names  # the audit sees them
    assert {n for n in names if re.search(r"PHYSICAL|ACCEPT|ENABLE|HARDWARE|REAL_ROBOT|ARM", n)} == set()
    for name in ("ENABLE_REAL_ROBOT", "DASHBOARD_PHYSICAL_EXECUTION", "DASHBOARD_HARDWARE_ACCEPTED", "BOOSTER_T2_PHYSICAL",
                 "DASHBOARD_UNITREE_R1_ENABLE_COMMANDS", "PHYSICAL_EXECUTION_ALLOWED"):
        monkeypatch.setenv(name, "true")
    monkeypatch.setenv("DASHBOARD_UNITREE_R1_SIM_SESSION", "armed")  # simulation only
    app = create_app(Settings(mock_mode=False), feed=FakeRosFeed().robot_live(), run_background=False)
    with TestClient(app, **LOCAL) as client:
        for robot in ("booster_t2", "unitree_r1"):
            assert _status(client, robot)["physical_execution_allowed"] is False


def test_the_test_only_override_cannot_leak_into_production():
    main = (APP / "main.py").read_text()
    assert "app = create_app()" in main  # production: no injected policy
    for path in APP.rglob("*.py"):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "PhysicalExecutionPolicy":
                assert path.name == "physical_policy.py" and not node.args and not node.keywords, path
            if isinstance(node, ast.Attribute) and node.attr == "ACCEPTED" and getattr(node.value, "id", "") == "HardwareAcceptance":
                assert path.name == "physical_policy.py", path  # only the comparison, never an assignment elsewhere
    text = (APP / "services" / "physical_policy.py").read_text()
    assert re.search(r'"booster_t2": HardwareAcceptance\.NOT_ACCEPTED', text) and re.search(r'"unitree_r1": HardwareAcceptance\.NOT_ACCEPTED', text)


# ---- the policy's own lifecycle prerequisites (not masked by the command guard) ------------------------------------

ALL_MET = PhysicalFacts(True, True, "configured", (PhysicalPrerequisite(key="robot", name="robot", ok=True),))
ACCEPT_ALL = PhysicalExecutionPolicy(acceptance={"booster_t2": "ACCEPTED"}, policy_enabled=True)


class _Registry:
    def adapter(self, robot_id):
        return type("A", (), {"availability": lambda self, k: type("S", (), {"available": True})()})()

    def active(self):
        return type("D", (), {"id": "booster_t2"})()


class _Gate:
    def __init__(self, reason=None):
        self.reason = reason

    def command_block(self, robot_id, command, kind):
        if self.reason is None:
            return None
        return ApiProblem("RUNTIME_UNAVAILABLE", f"refused: {self.reason}", details={"reason": self.reason})


@pytest.mark.parametrize("reason,unmet", [
    ("robot_offline", "link_connected"), ("connection_error", "link_connected"), ("connecting", "link_connected"),
    ("reconnecting", "link_connected"), ("command_path_degraded", "link_connected"), ("telemetry_stale", "telemetry_fresh"),
    ("runtime_failed", "runtime_ready"), ("runtime_unavailable", "runtime_ready"), ("switching", "not_switching"),
])
def test_each_lifecycle_refusal_is_its_own_unmet_prerequisite(reason, unmet):
    service = PhysicalExecutionService(_Registry(), _Gate(reason), ACCEPT_ALL)
    status = service.evaluate("booster_t2", ALL_MET)
    assert status.physical_execution_allowed is False and status.reasons == [unmet]
    assert PhysicalExecutionService(_Registry(), _Gate(None), ACCEPT_ALL).evaluate("booster_t2", ALL_MET).physical_execution_allowed is True


def test_the_unitree_adapter_reports_every_r1_prerequisite():
    keys = [p.key for p in UnitreeR1Adapter().physical_facts().robot_prerequisites]
    assert keys == ["commands_enabled", "runtime_loaded", "initialized", "armed", "dds_owned"]
    facts = {p.key: p.ok for p in UnitreeR1Adapter().physical_facts().robot_prerequisites}
    assert facts["commands_enabled"] is False and facts["armed"] is None
