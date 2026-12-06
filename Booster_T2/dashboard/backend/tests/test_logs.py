"""Stage 30: robot-neutral structured logs and audit: ownership, correlation, redaction, bounded queries."""

from __future__ import annotations

import ast
import hashlib
import json
import logging
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.status import Severity
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig
from app.services.log_service import LogService
from app.services.redaction import REDACTED, redact, redact_text
from tests import replay_fixtures as fx
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"


class World:
    def __init__(self, tmp: Path, unitree=None, live=True):
        self.data = tmp / "data"
        self.feed = FakeRosFeed().robot_live() if live else FakeRosFeed()
        registry = RobotRegistry([BoosterT2Adapter(replay_root=tmp / "none"), unitree or UnitreeR1Adapter()])
        self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data)), feed=self.feed, run_background=False, registry=registry)
        self.client = TestClient(self.app, **LOCAL)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    @property
    def log(self) -> LogService:
        return self.app.state.services.logs

    def logs(self, **params):
        r = self.client.get("/api/logs", params=params)
        assert r.status_code == 200, r.text
        return r.json()


@pytest.fixture
def world(tmp_path):
    with World(tmp_path) as w:
        yield w


def codes(entries):
    return [(e["robot_id"], e["category"], e["code"]) for e in entries]


# ---- model, compatibility, ordering ------------------------------------------------------------------


def test_legacy_queries_and_entries_still_work(world):
    world.log.add(Severity.WARN, "legacy", "a plain old entry")
    entries = world.logs(limit=5, min_severity="WARN", subsystem="legacy", after_seq=0, search="plain")
    assert [e["message"] for e in entries] == ["a plain old entry"]
    e = entries[0]
    assert {"seq", "timestamp", "severity", "subsystem", "message"} <= set(e)
    assert (e["robot_id"], e["category"], e["code"], e["source"], e["details"]) == (None, None, None, "dashboard", {})


def test_global_entries_belong_to_no_robot(world):
    started = [e for e in world.logs() if e["code"] == "backend_started"]
    assert started and started[0]["robot_id"] is None and started[0]["category"] == "backend"
    assert all(e["robot_id"] is None for e in world.logs(robot_id="global"))
    assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
    [switch] = [e for e in world.logs(code="active_robot_changed")]
    assert switch["robot_id"] is None and switch["details"] == {"from": "booster_t2", "to": "unitree_r1"}  # selection is not a robot's event


def test_ordering_is_by_seq_ascending_even_for_equal_timestamps(world, monkeypatch):
    import app.services.log_service as ls

    monkeypatch.setattr(ls.time, "time", lambda: 1_790_000_000.0)
    for i in range(5):
        world.log.add(Severity.INFO, "order", f"m{i}")
    entries = world.logs(subsystem="order")
    assert [e["message"] for e in entries] == ["m0", "m1", "m2", "m3", "m4"]
    assert len({e["timestamp"] for e in entries}) == 1 and [e["seq"] for e in entries] == sorted(e["seq"] for e in entries)
    newest = world.logs(subsystem="order", limit=2)
    assert [e["message"] for e in newest] == ["m3", "m4"]  # the newest `limit`, still ascending
    older = world.logs(subsystem="order", before_seq=newest[0]["seq"], limit=2)
    assert [e["message"] for e in older] == ["m1", "m2"]
    assert [e["message"] for e in world.logs(subsystem="order", after_seq=newest[0]["seq"])] == ["m4"]


@pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 2001}, {"limit": 10**9}, {"after_seq": -1}, {"before_seq": 0},
                                    {"request_id": "a b"}, {"category": "everything"}, {"search": "x" * 201}])
def test_queries_are_bounded_and_validated(world, params):
    assert world.client.get("/api/logs", params=params).status_code == 422


def test_limit_is_enforced_in_the_service_too(world):
    for i in range(30):
        world.log.add(Severity.INFO, "bulk", f"b{i}")
    assert len(world.log.query(limit=10**6, subsystem="bulk")) == 30
    assert len(world.log.query(limit=5, subsystem="bulk")) == 5
    big = LogService(capacity=5000)
    for i in range(4000):
        big.add(Severity.INFO, "x", "y")
    assert len(big.query(limit=10**9)) == 2000


def test_unknown_robot_filter_is_refused(world):
    assert world.client.get("/api/logs", params={"robot_id": "spot"}).json()["detail"]["code"] == "ROBOT_NOT_FOUND"


# ---- command logging with ownership and correlation ---------------------------------------------------------


def test_every_forwarded_teleop_command_is_logged_with_its_robot(world):
    c = world.client
    c.post("/api/robots/booster_t2/teleop/deadman", json={"held": True, "request_id": "t-1"})
    for _ in range(5):  # keep-alives of the same command
        c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.2, "request_id": "t-2"})
    c.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.0, "request_id": "t-3"})
    c.post("/api/robots/booster_t2/teleop/stop", json={"request_id": "t-4"})
    teleop = world.logs(category="teleop", code="command_forwarded")
    assert all(e["robot_id"] == "booster_t2" for e in teleop)
    assert [(e["details"]["command"], e["request_id"]) for e in teleop] == [
        ("deadman", "t-1"), ("cmd_vel", "t-2"), ("cmd_vel", "t-3"), ("stop", "t-4")]
    assert teleop[2]["details"]["previous_repeats"] == 4  # 4 identical keep-alives coalesced, none lost
    assert len(world.feed.published) >= 9  # each command was really forwarded


def test_refused_commands_are_logged_with_their_robot(world):
    assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
    world.client.post("/api/robots/booster_t2/teleop/cmd-vel", json={"vx": 0.1, "request_id": "r-1"})
    world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "r-2"})
    refused = world.logs(code="command_refused")
    assert {(e["robot_id"], e["category"], e["request_id"]) for e in refused} >= {("booster_t2", "teleop", "r-1"), ("booster_t2", "motion", "r-2")}


def test_motion_and_manipulation_requests_are_correlated(world):
    world.client.post("/api/robots/booster_t2/motions/wave_hand/request", json={"mode": "dry_run", "request_id": "m-1"})
    world.client.post("/api/robots/booster_t2/manipulation/request", json={"action_id": "hand_open_left", "mode": "dry_run", "request_id": "h-1"})
    assert codes(world.logs(request_id="m-1")) == [("booster_t2", "motion", "motion_validated")]
    assert codes(world.logs(request_id="h-1")) == [("booster_t2", "motion", "motion_validated"),
                                                   ("booster_t2", "manipulation", "command_forwarded")]
    assert world.logs(request_id="h-1")[1]["execution_mode"] == "dry_run"


def test_unitree_commands_are_unitree_s(world):
    assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
    world.client.post("/api/robots/unitree_r1/motions/wave_hand_continuous/request", json={"mode": "dry_run", "request_id": "u-1"})
    [entry] = world.logs(request_id="u-1")
    assert (entry["robot_id"], entry["category"]) == ("unitree_r1", "motion")
    assert all(e["robot_id"] == "booster_t2" for e in world.logs(robot_id="booster_t2"))
    assert "u-1" not in json.dumps(world.logs(robot_id="booster_t2"))


def test_navigation_refusals_are_logged(world):
    world.client.post("/api/robots/booster_t2/navigation/goal", json={"pose": {"frame": "map", "x": 1, "y": 0}, "request_id": "n-1"})
    [e] = world.logs(category="navigation")
    assert (e["robot_id"], e["code"], e["request_id"], e["severity"]) == ("booster_t2", "command_refused", "n-1", "WARN")


def test_ai_tasks_are_logged_with_task_and_request_ids(world):
    task = world.client.post("/api/robots/booster_t2/ai/tasks", json={"intent": "wave", "mode": "dry_run"}).json()
    world.client.post(f"/api/robots/booster_t2/ai/tasks/{task['task_id']}/run")
    by_task = world.logs(task_id=task["task_id"])
    assert codes(by_task) == [("booster_t2", "ai", "task_proposed"), ("booster_t2", "ai", "task_run")]
    step_request = f"{task['task_id']}-s2"
    assert by_task[1]["details"]["dispatched_requests"] == [step_request]
    assert codes(world.logs(request_id=step_request)) == [("booster_t2", "motion", "motion_validated")]


def test_replay_imports_are_logged_with_their_session(world):
    content = "\n".join([fx.header("log-session", "unitree_r1"), fx.frame(1, 0, "imu")])
    assert world.client.post("/api/replay/import", json={"file_name": "ls", "content": content}).status_code == 200
    [e] = world.logs(session_id="log-session")
    assert (e["robot_id"], e["category"], e["code"]) == ("unitree_r1", "replay", "replay_imported")


def test_state_transitions_keep_their_severity_offline_is_not_an_error(tmp_path):
    with World(tmp_path, live=False) as w:
        transitions = w.logs(code="state_transition")
    assert transitions and all(e["robot_id"] == "booster_t2" for e in transitions)
    assert not [e for e in transitions if e["severity"] in ("ERROR", "CRITICAL")]
    link = [e for e in transitions if e["message"].startswith("Robot link")]
    assert link and link[0]["category"] == "connection"


# ---- redaction and exceptions ---------------------------------------------------------------------------


def test_nested_secrets_are_redacted_before_storage(world):
    world.log.add(Severity.INFO, "cfg", "connect", details={"user": "op", "password": "hunter2", "nested": {"api_key": "AKIA1234",
                  "list": [{"token": "t0k"}, {"ok": 1}], "db": {"Authorization": "Bearer abc.def.ghi"}}})
    [e] = world.logs(subsystem="cfg")
    assert e["details"] == {"user": "op", "password": REDACTED, "nested": {"api_key": REDACTED, "list": [{"token": REDACTED}, {"ok": 1}],
                                                                          "db": {"Authorization": REDACTED}}}
    assert "hunter2" not in json.dumps(world.logs()) and "AKIA1234" not in json.dumps(world.logs())


@pytest.mark.parametrize("raw,secret", [
    ("Authorization: Bearer eyJhbGciOi.abc.def", "eyJhbGciOi"),
    ("login password=hunter2 user=op", "hunter2"),
    ('payload {"secret": "s3cr3t", "x": 1}', "s3cr3t"),
    ("db_passwd: 'p@ss w0rd'", "p@ss w0rd"),
    ("client_secret=abc123&x=1", "abc123"),
    ("-----BEGIN RSA PRIVATE KEY-----\nMIIEow\n-----END RSA PRIVATE KEY-----", "MIIEow"),
    ("private_key=AAAA credential=BBBB", "BBBB"),
])
def test_secrets_in_messages_are_redacted(world, raw, secret):
    world.log.add(Severity.WARN, "sec", raw)
    [e] = world.logs(subsystem="sec")
    assert secret not in e["message"] and REDACTED in e["message"]


def test_redaction_keeps_ordinary_text():
    assert redact_text("Robot link: CONNECTED -> STALE") == "Robot link: CONNECTED -> STALE"
    assert redact({"mode": "dry_run", "count": 3}) == {"mode": "dry_run", "count": 3}


def test_backend_exceptions_reach_the_log_without_a_traceback(world):
    try:
        raise RuntimeError("boom token=abc123456")
    except RuntimeError:
        logging.getLogger("app.test").exception("handler failed")
    [e] = [e for e in world.logs(subsystem="backend") if e["message"].startswith("handler failed")]
    assert "Traceback" not in json.dumps(e) and "abc123456" not in json.dumps(e)


def test_script_like_messages_are_stored_as_plain_text(world):
    world.log.add(Severity.INFO, "html", "<script>alert(1)</script><img src=x onerror=alert(2)>")
    [e] = world.logs(subsystem="html")
    assert e["message"] == "<script>alert(1)</script><img src=x onerror=alert(2)>"  # text, escaped by the page


def test_details_are_bounded(world):
    world.log.add(Severity.INFO, "big", "x", details={"blob": "y" * 10_000})
    assert world.logs(subsystem="big")[0]["details"] == {"truncated": True, "size": len(json.dumps({"blob": "y" * 10_000}))}


# ---- Unitree native audit, read-only -----------------------------------------------------------------


def _audit_workspace(tmp: Path) -> Path:
    d = tmp / "r1" / "logs" / "command_sessions"
    d.mkdir(parents=True)
    rows = [
        {"timestamp_unix": 1_790_000_000.0, "event": "command", "command": "wave_hand", "arguments": {"continuous": True},
         "result": "accepted", "armed": True, "initialized": True, "enable_commands": True},
        {"timestamp_unix": 1_790_000_001.0, "event": "command_refused", "command": "damp", "reason": "not armed",
         "arguments": {"password": "hunter2"}},
        {"timestamp_unix": 1_790_000_002.0, "event": "offline", "reason": "no DDS traffic"},
        {"timestamp_unix": 1_790_000_003.0, "event": "command_error", "command": "move", "result": "rpc error 3104"},
    ]
    (d / "r1_command_session_20261003_120000.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\nnot json\n")
    return tmp / "r1"


def test_unitree_native_audit_is_read_only_normalized_and_builds_nothing(tmp_path):
    workspace = _audit_workspace(tmp_path)
    factory = SpyFactory()
    factory._config = UnitreeR1RuntimeConfig(workspace=workspace)
    path = workspace / "logs" / "command_sessions" / "r1_command_session_20261003_120000.jsonl"
    digest, mtime = hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns
    with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        audit = w.client.get("/api/robots/unitree_r1/audit").json()
        booster = w.client.get("/api/robots/booster_t2/audit").json()
    assert factory.calls == 0
    assert (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_mtime_ns) == (digest, mtime)  # untouched
    assert audit["available"] and audit["robot_id"] == "unitree_r1" and len(audit["entries"]) == 4
    sev = [(e["code"], e["severity"]) for e in audit["entries"]]
    assert sev == [("command", "INFO"), ("command_refused", "WARN"), ("offline", "INFO"), ("command_error", "ERROR")]
    assert all(e["robot_id"] == "unitree_r1" and e["source"] == "unitree_r1_audit" and e["session_id"] == "20261003_120000"
               for e in audit["entries"])
    assert "hunter2" not in json.dumps(audit)
    assert not booster["available"] and booster["entries"] == []


def test_unitree_native_audit_without_files_is_honest(tmp_path):
    factory = SpyFactory()
    factory._config = UnitreeR1RuntimeConfig(workspace=tmp_path / "empty")
    with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        audit = w.client.get("/api/robots/unitree_r1/audit", params={"limit": 501})
        assert audit.status_code == 422
        audit = w.client.get("/api/robots/unitree_r1/audit").json()
    assert audit["entries"] == [] and "No R1 command audit" in audit["detail"] and factory.calls == 0


# ---- architecture ------------------------------------------------------------------------------------


def test_robot_log_writers_name_their_robot_explicitly():
    """Every LogService.add in robot or command code passes robot_id (never from the active selection)."""
    for rel in ("robots/booster_t2/teleop_service.py", "robots/booster_t2/motion_service.py", "robots/unitree_r1/motions.py",
                "services/navigation_service.py", "services/manipulation_service.py", "services/task_service.py",
                "services/telemetry_hub.py", "services/replay_service.py"):
        tree = ast.parse((APP / rel).read_text())
        adds = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "add"
                and "logs" in ast.unparse(n.func)]
        assert adds, rel
        for call in adds:
            kw = {k.arg: ast.unparse(k.value) for k in call.keywords}
            assert "robot_id" in kw, (rel, ast.unparse(call)[:80])
            assert "active" not in kw["robot_id"], (rel, kw["robot_id"])
