"""RTAB-Map mapping runtime (Navigation page): inputs from the graph, start / stop, saved maps.

The launch is replaced by tests/fake_mapping_launch.py (no ROS) and RTAB-Map's
outputs are written into the ``MappingStore`` as the ROS bridge would, with a
status shaped like the one the T2 mapping node published in the end-to-end
run (tests/sim_t2_room.py).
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

from app.models.cameras import CameraList, CameraStream, CameraStreamState
from app.models.mapping import InputState, MappingRequest, MappingState
from app.robots.booster_t2.cameras import classify_topic
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.mapping_runtime import MappingConfig, MappingRuntime, launch_arguments, map_yaml, pgm, pick_inputs
from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, LOW_STATE, GraphTopic, MappingStore, make_grid

BACKEND = Path(__file__).resolve().parents[1]
LAUNCH = BACKEND / "mapping" / "t2_rtabmap.launch.py"
FAKE = (sys.executable, str(Path(__file__).with_name("fake_mapping_launch.py")))

HEAD_RGB = "/camera/head/color/image_raw"
HEAD_DEPTH = "/camera/head/aligned_depth_to_color/image_raw"
HEAD_INFO = "/camera/head/color/camera_info"


def topic(name: str, type_name: str, publishers: int = 1) -> GraphTopic:
    return GraphTopic(name, (type_name,), publishers)


T2_GRAPH = [topic(HEAD_RGB, IMAGE), topic(HEAD_DEPTH, IMAGE), topic(HEAD_INFO, CAMERA_INFO), topic("/low_state", LOW_STATE)]

STATUS = {
    "stamp": 1.0, "uptime_s": 59.4, "errors": [],
    "camera_info": {"topic": HEAD_INFO, "frame": "head_camera_color_optical_frame", "width": 480, "height": 272, "rate_hz": 8.0, "age_s": 0.06},
    "low_state": {"topic": "/low_state", "rate_hz": 97.5, "age_s": 0.01, "joints": 29},
    "imu": {"source": "low_state", "robot_topic": "/imu/data", "frame": "trunk", "robot_rate_hz": None, "rate_hz": 46.0, "age_s": 0.01, "warning": None},
    "clock": {"mode": "offset", "offset_s": 3.12},
    "tf": {"camera_frame": "head_camera_color_optical_frame", "ground_parent": True, "head_joints": True, "camera_mount": True, "bridge": "identity",
           "detail": "Published: head joints from /low_state, the URDF head camera mount", "warnings": []},
    "body": {"height_m": 0.983, "roll": -0.025, "pitch": 0.034, "head_yaw": 0.25, "head_pitch": -0.25},
    "odometry": {"lost": False, "inliers": 210, "matches": 241, "features": 823, "time_ms": 45.4, "rate_hz": 8.0, "age_s": 0.02, "lost_events": 0},
    "slam": {"node_id": 12, "last_loop_id": 9, "working_memory": 10, "local_graph": 12, "time_ms": 138.6, "rate_hz": 1.0, "age_s": 0.07,
             "loop_closures": 2, "proximity_links": 1},
    "pose": {"frame": "map", "x": -0.322, "y": -0.429, "z": -0.096, "yaw": 0.7209},
    "path": [[0.0, 0.0], [3.0, 0.0], [3.0, 4.0]],
}


class Adapter:
    def __init__(self, rid: str, source: MappingStore | None) -> None:
        self.robot_id = rid
        self.descriptor = SimpleNamespace(name=rid.upper())
        self.source = source
        self.cameras: list[CameraStream] = []

    def mapping_source(self) -> Any:
        return self.source

    def mapping_detail(self) -> str:
        return f"{self.robot_id}: no mapping here"

    def camera_streams(self) -> CameraList:
        return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras)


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
        if robot_id == "active":
            if not allow_active:
                raise AssertionError("commands must name the robot")
            robot_id = self.registry.active_id
        return self.registry.adapters[robot_id]


def until(check: Callable[[], Any], timeout: float = 10.0) -> Any:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        value = check()
        if value:
            return value
        time.sleep(0.05)
    raise AssertionError("condition not met in time")


@pytest.fixture
def env(tmp_path, monkeypatch):
    record = tmp_path / "launch_args.jsonl"
    monkeypatch.setenv("FAKE_MAPPING_ARGS", str(record))
    for var in ("FAKE_MAPPING_CRASH", "FAKE_MAPPING_IGNORE_INT"):
        monkeypatch.delenv(var, raising=False)
    store = MappingStore(classify=classify_topic)
    store.set_graph(T2_GRAPH)
    t2, r1 = Adapter("booster_t2", store), Adapter("unitree_r1", None)
    registry = Registry(t2, r1)
    logs = LogService(200)
    config = MappingConfig(root=tmp_path / "mapping", ros_domain_id=20, command=FAKE, check_install=False, stop_timeout_s=1.0)
    runtime = MappingRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type]
    yield SimpleNamespace(runtime=runtime, store=store, t2=t2, registry=registry, logs=logs, record=record, root=config.root)
    runtime.shutdown()


def launched(env) -> list[dict[str, Any]]:
    return [json.loads(line) for line in env.record.read_text().splitlines()] if env.record.exists() else []


def start(env, **request: Any):
    """Start mapping and wait until the (fake) launch is up, as RTAB-Map is seconds after a click."""
    before = len(launched(env))
    status = env.runtime.configure("booster_t2", MappingRequest(run=True, **request))
    if status.pid and not os.environ.get("FAKE_MAPPING_CRASH"):
        until(lambda: len(launched(env)) > before)
    return status


def stop_and_wait(env) -> None:
    env.runtime.configure("booster_t2", MappingRequest(run=False))
    until(lambda: env.runtime.status("booster_t2").state in (MappingState.IDLE, MappingState.ERROR))


def grid_cells(width: int = 4, height: int = 3) -> bytes:
    cells = bytearray([255] * (width * height))
    cells[0], cells[1], cells[width] = 0, 100, 0
    return bytes(cells)


# ---- inputs from the ROS 2 graph -----------------------------------------------------------------


def test_the_head_camera_and_low_state_are_picked():
    picked = pick_inputs(T2_GRAPH)
    assert (picked.rgb, picked.depth, picked.info, picked.imu) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO, "low_state")
    assert picked.ready and (picked.rgb_transport, picked.depth_transport) == ("raw", "raw")
    assert {r.key: r.state for r in picked.rows} == {"color": InputState.OK, "depth": InputState.OK, "camera_info": InputState.OK,
                                                    "imu": InputState.OK, "tf": InputState.WAITING, "clock": InputState.WAITING}


def test_topics_without_publishers_are_not_inputs():
    """Another program's subscribers make topics appear on the graph; only publishers count."""
    picked = pick_inputs([GraphTopic(t.name, t.types, 0) for t in T2_GRAPH])
    assert not picked.ready
    assert {r.key for r in picked.rows if r.state == InputState.MISSING} == {"color", "depth", "camera_info", "imu"}


def test_the_robots_imu_topic_is_preferred():
    assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU)]).imu == "robot"
    assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU, publishers=0)]).imu == "low_state"


def test_compressed_streams_are_read_through_image_transport():
    graph = [topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic(f"{HEAD_DEPTH}/compressedDepth", COMPRESSED), topic(HEAD_INFO, CAMERA_INFO),
             topic("/low_state", LOW_STATE)]
    picked = pick_inputs(graph)
    assert (picked.rgb, picked.rgb_transport) == (HEAD_RGB, "compressed")
    assert (picked.depth, picked.depth_transport) == (HEAD_DEPTH, "compressedDepth")
    assert picked.rows[0].value == "compressed"


def test_raw_head_streams_beat_compressed_waist_and_overlay_streams():
    graph = [*T2_GRAPH, topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic("/camera/waist/color/image_raw", IMAGE),
             topic("/camera/waist/aligned_depth_to_color/image_raw", IMAGE), topic("/perception/debug/color/image_raw", IMAGE),
             topic("/camera/head/depth/image_rect_raw", IMAGE), topic("/camera/waist/color/camera_info", CAMERA_INFO)]
    picked = pick_inputs(graph)
    assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == (HEAD_RGB, "raw", HEAD_DEPTH, HEAD_INFO)


def test_a_depth_topic_not_named_registered_is_used_with_a_warning():
    graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/depth/image_raw", IMAGE), topic("/camera/color/camera_info", CAMERA_INFO),
             topic("/low_state", LOW_STATE)]
    picked = pick_inputs(graph)
    assert (picked.rgb, picked.depth, picked.info) == ("/camera/color/image_raw", "/camera/depth/image_raw", "/camera/color/camera_info")
    depth = next(r for r in picked.rows if r.key == "depth")
    assert depth.state == InputState.WARNING and "registered" in depth.detail


def test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head():
    """Booster's rules name /camera/color/image_raw the head camera (app/robots/booster_t2/cameras.py)."""
    graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/head_cam/color/image_raw", IMAGE), topic("/low_state", LOW_STATE)]
    assert pick_inputs(graph).rgb == "/camera/head_cam/color/image_raw"
    assert pick_inputs(graph, classify=classify_topic).rgb == "/camera/color/image_raw"


def test_topic_overrides_win():
    graph = [*T2_GRAPH, topic("/other/rgb/compressed", COMPRESSED)]
    picked = pick_inputs(graph, {"rgb": "/other/rgb/compressed", "depth": "/other/depth", "info": "/other/info"})
    assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == ("/other/rgb", "compressed", "/other/depth", "/other/info")


def test_the_launch_declares_every_argument_the_runtime_passes():
    tree = ast.parse(LAUNCH.read_text())
    declared = {n.args[0].value for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "DeclareLaunchArgument"}
    passed = {a.split(":=")[0] for a in launch_arguments(rgb="/c", depth="/d", info="/i", database="/db", new_map=True, decimation=1)}
    assert passed <= declared
    assert "NAMESPACE = \"/booster_t2/mapping\"" in LAUNCH.read_text()  # app/robots/booster_t2/ros/mapping_bridge.py reads it


# ---- start, run, stop --------------------------------------------------------------------------


def test_ready_to_start_and_nothing_runs(env):
    s = env.runtime.status("booster_t2")
    assert (s.state, s.can_start, s.can_stop, s.can_save, s.pid) == (MappingState.IDLE, True, False, False, None)
    assert s.detail.startswith("Ready") and launched(env) == []


def test_a_new_map_launches_rtabmap_with_the_picked_inputs(env):
    s = start(env)
    assert s.state == MappingState.STARTING and s.mode == "new" and s.pid
    args = launched(env)[0]
    assert (args["rgb_topic"], args["depth_topic"], args["camera_info_topic"]) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO)
    assert args["new_map"] == "true" and args["database_path"] == str(env.root / "rtabmap.db")
    assert args["ROS_DOMAIN_ID"] == "20" and args["low_state_topic"] == "/low_state"
    assert s.database.unsaved and not s.can_start and s.can_stop
    assert env.runtime.configure("booster_t2", MappingRequest(run=True)).pid == s.pid  # starting again while mapping does nothing


def test_mapping_state_comes_from_the_mapping_node(env):
    start(env)
    env.store.put_status(json.dumps({**STATUS, "tf": None, "odometry": {}}))
    assert env.runtime.status("booster_t2").state == MappingState.STARTING
    env.store.put_status(json.dumps(STATUS))
    s = env.runtime.status("booster_t2")
    assert s.state == MappingState.MAPPING
    assert (s.odometry.tracking, s.odometry.inliers, s.slam.nodes, s.slam.loop_closures, s.slam.path_length_m) == ("OK", 210, 12, 2, 7.0)
    assert (s.pose.frame, s.pose.x, s.pose.yaw) == ("map", -0.322, 0.7209) and s.path[-1] == (3.0, 4.0)
    assert s.body.height_m == 0.983
    rows = {r.key: r for r in s.inputs}
    assert rows["camera_info"].value == "480×272 · 8 Hz" and rows["imu"].value == "46 Hz" and "converted" in rows["imu"].detail
    assert rows["tf"].state == InputState.OK and rows["clock"].state == InputState.WARNING and rows["clock"].value == "+3.12 s"
    env.store.put_status(json.dumps({**STATUS, "odometry": {**STATUS["odometry"], "lost": True}}))
    s = env.runtime.status("booster_t2")
    assert s.odometry.tracking == "LOST" and "lost" in s.detail


def test_the_grid_is_served_by_seq(env):
    start(env)
    env.store.put_grid(4, 3, 0.5, -1.0, -2.0, grid_cells())
    s = env.runtime.status("booster_t2")
    assert (s.grid.width, s.grid.height, s.grid.resolution_m, s.grid.origin_x, s.grid.origin_y) == (4, 3, 0.5, -1.0, -2.0)
    assert s.grid.url.endswith(f"/navigation/mapping/grid?seq={s.grid.seq}")
    assert (s.grid.free_m2, s.grid.occupied_m2) == (0.5, 0.25)
    assert env.runtime.grid("booster_t2", s.grid.seq).data == grid_cells()
    assert env.runtime.grid("booster_t2", s.grid.seq + 1) is None


def test_stop_lets_rtabmap_save_and_keeps_the_map(env):
    start(env)
    env.store.put_status(json.dumps(STATUS))
    env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
    assert env.runtime.configure("booster_t2", MappingRequest(run=False)).state in (MappingState.STOPPING, MappingState.IDLE)
    until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE)
    s = env.runtime.status("booster_t2")
    assert any("Saving database" in line for line in s.log)
    assert s.path[-1] == (3.0, 4.0) and s.pose is None and s.slam.nodes == 12  # the last run stays on the page
    assert (s.slam.time_ms, s.slam.rate_hz, s.odometry) == (None, None, None)  # nothing updates any more
    assert s.can_save and s.can_start and not (env.root / "launch.pid").exists()
    assert (env.root / "grid.bin").read_bytes() == grid_cells()
    assert any(e.message == "Mapping stopped" for e in env.logs.query(category="navigation"))


def test_save_continue_and_delete_a_map(env):
    start(env)
    env.store.put_status(json.dumps(STATUS))
    env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
    with pytest.raises(ApiProblem) as running:
        env.runtime.save("booster_t2", "office")
    assert "Stop mapping first" in running.value.message
    stop_and_wait(env)
    s = env.runtime.save("booster_t2", "office")
    assert [m.name for m in s.maps] == ["office"] and s.maps[0].nodes == 12 and s.maps[0].width == 4
    assert s.maps[0].grid_url.endswith("/navigation/maps/office/grid")
    assert (s.database.unsaved, s.database.loaded_from) == (False, "office")
    folder = env.root / "maps" / "office"
    assert {p.name for p in folder.iterdir()} == {"rtabmap.db", "map.pgm", "map.yaml", "grid.bin", "grid.json"}
    assert "resolution: 0.050000" in (folder / "map.yaml").read_text()
    with pytest.raises(ApiProblem) as duplicate:
        env.runtime.save("booster_t2", "office")
    assert "already exists" in duplicate.value.message
    assert env.runtime.saved_grid("booster_t2", "office").data == grid_cells()

    # A new map replaces the working one; the saved one is untouched.
    start(env)
    assert env.runtime.status("booster_t2").grid is None  # the old grid is not shown over the new map
    stop_and_wait(env)
    s = start(env, mode="continue", map="office")
    args = launched(env)[-1]
    assert args["new_map"] == "false" and (env.root / "rtabmap.db").read_bytes().startswith(b"fake rtabmap database")
    assert s.mode == "continue" and s.database.loaded_from == "office" and s.grid is not None and s.grid.seq < 0
    stop_and_wait(env)

    assert [m.name for m in env.runtime.delete("booster_t2", "office").maps] == []
    assert env.runtime.status("booster_t2").database.loaded_from is None
    with pytest.raises(ApiProblem) as missing:
        env.runtime.delete("booster_t2", "office")
    assert missing.value.code.value == "NOT_FOUND"


@pytest.mark.parametrize("name", ["../etc", "a/b", "", " office", "x" * 41, "office\n"])
def test_map_names_cannot_escape_the_maps_folder(env, name):
    with pytest.raises(ApiProblem) as bad:
        env.runtime.delete("booster_t2", name)
    assert bad.value.code.value == "INVALID_REQUEST"


def test_continue_needs_a_working_map(env):
    with pytest.raises(ApiProblem) as nothing:
        start(env, mode="continue")
    assert "no map to continue" in nothing.value.message
    with pytest.raises(ApiProblem) as unknown:
        start(env, mode="continue", map="nowhere")
    assert unknown.value.code.value == "NOT_FOUND"


def test_rtabmap_exiting_by_itself_is_an_error(env, monkeypatch):
    monkeypatch.setenv("FAKE_MAPPING_CRASH", "1")
    start(env)
    s = until(lambda: (lambda st: st if st.state == MappingState.ERROR else None)(env.runtime.status("booster_t2")))
    assert "exited by itself (code 1)" in s.detail and "process has died" in s.detail
    assert s.can_start  # it can be started again
    assert any(e.code == "mapping_failed" for e in env.logs.query(category="navigation"))


def test_a_stop_that_hangs_is_escalated(env, monkeypatch):
    monkeypatch.setenv("FAKE_MAPPING_IGNORE_INT", "1")
    pid = start(env).pid
    env.runtime.configure("booster_t2", MappingRequest(run=False))
    assert env.runtime.status("booster_t2").state == MappingState.STOPPING
    until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE, timeout=10.0)
    with pytest.raises(ProcessLookupError):
        os.kill(pid, 0)


def test_only_the_active_robot_maps_and_a_switch_stops_it(env):
    with pytest.raises(ApiProblem) as other:
        env.runtime.configure("unitree_r1", MappingRequest(run=True))
    assert other.value.code.value == "ROBOT_COMMAND_TARGET_MISMATCH"
    start(env)
    env.registry.active_id = "unitree_r1"
    until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE)
    assert any("Active robot changed" in e.message for e in env.logs.query(category="navigation"))


def test_missing_inputs_refuse_to_start(env):
    env.store.set_graph([topic(HEAD_RGB, IMAGE), topic("/low_state", LOW_STATE)])
    with pytest.raises(ApiProblem) as refused:
        start(env)
    assert refused.value.code.value == "COMMAND_REJECTED" and set(refused.value.details["missing"]) == {"depth", "camera_info"}
    assert launched(env) == []


def test_a_robot_without_mapping_still_lists_the_saved_maps(env):
    start(env)
    env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
    stop_and_wait(env)
    env.runtime.save("booster_t2", "lab")
    env.t2.source = None  # e.g. the dashboard in mock mode
    s = env.runtime.status("booster_t2")
    assert (s.state, s.available, s.detail) == (MappingState.UNAVAILABLE, False, "booster_t2: no mapping here")
    assert [m.name for m in s.maps] == ["lab"] and s.grid is not None and s.database.exists
    with pytest.raises(ApiProblem) as unavailable:
        start(env)
    assert unavailable.value.code.value == "CAPABILITY_UNAVAILABLE"


def test_a_restarted_dashboard_shows_the_working_map_from_disk(env):
    start(env)
    env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
    stop_and_wait(env)
    fresh = MappingRuntime(env.registry, Scope(env.registry), LogService(10), env.runtime.config)  # type: ignore[arg-type]
    env.t2.source = MappingStore()
    s = fresh.status("booster_t2")
    assert s.grid is not None and s.grid.seq < 0 and fresh.grid("booster_t2", s.grid.seq).data == grid_cells()


def test_camera_resolution_and_hd_decimation(env):
    env.t2.cameras = [CameraStream(key="head_color", label="Head", kind="color", topic=HEAD_RGB, position="head", state=CameraStreamState.LIVE,
                                   detail="", frame_url="/f", width=1280, height=720, fps=15.0)]
    start(env)
    assert launched(env)[0]["decimation"] == "2"
    env.store.put_status(json.dumps(STATUS))
    rows = {r.key: r for r in env.runtime.status("booster_t2").inputs}
    assert rows["color"].value == "1280×720 · 15 FPS"


# ---- files -------------------------------------------------------------------------------------


def test_map_server_files():
    grid = make_grid(1, 3, 2, 0.05, -1.5, 2.0, bytes([0, 100, 255, 50, 0, 20]))
    image = pgm(grid)
    header, pixels = image.rsplit(b"255\n", 1)
    assert header.startswith(b"P5\n") and b"3 2\n" in header
    assert pixels == bytes([205, 254, 254, 254, 0, 205])  # top row = the grid's last row; 50 % is unknown
    assert map_yaml(grid) == ("image: map.pgm\nresolution: 0.050000\norigin: [-1.500000, 2.000000, 0.0]\n"
                              "negate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.25\n")


def test_malformed_grids_and_status_are_dropped():
    store = MappingStore()
    with pytest.raises(ValueError):
        store.put_grid(4, 3, 0.05, 0.0, 0.0, bytes(5))
    store.put_status("not json")
    store.put_status("[1, 2]")
    assert store.status() == (None, None) and store.grid() is None


def test_the_bridge_draws_only_axis_aligned_grids():
    from app.robots.booster_t2.ros.mapping_bridge import MappingBridge

    store = MappingStore()
    bridge = object.__new__(MappingBridge)
    bridge._store = store

    def msg(qz: float, qw: float) -> Any:
        origin = SimpleNamespace(position=SimpleNamespace(x=-1.0, y=-2.0), orientation=SimpleNamespace(x=0.0, y=0.0, z=qz, w=qw))
        return SimpleNamespace(info=SimpleNamespace(width=2, height=1, resolution=0.05, origin=origin), data=bytes([0, 255]))

    bridge._on_grid(msg(0.38, 0.92))
    assert store.grid() is None
    bridge._on_grid(msg(0.0, 1.0))
    assert store.grid().data == bytes([0, 255]) and store.grid().origin_x == -1.0


# ---- routes ------------------------------------------------------------------------------------


def test_routes_in_mock_mode(mock_client):
    base = "/api/robots/booster_t2/navigation"
    body = mock_client.get(f"{base}/mapping").json()
    assert (body["robot_id"], body["state"], body["available"]) == ("booster_t2", "UNAVAILABLE", False)
    assert "Mock mode" in body["detail"]
    refused = mock_client.put(f"{base}/mapping", json={"run": True})
    assert refused.status_code == 503 and refused.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
    assert mock_client.put(f"{base}/mapping", json={"run": True, "lidar": True}).status_code == 422
    assert mock_client.put("/api/robots/active/navigation/mapping", json={"run": False}).status_code == 400
    assert mock_client.put(f"{base}/mapping", json={"run": False}).status_code == 200  # stopping nothing is fine
    missing = mock_client.get(f"{base}/mapping/grid")
    assert missing.status_code == 404 and missing.json()["detail"]["robot_id"] == "booster_t2"
    assert mock_client.get(f"{base}/maps/office/grid").status_code == 404
    assert mock_client.delete(f"{base}/maps/office").status_code == 404
    bad = mock_client.put(f"{base}/maps/%20office")
    assert bad.status_code == 422 and bad.json()["detail"]["code"] == "INVALID_REQUEST"


def test_grid_route_headers(mock_client, tmp_path):
    runtime = mock_client.app.state.services.mapping
    runtime.config.root = tmp_path / "mapping"
    grid = make_grid(7, 4, 3, 0.05, -1.0, -2.0, grid_cells())
    runtime._set_disk_grid(grid)
    r = mock_client.get("/api/robots/booster_t2/navigation/mapping/grid?seq=7")
    assert r.status_code == 200 and r.content == grid_cells()
    assert {k: r.headers[k] for k in ("x-robot-id", "x-map-seq", "x-map-width", "x-map-height", "x-map-resolution", "x-map-origin-x")} == {
        "x-robot-id": "booster_t2", "x-map-seq": "7", "x-map-width": "4", "x-map-height": "3", "x-map-resolution": "0.050000",
        "x-map-origin-x": "-1.000000"}
    assert mock_client.get("/api/robots/active/navigation/mapping/grid").headers["x-robot-id"] == "booster_t2"


def test_the_api_process_runs_no_ros_for_mapping():
    """rclpy and ROS messages stay in the robot feed (ros/) and the mapping launch."""
    for name in ("app/services/mapping_runtime.py", "app/services/mapping_store.py", "app/models/mapping.py"):
        tree = ast.parse((BACKEND / name).read_text())
        modules = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        modules |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        assert not modules & {"rclpy", "nav_msgs", "sensor_msgs", "std_msgs", "rtabmap_msgs", "mapping"}, name


def test_sigint_reaches_the_whole_launch_group(env):
    """The launch runs in its own process group: the stop signal reaches ros2 launch and its nodes."""
    pid = start(env).pid
    assert os.getpgid(pid) == pid != os.getpgid(0)
    stop_and_wait(env)
    with pytest.raises(ProcessLookupError):
        os.killpg(pid, 0)
