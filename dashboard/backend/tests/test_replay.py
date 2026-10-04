"""Stage 29: recorded-session replay: discovery, validation, bounded reads, seek, isolation, no command path."""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config.settings import Settings
from app.main import create_app
from app.models.replay import ReplayFrame, ReplaySessionInfo
from app.robots.booster_t2 import BoosterT2Adapter
from app.robots.registry import RobotRegistry
from app.robots.unitree_r1 import UnitreeR1Adapter
from tests import replay_fixtures as fx
from tests.conftest import LOCAL, FakeRosFeed
from tests.test_sensors import SpyFactory

APP = Path(__file__).resolve().parents[1] / "app"
UNITREE_REPO = Path.home() / "robot_project" / "unitree_r1"


class World:
    def __init__(self, tmp: Path, fixtures: bool = True, unitree=None, data_dir: bool = True):
        self.data = tmp / "data"
        self.booster_root = tmp / "booster_telemetry"
        if fixtures:
            fx.write(self.data, self.booster_root)
        self.feed = FakeRosFeed().robot_live()
        booster = BoosterT2Adapter(replay_root=self.booster_root)
        self.app = create_app(Settings(mock_mode=False, data_dir=str(self.data) if data_dir else None), feed=self.feed,
                              run_background=False, registry=RobotRegistry([booster, unitree or UnitreeR1Adapter()]))
        self.client = TestClient(self.app, **LOCAL)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *exc):
        self.client.__exit__(*exc)

    def sessions(self) -> dict[str, ReplaySessionInfo]:
        body = self.client.get("/api/replay/sessions").json()
        assert body["source"] == "REPLAY"
        return {s["session_id"]: ReplaySessionInfo.model_validate(s) for s in body["sessions"]}

    def state(self, sid, at_ns):
        r = self.client.get(f"/api/replay/sessions/{sid}/state", params={"at_ns": at_ns})
        assert r.status_code == 200, r.text
        return r.json()


@pytest.fixture
def world(tmp_path):
    with World(tmp_path) as w:
        yield w


def code(r):
    return r.status_code, r.json()["detail"]["code"]


# ---- discovery ------------------------------------------------------------------------------------


def test_no_recordings_is_an_empty_list(tmp_path):
    with World(tmp_path, fixtures=False) as w:
        body = w.client.get("/api/replay/sessions").json()
    assert body["sessions"] == [] and {i["code"] for i in body["issues"]} == {"root_missing"}
    (tmp_path / "data" / "replay").mkdir(parents=True)
    (tmp_path / "booster_telemetry").mkdir()
    with World(tmp_path, fixtures=False) as w:
        body = w.client.get("/api/replay/sessions").json()
    assert body["sessions"] == [] and body["issues"] == []


def test_booster_section30_session_is_discovered_as_the_booster_s(world):
    s = world.sessions()["booster_t2-telemetry"]
    assert (s.robot_id, s.robot_display_name, s.source_type, s.status, s.source) == ("booster_t2", "Booster T2", "booster_section30", "valid", "REPLAY")
    assert s.frame_count == 7 and s.duration_ns == 1000 * fx.MS and s.started_at_ns == fx.T0
    assert {(x.name, x.kind) for x in s.available_streams} >= {("odometry", "telemetry"), ("keyboard_teleop", "command_event"),
                                                              ("action_validation", "command_event")}


def test_generic_unitree_session_metadata(world):
    s = world.sessions()["unitree-walk-1"]
    assert (s.robot_id, s.robot_display_name, s.robot_model, s.schema_version, s.status) == ("unitree_r1", "Unitree R1", "R1", 1, "valid")
    assert s.notes == "generic dashboard-format session" and s.frame_count == 7 and s.created_at is not None
    assert s.file_name == "unitree_generic.replay.jsonl"  # a name, never a path


@pytest.mark.parametrize("sid,status,codes", [
    ("empty-session", "empty", {"empty_session"}),
    ("malformed", "invalid", {"malformed_frame"}),
    ("out-of-order", "invalid", {"timestamp_regression"}),
    ("dup-seq", "invalid", {"duplicate_sequence"}),
    ("future_schema", "unsupported_schema", {"unsupported_schema"}),  # header not trusted: the file name is its id
])
def test_bad_or_empty_sessions_are_listed_with_why_and_never_played(world, sid, status, codes):
    s = world.sessions()[sid]
    assert s.status == status and codes <= {i.code for i in s.issues} and s.frame_count == 0
    for path in (f"/api/replay/sessions/{sid}/frames", f"/api/replay/sessions/{sid}/state?at_ns={fx.T0}"):
        assert code(world.client.get(path)) == (422, "INVALID_REQUEST")


def test_unknown_optional_stream_and_gaps_are_warnings(world):
    s = world.sessions()["unknown-stream"]
    assert s.status == "valid" and {i.code for i in s.issues} == {"unknown_stream", "sequence_gap"}
    assert {x.name: x.kind for x in s.available_streams}["thermal_camera_x"] == "unknown"


def test_partial_streams_and_recorded_stale_values(world):
    assert [x.name for x in world.sessions()["partial-imu"].available_streams] == ["imu"]
    late = world.state("stale-sensor", fx.T0 + 900 * fx.MS)
    assert late["streams"][0]["payload"] == {"joints": "STALE", "age_ms": 1500}  # shown as recorded, never "fixed"


@pytest.mark.parametrize("bad", [
    '{"timestamp_ns": 0, "sequence": 1, "source": "imu", "payload": {}}',  # zero timestamp
    '{"timestamp_ns": 1.5, "sequence": 1, "source": "imu", "payload": {}}',  # float timestamp
    '{"timestamp_ns": "1790000000000000000", "sequence": 1, "source": "imu", "payload": {}}',  # string timestamp
    '{"timestamp_ns": true, "sequence": 1, "source": "imu", "payload": {}}',  # bool
    '{"timestamp_ns": -5, "sequence": 1, "source": "imu", "payload": {}}',
    '{"timestamp_ns": 1, "sequence": 1, "source": "", "payload": {}}',
    '{"timestamp_ns": 1, "sequence": 1, "source": "IMU; rm -rf /", "payload": {}}',
    '{"timestamp_ns": 1, "sequence": 1, "source": "imu", "payload": "{}"}',
    '{"timestamp_ns": 1, "sequence": 1, "source": "imu"}',
    '[1, 2, 3]',
])
def test_malformed_booster_lines_reject_the_session(tmp_path, bad):
    w = World(tmp_path)
    (w.booster_root / "telemetry.jsonl").write_text(bad + "\n")  # alone: nothing else (ordering) can reject it
    with w:
        s = w.sessions()["booster_t2-telemetry"]
    assert s.status == "invalid" and s.frame_count == 0 and [i.code for i in s.issues] == ["malformed_frame"]


def test_a_header_naming_an_unregistered_robot_has_no_owner(tmp_path):
    w = World(tmp_path)
    (w.data / "replay" / "ghost.replay.jsonl").write_text(fx.header("ghost", "spot_x") + "\n" + fx.frame(1, 0, "imu") + "\n")
    with w:
        s = w.sessions()["ghost"]
    assert s.status == "invalid" and s.robot_id is None and "unknown_robot" in {i.code for i in s.issues}


# ---- bounded frame reads ---------------------------------------------------------------------------


def test_frame_pages_follow_the_cursor_and_are_bounded(world):
    frames, after = [], None
    while True:
        params = {"limit": 3, **({"after_sequence": after} if after is not None else {})}
        page = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params=params).json()
        assert page["source"] == "REPLAY" and len(page["frames"]) <= 3 and page["total"] == 7
        frames += page["frames"]
        after = page["next_after_sequence"]
        if after is None:
            break
    assert [f["sequence"] for f in frames] == [1, 2, 3, 4, 5, 6, 7]
    assert all(f["robot_id"] == "booster_t2" and f["source"] == "REPLAY" for f in frames)
    odo = world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"stream": "odometry"}).json()
    assert [f["sequence"] for f in odo["frames"]] == [2, 5, 7]
    for limit in (0, 1001, 10**9):
        assert world.client.get("/api/replay/sessions/booster_t2-telemetry/frames", params={"limit": limit}).status_code == 422
    assert code(world.client.get("/api/replay/sessions/nope/frames")) == (404, "NOT_FOUND")


# ---- seek: state at a timestamp ---------------------------------------------------------------------


def test_seek_shows_the_latest_frame_per_stream_and_nothing_later(world):
    early = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS)
    assert early["frame_index"] == 1 and early["frames_seen"] == 2
    assert {s["stream"]: s["payload"] for s in early["streams"]} == {"imu": {"roll": 0.01, "pitch": 0.02, "yaw": 0.0},
                                                                      "odometry": {"x": 0.0, "y": 0.0, "theta": 0.0}}
    assert early["events"] == []
    late = world.state("booster_t2-telemetry", fx.T0 + 450 * fx.MS)
    assert {s["stream"]: s["payload"]["x"] for s in late["streams"] if s["stream"] == "odometry"} == {"odometry": 0.05}
    assert [e["stream"] for e in late["events"]] == ["keyboard_teleop"]
    back = world.state("booster_t2-telemetry", fx.T0 + 150 * fx.MS)  # seeking back clears later state
    assert back == early
    between = world.state("booster_t2-telemetry", fx.T0 + 700 * fx.MS)  # no interpolation between 0.05 and 0.2
    assert [s["payload"]["x"] for s in between["streams"] if s["stream"] == "odometry"] == [0.05]
    assert world.state("booster_t2-telemetry", 0)["frame_index"] == 0  # clamped to the session
    by_offset = world.client.get("/api/replay/sessions/booster_t2-telemetry/state", params={"offset_ns": 450 * fx.MS}).json()
    assert by_offset == late and late["offset_ns"] == 450 * fx.MS and late["duration_ns"] == 1000 * fx.MS
    assert world.client.get("/api/replay/sessions/booster_t2-telemetry/state").status_code == 422  # one instant required
    assert [f["offset_ns"] for f in world.client.get("/api/replay/sessions/booster_t2-telemetry/frames").json()["frames"]][:3] == [0, 100 * fx.MS, 200 * fx.MS]
    end = world.state("booster_t2-telemetry", fx.T0 + 10**12)
    assert end["at_ns"] == end["ended_at_ns"] and end["frames_seen"] == 7


# ---- isolation and command events -----------------------------------------------------------------------


def test_replay_never_touches_live_state_or_command_paths(world, monkeypatch):
    services = world.app.state.services

    def boom(*a, **k):
        raise AssertionError("replay reached a command path")

    for target, name in ((services.motion_requests, "request"), (services.manipulation, "request"), (services.navigation, "goal"),
                         (services.navigation, "cancel"), (services.tasks, "run"), (services.tasks, "propose"), (services.robots, "teleop")):
        monkeypatch.setattr(target, name, boom)
    live_before = world.client.get("/api/robots/booster_t2/telemetry").json()
    health_before = world.client.get("/api/robots/booster_t2/health").json()["status"]
    for sid in ("booster-commands", "booster_t2-telemetry", "unitree-walk-1"):
        world.client.get(f"/api/replay/sessions/{sid}/frames")
        world.state(sid, fx.T0 + 10**12)
    live_after = world.client.get("/api/robots/booster_t2/telemetry").json()
    assert live_after["source"] == live_before["source"] == "ROS"
    assert live_after["robot_state"]["odometry"] == live_before["robot_state"]["odometry"]  # 1.0, 2.0 never written live
    assert world.client.get("/api/robots/booster_t2/health").json()["status"] == health_before
    assert world.feed.published == []
    assert world.client.get("/api/robots/booster_t2/motions/log").json() == []
    assert world.client.get("/api/robots/booster_t2/ai/tasks").json()["tasks"] == []


def test_recorded_commands_are_events_shown_never_executed(world):
    pwned = Path("/tmp/pwned")
    pwned.unlink(missing_ok=True)
    state = world.state("booster-commands", fx.T0 + 10**12)
    assert [e["stream"] for e in state["events"]] == ["teleop", "motion", "manipulation", "navigation", "ai_task"]
    assert all(e["kind"] == "command_event" and e["source"] == "REPLAY" for e in state["events"])
    assert state["events"][4]["payload"]["code"].startswith("__import__")  # data, as recorded
    assert not pwned.exists()
    assert world.client.get("/api/robots/booster_t2/motions/log").json() == [] and world.feed.published == []


def test_the_active_robot_never_changes_a_session_owner(world):
    before = {k: v.robot_id for k, v in world.sessions().items()}
    assert world.client.post("/api/robots/active/unitree_r1").status_code == 200
    assert {k: v.robot_id for k, v in world.sessions().items()} == before
    assert world.state("booster_t2-telemetry", fx.T0)["robot_id"] == "booster_t2"


def test_unitree_replay_reads_build_no_runtime(tmp_path):
    factory = SpyFactory()
    with World(tmp_path, unitree=UnitreeR1Adapter(runtime_factory=factory)) as w:
        w.sessions()
        w.state("unitree-walk-1", fx.T0)
    assert factory.calls == 0


def test_every_replay_frame_is_labelled_replay():
    with pytest.raises(ValueError):
        ReplayFrame(sequence=1, timestamp_ns=1, robot_id="booster_t2", stream="imu", kind="telemetry", payload={}, source="ROS")


# ---- import -----------------------------------------------------------------------------------------


def _import(w, name, content, robot_id=None):
    return w.client.post("/api/replay/import", json={"file_name": name, "content": content, **({"robot_id": robot_id} if robot_id else {})})


def test_import_stores_a_valid_session_in_the_dashboard_directory_only(world):
    content = "\n".join([fx.header("imported-1", "booster_t2"), fx.frame(1, 0, "imu"), fx.frame(2, 10, "imu")])
    r = _import(world, "my_session", content)
    assert r.status_code == 200 and r.json()["stored_as"] == "my_session.replay.jsonl"
    assert (world.data / "replay" / "my_session.replay.jsonl").read_text().startswith('{"type": "replay_session"')
    assert world.sessions()["imported-1"].status == "valid"
    assert code(_import(world, "my_session", content)) == (409, "REQUEST_ID_CONFLICT")  # never overwrites


def test_import_of_a_section30_recording_needs_its_robot(world):
    content = "\n".join(fx.BOOSTER_SECTION30)
    assert code(_import(world, "rec", content)) == (422, "INVALID_REQUEST")
    assert code(_import(world, "rec", content, robot_id="unitree_r1")) == (422, "INVALID_REQUEST")  # R1 records no such format
    r = _import(world, "rec", content, robot_id="booster_t2")
    assert r.status_code == 200 and r.json()["session"]["session_id"] == "import-rec" and r.json()["session"]["robot_id"] == "booster_t2"


@pytest.mark.parametrize("name", ["../evil", "..", "a/b", "/etc/passwd", "x\\y", ".hidden", "a b", "$(rm -rf ~)", "~/x", "a" * 100])
def test_import_path_traversal_and_odd_names_are_rejected(world, name):
    content = "\n".join([fx.header("trav", "booster_t2"), fx.frame(1, 0, "imu")])
    assert _import(world, name, content).status_code == 422
    assert not any(p.name == "trav" for p in world.data.rglob("*"))


@pytest.mark.parametrize("fixture", ["malformed.replay.jsonl", "out_of_order.replay.jsonl", "duplicate_sequence.replay.jsonl",
                                     "future_schema.replay.jsonl", "empty.replay.jsonl"])
def test_import_refuses_invalid_sessions(world, fixture):
    r = _import(world, "bad", "\n".join(fx.FIXTURES[fixture]))
    assert r.status_code == 422 and not (world.data / "replay" / "bad.replay.jsonl").exists()


def test_import_size_limit_and_extra_fields(world):
    from app.services.replay_service import MAX_IMPORT_BYTES

    head = fx.header("big", "booster_t2") + "\n"
    filler = fx.frame(1, 0, "imu", pad="x" * 100) + "\n"
    big = head + filler * (MAX_IMPORT_BYTES // len(filler) + 1)
    assert code(_import(world, "big", big)) == (422, "INVALID_REQUEST")
    assert world.client.post("/api/replay/import", json={"file_name": "x", "content": "{}", "path": "/tmp/x"}).status_code == 422


def test_import_without_a_data_directory_is_unavailable(tmp_path):
    with World(tmp_path, data_dir=False) as w:
        assert code(_import(w, "x", fx.header("x", "booster_t2"))) == (503, "CAPABILITY_UNAVAILABLE")


def test_replay_never_writes_into_the_unitree_project(world):
    before = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else []
    _import(world, "u", "\n".join(fx.UNITREE_GENERIC).replace("unitree-walk-1", "u-copy"))
    after = sorted(str(p) for p in UNITREE_REPO.rglob("*.replay.jsonl")) if UNITREE_REPO.exists() else []
    assert before == after


# ---- architecture -------------------------------------------------------------------------------------

REPLAY_MODULES = ("models/replay.py", "replay/source.py", "replay/reader.py", "services/replay_service.py", "api/replay.py",
                  "robots/booster_t2/replay.py")
COMMAND_MODULES = ("app.services.motion_requests", "app.services.manipulation_service", "app.services.navigation_service",
                   "app.services.task_service", "app.services.command_guard", "app.services.telemetry_hub", "app.api.teleop",
                   "app.robots.booster_t2.teleop_service", "app.robots.booster_t2.motion_service", "app.robots.unitree_r1.motions",
                   "app.services.robot_scope", "app.services.runtime_manager")
VENDOR = ("booster_robotics_sdk", "unitree_sdk2py", "rclpy", "booster_interface", "cyclonedds", "subprocess", "pickle", "yaml")


def _tree(rel):
    return ast.parse((APP / rel).read_text(encoding="utf-8"))


def test_replay_imports_no_command_path_vendor_sdk_or_code_loader():
    for rel in REPLAY_MODULES:
        tree = _tree(rel)
        names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
        names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]
        for name in names:
            assert not name.startswith(COMMAND_MODULES + VENDOR), f"{rel} imports {name}"
        builtins = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        attrs = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
        assert not builtins & {"eval", "exec", "compile", "__import__", "getattr", "open"}, rel
        assert not attrs & {"import_module", "system", "popen", "run", "Popen", "load_module"}, rel


def test_replay_routes_are_reads_plus_one_data_import():
    routes = {(m, p) for p, ops in create_app(Settings(), run_background=False).openapi()["paths"].items() if p.startswith("/api/replay")
              for m in ops}
    assert routes == {("get", "/api/replay/sessions"), ("get", "/api/replay/sessions/{session_id}"),
                      ("get", "/api/replay/sessions/{session_id}/frames"), ("get", "/api/replay/sessions/{session_id}/state"),
                      ("post", "/api/replay/import")}


def test_payloads_are_parsed_as_strict_json_data():
    from app.replay.reader import parse_json

    for text in ('{"a": NaN}', '{"a": Infinity}'):
        with pytest.raises(ValueError):
            parse_json(text)
    assert parse_json(json.dumps({"code": "__import__('os')"})) == {"code": "__import__('os')"}
