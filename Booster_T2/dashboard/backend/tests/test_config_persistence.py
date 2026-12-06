"""Stage 32: configuration persistence: precedence, atomic writes, revisions, import / export, rollback, safety."""

from __future__ import annotations

import json
import os
import subprocess
import threading
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.persistence import BACKUP_FILE, CONFIG_FILE
from app.config.schema import FieldSpec
from app.config.settings import Settings
from app.main import create_app
from app.models.config import MAX_IMPORT_BYTES
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests.conftest import LOCAL, FakeRosFeed

UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1"
STALE = "booster_t2.stale.robot_state_ms"


class App:
    def __init__(self, data: Path | None, settings: Settings | None = None, extra_specs=None):
        self.data = data
        registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), UnitreeR1Adapter()])
        if extra_specs:  # test-only fields join the schema of every adapter-declared field
            original = registry.adapters()[0].config_fields
            registry.adapters()[0].config_fields = lambda: original() + extra_specs  # type: ignore[method-assign]
        base = settings or Settings(mock_mode=False)
        self.app = create_app(Settings(**{**base.__dict__, "data_dir": str(data) if data else None}), feed=FakeRosFeed().robot_live(),
                              run_background=False, registry=registry)
        self.client = TestClient(self.app, **LOCAL)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    @property
    def config(self):
        return self.app.state.services.config

    def view(self):
        return self.client.get("/api/config/schema").json()

    def field(self, key):
        return next(f for s in self.view()["sections"] for f in s["fields"] if f["key"] == key)

    def patch(self, values, revision=None):
        rev = self.view()["revision"] if revision is None else revision
        return self.client.patch("/api/config/values", json={"expected_revision": rev, "values": values})


def path(data: Path) -> Path:
    return data / "config" / CONFIG_FILE


def write(data: Path, doc) -> None:  # type: ignore[no-untyped-def]
    path(data).parent.mkdir(parents=True, exist_ok=True)
    path(data).write_text(doc if isinstance(doc, str) else json.dumps(doc))


def issue_codes(view):
    return {i["code"] for i in view["issues"]}


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch):
    for name in ("DASHBOARD_ROBOT_STALE_MS", "DASHBOARD_TELEMETRY_HZ", "DASHBOARD_MOCK_SCENARIO", "DASHBOARD_LOG_BUFFER"):
        monkeypatch.delenv(name, raising=False)


# ---- load, precedence -------------------------------------------------------------------------------


def test_no_config_file_means_defaults_and_nothing_written(tmp_path):
    with App(tmp_path) as a:
        view = a.view()
        assert view["revision"] == 0 and view["persistence"]["enabled"] and not view["persistence"]["loaded"]
        assert a.field(STALE)["effective_value"] == 1000 and a.field(STALE)["source"] == "default"
    assert not path(tmp_path).exists()


def test_a_valid_file_overrides_defaults_at_startup(tmp_path):
    write(tmp_path, {"schema_version": 1, "revision": 4, "values": {"booster_t2": {"stale.robot_state_ms": 1500},
                                                                       "dashboard": {"telemetry_hz": 8.0, "log_buffer_size": 300}}})
    with App(tmp_path) as a:
        f = a.field(STALE)
        assert (f["effective_value"], f["source"], f["pending_restart"]) == (1500, "persisted", False)
        services = a.app.state.services
        assert services.settings.robot_stale_ms == 1500 and services.hub.rate_hz == 8.0  # applied before the services were built
        assert a.view()["revision"] == 4 and a.view()["persistence"]["loaded"]
        assert len(services.logs.query(limit=2000)) <= 300 and services.logs._entries.maxlen == 300  # noqa: SLF001


def test_environment_overrides_persisted_values_and_shows_both(tmp_path, monkeypatch):
    write(tmp_path, {"schema_version": 1, "revision": 1, "values": {"booster_t2": {"stale.robot_state_ms": 1500}}})
    monkeypatch.setenv("DASHBOARD_ROBOT_STALE_MS", "2000")
    with App(tmp_path, Settings(mock_mode=False, robot_stale_ms=2000)) as a:
        f = a.field(STALE)
        assert (f["effective_value"], f["configured_value"], f["source"], f["pending_restart"]) == (2000, 1500, "environment", False)
        assert a.app.state.services.settings.robot_stale_ms == 2000


@pytest.mark.parametrize("doc,why", [
    ("{not json", "not valid JSON"),
    ({"schema_version": 1, "values": {"booster_t2": {"stale.robot_state_ms": 5}}}, "invalid"),  # below the minimum
    ({"schema_version": 1, "values": {"booster_t2": {"limits.vx_max": 3.0}}}, "read_only"),  # safety limit
    ({"schema_version": 1, "values": {"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}}, "protected"),
    ({"schema_version": 1, "values": {"common": {"physical_execution": True}}}, "unknown"),
    ({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 8.0}}, "exec": "rm -rf /"}, "unknown top-level"),
    ([1, 2], "JSON object"),
])
def test_an_invalid_file_is_not_applied_at_all(tmp_path, doc, why):
    valid_neighbour = {"dashboard": {"telemetry_hz": 9.0}}
    if isinstance(doc, dict) and "values" in doc:
        doc = {**doc, "values": {**valid_neighbour, **doc["values"]}}
    write(tmp_path, doc)
    before = path(tmp_path).read_bytes()
    with App(tmp_path) as a:
        view = a.view()
        assert "persisted_config_invalid" in issue_codes(view) and why in json.dumps(view["issues"])
        assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0  # nothing partly applied
        assert a.app.state.services.hub.rate_hz == 5.0
        assert a.field("protected.booster_t2.hardware_acceptance")["effective_value"] == "NOT_ACCEPTED"
    assert path(tmp_path).read_bytes() == before  # kept as it was


def test_a_supported_old_schema_is_migrated(tmp_path):
    write(tmp_path, {"schema_version": 0, "values": {"booster_t2.stale.robot_state_ms": 1200}})
    with App(tmp_path) as a:
        assert a.field(STALE)["effective_value"] == 1200 and "persisted_config_migrated" in issue_codes(a.view())
        assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 200
    saved = json.loads(path(tmp_path).read_text())
    assert saved["schema_version"] == 1 and saved["values"]["booster_t2"] == {"stale.robot_state_ms": 1200}


def test_a_future_schema_is_refused_and_never_overwritten(tmp_path):
    write(tmp_path, {"schema_version": 2, "revision": 9, "values": {"dashboard": {"telemetry_hz": 12.0}}})
    before = path(tmp_path).read_bytes()
    with App(tmp_path) as a:
        view = a.view()
        assert "persisted_config_invalid" in issue_codes(view) and "not overwritten" in json.dumps(view["issues"])
        assert a.field("dashboard.telemetry_hz")["effective_value"] == 5.0 and not view["persistence"]["enabled"]
        r = a.patch({"dashboard.telemetry_hz": 6})
        assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE")
    assert path(tmp_path).read_bytes() == before


# ---- saving -----------------------------------------------------------------------------------------


def test_a_save_is_atomic_versioned_human_readable_and_keeps_a_backup(tmp_path):
    with App(tmp_path) as a:
        assert a.patch({"dashboard.telemetry_hz": 6}).json()["revision"] == 1
        first = path(tmp_path).read_text()
        assert a.patch({STALE: 1500}).json()["revision"] == 2
        assert a.patch({"booster_t2.teleop_defaults.vx": 0.1}).json()["revision"] == 3
    doc = json.loads(path(tmp_path).read_text())
    assert doc["schema_version"] == 1 and doc["revision"] == 3 and "saved_at" in doc
    assert doc["values"] == {"booster_t2": {"stale.robot_state_ms": 1500, "teleop_defaults.vx": 0.1}, "dashboard": {"telemetry_hz": 6.0}}
    assert path(tmp_path).read_text().startswith("{\n  ")  # indented, readable
    assert json.loads((tmp_path / "config" / BACKUP_FILE).read_text())["revision"] == 2
    assert json.loads(first)["revision"] == 1
    assert sorted(p.name for p in (tmp_path / "config").iterdir()) == sorted([BACKUP_FILE, CONFIG_FILE])  # no temp file left


@pytest.mark.parametrize("fail_on", ["replace", "fsync"])
def test_a_failed_write_keeps_the_previous_file_and_changes_nothing(tmp_path, fail_on):
    with App(tmp_path) as a:
        a.patch({"dashboard.telemetry_hz": 6})
        before = path(tmp_path).read_bytes()
        store = a.config._store  # noqa: SLF001

        def boom(*args):
            raise OSError("disk full")

        setattr(store, fail_on, boom)
        r = a.patch({"dashboard.telemetry_hz": 9})
        assert (r.status_code, r.json()["detail"]["code"]) == (503, "CAPABILITY_UNAVAILABLE")
        assert a.view()["revision"] == 1 and a.app.state.services.hub.rate_hz == 6.0  # not applied
        assert a.field("dashboard.telemetry_hz")["effective_value"] == 6.0
    assert path(tmp_path).read_bytes() == before
    assert sorted(p.name for p in (tmp_path / "config").iterdir() if p.name.endswith(".tmp")) == []


def test_a_stale_revision_never_overwrites_a_newer_change(tmp_path):
    with App(tmp_path) as a:
        assert a.patch({"dashboard.telemetry_hz": 6}, revision=0).status_code == 200
        r = a.patch({"dashboard.telemetry_hz": 7}, revision=0)
        assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")
    assert json.loads(path(tmp_path).read_text())["values"]["dashboard"]["telemetry_hz"] == 6.0


def test_concurrent_writers_from_one_revision_one_wins(tmp_path):
    with App(tmp_path) as a:
        results: list[int] = []

        def write_from_zero(hz):  # type: ignore[no-untyped-def]
            results.append(a.client.patch("/api/config/values", json={"expected_revision": 0, "values": {"dashboard.telemetry_hz": hz}}).status_code)

        threads = [threading.Thread(target=write_from_zero, args=(hz,)) for hz in (6, 7, 8, 9)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert sorted(results) == [200, 409, 409, 409] and a.view()["revision"] == 1


def test_a_pending_restart_value_persists_and_is_active_after_restart(tmp_path):
    with App(tmp_path) as a:
        assert a.patch({STALE: 1700}).json()["pending_restart"] == [STALE]
        f = a.field(STALE)
        assert (f["effective_value"], f["configured_value"], f["pending_restart"]) == (1000, 1700, True)  # pending, not active
    with App(tmp_path) as b:  # the restart
        f = b.field(STALE)
        assert (f["effective_value"], f["configured_value"], f["pending_restart"], f["source"]) == (1700, None, False, "persisted")


def test_runtime_facts_and_secrets_are_never_written(tmp_path):
    secret = FieldSpec("booster_t2.test_token", "booster_t2", "Test token", "str", lambda s: "", "", robot_id="booster_t2",
                       editable=True, sensitive=True)
    with App(tmp_path, extra_specs=[secret]) as a:
        assert a.patch({"booster_t2.test_token": "s3cr3t-value", "dashboard.telemetry_hz": 6}).status_code == 200
        assert a.field("booster_t2.test_token")["configured_value"] == "[REDACTED]"
        exported = a.client.get("/api/config/export").json()
    text = path(tmp_path).read_text() + json.dumps(exported)
    for forbidden in ("s3cr3t", "test_token", "protected", "hardware_acceptance", "physical", "armed", "initialized", "active_robot",
                      "runtime_state", "connection_state", "dds"):
        assert forbidden not in text, forbidden


# ---- export / import --------------------------------------------------------------------------------


def test_export_import_round_trip(tmp_path):
    with App(tmp_path / "a") as a:
        a.patch({"dashboard.telemetry_hz": 6, STALE: 1500, "booster_t2.ros_namespace": "/lab"})
        exported = a.client.get("/api/config/export").json()
    assert exported["values"] == {"booster_t2": {"ros_namespace": "/lab", "stale.robot_state_ms": 1500}, "dashboard": {"telemetry_hz": 6.0}}
    with App(tmp_path / "b") as b:
        content = json.dumps(exported)
        preview = b.client.post("/api/config/import/preview", json={"content": content}).json()
        assert preview["can_apply"] and {c["key"] for c in preview["changes"]} == {"dashboard.telemetry_hz", STALE, "booster_t2.ros_namespace"}
        assert {c["key"]: c["restart_required"] for c in preview["changes"]}[STALE] is True
        assert b.view()["revision"] == 0 and not path(tmp_path / "b").exists()  # a preview changes nothing
        applied = b.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).json()
        assert applied["revision"] == 1 and b.client.get("/api/config/export").json()["values"] == exported["values"]


@pytest.mark.parametrize("values,reason", [
    ({"protected": {"booster_t2.hardware_acceptance": "ACCEPTED"}}, "protected"),
    ({"protected": {"physical_execution_policy": "allow"}}, "protected"),
    ({"protected": {"unitree_r1.prerequisite.armed": True}}, "protected"),
    ({"booster_t2": {"hardware_acceptance": "ACCEPTED"}}, "unknown"),
    ({"common": {"physical_execution": True}}, "unknown"),
    ({"booster_t2": {"limits.vx_max": 9.0}}, "read_only"),
    ({"unitree_r1": {"initialize_dds": True}}, "read_only"),
    ({"../../etc": {"passwd": "x"}}, "unknown"),
    ({"dashboard": {"../telemetry_hz": 6}}, "unknown"),
    ({"dashboard": {"telemetry_hz/../../x": 6}}, "unknown"),
    ({"dashboard": {"data_dir": "/home/member1/robot_project/unitree_r1"}}, "read_only"),
    ({"booster_t2": {"ros_namespace": "$(rm -rf ~)"}}, "invalid"),
    ({"dashboard": {"mock_scenario": "__import__('os')"}}, "invalid"),
    ({"dashboard": {"telemetry_hz": {"$eval": "1+1"}}}, "invalid"),
])
def test_imports_that_reach_beyond_configuration_are_refused_whole(tmp_path, values, reason):
    content = json.dumps({"schema_version": 1, "values": {"dashboard": {"log_buffer_size": 500}, **values}})
    with App(tmp_path) as a:
        preview = a.client.post("/api/config/import/preview", json={"content": content}).json()
        assert not preview["can_apply"] and reason in {r["reason"] for r in preview["rejected"]}
        r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0})
        assert r.status_code == 422 and a.view()["revision"] == 0
        assert a.field("dashboard.log_buffer_size")["configured_value"] is None  # the valid neighbour was not applied either
    assert not path(tmp_path).exists()


def test_import_documents_are_bounded_and_strict(tmp_path):
    with App(tmp_path) as a:
        post = lambda content: a.client.post("/api/config/import/preview", json={"content": content})  # noqa: E731
        base = json.dumps({"schema_version": 1, "values": {}, "note": ""})
        exact = base.replace('"note": ""', '"note": "' + "x" * (MAX_IMPORT_BYTES - len(base)) + '"')
        assert len(exact.encode()) == MAX_IMPORT_BYTES and post(exact).status_code == 200  # the exact limit
        assert post(exact.replace('"note": "', '"note": "x', 1)).status_code == 422  # one byte over
        for bad in ('{"schema_version": 3, "values": {}}', '{"values": {"dashboard": {"telemetry_hz": NaN}}}', "[]", "not json"):
            assert post(bad).status_code == 422, bad
        assert a.client.post("/api/config/import/preview", json={"content": "{}", "path": "/etc/passwd"}).status_code == 422


def test_import_apply_needs_the_current_revision(tmp_path):
    content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}})
    with App(tmp_path) as a:
        a.patch({"dashboard.log_buffer_size": 500})
        r = a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0})
        assert (r.status_code, r.json()["detail"]["code"]) == (409, "REVISION_CONFLICT")


# ---- rollback ----------------------------------------------------------------------------------------


def test_rollback_restores_the_previous_persisted_values(tmp_path):
    with App(tmp_path) as a:
        assert a.client.post("/api/config/rollback", json={"expected_revision": 0}).status_code == 404  # nothing to roll back to
        a.patch({"dashboard.telemetry_hz": 6})
        a.patch({"dashboard.telemetry_hz": 9, STALE: 1500})
        assert a.app.state.services.hub.rate_hz == 9.0
        r = a.client.post("/api/config/rollback", json={"expected_revision": 2}).json()
        assert r["revision"] == 3 and a.app.state.services.hub.rate_hz == 6.0  # the live value is applied again
        assert a.field(STALE)["configured_value"] is None and a.field("dashboard.telemetry_hz")["effective_value"] == 6.0
    assert json.loads(path(tmp_path).read_text())["values"] == {"dashboard": {"telemetry_hz": 6.0}}


# ---- where persistence may write ---------------------------------------------------------------------


def _unitree_state():  # type: ignore[no-untyped-def]
    if not UNITREE_REPO.exists():
        return None
    return subprocess.run(["git", "-C", str(UNITREE_REPO), "status", "--short"], capture_output=True, text=True).stdout


def test_persistence_never_writes_into_the_unitree_project(tmp_path):
    before = _unitree_state()
    target = UNITREE_REPO / "dashboard_data"
    with App(target) as a:
        view = a.view()
        assert not view["persistence"]["enabled"] and "persistence_refused" in issue_codes(view)
        r = a.patch({"dashboard.telemetry_hz": 6})
        assert r.status_code == 503
        content = json.dumps({"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}})
        assert a.client.post("/api/config/import/apply", json={"content": content, "expected_revision": 0}).status_code == 503
        replay = '{"type": "replay_session", "schema_version": 1, "session_id": "u", "robot_id": "unitree_r1"}\n' \
                 '{"sequence": 1, "timestamp_ns": 1, "stream": "imu", "payload": {}}'
        assert a.client.post("/api/replay/import", json={"file_name": "u", "content": replay}).status_code == 503
    assert not target.exists() and _unitree_state() == before


def test_persistence_never_writes_into_the_booster_project(tmp_path):
    target = Path(BoosterT2Adapter().descriptor.workspace) / "dashboard_data_test"
    with App(target) as a:
        assert a.patch({"dashboard.telemetry_hz": 6}).status_code == 503
    assert not target.exists()


def test_the_default_data_directory_is_outside_every_robot_project(monkeypatch):
    from app.config.settings import load_settings

    monkeypatch.delenv("DASHBOARD_DATA_DIR", raising=False)
    data = Path(load_settings().data_dir).resolve()
    for root in (UNITREE_REPO, Path(BoosterT2Adapter().descriptor.workspace)):
        assert root.resolve() not in data.parents and data != root.resolve()
    assert str(data).startswith(os.path.expanduser("~"))


def test_persistence_never_writes_into_a_registered_robot_workspace(tmp_path):
    """Same rule with a stand-in R1 workspace, so a regression can never touch the real Unitree project."""
    from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory

    fake_r1 = tmp_path / "fake_unitree_r1"
    fake_r1.mkdir()
    unitree = UnitreeR1Adapter(runtime_factory=UnitreeR1RuntimeFactory(config=UnitreeR1RuntimeConfig(workspace=fake_r1)))
    registry = RobotRegistry([BoosterT2Adapter(replay_root=Path("/nonexistent/rec")), unitree])
    app = create_app(Settings(mock_mode=False, data_dir=str(fake_r1 / "dashboard_data")), feed=FakeRosFeed().robot_live(),
                     run_background=False, registry=registry)
    with TestClient(app, **LOCAL) as client:
        rev = client.get("/api/config/schema").json()["revision"]
        r = client.patch("/api/config/values", json={"expected_revision": rev, "values": {"dashboard.telemetry_hz": 6}})
        assert r.status_code == 503
    assert list(fake_r1.iterdir()) == []
