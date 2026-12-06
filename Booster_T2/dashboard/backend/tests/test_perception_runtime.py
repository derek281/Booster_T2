"""Perception runtime: only the functions switched on are loaded and run.

The runtime is driven against a fake worker (tests/fake_perception_worker.py:
the real protocol, no image stack) that logs every message, so these tests
see exactly what was configured and processed. The real worker's pure parts
(obstacles from depth, track ids) are tested when OpenCV is installed.
"""

from __future__ import annotations

import ast
import json
import os
import sys
import time
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable

import pytest

from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState
from app.models.perception_runtime import FunctionState, PerceptionRuntimeStatus
from app.robots.booster_t2.cameras import CameraFrame
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig, pick_sources

BACKEND = Path(__file__).resolve().parents[1]
FAKE = (sys.executable, str(Path(__file__).with_name("fake_perception_worker.py")))


def stream(key: str, kind: str, topic: str, position: str, state: CameraStreamState = CameraStreamState.LIVE) -> CameraStream:
    return CameraStream(key=key, label=key, kind=kind, topic=topic, position=position, state=state, detail="", frame_url=f"/f/{key}")


def frame(seq: int, encoding: str = "bgr8") -> CameraFrame:
    return CameraFrame(seq=seq, media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=bytes(12), width=2,
                       height=2, encoding=encoding, step=6)


class Adapter:
    def __init__(self, rid: str, cameras: list[CameraStream]) -> None:
        self.robot_id = rid
        self.descriptor = SimpleNamespace(name=rid.upper())
        self.cameras = cameras
        self.frames: dict[str, CameraFrame] = {}

    def camera_streams(self) -> CameraList:
        return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras)

    def camera_frame(self, key: str) -> Any:
        return self.frames.get(key)


class Registry:
    def __init__(self, *adapters: Adapter) -> None:
        self.adapters = {a.robot_id: a for a in adapters}
        self.active_id = adapters[0].robot_id

    def active(self) -> Any:
        return SimpleNamespace(id=self.active_id)

    def adapter(self, rid: str) -> Any:
        return self.adapters.get(rid)


class Scope:
    def __init__(self, registry: Registry) -> None:
        self.registry = registry

    def resolve(self, robot_id: str, *, allow_active: bool = False) -> Any:
        rid = self.registry.active_id if robot_id == "active" and allow_active else robot_id
        return self.registry.adapters[rid]


@pytest.fixture
def env(tmp_path, monkeypatch):
    log = tmp_path / "worker_calls.jsonl"
    monkeypatch.setenv("FAKE_WORKER_LOG", str(log))
    monkeypatch.delenv("FAKE_WORKER_MISSING", raising=False)
    head = stream("head_color", "color", "/camera/head/color/image_raw", "head")
    waist = stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist")
    t2 = Adapter("booster_t2", [head, waist])
    r1 = Adapter("unitree_r1", [])
    registry = Registry(t2, r1)
    logs = LogService(200)
    config = RuntimeConfig(model_dirs=[str(tmp_path)], faces_dir=str(tmp_path / "faces"), faces_db=str(tmp_path / "faces.db"), max_hz=50.0,
                           command=FAKE)
    runtime = PerceptionRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type]
    yield SimpleNamespace(runtime=runtime, t2=t2, registry=registry, log=log, logs=logs)
    runtime.shutdown()


def calls(log: Path, op: str) -> list[dict[str, Any]]:
    if not log.exists():
        return []
    return [c for c in map(json.loads, log.read_text().splitlines()) if c["op"] == op]


def until(check: Callable[[], Any], timeout: float = 15.0) -> Any:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            value = check()
        except StopIteration:  # next(...) found nothing yet
            value = None
        if value:
            return value
        time.sleep(0.05)
    raise AssertionError("condition not met in time")


def states(status: PerceptionRuntimeStatus) -> dict[str, FunctionState]:
    return {f.key: f.state for f in status.functions}


def pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


# ---- nothing on: nothing runs ------------------------------------------------------------------


def test_everything_is_off_at_start_and_no_worker_runs(env):
    s = env.runtime.status("booster_t2")
    assert set(states(s).values()) == {FunctionState.OFF}
    assert not s.worker.running and s.worker.pid is None and s.results is None
    env.runtime.configure("booster_t2", {"detections": False})
    time.sleep(0.3)
    assert not env.runtime.status("booster_t2").worker.running and calls(env.log, "configure") == []


# ---- one function on: only it loads and runs ---------------------------------------------------


def test_only_the_selected_function_is_loaded_and_run(env):
    env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")}
    env.runtime.configure("booster_t2", {"detections": True})
    s = until(lambda: (st := env.runtime.status("booster_t2")).results and st)
    assert calls(env.log, "configure")[-1]["functions"] == ["detections"]
    assert states(s) == {"detections": FunctionState.RUNNING, "faces": FunctionState.OFF, "poses": FunctionState.OFF,
                         "obstacles": FunctionState.OFF}
    assert s.results.detections and s.results.faces is None and s.results.poses is None and s.results.obstacles is None
    # Obstacles are off: the depth frame is not even sent to the worker.
    assert all(c["depth"] is None and c["loaded"] == ["detections"] for c in calls(env.log, "process"))
    assert s.worker.running and s.color_source and s.color_source.key == "head_color"


def test_switching_a_function_off_stops_it_and_all_off_stops_the_worker(env):
    env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")}
    env.runtime.configure("booster_t2", {"detections": True, "obstacles": True})
    s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.obstacles and st)
    pid = s.worker.pid
    assert pid and calls(env.log, "process")[-1]["depth"] is not None

    env.runtime.configure("booster_t2", {"detections": False})
    until(lambda: calls(env.log, "configure")[-1]["functions"] == ["obstacles"])
    env.t2.frames = {"head_color": frame(2), "waist_depth": frame(2, "16uc1")}
    s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.detections is None and st)
    assert states(s)["detections"] == FunctionState.OFF and s.results.obstacles
    # Only obstacles run now: no colour function needs the colour frame.
    assert calls(env.log, "process")[-1]["color"] is None and calls(env.log, "process")[-1]["loaded"] == ["obstacles"]

    env.runtime.configure("booster_t2", {"obstacles": False})
    until(lambda: not pid_alive(pid))
    s = env.runtime.status("booster_t2")
    assert not s.worker.running and s.results is None and set(states(s).values()) == {FunctionState.OFF}


def test_a_frame_is_processed_once(env):
    env.t2.frames = {"head_color": frame(7)}
    env.runtime.configure("booster_t2", {"poses": True})
    until(lambda: env.runtime.status("booster_t2").results)
    time.sleep(0.4)
    assert len(calls(env.log, "process")) == 1
    env.t2.frames = {"head_color": frame(8)}
    until(lambda: len(calls(env.log, "process")) == 2)


def test_processed_frames_are_kept_by_result_seq(env):
    env.t2.frames = {"head_color": frame(1)}
    env.runtime.configure("booster_t2", {"faces": True})
    s = until(lambda: env.runtime.status("booster_t2").results)
    assert env.runtime.frame("booster_t2", "color", s.seq) == (s.seq, b"\xff\xd8color")
    assert env.runtime.frame("booster_t2", "depth", s.seq) is None
    assert env.runtime.frame("booster_t2", "color", s.seq + 99) is None
    assert s.color and s.color.url == f"/api/robots/booster_t2/perception/runtime/frames/color?seq={s.seq}"


# ---- reasons -----------------------------------------------------------------------------------


def test_obstacles_without_a_depth_stream_wait_with_the_reason(env):
    env.t2.cameras = [env.t2.cameras[0]]
    env.t2.frames = {"head_color": frame(1)}
    env.runtime.configure("booster_t2", {"obstacles": True})
    f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.key == "obstacles" and f.state != "STARTING"))
    assert f.state == FunctionState.WAITING and "depth" in f.detail


def test_a_missing_model_is_an_error_and_the_others_still_run(env, monkeypatch):
    monkeypatch.setenv("FAKE_WORKER_MISSING", "poses")
    env.t2.frames = {"head_color": frame(1)}
    env.runtime.configure("booster_t2", {"poses": True, "detections": True})
    s = until(lambda: (st := env.runtime.status("booster_t2")).results and st)
    f = {f.key: f for f in s.functions}
    assert f["poses"].state == FunctionState.ERROR and "model not found" in f["poses"].detail
    assert f["detections"].state == FunctionState.RUNNING


def test_a_worker_that_cannot_start_is_reported(env):
    env.runtime.config.command = (sys.executable, "-c", "import sys; sys.exit(3)")
    env.runtime.configure("booster_t2", {"detections": True})
    f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.state == FunctionState.ERROR))
    assert "could not start" in f.detail and "code 3" in f.detail


def test_only_the_active_robot_can_switch_functions_on(env):
    with pytest.raises(ApiProblem) as err:
        env.runtime.configure("unitree_r1", {"detections": True})
    assert err.value.status_code == 409
    s = env.runtime.status("unitree_r1")
    assert not s.active and "not the active robot" in s.detail


def test_switching_robots_switches_everything_off(env):
    env.t2.frames = {"head_color": frame(1)}
    env.runtime.configure("booster_t2", {"detections": True})
    pid = until(lambda: env.runtime.status("booster_t2").worker.pid)
    env.registry.active_id = "unitree_r1"
    until(lambda: not pid_alive(pid))
    assert set(states(env.runtime.status("booster_t2")).values()) == {FunctionState.OFF}


def test_switching_is_logged(env):
    env.runtime.configure("booster_t2", {"detections": True, "faces": True})
    entry = env.logs.query(category="perception")[-1]
    assert entry.message == "Perception functions on: YOLO Detection, Face Recognition" and entry.robot_id == "booster_t2"


# ---- source choice -----------------------------------------------------------------------------


def test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays():
    cams = CameraList(robot_id="booster_t2", available=True, detail="", cameras=[
        stream("debug_image_color", "color", "/perception/debug_image", "other"),
        stream("front_color", "color", "/camera/front/color/image_raw", "other"),
        stream("head_color", "color", "/camera/color/image_raw", "head"),
        stream("head_depth", "depth", "/camera/head/depth/image_raw", "head"),
        stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist"),
    ])
    color, depth = pick_sources(cams)
    assert color and color.key == "head_color" and depth and depth.key == "waist_depth"
    color, _ = pick_sources(CameraList(robot_id="booster_t2", available=True, detail="", cameras=[cams.cameras[0]]))
    assert color is None


# ---- API ---------------------------------------------------------------------------------------


def test_routes(mock_client, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_WORKER_LOG", str(tmp_path / "calls.jsonl"))
    runtime = mock_client.app.state.services.perception_runtime
    runtime.config.command = FAKE
    base = "/api/robots/booster_t2/perception/runtime"
    body = mock_client.get(base).json()
    assert body["robot_id"] == "booster_t2" and [f["state"] for f in body["functions"]] == ["OFF"] * 4
    assert body["zones"] == {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0}
    assert mock_client.put(base, json={"functions": {"lidar": True}}).status_code == 422
    body = mock_client.put(base, json={"functions": {"detections": True}}).json()
    assert [f["enabled"] for f in body["functions"]] == [True, False, False, False]
    assert mock_client.put("/api/robots/active/perception/runtime", json={"functions": {"detections": False}}).status_code == 400
    body = mock_client.put(base, json={"functions": {"detections": False}}).json()
    assert not any(f["enabled"] for f in body["functions"])
    r = mock_client.get(f"{base}/frames/color")
    assert r.status_code == 404 and mock_client.get(f"{base}/frames/thermal").status_code == 404


# ---- architecture ------------------------------------------------------------------------------


def test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker():
    used = set()
    for path in (BACKEND / "app").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        used |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("perception_worker")}
    assert used == {"perception_worker.protocol", "perception_worker.face_db"}
    for module in ("protocol.py", "face_db.py"):
        tree = ast.parse((BACKEND / "perception_worker" / module).read_text(encoding="utf-8"))
        imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module != "__future__"}
        assert imported <= {"json", "struct", "sqlite3", "time", "unicodedata", "contextlib", "pathlib", "typing"}, (module, imported)


# ---- the real worker's pure parts (OpenCV / numpy) ---------------------------------------------


def test_obstacles_from_depth_and_zones():
    np = pytest.importorskip("numpy")
    pytest.importorskip("cv2")
    from perception_worker.functions import ZONES, Obstacles

    d = np.full((480, 640), 4.0, np.float32)
    d[250:400, 200:350] = 0.8
    d[100:300, 450:520] = 1.7
    out = Obstacles(dict(ZONES)).run(d)
    assert [(o["id"], o["distance_m"], o["zone"]) for o in out["obstacles"]] == [(1, 0.8, "warning"), (2, 1.7, "caution")]
    assert (out["warning"], out["caution"], out["safe"], out["closest_m"]) == (1, 1, 0, 0.8)
    assert Obstacles(dict(ZONES)).run(np.zeros((48, 64), np.float32))["closest_m"] is None


def test_track_ids_follow_a_box():
    pytest.importorskip("cv2")
    from perception_worker.functions import IouTracker

    t = IouTracker()
    a, b = {"x": 0, "y": 0, "width": 10, "height": 10}, {"x": 50, "y": 0, "width": 10, "height": 10}
    assert t.update([a, b], 0.0) == [1, 2]
    assert t.update([{**b, "x": 51}, {**a, "x": 1}], 0.1) == [2, 1]
    assert t.update([a], 5.0) == [3]
