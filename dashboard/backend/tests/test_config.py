"""Stage 31: robot-neutral configuration schema: domains, sources, protected facts, validated changes."""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.schema import FieldSpec
from app.config.settings import Settings
from app.main import create_app
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from app.services.config_service import ConfigService, MemoryConfigStore
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"


class World:
    def __init__(self, tmp: Path | None = None, environ=None, unitree=None, extra_specs=None):
        self.feed = FakeRosFeed().robot_live()
        registry = RobotRegistry([BoosterT2Adapter(replay_root=(tmp or Path("/nonexistent")) / "rec"), unitree or UnitreeR1Adapter()])
        self.app = create_app(Settings(mock_mode=False), feed=self.feed, run_background=False, registry=registry)
        services = self.app.state.services
        if environ is not None or extra_specs is not None:  # rebuild with a controlled environment / test-only specs
            services.config = ConfigService(services.settings, registry, services.health, services.motion_requests, MemoryConfigStore(),
                                            environ or {}, services.logs, extra_specs=extra_specs)
            services.config.on_change("dashboard.telemetry_hz", services.hub.set_rate)
        self.client = TestClient(self.app, **LOCAL)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    def view(self):
        r = self.client.get("/api/config/schema")
        assert r.status_code == 200, r.text
        return r.json()

    def fields(self):
        return {f["key"]: f for s in self.view()["sections"] for f in s["fields"]}

    def patch(self, values, revision=None):
        rev = self.view()["revision"] if revision is None else revision
        return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values})


@pytest.fixture
def world():
    with World(environ={}) as w:
        yield w


def rejected(r):
    assert r.status_code == 422, r.text
    return {x["key"]: x["reason"] for x in r.json()["detail"]["details"]["rejected"]}


# ---- domains and sources ------------------------------------------------------------------------------


def test_sections_are_dashboard_common_each_robot_and_protected(world):
    sections = world.view()["sections"]
    assert [(s["domain"], s["robot_id"], s["label"]) for s in sections] == [
        ("dashboard", None, "Dashboard"), ("common", None, "Common policy"), ("booster_t2", "booster_t2", "Booster T2"),
        ("unitree_r1", "unitree_r1", "Unitree R1"), ("protected", None, "Protected runtime status")]
    for s in sections:
        assert all(f["domain"] == s["domain"] for f in s["fields"])
        if s["domain"] in ("booster_t2", "unitree_r1"):
            assert all(f["robot_id"] == s["domain"] and f["key"].startswith(s["domain"] + ".") for f in s["fields"])


def test_common_dashboard_field(world):
    f = world.fields()["dashboard.telemetry_hz"]
    assert (f["robot_id"], f["type"], f["units"], f["editable"], f["restart_required"], f["source"]) == (None, "float", "Hz", True, False, "default")
    assert (f["minimum"], f["maximum"], f["env"]) == (0.5, 20.0, "DASHBOARD_TELEMETRY_HZ")


def test_booster_fields_are_booster_s_and_never_common(world):
    fields = world.fields()
    topic = fields["booster_t2.robot_topics.low_state"]
    assert (topic["effective_value"], topic["editable"], topic["restart_required"], topic["env"]) == (
        "/low_state", True, True, "DASHBOARD_ROBOT_LOW_STATE_TOPIC")
    assert fields["booster_t2.identity.variant"]["effective_value"] == "T2 · 31 DoF"
    assert not fields["booster_t2.limits.vx_max"]["editable"] and "code review" in fields["booster_t2.limits.vx_max"]["read_only_reason"]
    common = json.dumps([s for s in world.view()["sections"] if s["domain"] in ("dashboard", "common")])
    for booster_only in ("T2", "31 DoF", "/low_state", "booster", "Booster", "teleop", "/odometer"):
        assert booster_only not in common, booster_only


def test_unitree_fields_are_environment_owned_and_read_builds_nothing():
    factory = SpyFactory()
    with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        fields = w.fields()
    nic = fields["unitree_r1.network_interface"]
    assert (nic["robot_id"], nic["editable"], nic["env"]) == ("unitree_r1", False, "DASHBOARD_UNITREE_R1_INTERFACE")
    assert nic["effective_value"] == "r1test0" and fields["unitree_r1.initialize_dds"]["effective_value"] is True  # the spy's config
    assert "environment" in nic["read_only_reason"].lower()
    assert factory.calls == 0
    unitree = [k for k in fields if k.startswith("unitree_r1.")]
    assert not [k for k in unitree if "topic" in k or "teleop" in k or "limits" in k]  # Booster config never in Unitree's


def test_protected_runtime_facts_are_read_only(world):
    protected = {k: f for k, f in world.fields().items() if k.startswith("protected.")}
    assert all(f["source"] == "runtime" and not f["editable"] and not f["persistable"] for f in protected.values())
    assert protected["protected.active_robot"]["effective_value"] == "booster_t2"
    assert protected["protected.booster_t2.physical_execution_allowed"]["effective_value"] is False
    assert protected["protected.booster_t2.hardware_acceptance"]["effective_value"] == "NOT_ACCEPTED"
    assert protected["protected.unitree_r1.prerequisite.initialized"]["effective_value"] is None  # unknown, never faked
    assert protected["protected.unitree_r1.prerequisite.armed"]["effective_value"] is None
    assert "protected.unitree_r1.prerequisite.dds_owned" in protected


def test_environment_source_and_override():
    with World(environ={"DASHBOARD_TELEMETRY_HZ": "5", "DASHBOARD_ROBOT_STALE_MS": "1000"}) as w:
        f = w.fields()["dashboard.telemetry_hz"]
        assert f["source"] == "environment" and "Overridden by DASHBOARD_TELEMETRY_HZ" in f["read_only_reason"]
        r = w.patch({"dashboard.telemetry_hz": 12, "booster_t2.stale.robot_state_ms": 2000}).json()
        assert r["environment_overridden"] == ["dashboard.telemetry_hz", "booster_t2.stale.robot_state_ms"] and r["applied"] == []
        f = w.fields()["dashboard.telemetry_hz"]
        assert (f["effective_value"], f["configured_value"], f["source"]) == (5.0, 12.0, "environment")  # never claims 12 is active
        assert w.app.state.services.hub.rate_hz == 5.0


# ---- changes ---------------------------------------------------------------------------------------


def test_valid_live_change_applies_and_is_logged(world):
    r = world.patch({"dashboard.telemetry_hz": 10, "booster_t2.teleop_defaults.vx": 0.1})
    assert r.status_code == 200 and sorted(r.json()["applied"]) == ["booster_t2.teleop_defaults.vx", "dashboard.telemetry_hz"]
    assert r.json()["revision"] == 1
    assert world.app.state.services.hub.rate_hz == 10.0
    legacy = world.client.get("/api/config").json()
    assert legacy["telemetry_hz"] == 10.0 and legacy["teleop_defaults"]["vx"] == 0.1
    f = world.fields()["dashboard.telemetry_hz"]
    assert (f["effective_value"], f["source"], f["pending_restart"]) == (10.0, "persisted", False)
    [entry] = world.client.get("/api/logs", params={"category": "configuration"}).json()
    assert entry["code"] == "config_changed" and entry["details"]["values"] == {"dashboard.telemetry_hz": 10.0, "booster_t2.teleop_defaults.vx": 0.1}


def test_restart_required_values_stay_pending(world):
    r = world.patch({"booster_t2.stale.robot_state_ms": 1500, "dashboard.mock_scenario": "idle"}).json()
    assert sorted(r["pending_restart"]) == ["booster_t2.stale.robot_state_ms", "dashboard.mock_scenario"]
    f = world.fields()["booster_t2.stale.robot_state_ms"]
    assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1500, True)  # pending is not active
    assert world.app.state.services.settings.robot_stale_ms == 1000
    world.patch({"booster_t2.stale.robot_state_ms": 1000})
    assert world.fields()["booster_t2.stale.robot_state_ms"]["pending_restart"] is False


@pytest.mark.parametrize("values,reason", [
    ({"dashboard.telemetry_hz": 100}, "invalid"),
    ({"dashboard.telemetry_hz": "fast"}, "invalid"),
    ({"dashboard.telemetry_hz": -1}, "invalid"),
    ({"dashboard.log_buffer_size": 10.5}, "invalid"),
    ({"dashboard.mock_mode": "yes"}, "invalid"),
    ({"dashboard.mock_scenario": "chaos"}, "invalid"),
    ({"booster_t2.robot_topics.low_state": "low_state; rm -rf /"}, "invalid"),
    ({"booster_t2.ros_namespace": "../../etc"}, "invalid"),
    ({"booster_t2.teleop_defaults.vx": 5.0}, "invalid"),  # above the vx limit
    ({"booster_t2.limits.vx_max": 3.0}, "read_only"),
    ({"booster_t2.deadman_lease_ms": 60000}, "read_only"),
    ({"unitree_r1.network_interface": "eth0"}, "read_only"),
    ({"unitree_r1.initialize_dds": True}, "read_only"),
    ({"dashboard.host": "0.0.0.0"}, "read_only"),
    ({"dashboard.data_dir": "/home/member1/robot_project/unitree_r1"}, "read_only"),
    ({"protected.physical_execution_policy": "allow"}, "protected"),
    ({"protected.booster_t2.physical_execution_allowed": True}, "protected"),
    ({"protected.booster_t2.hardware_acceptance": "ACCEPTED"}, "protected"),
    ({"protected.unitree_r1.prerequisite.armed": True}, "protected"),
    ({"protected.unitree_r1.prerequisite.initialized": True}, "protected"),
    ({"protected.unitree_r1.prerequisite.dds_owned": True}, "protected"),
    ({"protected.active_robot": "unitree_r1"}, "protected"),
    ({"physical_execution_enabled": True}, "unknown"),
    ({"common.physical_execution": "enabled"}, "unknown"),
])
def test_invalid_read_only_protected_and_unknown_changes_are_refused(world, values, reason):
    r = world.patch({**values, "booster_t2.teleop_defaults.vy": 0.05})  # a valid value alongside: nothing is applied
    assert rejected(r) == {next(iter(values)): reason}
    assert world.view()["revision"] == 0 and world.fields()["booster_t2.teleop_defaults.vy"]["effective_value"] == 0.30


def test_a_non_finite_number_is_refused(world):
    raw = '{"expected_revision": 0, "values": {"dashboard.telemetry_hz": 1e309}}'  # parses to infinity
    r = world.client.patch("/api/config/values", content=raw, headers={"Content-Type": "application/json"})
    assert rejected(r) == {"dashboard.telemetry_hz": "invalid"}


def test_a_stale_revision_is_a_conflict(world):
    assert world.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200
    r = world.patch({"dashboard.telemetry_hz": 7}, revision=0)
    assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")
    assert world.fields()["dashboard.telemetry_hz"]["effective_value"] == 6.0


def test_change_body_is_strict(world):
    for body in ({"values": {"dashboard.telemetry_hz": 6}}, {"expected_revision": 0, "values": {}},
                 {"expected_revision": 0, "values": {"dashboard.telemetry_hz": 6}, "force": True}):
        assert world.client.patch("/api/config/values", json=body).status_code == 422


def test_sensitive_fields_are_never_returned_or_logged_raw():
    secret = FieldSpec("dashboard.test_token", "dashboard", "Test token", "str", lambda s: "", "", editable=True, sensitive=True,
                       env="DASHBOARD_TEST_TOKEN")
    with World(environ={}, extra_specs=[secret]) as w:
        assert w.patch({"dashboard.test_token": "s3cr3t-value"}).status_code == 200
        body = json.dumps(w.view()) + json.dumps(w.client.get("/api/logs").json())
        assert "s3cr3t-value" not in body
        assert w.fields()["dashboard.test_token"]["configured_value"] == "[REDACTED]"


def test_config_reads_build_no_runtime_for_unitree():
    factory = SpyFactory()
    with World(environ={}, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        w.view()
        w.client.get("/api/config")
    assert factory.calls == 0


# ---- architecture --------------------------------------------------------------------------------------


def test_common_config_code_knows_no_robot():
    for rel in ("config/schema.py", "services/config_service.py", "models/config.py"):
        text = (APP / rel).read_text()
        tree = ast.parse(text)
        strings = " ".join(n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                           and not (isinstance(n, ast.Constant) and n is getattr(tree.body[0], "value", None)))
        for word in ("T2", "31 DoF", "/low_state", "low_state", "DASHBOARD_UNITREE", "R1Robot", "eth0"):
            assert word not in strings, (rel, word)
        names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
        names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]
        assert not [m for m in names if m.startswith(("app.robots.booster_t2", "app.robots.unitree_r1"))], rel


def test_no_field_can_enable_physical_execution_or_arm_a_robot(world):
    editable = [k for k, f in world.fields().items() if f["editable"]]
    for word in ("physical", "accept", "arm", "initiali", "enable_commands", "dds", "safety", "bypass"):
        assert not [k for k in editable if word in k.lower() and k != "dashboard.mock_mode"], word
