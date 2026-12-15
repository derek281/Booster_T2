# Source atlas · Part 47

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_046.md) · [Next part](part_048.md)

<a id="f-2a3d1defa9b48d"></a>

#### 10.414 Booster_T2/dashboard/backend/tests/test_mapping_runtime.py

- Package and format — · python · test/development. 500 lines.
- Role RTAB-Map mapping runtime (Navigation page): inputs from the graph, start / stop, saved maps..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/mapping.py](part_036.md#f-d7e49394fcacc4), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py](part_038.md#f-ebf66fa17dee1a), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/mapping_store.py](part_042.md#f-a2c0f84de4f29f).
- Referenced by No incoming static filename match.
- Definitions topic L39, Adapter L62, Registry L79, Scope L91, until L103, env L114, launched L130, start L134, stop_and_wait L143, grid_cells L148, test_the_head_camera_and_low_state_are_picked L157, test_topics_without_publishers_are_not_inputs L165, test_the_robots_imu_topic_is_preferred L172, test_compressed_streams_are_read_through_image_transport L177, test_raw_head_streams_beat_compressed_waist_and_overlay_streams L186, test_a_depth_topic_not_named_registered_is_used_with_a_warning L194, test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head L203, test_topic_overrides_win L210, test_the_launch_declares_every_argument_the_runtime_passes L216, test_ready_to_start_and_nothing_runs L227, test_a_new_map_launches_rtabmap_with_the_picked_inputs L233, test_mapping_state_comes_from_the_mapping_node L244, test_the_grid_is_served_by_seq L262, test_stop_lets_rtabmap_save_and_keeps_the_map L273, test_save_continue_and_delete_a_map L288, test_map_names_cannot_escape_the_maps_folder L326, test_continue_needs_a_working_map L332, test_rtabmap_exiting_by_itself_is_an_error L341, test_a_stop_that_hangs_is_escalated L350, test_only_the_active_robot_maps_and_a_switch_stops_it L360, test_missing_inputs_refuse_to_start L370, test_a_robot_without_mapping_still_lists_the_saved_maps L378, test_a_restarted_dashboard_shows_the_working_map_from_disk L392, test_camera_resolution_and_hd_decimation L402, test_map_server_files L415, test_malformed_grids_and_status_are_dropped L425, test_the_bridge_draws_only_axis_aligned_grids L434, test_routes_in_mock_mode L454, test_grid_route_headers L472, test_the_api_process_runs_no_ros_for_mapping L485, test_sigint_reaches_the_whole_launch_group L494, __init__ L63, mapping_source L69, mapping_detail L72, camera_streams L75, __init__ L80, active L84, adapter L87, __init__ L92, resolve L95, msg L441.

**Original source with line numbers**

```python
    1  """RTAB-Map mapping runtime (Navigation page): inputs from the graph, start / stop, saved maps.
    2  
    3  The launch is replaced by tests/fake_mapping_launch.py (no ROS) and RTAB-Map's
    4  outputs are written into the ``MappingStore`` as the ROS bridge would, with a
    5  status shaped like the one the T2 mapping node published in the end-to-end
    6  run (tests/sim_t2_room.py).
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import ast
   12  import json
   13  import os
   14  import sys
   15  import time
   16  from pathlib import Path
   17  from types import SimpleNamespace
   18  from typing import Any, Callable
   19  
   20  import pytest
   21  
   22  from app.models.cameras import CameraList, CameraStream, CameraStreamState
   23  from app.models.mapping import InputState, MappingRequest, MappingState
   24  from app.robots.booster_t2.cameras import classify_topic
   25  from app.services.errors import ApiProblem
   26  from app.services.log_service import LogService
   27  from app.services.mapping_runtime import MappingConfig, MappingRuntime, launch_arguments, map_yaml, pgm, pick_inputs
   28  from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, LOW_STATE, GraphTopic, MappingStore, make_grid
   29  
   30  BACKEND = Path(__file__).resolve().parents[1]
   31  LAUNCH = BACKEND / "mapping" / "t2_rtabmap.launch.py"
   32  FAKE = (sys.executable, str(Path(__file__).with_name("fake_mapping_launch.py")))
   33  
   34  HEAD_RGB = "/camera/head/color/image_raw"
   35  HEAD_DEPTH = "/camera/head/aligned_depth_to_color/image_raw"
   36  HEAD_INFO = "/camera/head/color/camera_info"
   37  
   38  
   39  def topic(name: str, type_name: str, publishers: int = 1) -> GraphTopic:
   40      return GraphTopic(name, (type_name,), publishers)
   41  
   42  
   43  T2_GRAPH = [topic(HEAD_RGB, IMAGE), topic(HEAD_DEPTH, IMAGE), topic(HEAD_INFO, CAMERA_INFO), topic("/low_state", LOW_STATE)]
   44  
   45  STATUS = {
   46      "stamp": 1.0, "uptime_s": 59.4, "errors": [],
   47      "camera_info": {"topic": HEAD_INFO, "frame": "head_camera_color_optical_frame", "width": 480, "height": 272, "rate_hz": 8.0, "age_s": 0.06},
   48      "low_state": {"topic": "/low_state", "rate_hz": 97.5, "age_s": 0.01, "joints": 29},
   49      "imu": {"source": "low_state", "robot_topic": "/imu/data", "frame": "trunk", "robot_rate_hz": None, "rate_hz": 46.0, "age_s": 0.01, "warning": None},
   50      "clock": {"mode": "offset", "offset_s": 3.12},
   51      "tf": {"camera_frame": "head_camera_color_optical_frame", "ground_parent": True, "head_joints": True, "camera_mount": True, "bridge": "identity",
   52             "detail": "Published: head joints from /low_state, the URDF head camera mount", "warnings": []},
   53      "body": {"height_m": 0.983, "roll": -0.025, "pitch": 0.034, "head_yaw": 0.25, "head_pitch": -0.25},
   54      "odometry": {"lost": False, "inliers": 210, "matches": 241, "features": 823, "time_ms": 45.4, "rate_hz": 8.0, "age_s": 0.02, "lost_events": 0},
   55      "slam": {"node_id": 12, "last_loop_id": 9, "working_memory": 10, "local_graph": 12, "time_ms": 138.6, "rate_hz": 1.0, "age_s": 0.07,
   56               "loop_closures": 2, "proximity_links": 1},
   57      "pose": {"frame": "map", "x": -0.322, "y": -0.429, "z": -0.096, "yaw": 0.7209},
   58      "path": [[0.0, 0.0], [3.0, 0.0], [3.0, 4.0]],
   59  }
   60  
   61  
   62  class Adapter:
   63      def __init__(self, rid: str, source: MappingStore | None) -> None:
   64          self.robot_id = rid
   65          self.descriptor = SimpleNamespace(name=rid.upper())
   66          self.source = source
   67          self.cameras: list[CameraStream] = []
   68  
   69      def mapping_source(self) -> Any:
   70          return self.source
   71  
   72      def mapping_detail(self) -> str:
   73          return f"{self.robot_id}: no mapping here"
   74  
   75      def camera_streams(self) -> CameraList:
   76          return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras)
   77  
   78  
   79  class Registry:
   80      def __init__(self, *adapters: Adapter) -> None:
   81          self.adapters = {a.robot_id: a for a in adapters}
   82          self.active_id = adapters[0].robot_id
   83  
   84      def active(self) -> Any:
   85          return SimpleNamespace(id=self.active_id)
   86  
   87      def adapter(self, rid: str) -> Any:
   88          return self.adapters.get(rid)
   89  
   90  
   91  class Scope:
   92      def __init__(self, registry: Registry) -> None:
   93          self.registry = registry
   94  
   95      def resolve(self, robot_id: str, *, allow_active: bool = False) -> Any:
   96          if robot_id == "active":
   97              if not allow_active:
   98                  raise AssertionError("commands must name the robot")
   99              robot_id = self.registry.active_id
  100          return self.registry.adapters[robot_id]
  101  
  102  
  103  def until(check: Callable[[], Any], timeout: float = 10.0) -> Any:
  104      deadline = time.monotonic() + timeout
  105      while time.monotonic() < deadline:
  106          value = check()
  107          if value:
  108              return value
  109          time.sleep(0.05)
  110      raise AssertionError("condition not met in time")
  111  
  112  
  113  @pytest.fixture
  114  def env(tmp_path, monkeypatch):
  115      record = tmp_path / "launch_args.jsonl"
  116      monkeypatch.setenv("FAKE_MAPPING_ARGS", str(record))
  117      for var in ("FAKE_MAPPING_CRASH", "FAKE_MAPPING_IGNORE_INT"):
  118          monkeypatch.delenv(var, raising=False)
  119      store = MappingStore(classify=classify_topic)
  120      store.set_graph(T2_GRAPH)
  121      t2, r1 = Adapter("booster_t2", store), Adapter("unitree_r1", None)
  122      registry = Registry(t2, r1)
  123      logs = LogService(200)
  124      config = MappingConfig(root=tmp_path / "mapping", ros_domain_id=20, command=FAKE, check_install=False, stop_timeout_s=1.0)
  125      runtime = MappingRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type]
  126      yield SimpleNamespace(runtime=runtime, store=store, t2=t2, registry=registry, logs=logs, record=record, root=config.root)
  127      runtime.shutdown()
  128  
  129  
  130  def launched(env) -> list[dict[str, Any]]:
  131      return [json.loads(line) for line in env.record.read_text().splitlines()] if env.record.exists() else []
  132  
  133  
  134  def start(env, **request: Any):
  135      """Start mapping and wait until the (fake) launch is up, as RTAB-Map is seconds after a click."""
  136      before = len(launched(env))
  137      status = env.runtime.configure("booster_t2", MappingRequest(run=True, **request))
  138      if status.pid and not os.environ.get("FAKE_MAPPING_CRASH"):
  139          until(lambda: len(launched(env)) > before)
  140      return status
  141  
  142  
  143  def stop_and_wait(env) -> None:
  144      env.runtime.configure("booster_t2", MappingRequest(run=False))
  145      until(lambda: env.runtime.status("booster_t2").state in (MappingState.IDLE, MappingState.ERROR))
  146  
  147  
  148  def grid_cells(width: int = 4, height: int = 3) -> bytes:
  149      cells = bytearray([255] * (width * height))
  150      cells[0], cells[1], cells[width] = 0, 100, 0
  151      return bytes(cells)
  152  
  153  
  154  # ---- inputs from the ROS 2 graph -----------------------------------------------------------------
  155  
  156  
  157  def test_the_head_camera_and_low_state_are_picked():
  158      picked = pick_inputs(T2_GRAPH)
  159      assert (picked.rgb, picked.depth, picked.info, picked.imu) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO, "low_state")
  160      assert picked.ready and (picked.rgb_transport, picked.depth_transport) == ("raw", "raw")
  161      assert {r.key: r.state for r in picked.rows} == {"color": InputState.OK, "depth": InputState.OK, "camera_info": InputState.OK,
  162                                                      "imu": InputState.OK, "tf": InputState.WAITING, "clock": InputState.WAITING}
  163  
  164  
  165  def test_topics_without_publishers_are_not_inputs():
  166      """Another program's subscribers make topics appear on the graph; only publishers count."""
  167      picked = pick_inputs([GraphTopic(t.name, t.types, 0) for t in T2_GRAPH])
  168      assert not picked.ready
  169      assert {r.key for r in picked.rows if r.state == InputState.MISSING} == {"color", "depth", "camera_info", "imu"}
  170  
  171  
  172  def test_the_robots_imu_topic_is_preferred():
  173      assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU)]).imu == "robot"
  174      assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU, publishers=0)]).imu == "low_state"
  175  
  176  
  177  def test_compressed_streams_are_read_through_image_transport():
  178      graph = [topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic(f"{HEAD_DEPTH}/compressedDepth", COMPRESSED), topic(HEAD_INFO, CAMERA_INFO),
  179               topic("/low_state", LOW_STATE)]
  180      picked = pick_inputs(graph)
  181      assert (picked.rgb, picked.rgb_transport) == (HEAD_RGB, "compressed")
  182      assert (picked.depth, picked.depth_transport) == (HEAD_DEPTH, "compressedDepth")
  183      assert picked.rows[0].value == "compressed"
  184  
  185  
  186  def test_raw_head_streams_beat_compressed_waist_and_overlay_streams():
  187      graph = [*T2_GRAPH, topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic("/camera/waist/color/image_raw", IMAGE),
  188               topic("/camera/waist/aligned_depth_to_color/image_raw", IMAGE), topic("/perception/debug/color/image_raw", IMAGE),
  189               topic("/camera/head/depth/image_rect_raw", IMAGE), topic("/camera/waist/color/camera_info", CAMERA_INFO)]
  190      picked = pick_inputs(graph)
  191      assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == (HEAD_RGB, "raw", HEAD_DEPTH, HEAD_INFO)
  192  
  193  
  194  def test_a_depth_topic_not_named_registered_is_used_with_a_warning():
  195      graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/depth/image_raw", IMAGE), topic("/camera/color/camera_info", CAMERA_INFO),
  196               topic("/low_state", LOW_STATE)]
  197      picked = pick_inputs(graph)
  198      assert (picked.rgb, picked.depth, picked.info) == ("/camera/color/image_raw", "/camera/depth/image_raw", "/camera/color/camera_info")
  199      depth = next(r for r in picked.rows if r.key == "depth")
  200      assert depth.state == InputState.WARNING and "registered" in depth.detail
  201  
  202  
  203  def test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head():
  204      """Booster's rules name /camera/color/image_raw the head camera (app/robots/booster_t2/cameras.py)."""
  205      graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/head_cam/color/image_raw", IMAGE), topic("/low_state", LOW_STATE)]
  206      assert pick_inputs(graph).rgb == "/camera/head_cam/color/image_raw"
  207      assert pick_inputs(graph, classify=classify_topic).rgb == "/camera/color/image_raw"
  208  
  209  
  210  def test_topic_overrides_win():
  211      graph = [*T2_GRAPH, topic("/other/rgb/compressed", COMPRESSED)]
  212      picked = pick_inputs(graph, {"rgb": "/other/rgb/compressed", "depth": "/other/depth", "info": "/other/info"})
  213      assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == ("/other/rgb", "compressed", "/other/depth", "/other/info")
  214  
  215  
  216  def test_the_launch_declares_every_argument_the_runtime_passes():
  217      tree = ast.parse(LAUNCH.read_text())
  218      declared = {n.args[0].value for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "DeclareLaunchArgument"}
  219      passed = {a.split(":=")[0] for a in launch_arguments(rgb="/c", depth="/d", info="/i", database="/db", new_map=True, decimation=1)}
  220      assert passed <= declared
  221      assert "NAMESPACE = \"/booster_t2/mapping\"" in LAUNCH.read_text()  # app/robots/booster_t2/ros/mapping_bridge.py reads it
  222  
  223  
  224  # ---- start, run, stop --------------------------------------------------------------------------
  225  
  226  
  227  def test_ready_to_start_and_nothing_runs(env):
  228      s = env.runtime.status("booster_t2")
  229      assert (s.state, s.can_start, s.can_stop, s.can_save, s.pid) == (MappingState.IDLE, True, False, False, None)
  230      assert s.detail.startswith("Ready") and launched(env) == []
  231  
  232  
  233  def test_a_new_map_launches_rtabmap_with_the_picked_inputs(env):
  234      s = start(env)
  235      assert s.state == MappingState.STARTING and s.mode == "new" and s.pid
  236      args = launched(env)[0]
  237      assert (args["rgb_topic"], args["depth_topic"], args["camera_info_topic"]) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO)
  238      assert args["new_map"] == "true" and args["database_path"] == str(env.root / "rtabmap.db")
  239      assert args["ROS_DOMAIN_ID"] == "20" and args["low_state_topic"] == "/low_state"
  240      assert s.database.unsaved and not s.can_start and s.can_stop
  241      assert env.runtime.configure("booster_t2", MappingRequest(run=True)).pid == s.pid  # starting again while mapping does nothing
  242  
  243  
  244  def test_mapping_state_comes_from_the_mapping_node(env):
  245      start(env)
  246      env.store.put_status(json.dumps({**STATUS, "tf": None, "odometry": {}}))
  247      assert env.runtime.status("booster_t2").state == MappingState.STARTING
  248      env.store.put_status(json.dumps(STATUS))
  249      s = env.runtime.status("booster_t2")
  250      assert s.state == MappingState.MAPPING
  251      assert (s.odometry.tracking, s.odometry.inliers, s.slam.nodes, s.slam.loop_closures, s.slam.path_length_m) == ("OK", 210, 12, 2, 7.0)
  252      assert (s.pose.frame, s.pose.x, s.pose.yaw) == ("map", -0.322, 0.7209) and s.path[-1] == (3.0, 4.0)
  253      assert s.body.height_m == 0.983
  254      rows = {r.key: r for r in s.inputs}
  255      assert rows["camera_info"].value == "480×272 · 8 Hz" and rows["imu"].value == "46 Hz" and "converted" in rows["imu"].detail
  256      assert rows["tf"].state == InputState.OK and rows["clock"].state == InputState.WARNING and rows["clock"].value == "+3.12 s"
  257      env.store.put_status(json.dumps({**STATUS, "odometry": {**STATUS["odometry"], "lost": True}}))
  258      s = env.runtime.status("booster_t2")
  259      assert s.odometry.tracking == "LOST" and "lost" in s.detail
  260  
  261  
  262  def test_the_grid_is_served_by_seq(env):
  263      start(env)
  264      env.store.put_grid(4, 3, 0.5, -1.0, -2.0, grid_cells())
  265      s = env.runtime.status("booster_t2")
  266      assert (s.grid.width, s.grid.height, s.grid.resolution_m, s.grid.origin_x, s.grid.origin_y) == (4, 3, 0.5, -1.0, -2.0)
  267      assert s.grid.url.endswith(f"/navigation/mapping/grid?seq={s.grid.seq}")
  268      assert (s.grid.free_m2, s.grid.occupied_m2) == (0.5, 0.25)
  269      assert env.runtime.grid("booster_t2", s.grid.seq).data == grid_cells()
  270      assert env.runtime.grid("booster_t2", s.grid.seq + 1) is None
  271  
  272  
  273  def test_stop_lets_rtabmap_save_and_keeps_the_map(env):
  274      start(env)
  275      env.store.put_status(json.dumps(STATUS))
  276      env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
  277      assert env.runtime.configure("booster_t2", MappingRequest(run=False)).state in (MappingState.STOPPING, MappingState.IDLE)
  278      until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE)
  279      s = env.runtime.status("booster_t2")
  280      assert any("Saving database" in line for line in s.log)
  281      assert s.path[-1] == (3.0, 4.0) and s.pose is None and s.slam.nodes == 12  # the last run stays on the page
  282      assert (s.slam.time_ms, s.slam.rate_hz, s.odometry) == (None, None, None)  # nothing updates any more
  283      assert s.can_save and s.can_start and not (env.root / "launch.pid").exists()
  284      assert (env.root / "grid.bin").read_bytes() == grid_cells()
  285      assert any(e.message == "Mapping stopped" for e in env.logs.query(category="navigation"))
  286  
  287  
  288  def test_save_continue_and_delete_a_map(env):
  289      start(env)
  290      env.store.put_status(json.dumps(STATUS))
  291      env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
  292      with pytest.raises(ApiProblem) as running:
  293          env.runtime.save("booster_t2", "office")
  294      assert "Stop mapping first" in running.value.message
  295      stop_and_wait(env)
  296      s = env.runtime.save("booster_t2", "office")
  297      assert [m.name for m in s.maps] == ["office"] and s.maps[0].nodes == 12 and s.maps[0].width == 4
  298      assert s.maps[0].grid_url.endswith("/navigation/maps/office/grid")
  299      assert (s.database.unsaved, s.database.loaded_from) == (False, "office")
  300      folder = env.root / "maps" / "office"
  301      assert {p.name for p in folder.iterdir()} == {"rtabmap.db", "map.pgm", "map.yaml", "grid.bin", "grid.json"}
  302      assert "resolution: 0.050000" in (folder / "map.yaml").read_text()
  303      with pytest.raises(ApiProblem) as duplicate:
  304          env.runtime.save("booster_t2", "office")
  305      assert "already exists" in duplicate.value.message
  306      assert env.runtime.saved_grid("booster_t2", "office").data == grid_cells()
  307  
  308      # A new map replaces the working one; the saved one is untouched.
  309      start(env)
  310      assert env.runtime.status("booster_t2").grid is None  # the old grid is not shown over the new map
  311      stop_and_wait(env)
  312      s = start(env, mode="continue", map="office")
  313      args = launched(env)[-1]
  314      assert args["new_map"] == "false" and (env.root / "rtabmap.db").read_bytes().startswith(b"fake rtabmap database")
  315      assert s.mode == "continue" and s.database.loaded_from == "office" and s.grid is not None and s.grid.seq < 0
  316      stop_and_wait(env)
  317  
  318      assert [m.name for m in env.runtime.delete("booster_t2", "office").maps] == []
  319      assert env.runtime.status("booster_t2").database.loaded_from is None
  320      with pytest.raises(ApiProblem) as missing:
  321          env.runtime.delete("booster_t2", "office")
  322      assert missing.value.code.value == "NOT_FOUND"
  323  
  324  
  325  @pytest.mark.parametrize("name", ["../etc", "a/b", "", " office", "x" * 41, "office\n"])
  326  def test_map_names_cannot_escape_the_maps_folder(env, name):
  327      with pytest.raises(ApiProblem) as bad:
  328          env.runtime.delete("booster_t2", name)
  329      assert bad.value.code.value == "INVALID_REQUEST"
  330  
  331  
  332  def test_continue_needs_a_working_map(env):
  333      with pytest.raises(ApiProblem) as nothing:
  334          start(env, mode="continue")
  335      assert "no map to continue" in nothing.value.message
  336      with pytest.raises(ApiProblem) as unknown:
  337          start(env, mode="continue", map="nowhere")
  338      assert unknown.value.code.value == "NOT_FOUND"
  339  
  340  
  341  def test_rtabmap_exiting_by_itself_is_an_error(env, monkeypatch):
  342      monkeypatch.setenv("FAKE_MAPPING_CRASH", "1")
  343      start(env)
  344      s = until(lambda: (lambda st: st if st.state == MappingState.ERROR else None)(env.runtime.status("booster_t2")))
  345      assert "exited by itself (code 1)" in s.detail and "process has died" in s.detail
  346      assert s.can_start  # it can be started again
  347      assert any(e.code == "mapping_failed" for e in env.logs.query(category="navigation"))
  348  
  349  
  350  def test_a_stop_that_hangs_is_escalated(env, monkeypatch):
  351      monkeypatch.setenv("FAKE_MAPPING_IGNORE_INT", "1")
  352      pid = start(env).pid
  353      env.runtime.configure("booster_t2", MappingRequest(run=False))
  354      assert env.runtime.status("booster_t2").state == MappingState.STOPPING
  355      until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE, timeout=10.0)
  356      with pytest.raises(ProcessLookupError):
  357          os.kill(pid, 0)
  358  
  359  
  360  def test_only_the_active_robot_maps_and_a_switch_stops_it(env):
  361      with pytest.raises(ApiProblem) as other:
  362          env.runtime.configure("unitree_r1", MappingRequest(run=True))
  363      assert other.value.code.value == "ROBOT_COMMAND_TARGET_MISMATCH"
  364      start(env)
  365      env.registry.active_id = "unitree_r1"
  366      until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE)
  367      assert any("Active robot changed" in e.message for e in env.logs.query(category="navigation"))
  368  
  369  
  370  def test_missing_inputs_refuse_to_start(env):
  371      env.store.set_graph([topic(HEAD_RGB, IMAGE), topic("/low_state", LOW_STATE)])
  372      with pytest.raises(ApiProblem) as refused:
  373          start(env)
  374      assert refused.value.code.value == "COMMAND_REJECTED" and set(refused.value.details["missing"]) == {"depth", "camera_info"}
  375      assert launched(env) == []
  376  
  377  
  378  def test_a_robot_without_mapping_still_lists_the_saved_maps(env):
  379      start(env)
  380      env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
  381      stop_and_wait(env)
  382      env.runtime.save("booster_t2", "lab")
  383      env.t2.source = None  # e.g. the dashboard in mock mode
  384      s = env.runtime.status("booster_t2")
  385      assert (s.state, s.available, s.detail) == (MappingState.UNAVAILABLE, False, "booster_t2: no mapping here")
  386      assert [m.name for m in s.maps] == ["lab"] and s.grid is not None and s.database.exists
  387      with pytest.raises(ApiProblem) as unavailable:
  388          start(env)
  389      assert unavailable.value.code.value == "CAPABILITY_UNAVAILABLE"
  390  
  391  
  392  def test_a_restarted_dashboard_shows_the_working_map_from_disk(env):
  393      start(env)
  394      env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells())
  395      stop_and_wait(env)
  396      fresh = MappingRuntime(env.registry, Scope(env.registry), LogService(10), env.runtime.config)  # type: ignore[arg-type]
  397      env.t2.source = MappingStore()
  398      s = fresh.status("booster_t2")
  399      assert s.grid is not None and s.grid.seq < 0 and fresh.grid("booster_t2", s.grid.seq).data == grid_cells()
  400  
  401  
  402  def test_camera_resolution_and_hd_decimation(env):
  403      env.t2.cameras = [CameraStream(key="head_color", label="Head", kind="color", topic=HEAD_RGB, position="head", state=CameraStreamState.LIVE,
  404                                     detail="", frame_url="/f", width=1280, height=720, fps=15.0)]
  405      start(env)
  406      assert launched(env)[0]["decimation"] == "2"
  407      env.store.put_status(json.dumps(STATUS))
  408      rows = {r.key: r for r in env.runtime.status("booster_t2").inputs}
  409      assert rows["color"].value == "1280×720 · 15 FPS"
  410  
  411  
  412  # ---- files -------------------------------------------------------------------------------------
  413  
  414  
  415  def test_map_server_files():
  416      grid = make_grid(1, 3, 2, 0.05, -1.5, 2.0, bytes([0, 100, 255, 50, 0, 20]))
  417      image = pgm(grid)
  418      header, pixels = image.rsplit(b"255\n", 1)
  419      assert header.startswith(b"P5\n") and b"3 2\n" in header
  420      assert pixels == bytes([205, 254, 254, 254, 0, 205])  # top row = the grid's last row; 50 % is unknown
  421      assert map_yaml(grid) == ("image: map.pgm\nresolution: 0.050000\norigin: [-1.500000, 2.000000, 0.0]\n"
  422                                "negate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.25\n")
  423  
  424  
  425  def test_malformed_grids_and_status_are_dropped():
  426      store = MappingStore()
  427      with pytest.raises(ValueError):
  428          store.put_grid(4, 3, 0.05, 0.0, 0.0, bytes(5))
  429      store.put_status("not json")
  430      store.put_status("[1, 2]")
  431      assert store.status() == (None, None) and store.grid() is None
  432  
  433  
  434  def test_the_bridge_draws_only_axis_aligned_grids():
  435      from app.robots.booster_t2.ros.mapping_bridge import MappingBridge
  436  
  437      store = MappingStore()
  438      bridge = object.__new__(MappingBridge)
  439      bridge._store = store
  440  
  441      def msg(qz: float, qw: float) -> Any:
  442          origin = SimpleNamespace(position=SimpleNamespace(x=-1.0, y=-2.0), orientation=SimpleNamespace(x=0.0, y=0.0, z=qz, w=qw))
  443          return SimpleNamespace(info=SimpleNamespace(width=2, height=1, resolution=0.05, origin=origin), data=bytes([0, 255]))
  444  
  445      bridge._on_grid(msg(0.38, 0.92))
  446      assert store.grid() is None
  447      bridge._on_grid(msg(0.0, 1.0))
  448      assert store.grid().data == bytes([0, 255]) and store.grid().origin_x == -1.0
  449  
  450  
  451  # ---- routes ------------------------------------------------------------------------------------
  452  
  453  
  454  def test_routes_in_mock_mode(mock_client):
  455      base = "/api/robots/booster_t2/navigation"
  456      body = mock_client.get(f"{base}/mapping").json()
  457      assert (body["robot_id"], body["state"], body["available"]) == ("booster_t2", "UNAVAILABLE", False)
  458      assert "Mock mode" in body["detail"]
  459      refused = mock_client.put(f"{base}/mapping", json={"run": True})
  460      assert refused.status_code == 503 and refused.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
  461      assert mock_client.put(f"{base}/mapping", json={"run": True, "lidar": True}).status_code == 422
  462      assert mock_client.put("/api/robots/active/navigation/mapping", json={"run": False}).status_code == 400
  463      assert mock_client.put(f"{base}/mapping", json={"run": False}).status_code == 200  # stopping nothing is fine
  464      missing = mock_client.get(f"{base}/mapping/grid")
  465      assert missing.status_code == 404 and missing.json()["detail"]["robot_id"] == "booster_t2"
  466      assert mock_client.get(f"{base}/maps/office/grid").status_code == 404
  467      assert mock_client.delete(f"{base}/maps/office").status_code == 404
  468      bad = mock_client.put(f"{base}/maps/%20office")
  469      assert bad.status_code == 422 and bad.json()["detail"]["code"] == "INVALID_REQUEST"
  470  
  471  
  472  def test_grid_route_headers(mock_client, tmp_path):
  473      runtime = mock_client.app.state.services.mapping
  474      runtime.config.root = tmp_path / "mapping"
  475      grid = make_grid(7, 4, 3, 0.05, -1.0, -2.0, grid_cells())
  476      runtime._set_disk_grid(grid)
  477      r = mock_client.get("/api/robots/booster_t2/navigation/mapping/grid?seq=7")
  478      assert r.status_code == 200 and r.content == grid_cells()
  479      assert {k: r.headers[k] for k in ("x-robot-id", "x-map-seq", "x-map-width", "x-map-height", "x-map-resolution", "x-map-origin-x")} == {
  480          "x-robot-id": "booster_t2", "x-map-seq": "7", "x-map-width": "4", "x-map-height": "3", "x-map-resolution": "0.050000",
  481          "x-map-origin-x": "-1.000000"}
  482      assert mock_client.get("/api/robots/active/navigation/mapping/grid").headers["x-robot-id"] == "booster_t2"
  483  
  484  
  485  def test_the_api_process_runs_no_ros_for_mapping():
  486      """rclpy and ROS messages stay in the robot feed (ros/) and the mapping launch."""
  487      for name in ("app/services/mapping_runtime.py", "app/services/mapping_store.py", "app/models/mapping.py"):
  488          tree = ast.parse((BACKEND / name).read_text())
  489          modules = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
  490          modules |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
  491          assert not modules & {"rclpy", "nav_msgs", "sensor_msgs", "std_msgs", "rtabmap_msgs", "mapping"}, name
  492  
  493  
  494  def test_sigint_reaches_the_whole_launch_group(env):
  495      """The launch runs in its own process group: the stop signal reaches ros2 launch and its nodes."""
  496      pid = start(env).pid
  497      assert os.getpgid(pid) == pid != os.getpgid(0)
  498      stop_and_wait(env)
  499      with pytest.raises(ProcessLookupError):
  500          os.killpg(pid, 0)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """RTAB-Map mapping runtime (Navigation page): inputs from the graph, start / stop, saved maps. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The launch is replaced by tests/fake_mapping_launch.py (no ROS) and RTAB-Map's | Statement / continuation | Contributes The launch is replaced by tests/fake_mapping_launch.py (no ROS) and RTAB-Map's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | outputs are written into the ``MappingStore`` as the ROS bridge would, with a | Statement / continuation | Contributes outputs are written into the ``MappingStore`` as the ROS bridge would, with a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | status shaped like the one the T2 mapping node published in the end-to-end | Statement / continuation | Contributes status shaped like the one the T2 mapping node published in the end-to-end to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | run (tests/sim_t2_room.py). | Statement / continuation | Contributes run (tests/sim_t2_room.py). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Any, Callable | Python import | from typing import Any, Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Python import | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.mapping import InputState, MappingRequest, MappingState | Python import | from app.models.mapping import InputState, MappingRequest, MappingState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2.cameras import classify_topic | Python import | from app.robots.booster_t2.cameras import classify_topic | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.mapping_runtime import MappingConfig, MappingRuntime, launch_arguments, map_yaml, pgm, pick_inputs | Python import | from app.services.mapping_runtime import MappingConfig, MappingRuntime, launch_arguments, map_yaml, pgm, pick_inputs | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, LOW_STATE, GraphTopic, MappingStore, make_grid | Python import | from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, LOW_STATE, GraphTopic, MappingStore, make_grid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 31 | LAUNCH = BACKEND / "mapping" / "t2_rtabmap.launch.py" | Assignment / annotation | Updates LAUNCH from BACKEND / 'mapping' / 't2_rtabmap.launch.py'. | Evaluated in module / file scope; state changes may affect later calls. | LAUNCH |
| 32 | FAKE = (sys.executable, str(Path(__file__).with_name("fake_mapping_launch.py"))) | Assignment / annotation | Updates FAKE from (sys.executable, str(Path(__file__).with_name('fake_mapping_launch.py'))). | Evaluated in module / file scope; state changes may affect later calls. | FAKE |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | HEAD_RGB = "/camera/head/color/image_raw" | Assignment / annotation | Updates HEAD_RGB from '/camera/head/color/image_raw'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_RGB |
| 35 | HEAD_DEPTH = "/camera/head/aligned_depth_to_color/image_raw" | Assignment / annotation | Updates HEAD_DEPTH from '/camera/head/aligned_depth_to_color/image_raw'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_DEPTH |
| 36 | HEAD_INFO = "/camera/head/color/camera_info" | Assignment / annotation | Updates HEAD_INFO from '/camera/head/color/camera_info'. | Evaluated in module / file scope; state changes may affect later calls. | HEAD_INFO |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def topic(name: str, type_name: str, publishers: int = 1) -&gt; GraphTopic: | Function definition | Binds topic with arguments name: str, type_name: str, publishers: int=1 . | Defines the callable during module or class initialization; body runs on invocation. | topic |
| 40 | return GraphTopic(name, (type_name,), publishers) | Return | Exits with GraphTopic(name, (type_name,), publishers). | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | T2_GRAPH = [topic(HEAD_RGB, IMAGE), topic(HEAD_DEPTH, IMAGE), topic(HEAD_INFO, CAMERA_INFO), topic("/low_state", LOW_STATE)] | Assignment / annotation | Updates T2_GRAPH from [topic(HEAD_RGB, IMAGE), topic(HEAD_DEPTH, IMAGE), topic(HEAD_INFO, CAMERA_INFO), topic('/low_state', LOW_STATE)]. | Evaluated in module / file scope; state changes may affect later calls. | T2_GRAPH |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | STATUS = { | Assignment / annotation | Updates STATUS from {'stamp': 1.0, 'uptime_s': 59.4, 'errors': [], 'camera_info': {'topic': HEAD_INFO, 'frame': 'head_camera_color_optical_frame', 'width': 480, 'height': 272, 'ra…. | Evaluated in module / file scope; state changes may affect later calls. | STATUS |
| 46 | "stamp": 1.0, "uptime_s": 59.4, "errors": [], | Statement / continuation | Contributes "stamp": 1.0, "uptime_s": 59.4, "errors": [], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "camera_info": {"topic": HEAD_INFO, "frame": "head_camera_color_optical_frame", "width": 480, "height": 272, "rate_hz": 8.0, "age_s": 0.06}, | Statement / continuation | Contributes "camera_info": {"topic": HEAD_INFO, "frame": "head_camera_color_optical_frame", "width": 480, "height": 272, "rate_hz": 8.0, "age_s": 0.06}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "low_state": {"topic": "/low_state", "rate_hz": 97.5, "age_s": 0.01, "joints": 29}, | Statement / continuation | Contributes "low_state": {"topic": "/low_state", "rate_hz": 97.5, "age_s": 0.01, "joints": 29}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "imu": {"source": "low_state", "robot_topic": "/imu/data", "frame": "trunk", "robot_rate_hz": None, "rate_hz": 46.0, "age_s": 0.01, "warning": None}, | Statement / continuation | Contributes "imu": {"source": "low_state", "robot_topic": "/imu/data", "frame": "trunk", "robot_rate_hz": None, "rate_hz": 46.0, "age_s": 0.01, "warning": None}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "clock": {"mode": "offset", "offset_s": 3.12}, | Statement / continuation | Contributes "clock": {"mode": "offset", "offset_s": 3.12}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "tf": {"camera_frame": "head_camera_color_optical_frame", "ground_parent": True, "head_joints": True, "camera_mount": True, "bridge": "identity", | Statement / continuation | Contributes "tf": {"camera_frame": "head_camera_color_optical_frame", "ground_parent": True, "head_joints": True, "camera_mount": True, "bridge": "identity", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "detail": "Published: head joints from /low_state, the URDF head camera mount", "warnings": []}, | Statement / continuation | Contributes "detail": "Published: head joints from /low_state, the URDF head camera mount", "warnings": []}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "body": {"height_m": 0.983, "roll": -0.025, "pitch": 0.034, "head_yaw": 0.25, "head_pitch": -0.25}, | Statement / continuation | Contributes "body": {"height_m": 0.983, "roll": -0.025, "pitch": 0.034, "head_yaw": 0.25, "head_pitch": -0.25}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "odometry": {"lost": False, "inliers": 210, "matches": 241, "features": 823, "time_ms": 45.4, "rate_hz": 8.0, "age_s": 0.02, "lost_events": 0}, | Statement / continuation | Contributes "odometry": {"lost": False, "inliers": 210, "matches": 241, "features": 823, "time_ms": 45.4, "rate_hz": 8.0, "age_s": 0.02, "lost_events": 0}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "slam": {"node_id": 12, "last_loop_id": 9, "working_memory": 10, "local_graph": 12, "time_ms": 138.6, "rate_hz": 1.0, "age_s": 0.07, | Statement / continuation | Contributes "slam": {"node_id": 12, "last_loop_id": 9, "working_memory": 10, "local_graph": 12, "time_ms": 138.6, "rate_hz": 1.0, "age_s": 0.07, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "loop_closures": 2, "proximity_links": 1}, | Statement / continuation | Contributes "loop_closures": 2, "proximity_links": 1}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "pose": {"frame": "map", "x": -0.322, "y": -0.429, "z": -0.096, "yaw": 0.7209}, | Statement / continuation | Contributes "pose": {"frame": "map", "x": -0.322, "y": -0.429, "z": -0.096, "yaw": 0.7209}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "path": [[0.0, 0.0], [3.0, 0.0], [3.0, 4.0]], | Statement / continuation | Contributes "path": [[0.0, 0.0], [3.0, 0.0], [3.0, 4.0]], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | class Adapter: | Class definition | Binds Adapter with bases object. | Class body is evaluated when the definition is reached. | Adapter |
| 63 | def __init__(self, rid: str, source: MappingStore \| None) -&gt; None: | Function definition | Binds __init__ with arguments self, rid: str, source: MappingStore \| None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 64 | self.robot_id = rid | Assignment / annotation | Updates self.robot_id from rid. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.robot_id |
| 65 | self.descriptor = SimpleNamespace(name=rid.upper()) | Assignment / annotation | Updates self.descriptor from SimpleNamespace(name=rid.upper()). | Evaluated in Adapter.__init__; state changes may affect later calls. | self.descriptor |
| 66 | self.source = source | Assignment / annotation | Updates self.source from source. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.source |
| 67 | self.cameras: list[CameraStream] = [] | Assignment / annotation | Updates self.cameras from []. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.cameras |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def mapping_source(self) -&gt; Any: | Function definition | Binds mapping_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_source |
| 70 | return self.source | Return | Exits with self.source. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def mapping_detail(self) -&gt; str: | Function definition | Binds mapping_detail with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_detail |
| 73 | return f"{self.robot_id}: no mapping here" | Return | Exits with f'{self.robot_id}: no mapping here'. | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def camera_streams(self) -&gt; CameraList: | Function definition | Binds camera_streams with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | camera_streams |
| 76 | return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras) | Return | Exits with CameraList(robot_id=self.robot_id, available=True, detail='', cameras=self.cameras). | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | class Registry: | Class definition | Binds Registry with bases object. | Class body is evaluated when the definition is reached. | Registry |
| 80 | def __init__(self, *adapters: Adapter) -&gt; None: | Function definition | Binds __init__ with arguments self, *adapters: Adapter . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 81 | self.adapters = {a.robot_id: a for a in adapters} | Assignment / annotation | Updates self.adapters from {a.robot_id: a for a in adapters}. | Evaluated in Registry.__init__; state changes may affect later calls. | self.adapters |
| 82 | self.active_id = adapters[0].robot_id | Assignment / annotation | Updates self.active_id from adapters[0].robot_id. | Evaluated in Registry.__init__; state changes may affect later calls. | self.active_id |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def active(self) -&gt; Any: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 85 | return SimpleNamespace(id=self.active_id) | Return | Exits with SimpleNamespace(id=self.active_id). | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def adapter(self, rid: str) -&gt; Any: | Function definition | Binds adapter with arguments self, rid: str . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 88 | return self.adapters.get(rid) | Return | Exits with self.adapters.get(rid). | Control and any result return to the caller. | Caller |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | class Scope: | Class definition | Binds Scope with bases object. | Class body is evaluated when the definition is reached. | Scope |
| 92 | def __init__(self, registry: Registry) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: Registry . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 93 | self.registry = registry | Assignment / annotation | Updates self.registry from registry. | Evaluated in Scope.__init__; state changes may affect later calls. | self.registry |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def resolve(self, robot_id: str, *, allow_active: bool = False) -&gt; Any: | Function definition | Binds resolve with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | resolve |
| 96 | if robot_id == "active": | Conditional | Checks robot_id == 'active'. | Only the matching branch executes in Scope.resolve. | Branch body |
| 97 | if not allow_active: | Conditional | Checks not allow_active. | Only the matching branch executes in Scope.resolve. | Branch body |
| 98 | raise AssertionError("commands must name the robot") | Exception | Raises AssertionError('commands must name the robot'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 99 | robot_id = self.registry.active_id | Assignment / annotation | Updates robot_id from self.registry.active_id. | Evaluated in Scope.resolve; state changes may affect later calls. | robot_id |
| 100 | return self.registry.adapters[robot_id] | Return | Exits with self.registry.adapters[robot_id]. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def until(check: Callable[[], Any], timeout: float = 10.0) -&gt; Any: | Function definition | Binds until with arguments check: Callable[[], Any], timeout: float=10.0 . | Defines the callable during module or class initialization; body runs on invocation. | until |
| 104 | deadline = time.monotonic() + timeout | Assignment / annotation | Updates deadline from time.monotonic() + timeout. | Evaluated in until; state changes may affect later calls. | deadline |
| 105 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 106 | value = check() | Assignment / annotation | Updates value from check(). | Evaluated in until; state changes may affect later calls. | value |
| 107 | if value: | Conditional | Checks value. | Only the matching branch executes in until. | Branch body |
| 108 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 109 | time.sleep(0.05) | Function or method call | Applies time.sleep to 0.05. | Runs when until reaches the expression. | time.sleep |
| 110 | raise AssertionError("condition not met in time") | Exception | Raises AssertionError('condition not met in time'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | def env(tmp_path, monkeypatch): | Function definition | Binds env with arguments tmp_path, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | env |
| 115 | record = tmp_path / "launch_args.jsonl" | Assignment / annotation | Updates record from tmp_path / 'launch_args.jsonl'. | Evaluated in env; state changes may affect later calls. | record |
| 116 | monkeypatch.setenv("FAKE_MAPPING_ARGS", str(record)) | Function or method call | Applies monkeypatch.setenv to 'FAKE_MAPPING_ARGS', str(record). | Runs when env reaches the expression. | monkeypatch.setenv |
| 117 | for var in ("FAKE_MAPPING_CRASH", "FAKE_MAPPING_IGNORE_INT"): | Iteration | Binds var for members of ('FAKE_MAPPING_CRASH', 'FAKE_MAPPING_IGNORE_INT'). | Repeats the enclosed operations in env. | Loop body |
| 118 | monkeypatch.delenv(var, raising=False) | Function or method call | Applies monkeypatch.delenv to var. | Runs when env reaches the expression. | monkeypatch.delenv |
| 119 | store = MappingStore(classify=classify_topic) | Assignment / annotation | Updates store from MappingStore(classify=classify_topic). | Evaluated in env; state changes may affect later calls. | store |
| 120 | store.set_graph(T2_GRAPH) | Function or method call | Applies store.set_graph to T2_GRAPH. | Runs when env reaches the expression. | store.set_graph |
| 121 | t2, r1 = Adapter("booster_t2", store), Adapter("unitree_r1", None) | Assignment / annotation | Updates (t2, r1) from (Adapter('booster_t2', store), Adapter('unitree_r1', None)). | Evaluated in env; state changes may affect later calls. | (t2, r1) |
| 122 | registry = Registry(t2, r1) | Assignment / annotation | Updates registry from Registry(t2, r1). | Evaluated in env; state changes may affect later calls. | registry |
| 123 | logs = LogService(200) | Assignment / annotation | Updates logs from LogService(200). | Evaluated in env; state changes may affect later calls. | logs |
| 124 | config = MappingConfig(root=tmp_path / "mapping", ros_domain_id=20, command=FAKE, check_install=False, stop_timeout_s=1.0) | Assignment / annotation | Updates config from MappingConfig(root=tmp_path / 'mapping', ros_domain_id=20, command=FAKE, check_install=False, stop_timeout_s=1.0). | Evaluated in env; state changes may affect later calls. | config |
| 125 | runtime = MappingRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type] | Assignment / annotation | Updates runtime from MappingRuntime(registry, Scope(registry), logs, config). | Evaluated in env; state changes may affect later calls. | runtime |
| 126 | yield SimpleNamespace(runtime=runtime, store=store, t2=t2, registry=registry, logs=logs, record=record, root=config.root) | Function or method call | Applies SimpleNamespace to the configured arguments. | Runs when env reaches the expression. | SimpleNamespace |
| 127 | runtime.shutdown() | Function or method call | Applies runtime.shutdown to the configured arguments. | Runs when env reaches the expression. | runtime.shutdown |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | def launched(env) -&gt; list[dict[str, Any]]: | Function definition | Binds launched with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | launched |
| 131 | return [json.loads(line) for line in env.record.read_text().splitlines()] if env.record.exists() else [] | API call | Invokes env.record.read_text with the resolved arguments. | env.record.read_text. Runs in launched. | env.record.read_text |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def start(env, **request: Any): | Function definition | Binds start with arguments env, **request: Any . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 135 | """Start mapping and wait until the (fake) launch is up, as RTAB-Map is seconds after a click.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 136 | before = len(launched(env)) | Assignment / annotation | Updates before from len(launched(env)). | Evaluated in start; state changes may affect later calls. | before |
| 137 | status = env.runtime.configure("booster_t2", MappingRequest(run=True, **request)) | Assignment / annotation | Updates status from env.runtime.configure('booster_t2', MappingRequest(run=True, **request)). | Evaluated in start; state changes may affect later calls. | status |
| 138 | if status.pid and not os.environ.get("FAKE_MAPPING_CRASH"): | Conditional | Checks status.pid and (not os.environ.get('FAKE_MAPPING_CRASH')). | Only the matching branch executes in start. | Branch body |
| 139 | until(lambda: len(launched(env)) &gt; before) | Function or method call | Applies until to lambda: len(launched(env)) &gt; before. | Runs when start reaches the expression. | until |
| 140 | return status | Return | Exits with status. | Control and any result return to the caller. | Caller |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def stop_and_wait(env) -&gt; None: | Function definition | Binds stop_and_wait with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | stop_and_wait |
| 144 | env.runtime.configure("booster_t2", MappingRequest(run=False)) | Function or method call | Applies env.runtime.configure to 'booster_t2', MappingRequest(run=False). | Runs when stop_and_wait reaches the expression. | env.runtime.configure |
| 145 | until(lambda: env.runtime.status("booster_t2").state in (MappingState.IDLE, MappingState.ERROR)) | Function or method call | Applies until to lambda: env.runtime.status('booster_t2').state in (MappingState.IDLE, MappingState.ERROR). | Runs when stop_and_wait reaches the expression. | until |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def grid_cells(width: int = 4, height: int = 3) -&gt; bytes: | Function definition | Binds grid_cells with arguments width: int=4, height: int=3 . | Defines the callable during module or class initialization; body runs on invocation. | grid_cells |
| 149 | cells = bytearray([255] * (width * height)) | Assignment / annotation | Updates cells from bytearray([255] * (width * height)). | Evaluated in grid_cells; state changes may affect later calls. | cells |
| 150 | cells[0], cells[1], cells[width] = 0, 100, 0 | Assignment / annotation | Updates (cells[0], cells[1], cells[width]) from (0, 100, 0). | Evaluated in grid_cells; state changes may affect later calls. | (cells[0], cells[1], cells[width]) |
| 151 | return bytes(cells) | Return | Exits with bytes(cells). | Control and any result return to the caller. | Caller |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | # ---- inputs from the ROS 2 graph ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def test_the_head_camera_and_low_state_are_picked(): | Function definition | Binds test_the_head_camera_and_low_state_are_picked with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_head_camera_and_low_state_are_picked |
| 158 | picked = pick_inputs(T2_GRAPH) | Assignment / annotation | Updates picked from pick_inputs(T2_GRAPH). | Evaluated in test_the_head_camera_and_low_state_are_picked; state changes may affect later calls. | picked |
| 159 | assert (picked.rgb, picked.depth, picked.info, picked.imu) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO, "low_state") | Assertion | Checks (picked.rgb, picked.depth, picked.info, picked.imu) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO, 'low_state'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert picked.ready and (picked.rgb_transport, picked.depth_transport) == ("raw", "raw") | Assertion | Checks picked.ready and (picked.rgb_transport, picked.depth_transport) == ('raw', 'raw'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 | assert {r.key: r.state for r in picked.rows} == {"color": InputState.OK, "depth": InputState.OK, "camera_info": InputState.OK, | Assertion | Checks {r.key: r.state for r in picked.rows} == {'color': InputState.OK, 'depth': InputState.OK, 'camera_info': InputState.OK, 'imu': InputState.OK, 'tf': I…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 162 | "imu": InputState.OK, "tf": InputState.WAITING, "clock": InputState.WAITING} | Statement / continuation | Contributes "imu": InputState.OK, "tf": InputState.WAITING, "clock": InputState.WAITING} to the surrounding expression, declaration or configuration. | Interpreted in test_the_head_camera_and_low_state_are_picked; effects depend on adjacent lines. | Enclosing construct |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | def test_topics_without_publishers_are_not_inputs(): | Function definition | Binds test_topics_without_publishers_are_not_inputs with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_topics_without_publishers_are_not_inputs |
| 166 | """Another program's subscribers make topics appear on the graph; only publishers count.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 167 | picked = pick_inputs([GraphTopic(t.name, t.types, 0) for t in T2_GRAPH]) | Assignment / annotation | Updates picked from pick_inputs([GraphTopic(t.name, t.types, 0) for t in T2_GRAPH]). | Evaluated in test_topics_without_publishers_are_not_inputs; state changes may affect later calls. | picked |
| 168 | assert not picked.ready | Assertion | Checks not picked.ready. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 169 | assert {r.key for r in picked.rows if r.state == InputState.MISSING} == {"color", "depth", "camera_info", "imu"} | Assertion | Checks {r.key for r in picked.rows if r.state == InputState.MISSING} == {'color', 'depth', 'camera_info', 'imu'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def test_the_robots_imu_topic_is_preferred(): | Function definition | Binds test_the_robots_imu_topic_is_preferred with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_robots_imu_topic_is_preferred |
| 173 | assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU)]).imu == "robot" | Assertion | Checks pick_inputs([*T2_GRAPH, topic('/imu/data', IMU)]).imu == 'robot'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 | assert pick_inputs([*T2_GRAPH, topic("/imu/data", IMU, publishers=0)]).imu == "low_state" | Assertion | Checks pick_inputs([*T2_GRAPH, topic('/imu/data', IMU, publishers=0)]).imu == 'low_state'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def test_compressed_streams_are_read_through_image_transport(): | Function definition | Binds test_compressed_streams_are_read_through_image_transport with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_compressed_streams_are_read_through_image_transport |
| 178 | graph = [topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic(f"{HEAD_DEPTH}/compressedDepth", COMPRESSED), topic(HEAD_INFO, CAMERA_INFO), | Assignment / annotation | Updates graph from [topic(f'{HEAD_RGB}/compressed', COMPRESSED), topic(f'{HEAD_DEPTH}/compressedDepth', COMPRESSED), topic(HEAD_INFO, CAMERA_INFO), topic('/low_state', LOW_STATE)]. | Evaluated in test_compressed_streams_are_read_through_image_transport; state changes may affect later calls. | graph |
| 179 | topic("/low_state", LOW_STATE)] | Function or method call | Applies topic to '/low_state', LOW_STATE. | Runs when test_compressed_streams_are_read_through_image_transport reaches the expression. | topic |
| 180 | picked = pick_inputs(graph) | Assignment / annotation | Updates picked from pick_inputs(graph). | Evaluated in test_compressed_streams_are_read_through_image_transport; state changes may affect later calls. | picked |
| 181 | assert (picked.rgb, picked.rgb_transport) == (HEAD_RGB, "compressed") | Assertion | Checks (picked.rgb, picked.rgb_transport) == (HEAD_RGB, 'compressed'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | assert (picked.depth, picked.depth_transport) == (HEAD_DEPTH, "compressedDepth") | Assertion | Checks (picked.depth, picked.depth_transport) == (HEAD_DEPTH, 'compressedDepth'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | assert picked.rows[0].value == "compressed" | Assertion | Checks picked.rows[0].value == 'compressed'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def test_raw_head_streams_beat_compressed_waist_and_overlay_streams(): | Function definition | Binds test_raw_head_streams_beat_compressed_waist_and_overlay_streams with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_raw_head_streams_beat_compressed_waist_and_overlay_streams |
| 187 | graph = [*T2_GRAPH, topic(f"{HEAD_RGB}/compressed", COMPRESSED), topic("/camera/waist/color/image_raw", IMAGE), | Assignment / annotation | Updates graph from [*T2_GRAPH, topic(f'{HEAD_RGB}/compressed', COMPRESSED), topic('/camera/waist/color/image_raw', IMAGE), topic('/camera/waist/aligned_depth_to_color/image_raw',…. | Evaluated in test_raw_head_streams_beat_compressed_waist_and_overlay_streams; state changes may affect later calls. | graph |
| 188 | topic("/camera/waist/aligned_depth_to_color/image_raw", IMAGE), topic("/perception/debug/color/image_raw", IMAGE), | Function or method call | Applies topic to '/camera/waist/aligned_depth_to_color/image_raw', IMAGE. | Runs when test_raw_head_streams_beat_compressed_waist_and_overlay_streams reaches the expression. | topic |
| 189 | topic("/camera/head/depth/image_rect_raw", IMAGE), topic("/camera/waist/color/camera_info", CAMERA_INFO)] | Function or method call | Applies topic to '/camera/head/depth/image_rect_raw', IMAGE. | Runs when test_raw_head_streams_beat_compressed_waist_and_overlay_streams reaches the expression. | topic |
| 190 | picked = pick_inputs(graph) | Assignment / annotation | Updates picked from pick_inputs(graph). | Evaluated in test_raw_head_streams_beat_compressed_waist_and_overlay_streams; state changes may affect later calls. | picked |
| 191 | assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == (HEAD_RGB, "raw", HEAD_DEPTH, HEAD_INFO) | Assertion | Checks (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == (HEAD_RGB, 'raw', HEAD_DEPTH, HEAD_INFO). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | def test_a_depth_topic_not_named_registered_is_used_with_a_warning(): | Function definition | Binds test_a_depth_topic_not_named_registered_is_used_with_a_warning with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_depth_topic_not_named_registered_is_used_with_a_warning |
| 195 | graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/depth/image_raw", IMAGE), topic("/camera/color/camera_info", CAMERA_INFO), | Assignment / annotation | Updates graph from [topic('/camera/color/image_raw', IMAGE), topic('/camera/depth/image_raw', IMAGE), topic('/camera/color/camera_info', CAMERA_INFO), topic('/low_state', LOW_STA…. | Evaluated in test_a_depth_topic_not_named_registered_is_used_with_a_warning; state changes may affect later calls. | graph |
| 196 | topic("/low_state", LOW_STATE)] | Function or method call | Applies topic to '/low_state', LOW_STATE. | Runs when test_a_depth_topic_not_named_registered_is_used_with_a_warning reaches the expression. | topic |
| 197 | picked = pick_inputs(graph) | Assignment / annotation | Updates picked from pick_inputs(graph). | Evaluated in test_a_depth_topic_not_named_registered_is_used_with_a_warning; state changes may affect later calls. | picked |
| 198 | assert (picked.rgb, picked.depth, picked.info) == ("/camera/color/image_raw", "/camera/depth/image_raw", "/camera/color/camera_info") | Assertion | Checks (picked.rgb, picked.depth, picked.info) == ('/camera/color/image_raw', '/camera/depth/image_raw', '/camera/color/camera_info'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 | depth = next(r for r in picked.rows if r.key == "depth") | Assignment / annotation | Updates depth from next((r for r in picked.rows if r.key == 'depth')). | Evaluated in test_a_depth_topic_not_named_registered_is_used_with_a_warning; state changes may affect later calls. | depth |
| 200 | assert depth.state == InputState.WARNING and "registered" in depth.detail | Assertion | Checks depth.state == InputState.WARNING and 'registered' in depth.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | def test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head(): | Function definition | Binds test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head |
| 204 | """Booster's rules name /camera/color/image_raw the head camera (app/robots/booster_t2/cameras.py).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 205 | graph = [topic("/camera/color/image_raw", IMAGE), topic("/camera/head_cam/color/image_raw", IMAGE), topic("/low_state", LOW_STATE)] | Assignment / annotation | Updates graph from [topic('/camera/color/image_raw', IMAGE), topic('/camera/head_cam/color/image_raw', IMAGE), topic('/low_state', LOW_STATE)]. | Evaluated in test_the_robot_feeds_camera_rules_decide_which_camera_is_the_head; state changes may affect later calls. | graph |
| 206 | assert pick_inputs(graph).rgb == "/camera/head_cam/color/image_raw" | Assertion | Checks pick_inputs(graph).rgb == '/camera/head_cam/color/image_raw'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | assert pick_inputs(graph, classify=classify_topic).rgb == "/camera/color/image_raw" | Assertion | Checks pick_inputs(graph, classify=classify_topic).rgb == '/camera/color/image_raw'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | def test_topic_overrides_win(): | Function definition | Binds test_topic_overrides_win with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_topic_overrides_win |
| 211 | graph = [*T2_GRAPH, topic("/other/rgb/compressed", COMPRESSED)] | Assignment / annotation | Updates graph from [*T2_GRAPH, topic('/other/rgb/compressed', COMPRESSED)]. | Evaluated in test_topic_overrides_win; state changes may affect later calls. | graph |
| 212 | picked = pick_inputs(graph, {"rgb": "/other/rgb/compressed", "depth": "/other/depth", "info": "/other/info"}) | Assignment / annotation | Updates picked from pick_inputs(graph, {'rgb': '/other/rgb/compressed', 'depth': '/other/depth', 'info': '/other/info'}). | Evaluated in test_topic_overrides_win; state changes may affect later calls. | picked |
| 213 | assert (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == ("/other/rgb", "compressed", "/other/depth", "/other/info") | Assertion | Checks (picked.rgb, picked.rgb_transport, picked.depth, picked.info) == ('/other/rgb', 'compressed', '/other/depth', '/other/info'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def test_the_launch_declares_every_argument_the_runtime_passes(): | Function definition | Binds test_the_launch_declares_every_argument_the_runtime_passes with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_launch_declares_every_argument_the_runtime_passes |
| 217 | tree = ast.parse(LAUNCH.read_text()) | API call | Invokes LAUNCH.read_text with the resolved arguments. | LAUNCH.read_text. Runs in test_the_launch_declares_every_argument_the_runtime_passes. | LAUNCH.read_text |
| 218 | declared = {n.args[0].value for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "DeclareLaunchArgument"} | Assignment / annotation | Updates declared from {n.args[0].value for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'DeclareLaunchArgument'}. | Evaluated in test_the_launch_declares_every_argument_the_runtime_passes; state changes may affect later calls. | declared |
| 219 | passed = {a.split(":=")[0] for a in launch_arguments(rgb="/c", depth="/d", info="/i", database="/db", new_map=True, decimation=1)} | Assignment / annotation | Updates passed from {a.split(':=')[0] for a in launch_arguments(rgb='/c', depth='/d', info='/i', database='/db', new_map=True, decimation=1)}. | Evaluated in test_the_launch_declares_every_argument_the_runtime_passes; state changes may affect later calls. | passed |
| 220 | assert passed &lt;= declared | Assertion | Checks passed &lt;= declared. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 | assert "NAMESPACE = \\"/booster_t2/mapping\\"" in LAUNCH.read_text()  # app/robots/booster_t2/ros/mapping_bridge.py reads it | API call | Invokes LAUNCH.read_text with the resolved arguments. | LAUNCH.read_text. Runs in test_the_launch_declares_every_argument_the_runtime_passes. | LAUNCH.read_text |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | # ---- start, run, stop -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | def test_ready_to_start_and_nothing_runs(env): | Function definition | Binds test_ready_to_start_and_nothing_runs with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_ready_to_start_and_nothing_runs |
| 228 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_ready_to_start_and_nothing_runs; state changes may affect later calls. | s |
| 229 | assert (s.state, s.can_start, s.can_stop, s.can_save, s.pid) == (MappingState.IDLE, True, False, False, None) | Assertion | Checks (s.state, s.can_start, s.can_stop, s.can_save, s.pid) == (MappingState.IDLE, True, False, False, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 230 | assert s.detail.startswith("Ready") and launched(env) == [] | Assertion | Checks s.detail.startswith('Ready') and launched(env) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | def test_a_new_map_launches_rtabmap_with_the_picked_inputs(env): | Function definition | Binds test_a_new_map_launches_rtabmap_with_the_picked_inputs with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_a_new_map_launches_rtabmap_with_the_picked_inputs |
| 234 | s = start(env) | Assignment / annotation | Updates s from start(env). | Evaluated in test_a_new_map_launches_rtabmap_with_the_picked_inputs; state changes may affect later calls. | s |
| 235 | assert s.state == MappingState.STARTING and s.mode == "new" and s.pid | Assertion | Checks s.state == MappingState.STARTING and s.mode == 'new' and s.pid. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 236 | args = launched(env)[0] | Assignment / annotation | Updates args from launched(env)[0]. | Evaluated in test_a_new_map_launches_rtabmap_with_the_picked_inputs; state changes may affect later calls. | args |
| 237 | assert (args["rgb_topic"], args["depth_topic"], args["camera_info_topic"]) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO) | Assertion | Checks (args['rgb_topic'], args['depth_topic'], args['camera_info_topic']) == (HEAD_RGB, HEAD_DEPTH, HEAD_INFO). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 | assert args["new_map"] == "true" and args["database_path"] == str(env.root / "rtabmap.db") | Assertion | Checks args['new_map'] == 'true' and args['database_path'] == str(env.root / 'rtabmap.db'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 239 | assert args["ROS_DOMAIN_ID"] == "20" and args["low_state_topic"] == "/low_state" | Assertion | Checks args['ROS_DOMAIN_ID'] == '20' and args['low_state_topic'] == '/low_state'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 240 | assert s.database.unsaved and not s.can_start and s.can_stop | Assertion | Checks s.database.unsaved and (not s.can_start) and s.can_stop. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 241 | assert env.runtime.configure("booster_t2", MappingRequest(run=True)).pid == s.pid  # starting again while mapping does nothing | Assertion | Checks env.runtime.configure('booster_t2', MappingRequest(run=True)).pid == s.pid. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | def test_mapping_state_comes_from_the_mapping_node(env): | Function definition | Binds test_mapping_state_comes_from_the_mapping_node with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_mapping_state_comes_from_the_mapping_node |
| 245 | start(env) | Function or method call | Applies start to env. | Runs when test_mapping_state_comes_from_the_mapping_node reaches the expression. | start |
| 246 | env.store.put_status(json.dumps({**STATUS, "tf": None, "odometry": {}})) | Function or method call | Applies env.store.put_status to json.dumps({**STATUS, 'tf': None, 'odometry': {}}). | Runs when test_mapping_state_comes_from_the_mapping_node reaches the expression. | env.store.put_status |
| 247 | assert env.runtime.status("booster_t2").state == MappingState.STARTING | Assertion | Checks env.runtime.status('booster_t2').state == MappingState.STARTING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 248 | env.store.put_status(json.dumps(STATUS)) | Function or method call | Applies env.store.put_status to json.dumps(STATUS). | Runs when test_mapping_state_comes_from_the_mapping_node reaches the expression. | env.store.put_status |
| 249 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_mapping_state_comes_from_the_mapping_node; state changes may affect later calls. | s |
| 250 | assert s.state == MappingState.MAPPING | Assertion | Checks s.state == MappingState.MAPPING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 | assert (s.odometry.tracking, s.odometry.inliers, s.slam.nodes, s.slam.loop_closures, s.slam.path_length_m) == ("OK", 210, 12, 2, 7.0) | Assertion | Checks (s.odometry.tracking, s.odometry.inliers, s.slam.nodes, s.slam.loop_closures, s.slam.path_length_m) == ('OK', 210, 12, 2, 7.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 252 | assert (s.pose.frame, s.pose.x, s.pose.yaw) == ("map", -0.322, 0.7209) and s.path[-1] == (3.0, 4.0) | Assertion | Checks (s.pose.frame, s.pose.x, s.pose.yaw) == ('map', -0.322, 0.7209) and s.path[-1] == (3.0, 4.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 253 | assert s.body.height_m == 0.983 | Assertion | Checks s.body.height_m == 0.983. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 254 | rows = {r.key: r for r in s.inputs} | Assignment / annotation | Updates rows from {r.key: r for r in s.inputs}. | Evaluated in test_mapping_state_comes_from_the_mapping_node; state changes may affect later calls. | rows |
| 255 | assert rows["camera_info"].value == "480×272 · 8 Hz" and rows["imu"].value == "46 Hz" and "converted" in rows["imu"].detail | Assertion | Checks rows['camera_info'].value == '480×272 · 8 Hz' and rows['imu'].value == '46 Hz' and ('converted' in rows['imu'].detail). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 256 | assert rows["tf"].state == InputState.OK and rows["clock"].state == InputState.WARNING and rows["clock"].value == "+3.12 s" | Assertion | Checks rows['tf'].state == InputState.OK and rows['clock'].state == InputState.WARNING and (rows['clock'].value == '+3.12 s'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 257 | env.store.put_status(json.dumps({**STATUS, "odometry": {**STATUS["odometry"], "lost": True}})) | Function or method call | Applies env.store.put_status to json.dumps({**STATUS, 'odometry': {**STATUS['odometry'], 'lost': True}}). | Runs when test_mapping_state_comes_from_the_mapping_node reaches the expression. | env.store.put_status |
| 258 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_mapping_state_comes_from_the_mapping_node; state changes may affect later calls. | s |
| 259 | assert s.odometry.tracking == "LOST" and "lost" in s.detail | Assertion | Checks s.odometry.tracking == 'LOST' and 'lost' in s.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | def test_the_grid_is_served_by_seq(env): | Function definition | Binds test_the_grid_is_served_by_seq with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_the_grid_is_served_by_seq |
| 263 | start(env) | Function or method call | Applies start to env. | Runs when test_the_grid_is_served_by_seq reaches the expression. | start |
| 264 | env.store.put_grid(4, 3, 0.5, -1.0, -2.0, grid_cells()) | Function or method call | Applies env.store.put_grid to 4, 3, 0.5, -1.0, -2.0, grid_cells(). | Runs when test_the_grid_is_served_by_seq reaches the expression. | env.store.put_grid |
| 265 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_the_grid_is_served_by_seq; state changes may affect later calls. | s |
| 266 | assert (s.grid.width, s.grid.height, s.grid.resolution_m, s.grid.origin_x, s.grid.origin_y) == (4, 3, 0.5, -1.0, -2.0) | Assertion | Checks (s.grid.width, s.grid.height, s.grid.resolution_m, s.grid.origin_x, s.grid.origin_y) == (4, 3, 0.5, -1.0, -2.0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 267 | assert s.grid.url.endswith(f"/navigation/mapping/grid?seq={s.grid.seq}") | Assertion | Checks s.grid.url.endswith(f'/navigation/mapping/grid?seq={s.grid.seq}'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 268 | assert (s.grid.free_m2, s.grid.occupied_m2) == (0.5, 0.25) | Assertion | Checks (s.grid.free_m2, s.grid.occupied_m2) == (0.5, 0.25). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 269 | assert env.runtime.grid("booster_t2", s.grid.seq).data == grid_cells() | Assertion | Checks env.runtime.grid('booster_t2', s.grid.seq).data == grid_cells(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 270 | assert env.runtime.grid("booster_t2", s.grid.seq + 1) is None | Assertion | Checks env.runtime.grid('booster_t2', s.grid.seq + 1) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | def test_stop_lets_rtabmap_save_and_keeps_the_map(env): | Function definition | Binds test_stop_lets_rtabmap_save_and_keeps_the_map with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_stop_lets_rtabmap_save_and_keeps_the_map |
| 274 | start(env) | Function or method call | Applies start to env. | Runs when test_stop_lets_rtabmap_save_and_keeps_the_map reaches the expression. | start |
| 275 | env.store.put_status(json.dumps(STATUS)) | Function or method call | Applies env.store.put_status to json.dumps(STATUS). | Runs when test_stop_lets_rtabmap_save_and_keeps_the_map reaches the expression. | env.store.put_status |
| 276 | env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells()) | Function or method call | Applies env.store.put_grid to 4, 3, 0.05, -1.0, -2.0, grid_cells(). | Runs when test_stop_lets_rtabmap_save_and_keeps_the_map reaches the expression. | env.store.put_grid |
| 277 | assert env.runtime.configure("booster_t2", MappingRequest(run=False)).state in (MappingState.STOPPING, MappingState.IDLE) | Assertion | Checks env.runtime.configure('booster_t2', MappingRequest(run=False)).state in (MappingState.STOPPING, MappingState.IDLE). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 278 | until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE) | Function or method call | Applies until to lambda: env.runtime.status('booster_t2').state == MappingState.IDLE. | Runs when test_stop_lets_rtabmap_save_and_keeps_the_map reaches the expression. | until |
| 279 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_stop_lets_rtabmap_save_and_keeps_the_map; state changes may affect later calls. | s |
| 280 | assert any("Saving database" in line for line in s.log) | Assertion | Checks any(('Saving database' in line for line in s.log)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 281 | assert s.path[-1] == (3.0, 4.0) and s.pose is None and s.slam.nodes == 12  # the last run stays on the page | Assertion | Checks s.path[-1] == (3.0, 4.0) and s.pose is None and (s.slam.nodes == 12). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 | assert (s.slam.time_ms, s.slam.rate_hz, s.odometry) == (None, None, None)  # nothing updates any more | Assertion | Checks (s.slam.time_ms, s.slam.rate_hz, s.odometry) == (None, None, None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 283 | assert s.can_save and s.can_start and not (env.root / "launch.pid").exists() | Assertion | Checks s.can_save and s.can_start and (not (env.root / 'launch.pid').exists()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 284 | assert (env.root / "grid.bin").read_bytes() == grid_cells() | Assertion | Checks (env.root / 'grid.bin').read_bytes() == grid_cells(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 285 | assert any(e.message == "Mapping stopped" for e in env.logs.query(category="navigation")) | Assertion | Checks any((e.message == 'Mapping stopped' for e in env.logs.query(category='navigation'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | def test_save_continue_and_delete_a_map(env): | Function definition | Binds test_save_continue_and_delete_a_map with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_save_continue_and_delete_a_map |
| 289 | start(env) | Function or method call | Applies start to env. | Runs when test_save_continue_and_delete_a_map reaches the expression. | start |
| 290 | env.store.put_status(json.dumps(STATUS)) | Function or method call | Applies env.store.put_status to json.dumps(STATUS). | Runs when test_save_continue_and_delete_a_map reaches the expression. | env.store.put_status |
| 291 | env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells()) | Function or method call | Applies env.store.put_grid to 4, 3, 0.05, -1.0, -2.0, grid_cells(). | Runs when test_save_continue_and_delete_a_map reaches the expression. | env.store.put_grid |
| 292 | with pytest.raises(ApiProblem) as running: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 293 | env.runtime.save("booster_t2", "office") | Function or method call | Applies env.runtime.save to 'booster_t2', 'office'. | Runs when test_save_continue_and_delete_a_map reaches the expression. | env.runtime.save |
| 294 | assert "Stop mapping first" in running.value.message | Assertion | Checks 'Stop mapping first' in running.value.message. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 295 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_save_continue_and_delete_a_map reaches the expression. | stop_and_wait |
| 296 | s = env.runtime.save("booster_t2", "office") | Assignment / annotation | Updates s from env.runtime.save('booster_t2', 'office'). | Evaluated in test_save_continue_and_delete_a_map; state changes may affect later calls. | s |
| 297 | assert [m.name for m in s.maps] == ["office"] and s.maps[0].nodes == 12 and s.maps[0].width == 4 | Assertion | Checks [m.name for m in s.maps] == ['office'] and s.maps[0].nodes == 12 and (s.maps[0].width == 4). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 | assert s.maps[0].grid_url.endswith("/navigation/maps/office/grid") | Assertion | Checks s.maps[0].grid_url.endswith('/navigation/maps/office/grid'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 299 | assert (s.database.unsaved, s.database.loaded_from) == (False, "office") | Assertion | Checks (s.database.unsaved, s.database.loaded_from) == (False, 'office'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 300 | folder = env.root / "maps" / "office" | Assignment / annotation | Updates folder from env.root / 'maps' / 'office'. | Evaluated in test_save_continue_and_delete_a_map; state changes may affect later calls. | folder |
| 301 | assert {p.name for p in folder.iterdir()} == {"rtabmap.db", "map.pgm", "map.yaml", "grid.bin", "grid.json"} | Assertion | Checks {p.name for p in folder.iterdir()} == {'rtabmap.db', 'map.pgm', 'map.yaml', 'grid.bin', 'grid.json'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 302 | assert "resolution: 0.050000" in (folder / "map.yaml").read_text() | API call | Invokes (folder / 'map.yaml').read_text with the resolved arguments. | (folder / 'map.yaml').read_text. Runs in test_save_continue_and_delete_a_map. | (folder / 'map.yaml').read_text |
| 303 | with pytest.raises(ApiProblem) as duplicate: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 304 | env.runtime.save("booster_t2", "office") | Function or method call | Applies env.runtime.save to 'booster_t2', 'office'. | Runs when test_save_continue_and_delete_a_map reaches the expression. | env.runtime.save |
| 305 | assert "already exists" in duplicate.value.message | Assertion | Checks 'already exists' in duplicate.value.message. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 306 | assert env.runtime.saved_grid("booster_t2", "office").data == grid_cells() | Assertion | Checks env.runtime.saved_grid('booster_t2', 'office').data == grid_cells(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | # A new map replaces the working one; the saved one is untouched. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 309 | start(env) | Function or method call | Applies start to env. | Runs when test_save_continue_and_delete_a_map reaches the expression. | start |
| 310 | assert env.runtime.status("booster_t2").grid is None  # the old grid is not shown over the new map | Assertion | Checks env.runtime.status('booster_t2').grid is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 311 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_save_continue_and_delete_a_map reaches the expression. | stop_and_wait |
| 312 | s = start(env, mode="continue", map="office") | Assignment / annotation | Updates s from start(env, mode='continue', map='office'). | Evaluated in test_save_continue_and_delete_a_map; state changes may affect later calls. | s |
| 313 | args = launched(env)[-1] | Assignment / annotation | Updates args from launched(env)[-1]. | Evaluated in test_save_continue_and_delete_a_map; state changes may affect later calls. | args |
| 314 | assert args["new_map"] == "false" and (env.root / "rtabmap.db").read_bytes().startswith(b"fake rtabmap database") | Assertion | Checks args['new_map'] == 'false' and (env.root / 'rtabmap.db').read_bytes().startswith(b'fake rtabmap database'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 315 | assert s.mode == "continue" and s.database.loaded_from == "office" and s.grid is not None and s.grid.seq &lt; 0 | Assertion | Checks s.mode == 'continue' and s.database.loaded_from == 'office' and (s.grid is not None) and (s.grid.seq &lt; 0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 316 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_save_continue_and_delete_a_map reaches the expression. | stop_and_wait |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | assert [m.name for m in env.runtime.delete("booster_t2", "office").maps] == [] | Assertion | Checks [m.name for m in env.runtime.delete('booster_t2', 'office').maps] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 319 | assert env.runtime.status("booster_t2").database.loaded_from is None | Assertion | Checks env.runtime.status('booster_t2').database.loaded_from is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 320 | with pytest.raises(ApiProblem) as missing: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 321 | env.runtime.delete("booster_t2", "office") | Function or method call | Applies env.runtime.delete to 'booster_t2', 'office'. | Runs when test_save_continue_and_delete_a_map reaches the expression. | env.runtime.delete |
| 322 | assert missing.value.code.value == "NOT_FOUND" | Assertion | Checks missing.value.code.value == 'NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | @pytest.mark.parametrize("name", ["../etc", "a/b", "", " office", "x" * 41, "office\\n"]) | Function or method call | Applies pytest.mark.parametrize to 'name', ['../etc', 'a/b', '', ' office', 'x' * 41, 'office\\n']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 326 | def test_map_names_cannot_escape_the_maps_folder(env, name): | Function definition | Binds test_map_names_cannot_escape_the_maps_folder with arguments env, name . | Defines the callable during module or class initialization; body runs on invocation. | test_map_names_cannot_escape_the_maps_folder |
| 327 | with pytest.raises(ApiProblem) as bad: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 328 | env.runtime.delete("booster_t2", name) | Function or method call | Applies env.runtime.delete to 'booster_t2', name. | Runs when test_map_names_cannot_escape_the_maps_folder reaches the expression. | env.runtime.delete |
| 329 | assert bad.value.code.value == "INVALID_REQUEST" | Assertion | Checks bad.value.code.value == 'INVALID_REQUEST'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | def test_continue_needs_a_working_map(env): | Function definition | Binds test_continue_needs_a_working_map with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_continue_needs_a_working_map |
| 333 | with pytest.raises(ApiProblem) as nothing: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 334 | start(env, mode="continue") | Function or method call | Applies start to env. | Runs when test_continue_needs_a_working_map reaches the expression. | start |
| 335 | assert "no map to continue" in nothing.value.message | Assertion | Checks 'no map to continue' in nothing.value.message. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 336 | with pytest.raises(ApiProblem) as unknown: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 337 | start(env, mode="continue", map="nowhere") | Function or method call | Applies start to env. | Runs when test_continue_needs_a_working_map reaches the expression. | start |
| 338 | assert unknown.value.code.value == "NOT_FOUND" | Assertion | Checks unknown.value.code.value == 'NOT_FOUND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | def test_rtabmap_exiting_by_itself_is_an_error(env, monkeypatch): | Function definition | Binds test_rtabmap_exiting_by_itself_is_an_error with arguments env, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_rtabmap_exiting_by_itself_is_an_error |
| 342 | monkeypatch.setenv("FAKE_MAPPING_CRASH", "1") | Function or method call | Applies monkeypatch.setenv to 'FAKE_MAPPING_CRASH', '1'. | Runs when test_rtabmap_exiting_by_itself_is_an_error reaches the expression. | monkeypatch.setenv |
| 343 | start(env) | Function or method call | Applies start to env. | Runs when test_rtabmap_exiting_by_itself_is_an_error reaches the expression. | start |
| 344 | s = until(lambda: (lambda st: st if st.state == MappingState.ERROR else None)(env.runtime.status("booster_t2"))) | Assignment / annotation | Updates s from until(lambda: (lambda st: st if st.state == MappingState.ERROR else None)(env.runtime.status('booster_t2'))). | Evaluated in test_rtabmap_exiting_by_itself_is_an_error; state changes may affect later calls. | s |
| 345 | assert "exited by itself (code 1)" in s.detail and "process has died" in s.detail | Assertion | Checks 'exited by itself (code 1)' in s.detail and 'process has died' in s.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 346 | assert s.can_start  # it can be started again | Assertion | Checks s.can_start. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 347 | assert any(e.code == "mapping_failed" for e in env.logs.query(category="navigation")) | Assertion | Checks any((e.code == 'mapping_failed' for e in env.logs.query(category='navigation'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | def test_a_stop_that_hangs_is_escalated(env, monkeypatch): | Function definition | Binds test_a_stop_that_hangs_is_escalated with arguments env, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_a_stop_that_hangs_is_escalated |
| 351 | monkeypatch.setenv("FAKE_MAPPING_IGNORE_INT", "1") | Function or method call | Applies monkeypatch.setenv to 'FAKE_MAPPING_IGNORE_INT', '1'. | Runs when test_a_stop_that_hangs_is_escalated reaches the expression. | monkeypatch.setenv |
| 352 | pid = start(env).pid | Assignment / annotation | Updates pid from start(env).pid. | Evaluated in test_a_stop_that_hangs_is_escalated; state changes may affect later calls. | pid |
| 353 | env.runtime.configure("booster_t2", MappingRequest(run=False)) | Function or method call | Applies env.runtime.configure to 'booster_t2', MappingRequest(run=False). | Runs when test_a_stop_that_hangs_is_escalated reaches the expression. | env.runtime.configure |
| 354 | assert env.runtime.status("booster_t2").state == MappingState.STOPPING | Assertion | Checks env.runtime.status('booster_t2').state == MappingState.STOPPING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 355 | until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE, timeout=10.0) | Function or method call | Applies until to lambda: env.runtime.status('booster_t2').state == MappingState.IDLE. | Runs when test_a_stop_that_hangs_is_escalated reaches the expression. | until |
| 356 | with pytest.raises(ProcessLookupError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 357 | os.kill(pid, 0) | Function or method call | Applies os.kill to pid, 0. | Runs when test_a_stop_that_hangs_is_escalated reaches the expression. | os.kill |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | def test_only_the_active_robot_maps_and_a_switch_stops_it(env): | Function definition | Binds test_only_the_active_robot_maps_and_a_switch_stops_it with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_only_the_active_robot_maps_and_a_switch_stops_it |
| 361 | with pytest.raises(ApiProblem) as other: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 362 | env.runtime.configure("unitree_r1", MappingRequest(run=True)) | Function or method call | Applies env.runtime.configure to 'unitree_r1', MappingRequest(run=True). | Runs when test_only_the_active_robot_maps_and_a_switch_stops_it reaches the expression. | env.runtime.configure |
| 363 | assert other.value.code.value == "ROBOT_COMMAND_TARGET_MISMATCH" | Assertion | Checks other.value.code.value == 'ROBOT_COMMAND_TARGET_MISMATCH'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 364 | start(env) | Function or method call | Applies start to env. | Runs when test_only_the_active_robot_maps_and_a_switch_stops_it reaches the expression. | start |
| 365 | env.registry.active_id = "unitree_r1" | Assignment / annotation | Updates env.registry.active_id from 'unitree_r1'. | Evaluated in test_only_the_active_robot_maps_and_a_switch_stops_it; state changes may affect later calls. | env.registry.active_id |
| 366 | until(lambda: env.runtime.status("booster_t2").state == MappingState.IDLE) | Function or method call | Applies until to lambda: env.runtime.status('booster_t2').state == MappingState.IDLE. | Runs when test_only_the_active_robot_maps_and_a_switch_stops_it reaches the expression. | until |
| 367 | assert any("Active robot changed" in e.message for e in env.logs.query(category="navigation")) | Assertion | Checks any(('Active robot changed' in e.message for e in env.logs.query(category='navigation'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | def test_missing_inputs_refuse_to_start(env): | Function definition | Binds test_missing_inputs_refuse_to_start with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_inputs_refuse_to_start |
| 371 | env.store.set_graph([topic(HEAD_RGB, IMAGE), topic("/low_state", LOW_STATE)]) | Function or method call | Applies env.store.set_graph to [topic(HEAD_RGB, IMAGE), topic('/low_state', LOW_STATE)]. | Runs when test_missing_inputs_refuse_to_start reaches the expression. | env.store.set_graph |
| 372 | with pytest.raises(ApiProblem) as refused: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 373 | start(env) | Function or method call | Applies start to env. | Runs when test_missing_inputs_refuse_to_start reaches the expression. | start |
| 374 | assert refused.value.code.value == "COMMAND_REJECTED" and set(refused.value.details["missing"]) == {"depth", "camera_info"} | Assertion | Checks refused.value.code.value == 'COMMAND_REJECTED' and set(refused.value.details['missing']) == {'depth', 'camera_info'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 375 | assert launched(env) == [] | Assertion | Checks launched(env) == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | def test_a_robot_without_mapping_still_lists_the_saved_maps(env): | Function definition | Binds test_a_robot_without_mapping_still_lists_the_saved_maps with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_a_robot_without_mapping_still_lists_the_saved_maps |
| 379 | start(env) | Function or method call | Applies start to env. | Runs when test_a_robot_without_mapping_still_lists_the_saved_maps reaches the expression. | start |
| 380 | env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells()) | Function or method call | Applies env.store.put_grid to 4, 3, 0.05, -1.0, -2.0, grid_cells(). | Runs when test_a_robot_without_mapping_still_lists_the_saved_maps reaches the expression. | env.store.put_grid |
| 381 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_a_robot_without_mapping_still_lists_the_saved_maps reaches the expression. | stop_and_wait |
| 382 | env.runtime.save("booster_t2", "lab") | Function or method call | Applies env.runtime.save to 'booster_t2', 'lab'. | Runs when test_a_robot_without_mapping_still_lists_the_saved_maps reaches the expression. | env.runtime.save |
| 383 | env.t2.source = None  # e.g. the dashboard in mock mode | Assignment / annotation | Updates env.t2.source from None. | Evaluated in test_a_robot_without_mapping_still_lists_the_saved_maps; state changes may affect later calls. | env.t2.source |
| 384 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_a_robot_without_mapping_still_lists_the_saved_maps; state changes may affect later calls. | s |
| 385 | assert (s.state, s.available, s.detail) == (MappingState.UNAVAILABLE, False, "booster_t2: no mapping here") | Assertion | Checks (s.state, s.available, s.detail) == (MappingState.UNAVAILABLE, False, 'booster_t2: no mapping here'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 386 | assert [m.name for m in s.maps] == ["lab"] and s.grid is not None and s.database.exists | Assertion | Checks [m.name for m in s.maps] == ['lab'] and s.grid is not None and s.database.exists. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 387 | with pytest.raises(ApiProblem) as unavailable: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 388 | start(env) | Function or method call | Applies start to env. | Runs when test_a_robot_without_mapping_still_lists_the_saved_maps reaches the expression. | start |
| 389 | assert unavailable.value.code.value == "CAPABILITY_UNAVAILABLE" | Assertion | Checks unavailable.value.code.value == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 | def test_a_restarted_dashboard_shows_the_working_map_from_disk(env): | Function definition | Binds test_a_restarted_dashboard_shows_the_working_map_from_disk with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_a_restarted_dashboard_shows_the_working_map_from_disk |
| 393 | start(env) | Function or method call | Applies start to env. | Runs when test_a_restarted_dashboard_shows_the_working_map_from_disk reaches the expression. | start |
| 394 | env.store.put_grid(4, 3, 0.05, -1.0, -2.0, grid_cells()) | Function or method call | Applies env.store.put_grid to 4, 3, 0.05, -1.0, -2.0, grid_cells(). | Runs when test_a_restarted_dashboard_shows_the_working_map_from_disk reaches the expression. | env.store.put_grid |
| 395 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_a_restarted_dashboard_shows_the_working_map_from_disk reaches the expression. | stop_and_wait |
| 396 | fresh = MappingRuntime(env.registry, Scope(env.registry), LogService(10), env.runtime.config)  # type: ignore[arg-type] | Assignment / annotation | Updates fresh from MappingRuntime(env.registry, Scope(env.registry), LogService(10), env.runtime.config). | Evaluated in test_a_restarted_dashboard_shows_the_working_map_from_disk; state changes may affect later calls. | fresh |
| 397 | env.t2.source = MappingStore() | Assignment / annotation | Updates env.t2.source from MappingStore(). | Evaluated in test_a_restarted_dashboard_shows_the_working_map_from_disk; state changes may affect later calls. | env.t2.source |
| 398 | s = fresh.status("booster_t2") | Assignment / annotation | Updates s from fresh.status('booster_t2'). | Evaluated in test_a_restarted_dashboard_shows_the_working_map_from_disk; state changes may affect later calls. | s |
| 399 | assert s.grid is not None and s.grid.seq &lt; 0 and fresh.grid("booster_t2", s.grid.seq).data == grid_cells() | Assertion | Checks s.grid is not None and s.grid.seq &lt; 0 and (fresh.grid('booster_t2', s.grid.seq).data == grid_cells()). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | def test_camera_resolution_and_hd_decimation(env): | Function definition | Binds test_camera_resolution_and_hd_decimation with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_camera_resolution_and_hd_decimation |
| 403 | env.t2.cameras = [CameraStream(key="head_color", label="Head", kind="color", topic=HEAD_RGB, position="head", state=CameraStreamState.LIVE, | Assignment / annotation | Updates env.t2.cameras from [CameraStream(key='head_color', label='Head', kind='color', topic=HEAD_RGB, position='head', state=CameraStreamState.LIVE, detail='', frame_url='/f', width=128…. | Evaluated in test_camera_resolution_and_hd_decimation; state changes may affect later calls. | env.t2.cameras |
| 404 | detail="", frame_url="/f", width=1280, height=720, fps=15.0)] | Statement / continuation | Contributes detail="", frame_url="/f", width=1280, height=720, fps=15.0)] to the surrounding expression, declaration or configuration. | Interpreted in test_camera_resolution_and_hd_decimation; effects depend on adjacent lines. | Enclosing construct |
| 405 | start(env) | Function or method call | Applies start to env. | Runs when test_camera_resolution_and_hd_decimation reaches the expression. | start |
| 406 | assert launched(env)[0]["decimation"] == "2" | Assertion | Checks launched(env)[0]['decimation'] == '2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 407 | env.store.put_status(json.dumps(STATUS)) | Function or method call | Applies env.store.put_status to json.dumps(STATUS). | Runs when test_camera_resolution_and_hd_decimation reaches the expression. | env.store.put_status |
| 408 | rows = {r.key: r for r in env.runtime.status("booster_t2").inputs} | Assignment / annotation | Updates rows from {r.key: r for r in env.runtime.status('booster_t2').inputs}. | Evaluated in test_camera_resolution_and_hd_decimation; state changes may affect later calls. | rows |
| 409 | assert rows["color"].value == "1280×720 · 15 FPS" | Assertion | Checks rows['color'].value == '1280×720 · 15 FPS'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | # ---- files ------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | def test_map_server_files(): | Function definition | Binds test_map_server_files with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_map_server_files |
| 416 | grid = make_grid(1, 3, 2, 0.05, -1.5, 2.0, bytes([0, 100, 255, 50, 0, 20])) | Assignment / annotation | Updates grid from make_grid(1, 3, 2, 0.05, -1.5, 2.0, bytes([0, 100, 255, 50, 0, 20])). | Evaluated in test_map_server_files; state changes may affect later calls. | grid |
| 417 | image = pgm(grid) | Assignment / annotation | Updates image from pgm(grid). | Evaluated in test_map_server_files; state changes may affect later calls. | image |
| 418 | header, pixels = image.rsplit(b"255\\n", 1) | Assignment / annotation | Updates (header, pixels) from image.rsplit(b'255\\n', 1). | Evaluated in test_map_server_files; state changes may affect later calls. | (header, pixels) |
| 419 | assert header.startswith(b"P5\\n") and b"3 2\\n" in header | Assertion | Checks header.startswith(b'P5\\n') and b'3 2\\n' in header. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 420 | assert pixels == bytes([205, 254, 254, 254, 0, 205])  # top row = the grid's last row; 50 % is unknown | Assertion | Checks pixels == bytes([205, 254, 254, 254, 0, 205]). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 421 | assert map_yaml(grid) == ("image: map.pgm\\nresolution: 0.050000\\norigin: [-1.500000, 2.000000, 0.0]\\n" | Assertion | Checks map_yaml(grid) == 'image: map.pgm\\nresolution: 0.050000\\norigin: [-1.500000, 2.000000, 0.0]\\nnegate: 0\\noccupied_thresh: 0.65\\nfree_thresh: 0.25\\n'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 422 | "negate: 0\\noccupied_thresh: 0.65\\nfree_thresh: 0.25\\n") | Statement / continuation | Contributes "negate: 0\\noccupied_thresh: 0.65\\nfree_thresh: 0.25\\n") to the surrounding expression, declaration or configuration. | Interpreted in test_map_server_files; effects depend on adjacent lines. | Enclosing construct |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | def test_malformed_grids_and_status_are_dropped(): | Function definition | Binds test_malformed_grids_and_status_are_dropped with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_grids_and_status_are_dropped |
| 426 | store = MappingStore() | Assignment / annotation | Updates store from MappingStore(). | Evaluated in test_malformed_grids_and_status_are_dropped; state changes may affect later calls. | store |
| 427 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 428 | store.put_grid(4, 3, 0.05, 0.0, 0.0, bytes(5)) | Function or method call | Applies store.put_grid to 4, 3, 0.05, 0.0, 0.0, bytes(5). | Runs when test_malformed_grids_and_status_are_dropped reaches the expression. | store.put_grid |
| 429 | store.put_status("not json") | Function or method call | Applies store.put_status to 'not json'. | Runs when test_malformed_grids_and_status_are_dropped reaches the expression. | store.put_status |
| 430 | store.put_status("[1, 2]") | Function or method call | Applies store.put_status to '[1, 2]'. | Runs when test_malformed_grids_and_status_are_dropped reaches the expression. | store.put_status |
| 431 | assert store.status() == (None, None) and store.grid() is None | Assertion | Checks store.status() == (None, None) and store.grid() is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | def test_the_bridge_draws_only_axis_aligned_grids(): | Function definition | Binds test_the_bridge_draws_only_axis_aligned_grids with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_bridge_draws_only_axis_aligned_grids |
| 435 | from app.robots.booster_t2.ros.mapping_bridge import MappingBridge | Python import | from app.robots.booster_t2.ros.mapping_bridge import MappingBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | store = MappingStore() | Assignment / annotation | Updates store from MappingStore(). | Evaluated in test_the_bridge_draws_only_axis_aligned_grids; state changes may affect later calls. | store |
| 438 | bridge = object.__new__(MappingBridge) | Assignment / annotation | Updates bridge from object.__new__(MappingBridge). | Evaluated in test_the_bridge_draws_only_axis_aligned_grids; state changes may affect later calls. | bridge |
| 439 | bridge._store = store | Assignment / annotation | Updates bridge._store from store. | Evaluated in test_the_bridge_draws_only_axis_aligned_grids; state changes may affect later calls. | bridge._store |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | def msg(qz: float, qw: float) -&gt; Any: | Function definition | Binds msg with arguments qz: float, qw: float . | Defines the callable during module or class initialization; body runs on invocation. | msg |
| 442 | origin = SimpleNamespace(position=SimpleNamespace(x=-1.0, y=-2.0), orientation=SimpleNamespace(x=0.0, y=0.0, z=qz, w=qw)) | Assignment / annotation | Updates origin from SimpleNamespace(position=SimpleNamespace(x=-1.0, y=-2.0), orientation=SimpleNamespace(x=0.0, y=0.0, z=qz, w=qw)). | Evaluated in test_the_bridge_draws_only_axis_aligned_grids.msg; state changes may affect later calls. | origin |
| 443 | return SimpleNamespace(info=SimpleNamespace(width=2, height=1, resolution=0.05, origin=origin), data=bytes([0, 255])) | Return | Exits with SimpleNamespace(info=SimpleNamespace(width=2, height=1, resolution=0.05, origin=origin), data=bytes([0, 255])). | Control and any result return to the caller. | Caller |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | bridge._on_grid(msg(0.38, 0.92)) | Function or method call | Applies bridge._on_grid to msg(0.38, 0.92). | Runs when test_the_bridge_draws_only_axis_aligned_grids reaches the expression. | bridge._on_grid |
| 446 | assert store.grid() is None | Assertion | Checks store.grid() is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 447 | bridge._on_grid(msg(0.0, 1.0)) | Function or method call | Applies bridge._on_grid to msg(0.0, 1.0). | Runs when test_the_bridge_draws_only_axis_aligned_grids reaches the expression. | bridge._on_grid |
| 448 | assert store.grid().data == bytes([0, 255]) and store.grid().origin_x == -1.0 | Assertion | Checks store.grid().data == bytes([0, 255]) and store.grid().origin_x == -1.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | # ---- routes ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | def test_routes_in_mock_mode(mock_client): | Function definition | Binds test_routes_in_mock_mode with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_routes_in_mock_mode |
| 455 | base = "/api/robots/booster_t2/navigation" | Assignment / annotation | Updates base from '/api/robots/booster_t2/navigation'. | Evaluated in test_routes_in_mock_mode; state changes may affect later calls. | base |
| 456 | body = mock_client.get(f"{base}/mapping").json() | Assignment / annotation | Updates body from mock_client.get(f'{base}/mapping').json(). | Evaluated in test_routes_in_mock_mode; state changes may affect later calls. | body |
| 457 | assert (body["robot_id"], body["state"], body["available"]) == ("booster_t2", "UNAVAILABLE", False) | Assertion | Checks (body['robot_id'], body['state'], body['available']) == ('booster_t2', 'UNAVAILABLE', False). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 458 | assert "Mock mode" in body["detail"] | Assertion | Checks 'Mock mode' in body['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 459 | refused = mock_client.put(f"{base}/mapping", json={"run": True}) | Assignment / annotation | Updates refused from mock_client.put(f'{base}/mapping', json={'run': True}). | Evaluated in test_routes_in_mock_mode; state changes may affect later calls. | refused |
| 460 | assert refused.status_code == 503 and refused.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE" | Assertion | Checks refused.status_code == 503 and refused.json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 461 | assert mock_client.put(f"{base}/mapping", json={"run": True, "lidar": True}).status_code == 422 | Assertion | Checks mock_client.put(f'{base}/mapping', json={'run': True, 'lidar': True}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 462 | assert mock_client.put("/api/robots/active/navigation/mapping", json={"run": False}).status_code == 400 | Assertion | Checks mock_client.put('/api/robots/active/navigation/mapping', json={'run': False}).status_code == 400. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 463 | assert mock_client.put(f"{base}/mapping", json={"run": False}).status_code == 200  # stopping nothing is fine | Assertion | Checks mock_client.put(f'{base}/mapping', json={'run': False}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 464 | missing = mock_client.get(f"{base}/mapping/grid") | Assignment / annotation | Updates missing from mock_client.get(f'{base}/mapping/grid'). | Evaluated in test_routes_in_mock_mode; state changes may affect later calls. | missing |
| 465 | assert missing.status_code == 404 and missing.json()["detail"]["robot_id"] == "booster_t2" | Assertion | Checks missing.status_code == 404 and missing.json()['detail']['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 466 | assert mock_client.get(f"{base}/maps/office/grid").status_code == 404 | Assertion | Checks mock_client.get(f'{base}/maps/office/grid').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 467 | assert mock_client.delete(f"{base}/maps/office").status_code == 404 | Assertion | Checks mock_client.delete(f'{base}/maps/office').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 468 | bad = mock_client.put(f"{base}/maps/%20office") | Assignment / annotation | Updates bad from mock_client.put(f'{base}/maps/%20office'). | Evaluated in test_routes_in_mock_mode; state changes may affect later calls. | bad |
| 469 | assert bad.status_code == 422 and bad.json()["detail"]["code"] == "INVALID_REQUEST" | Assertion | Checks bad.status_code == 422 and bad.json()['detail']['code'] == 'INVALID_REQUEST'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | def test_grid_route_headers(mock_client, tmp_path): | Function definition | Binds test_grid_route_headers with arguments mock_client, tmp_path . | Defines the callable during module or class initialization; body runs on invocation. | test_grid_route_headers |
| 473 | runtime = mock_client.app.state.services.mapping | Assignment / annotation | Updates runtime from mock_client.app.state.services.mapping. | Evaluated in test_grid_route_headers; state changes may affect later calls. | runtime |
| 474 | runtime.config.root = tmp_path / "mapping" | Assignment / annotation | Updates runtime.config.root from tmp_path / 'mapping'. | Evaluated in test_grid_route_headers; state changes may affect later calls. | runtime.config.root |
| 475 | grid = make_grid(7, 4, 3, 0.05, -1.0, -2.0, grid_cells()) | Assignment / annotation | Updates grid from make_grid(7, 4, 3, 0.05, -1.0, -2.0, grid_cells()). | Evaluated in test_grid_route_headers; state changes may affect later calls. | grid |
| 476 | runtime._set_disk_grid(grid) | Function or method call | Applies runtime._set_disk_grid to grid. | Runs when test_grid_route_headers reaches the expression. | runtime._set_disk_grid |
| 477 | r = mock_client.get("/api/robots/booster_t2/navigation/mapping/grid?seq=7") | Assignment / annotation | Updates r from mock_client.get('/api/robots/booster_t2/navigation/mapping/grid?seq=7'). | Evaluated in test_grid_route_headers; state changes may affect later calls. | r |
| 478 | assert r.status_code == 200 and r.content == grid_cells() | Assertion | Checks r.status_code == 200 and r.content == grid_cells(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 479 | assert {k: r.headers[k] for k in ("x-robot-id", "x-map-seq", "x-map-width", "x-map-height", "x-map-resolution", "x-map-origin-x")} == { | Assertion | Checks {k: r.headers[k] for k in ('x-robot-id', 'x-map-seq', 'x-map-width', 'x-map-height', 'x-map-resolution', 'x-map-origin-x')} == {'x-robot-id': 'booste…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 480 | "x-robot-id": "booster_t2", "x-map-seq": "7", "x-map-width": "4", "x-map-height": "3", "x-map-resolution": "0.050000", | Statement / continuation | Contributes "x-robot-id": "booster_t2", "x-map-seq": "7", "x-map-width": "4", "x-map-height": "3", "x-map-resolution": "0.050000", to the surrounding expression, declaration or configuration. | Interpreted in test_grid_route_headers; effects depend on adjacent lines. | Enclosing construct |
| 481 | "x-map-origin-x": "-1.000000"} | Statement / continuation | Contributes "x-map-origin-x": "-1.000000"} to the surrounding expression, declaration or configuration. | Interpreted in test_grid_route_headers; effects depend on adjacent lines. | Enclosing construct |
| 482 | assert mock_client.get("/api/robots/active/navigation/mapping/grid").headers["x-robot-id"] == "booster_t2" | Assertion | Checks mock_client.get('/api/robots/active/navigation/mapping/grid').headers['x-robot-id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 485 | def test_the_api_process_runs_no_ros_for_mapping(): | Function definition | Binds test_the_api_process_runs_no_ros_for_mapping with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_api_process_runs_no_ros_for_mapping |
| 486 | """rclpy and ROS messages stay in the robot feed (ros/) and the mapping launch.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 487 | for name in ("app/services/mapping_runtime.py", "app/services/mapping_store.py", "app/models/mapping.py"): | Iteration | Binds name for members of ('app/services/mapping_runtime.py', 'app/services/mapping_store.py', 'app/models/mapping.py'). | Repeats the enclosed operations in test_the_api_process_runs_no_ros_for_mapping. | Loop body |
| 488 | tree = ast.parse((BACKEND / name).read_text()) | API call | Invokes (BACKEND / name).read_text with the resolved arguments. | (BACKEND / name).read_text. Runs in test_the_api_process_runs_no_ros_for_mapping. | (BACKEND / name).read_text |
| 489 | modules = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | Assignment / annotation | Updates modules from {a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}. | Evaluated in test_the_api_process_runs_no_ros_for_mapping; state changes may affect later calls. | modules |
| 490 | modules \|= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | Assignment / annotation | Updates modules from {n.module.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}. | Evaluated in test_the_api_process_runs_no_ros_for_mapping; state changes may affect later calls. | modules |
| 491 | assert not modules & {"rclpy", "nav_msgs", "sensor_msgs", "std_msgs", "rtabmap_msgs", "mapping"}, name | Assertion | Checks not modules & {'rclpy', 'nav_msgs', 'sensor_msgs', 'std_msgs', 'rtabmap_msgs', 'mapping'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 492 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | def test_sigint_reaches_the_whole_launch_group(env): | Function definition | Binds test_sigint_reaches_the_whole_launch_group with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_sigint_reaches_the_whole_launch_group |
| 495 | """The launch runs in its own process group: the stop signal reaches ros2 launch and its nodes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 496 | pid = start(env).pid | Assignment / annotation | Updates pid from start(env).pid. | Evaluated in test_sigint_reaches_the_whole_launch_group; state changes may affect later calls. | pid |
| 497 | assert os.getpgid(pid) == pid != os.getpgid(0) | Assertion | Checks os.getpgid(pid) == pid != os.getpgid(0). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 498 | stop_and_wait(env) | Function or method call | Applies stop_and_wait to env. | Runs when test_sigint_reaches_the_whole_launch_group reaches the expression. | stop_and_wait |
| 499 | with pytest.raises(ProcessLookupError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 500 | os.killpg(pid, 0) | Function or method call | Applies os.killpg to pid, 0. | Runs when test_sigint_reaches_the_whole_launch_group reaches the expression. | os.killpg |

<a id="f-ad20a077f638cc"></a>

#### 10.415 Booster_T2/dashboard/backend/tests/test_mock_core.py

- Package and format — · python · test/development. 74 lines.
- Role MockTeleopCore must agree with ros_teleop_core.cpp decision rules..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6).
- Referenced by No incoming static filename match.
- Definitions core L9, test_initial_no_command L13, test_deadman_required L19, test_valid_dry_run_and_execute_request L26, test_limits_inclusive_and_rejected L39, test_non_finite L48, test_deadman_release_and_watchdog L55, test_mock_feed_never_reports_execution_enabled L66.

**Original source with line numbers**

```python
    1  """MockTeleopCore must agree with ros_teleop_core.cpp decision rules."""
    2  
    3  import time
    4  
    5  from app.config.settings import Settings
    6  from app.robots.booster_t2.mock_feed import MockFeed, MockTeleopCore
    7  
    8  
    9  def core() -> MockTeleopCore:
   10      return MockTeleopCore(Settings())
   11  
   12  
   13  def test_initial_no_command():
   14      c = core()
   15      assert c.decision["reason"] == "NO_COMMAND"
   16      assert c.decision["stop_required"] is True
   17  
   18  
   19  def test_deadman_required():
   20      c = core()
   21      c.accept(0.08, 0.0, 0.0)
   22      assert c.decision["reason"] == "DEADMAN_NOT_HELD"
   23      assert c.decision["command"] == {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}
   24  
   25  
   26  def test_valid_dry_run_and_execute_request():
   27      c = core()
   28      c.set_deadman(True)
   29      c.accept(0.08, 0.06, 0.15)
   30      assert c.decision["valid"] is True
   31      assert c.decision["reason"] == "VALID_DRY_RUN"
   32      assert c.decision["dry_run_only"] is True
   33      c.set_execute_requested(True)
   34      c.accept(0.08, 0.06, 0.15)
   35      assert c.decision["reason"] == "VALID_EXECUTION_REQUEST_DRY_RUN"
   36      assert c.decision["dry_run_only"] is True
   37  
   38  
   39  def test_limits_inclusive_and_rejected():
   40      c = core()
   41      c.set_deadman(True)
   42      c.accept(2.0, -0.5, 1.0)
   43      assert c.decision["valid"] is True
   44      c.accept(2.0001, 0.0, 0.0)
   45      assert c.decision["reason"] == "COMPONENT_LIMIT_REJECTED"
   46  
   47  
   48  def test_non_finite():
   49      c = core()
   50      c.set_deadman(True)
   51      c.accept(float("nan"), 0.0, 0.0)
   52      assert c.decision["reason"] == "NON_FINITE_COMMAND"
   53  
   54  
   55  def test_deadman_release_and_watchdog():
   56      c = core()
   57      c.set_deadman(True)
   58      c.accept(0.08, 0.0, 0.0)
   59      c.set_deadman(False)
   60      assert c.decision["reason"] == "DEADMAN_RELEASED"
   61      c._last_command = time.monotonic() - 1.0
   62      c.evaluate_watchdog()
   63      assert c.decision["reason"] == "WATCHDOG_TIMEOUT"
   64  
   65  
   66  def test_mock_feed_never_reports_execution_enabled():
   67      feed = MockFeed(Settings(mock_scenario="demo"))
   68      for _ in range(450):  # > one 40 s demo cycle worth of ticks
   69          feed._started -= 0.1
   70          feed.tick()
   71      import json
   72      status = json.loads(feed.cache.get(Settings().topics.bridge_status).raw)
   73      assert status["execution_enabled"] is False
   74      assert json.loads(feed.cache.get(Settings().topics.teleop_status).raw)["dry_run_only"] is True
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """MockTeleopCore must agree with ros_teleop_core.cpp decision rules.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from app.robots.booster_t2.mock_feed import MockFeed, MockTeleopCore | Python import | from app.robots.booster_t2.mock_feed import MockFeed, MockTeleopCore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | def core() -&gt; MockTeleopCore: | Function definition | Binds core with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | core |
| 10 | return MockTeleopCore(Settings()) | Return | Exits with MockTeleopCore(Settings()). | Control and any result return to the caller. | Caller |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def test_initial_no_command(): | Function definition | Binds test_initial_no_command with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_initial_no_command |
| 14 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_initial_no_command; state changes may affect later calls. | c |
| 15 | assert c.decision["reason"] == "NO_COMMAND" | Assertion | Checks c.decision['reason'] == 'NO_COMMAND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 16 | assert c.decision["stop_required"] is True | Assertion | Checks c.decision['stop_required'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def test_deadman_required(): | Function definition | Binds test_deadman_required with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_deadman_required |
| 20 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_deadman_required; state changes may affect later calls. | c |
| 21 | c.accept(0.08, 0.0, 0.0) | Function or method call | Applies c.accept to 0.08, 0.0, 0.0. | Runs when test_deadman_required reaches the expression. | c.accept |
| 22 | assert c.decision["reason"] == "DEADMAN_NOT_HELD" | Assertion | Checks c.decision['reason'] == 'DEADMAN_NOT_HELD'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 23 | assert c.decision["command"] == {"vx": 0.0, "vy": 0.0, "vyaw": 0.0} | Assertion | Checks c.decision['command'] == {'vx': 0.0, 'vy': 0.0, 'vyaw': 0.0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def test_valid_dry_run_and_execute_request(): | Function definition | Binds test_valid_dry_run_and_execute_request with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_valid_dry_run_and_execute_request |
| 27 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_valid_dry_run_and_execute_request; state changes may affect later calls. | c |
| 28 | c.set_deadman(True) | Function or method call | Applies c.set_deadman to True. | Runs when test_valid_dry_run_and_execute_request reaches the expression. | c.set_deadman |
| 29 | c.accept(0.08, 0.06, 0.15) | Function or method call | Applies c.accept to 0.08, 0.06, 0.15. | Runs when test_valid_dry_run_and_execute_request reaches the expression. | c.accept |
| 30 | assert c.decision["valid"] is True | Assertion | Checks c.decision['valid'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 31 | assert c.decision["reason"] == "VALID_DRY_RUN" | Assertion | Checks c.decision['reason'] == 'VALID_DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 32 | assert c.decision["dry_run_only"] is True | Assertion | Checks c.decision['dry_run_only'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 33 | c.set_execute_requested(True) | Function or method call | Applies c.set_execute_requested to True. | Runs when test_valid_dry_run_and_execute_request reaches the expression. | c.set_execute_requested |
| 34 | c.accept(0.08, 0.06, 0.15) | Function or method call | Applies c.accept to 0.08, 0.06, 0.15. | Runs when test_valid_dry_run_and_execute_request reaches the expression. | c.accept |
| 35 | assert c.decision["reason"] == "VALID_EXECUTION_REQUEST_DRY_RUN" | Assertion | Checks c.decision['reason'] == 'VALID_EXECUTION_REQUEST_DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 | assert c.decision["dry_run_only"] is True | Assertion | Checks c.decision['dry_run_only'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def test_limits_inclusive_and_rejected(): | Function definition | Binds test_limits_inclusive_and_rejected with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_limits_inclusive_and_rejected |
| 40 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_limits_inclusive_and_rejected; state changes may affect later calls. | c |
| 41 | c.set_deadman(True) | Function or method call | Applies c.set_deadman to True. | Runs when test_limits_inclusive_and_rejected reaches the expression. | c.set_deadman |
| 42 | c.accept(2.0, -0.5, 1.0) | Function or method call | Applies c.accept to 2.0, -0.5, 1.0. | Runs when test_limits_inclusive_and_rejected reaches the expression. | c.accept |
| 43 | assert c.decision["valid"] is True | Assertion | Checks c.decision['valid'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 44 | c.accept(2.0001, 0.0, 0.0) | Function or method call | Applies c.accept to 2.0001, 0.0, 0.0. | Runs when test_limits_inclusive_and_rejected reaches the expression. | c.accept |
| 45 | assert c.decision["reason"] == "COMPONENT_LIMIT_REJECTED" | Assertion | Checks c.decision['reason'] == 'COMPONENT_LIMIT_REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_non_finite(): | Function definition | Binds test_non_finite with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_non_finite |
| 49 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_non_finite; state changes may affect later calls. | c |
| 50 | c.set_deadman(True) | Function or method call | Applies c.set_deadman to True. | Runs when test_non_finite reaches the expression. | c.set_deadman |
| 51 | c.accept(float("nan"), 0.0, 0.0) | Function or method call | Applies c.accept to float('nan'), 0.0, 0.0. | Runs when test_non_finite reaches the expression. | c.accept |
| 52 | assert c.decision["reason"] == "NON_FINITE_COMMAND" | Assertion | Checks c.decision['reason'] == 'NON_FINITE_COMMAND'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def test_deadman_release_and_watchdog(): | Function definition | Binds test_deadman_release_and_watchdog with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_deadman_release_and_watchdog |
| 56 | c = core() | Assignment / annotation | Updates c from core(). | Evaluated in test_deadman_release_and_watchdog; state changes may affect later calls. | c |
| 57 | c.set_deadman(True) | Function or method call | Applies c.set_deadman to True. | Runs when test_deadman_release_and_watchdog reaches the expression. | c.set_deadman |
| 58 | c.accept(0.08, 0.0, 0.0) | Function or method call | Applies c.accept to 0.08, 0.0, 0.0. | Runs when test_deadman_release_and_watchdog reaches the expression. | c.accept |
| 59 | c.set_deadman(False) | Function or method call | Applies c.set_deadman to False. | Runs when test_deadman_release_and_watchdog reaches the expression. | c.set_deadman |
| 60 | assert c.decision["reason"] == "DEADMAN_RELEASED" | Assertion | Checks c.decision['reason'] == 'DEADMAN_RELEASED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 | c._last_command = time.monotonic() - 1.0 | Assignment / annotation | Updates c._last_command from time.monotonic() - 1.0. | Evaluated in test_deadman_release_and_watchdog; state changes may affect later calls. | c._last_command |
| 62 | c.evaluate_watchdog() | Function or method call | Applies c.evaluate_watchdog to the configured arguments. | Runs when test_deadman_release_and_watchdog reaches the expression. | c.evaluate_watchdog |
| 63 | assert c.decision["reason"] == "WATCHDOG_TIMEOUT" | Assertion | Checks c.decision['reason'] == 'WATCHDOG_TIMEOUT'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def test_mock_feed_never_reports_execution_enabled(): | Function definition | Binds test_mock_feed_never_reports_execution_enabled with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_mock_feed_never_reports_execution_enabled |
| 67 | feed = MockFeed(Settings(mock_scenario="demo")) | Assignment / annotation | Updates feed from MockFeed(Settings(mock_scenario='demo')). | Evaluated in test_mock_feed_never_reports_execution_enabled; state changes may affect later calls. | feed |
| 68 | for _ in range(450):  # &gt; one 40 s demo cycle worth of ticks | Iteration | Binds _ for members of range(450). | Repeats the enclosed operations in test_mock_feed_never_reports_execution_enabled. | Loop body |
| 69 | feed._started -= 0.1 | Assignment / annotation | Updates feed._started from 0.1. | Evaluated in test_mock_feed_never_reports_execution_enabled; state changes may affect later calls. | feed._started |
| 70 | feed.tick() | Function or method call | Applies feed.tick to the configured arguments. | Runs when test_mock_feed_never_reports_execution_enabled reaches the expression. | feed.tick |
| 71 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 72 | status = json.loads(feed.cache.get(Settings().topics.bridge_status).raw) | Assignment / annotation | Updates status from json.loads(feed.cache.get(Settings().topics.bridge_status).raw). | Evaluated in test_mock_feed_never_reports_execution_enabled; state changes may affect later calls. | status |
| 73 | assert status["execution_enabled"] is False | Assertion | Checks status['execution_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert json.loads(feed.cache.get(Settings().topics.teleop_status).raw)["dry_run_only"] is True | Assertion | Checks json.loads(feed.cache.get(Settings().topics.teleop_status).raw)['dry_run_only'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-20e5d153e74592"></a>

#### 10.416 Booster_T2/dashboard/backend/tests/test_motion_execution.py

- Package and format — · python · test/development. 218 lines.
- Role Stage 16: robot-neutral motion model, common motion service, execution boundary..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](part_038.md#f-4983490160a7bd), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450).
- Referenced by No incoming static filename match.
- Definitions url L38, request L42, test_common_motion_descriptor_requires_no_robot_specific_field L49, test_booster_metadata_stays_available_as_extensions L59, test_common_motion_code_names_no_robot_or_sdk L66, test_booster_dry_run_is_unchanged_and_terminal L81, test_validation_failure_is_a_normalized_rejected_record L90, test_physical_is_dispatched_to_the_robot_path_and_refused_there L98, test_physical_execution_stays_disabled_everywhere L111, test_unknown_action_is_404_in_both_modes L121, test_active_is_never_an_execute_or_dry_run_target L129, test_the_stage10_guard_runs_before_the_execution_refusal L135, test_failed_runtime_refuses_execute L142, test_status_is_normalized_and_linked_by_request_id L155, test_request_ids_are_always_set_and_robot_scoped L168, test_cancel_is_not_offered_because_nothing_can_be_cancelled L175, test_unitree_motions_answer_without_a_runtime L184, test_motion_state_and_requests_stay_with_their_robot L200, test_unknown_robot_is_a_common_404 L216, BrokenFeed L143, start L144.

**Original source with line numbers**

```python
    1  """Stage 16: robot-neutral motion model, common motion service, execution boundary.
    2  
    3  The common motion model names no robot; Booster facts travel in
    4  ``extensions``. Every motion read and request goes through
    5  ``MotionRequests`` -> RobotScope -> the robot's MotionPath. Booster has no
    6  action execution authority the dashboard can reach (Stage 16 audit), so a dry
    7  run is validated and recorded (VALIDATED / REJECTED) and an execute request is
    8  refused after the command guard; physical execution stays disabled.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import ast
   14  import re
   15  from pathlib import Path
   16  
   17  import pytest
   18  from fastapi.testclient import TestClient
   19  
   20  from app.config.settings import Settings
   21  from app.main import create_app
   22  from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionStatusResponse
   23  from app.models.status import Link, LinkState
   24  from app.robots.booster_t2 import BoosterT2Adapter
   25  from app.robots.booster_t2.motion_catalog import BY_ID
   26  from app.robots.booster_t2.motion_service import MotionService
   27  from app.robots.registry import RobotRegistry
   28  from tests.conftest import LOCAL, FakeRosFeed
   29  from tests.test_common_api import _client, _error, _no_unitree_runtime
   30  from tests.test_runtime_manager import _robot_topics_live, unitree
   31  from tests.unitree_contract import RecordingLoader
   32  
   33  APP = Path(__file__).resolve().parents[1] / "app"
   34  ACTION = "wave_hand"
   35  EXECUTE = {"mode": "physical"}
   36  
   37  
   38  def url(robot_id: str, suffix: str) -> str:
   39      return f"/api/robots/{robot_id}/motions/{suffix}"
   40  
   41  
   42  def request(client, robot_id: str, action: str = ACTION, body: dict | None = None):
   43      return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"})
   44  
   45  
   46  # ---- robot-neutral model -----------------------------------------------------------------------
   47  
   48  
   49  def test_common_motion_descriptor_requires_no_robot_specific_field():
   50      required = {name for name, f in MotionActionModel.model_fields.items() if f.is_required()}
   51      assert required == {"id", "label", "category", "group", "description", "availability", "availability_detail"}
   52      for model in (MotionActionModel, MotionCatalogResponse, MotionStatusResponse):
   53          assert not {"support", "sdk_call", "section"} & set(model.model_fields), model
   54      # Another robot's action needs nothing Booster-specific.
   55      MotionActionModel(id="wave", label="Wave", category="gesture", group="Greeting", description="",
   56                        availability="DRY_RUN", availability_detail="validated only")
   57  
   58  
   59  def test_booster_metadata_stays_available_as_extensions(ros_client):
   60      actions = {a["id"]: a for a in ros_client.get(url("booster_t2", "catalog")).json()["actions"]}
   61      wave, source = actions[ACTION], BY_ID[ACTION]
   62      assert wave["extensions"] == {"t2_support": source.support.value, "sdk_call": source.sdk_call, "section": source.section}
   63      assert not {"support", "sdk_call", "section"} & set(wave)
   64  
   65  
   66  def test_common_motion_code_names_no_robot_or_sdk():
   67      banned = re.compile(r"booster|unitree|t2|sdk|ros|r1robot|b1loco", re.IGNORECASE)
   68      for module in ("services/motion_requests.py", "models/motions.py"):
   69          tree = ast.parse((APP / module).read_text(encoding="utf-8"))
   70          for node in ast.walk(tree):
   71              if isinstance(node, ast.ImportFrom):
   72                  assert not (node.module or "").startswith("app.robots"), (module, node.module)
   73              if isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AnnAssign):
   74                  name = node.name if not isinstance(node, ast.AnnAssign) else ast.unparse(node.target)
   75                  assert not banned.search(name), (module, name)
   76  
   77  
   78  # ---- dry run (unchanged) and execute (refused) -------------------------------------------------
   79  
   80  
   81  def test_booster_dry_run_is_unchanged_and_terminal(ros_client, ros_feed):
   82      record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-16"}).json()
   83      assert record["state"] == "VALIDATED" and record["accepted"] is True and record["mode"] == "dry_run"
   84      assert record["message"] == "Validated only. Nothing was sent to the robot."
   85      assert [c["name"] for c in record["checks"]][0] == "T2 support" and record["checks"][-1]["name"] == "Execution path"
   86      assert record["finished_at"] == record["requested_at"]  # validation is synchronous
   87      assert ros_feed.published == []
   88  
   89  
   90  def test_validation_failure_is_a_normalized_rejected_record(ros_client):
   91      rejected = request(ros_client, "booster_t2", "dance").json()  # catalog: not supported on T2
   92      assert rejected["state"] == "REJECTED" and rejected["accepted"] is False and rejected["finished_at"]
   93      assert rejected["message"].startswith("Rejected:")
   94      grasp = request(ros_client, "booster_t2", "hand_grasp_left", {"mode": "dry_run", "closure": 3}).json()
   95      assert grasp["state"] == "REJECTED" and grasp["closure"] is None
   96  
   97  
   98  def test_physical_is_dispatched_to_the_robot_path_and_refused_there(live_ros_client, ros_feed, monkeypatch):
   99      modes = []
  100      original = MotionService.request
  101      monkeypatch.setattr(MotionService, "request", lambda self, a, mode, **k: modes.append(mode.value) or original(self, a, mode, **k))
  102      detail = _error(request(live_ros_client, "booster_t2", body=EXECUTE), "COMMAND_DISABLED")
  103      assert modes == ["physical"]  # the common service dispatched; the Booster path decided
  104      assert detail["details"]["reason"] == "physical_execution_disabled"
  105      assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False
  106      assert {"backend_configured", "policy_enabled", "hardware_accepted"} <= set(detail["details"]["missing"])
  107      assert live_ros_client.get(url("booster_t2", "log")).json() == []  # nothing recorded
  108      assert ros_feed.published == []  # nothing sent
  109  
  110  
  111  def test_physical_execution_stays_disabled_everywhere(ros_client):
  112      facts = {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True,
  113               "physical_execution": False, "cancel": False}
  114      execution = ros_client.get(url("booster_t2", "catalog")).json()["execution"]
  115      assert {k: execution[k] for k in facts} == facts
  116      assert ros_client.get(url("booster_t2", "status")).json()["execution"] == execution
  117      assert ros_client.get("/api/config").json()["execution"]["physical_execution_enabled"] is False
  118      assert ros_client.get("/api/robots/booster_t2/runtime").json()["physical_commands_enabled"] is False
  119  
  120  
  121  def test_unknown_action_is_404_in_both_modes(live_ros_client):
  122      for body in ({"mode": "dry_run"}, EXECUTE):
  123          assert _error(request(live_ros_client, "booster_t2", "backflip", body), "NOT_FOUND")["details"] == {"action_id": "backflip"}
  124  
  125  
  126  # ---- explicit robot and guards ------------------------------------------------------------------
  127  
  128  
  129  def test_active_is_never_an_execute_or_dry_run_target(ros_client):
  130      for body in ({"mode": "dry_run"}, EXECUTE):
  131          _error(request(ros_client, "active", body=body), "EXPLICIT_ROBOT_REQUIRED")
  132      assert ros_client.get(url("active", "status")).json()["robot_id"] == "booster_t2"  # reads may
  133  
  134  
  135  def test_the_stage10_guard_runs_before_the_execution_refusal(ros_client, ros_feed):
  136      _robot_topics_live(ros_feed)
  137      ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  138      detail = _error(request(ros_client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE")
  139      assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
  140  
  141  
  142  def test_failed_runtime_refuses_execute():
  143      class BrokenFeed(FakeRosFeed):
  144          async def start(self):
  145              raise OSError("socket exploded")
  146  
  147      app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
  148      with TestClient(app, **LOCAL) as client:
  149          assert _error(request(client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE")["details"]["runtime_state"] == "FAILED"
  150  
  151  
  152  # ---- status and request ids ------------------------------------------------------------------------
  153  
  154  
  155  def test_status_is_normalized_and_linked_by_request_id(ros_client, ros_feed):
  156      empty = ros_client.get(url("booster_t2", "status")).json()
  157      assert empty["robot_id"] == "booster_t2" and empty["active"] is None and empty["last"] is None
  158      assert empty["robot_reported"] == {"actions": [], "received": False, "stale": True, "detail": empty["robot_reported"]["detail"]}
  159      _robot_topics_live(ros_feed)  # /robot_states received: the robot's own report
  160      record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-42"}).json()
  161      status = ros_client.get(url("booster_t2", "status")).json()
  162      assert status["last"] == record and status["last"]["request_id"] == "op-42"
  163      assert status["active"] is None  # a dry run is terminal when recorded: no active motion
  164      assert ros_client.get(url("booster_t2", "log")).json()[0]["request_id"] == "op-42"
  165      assert status["robot_reported"]["received"] is True and status["robot_reported"]["actions"] == []
  166  
  167  
  168  def test_request_ids_are_always_set_and_robot_scoped(ros_client):
  169      ids = [request(ros_client, "booster_t2").json()["request_id"] for _ in range(2)]
  170      ids.append(ros_client.post(f"/api/motions/{ACTION}/request").json()["request_id"])  # legacy alias too
  171      assert all(i.startswith("booster_t2-") for i in ids) and len(set(ids)) == 3
  172      assert [r["request_id"] for r in ros_client.get(url("booster_t2", "log")).json()] == ids[::-1]
  173  
  174  
  175  def test_cancel_is_not_offered_because_nothing_can_be_cancelled(ros_client):
  176      assert ros_client.get(url("booster_t2", "status")).json()["execution"]["cancel"] is False
  177      # Navigation cancel (Stage 26) is the robot's own; AI task cancel (Stage 28) stops orchestration, no motion.
  178      assert not [p for p in ros_client.get("/openapi.json").json()["paths"] if "cancel" in p and "/navigation/" not in p and "/ai/tasks/" not in p]
  179  
  180  
  181  # ---- Unitree and isolation -----------------------------------------------------------------------
  182  
  183  
  184  def test_unitree_motions_answer_without_a_runtime():
  185      """Stage 19: Unitree has its own motions path; reads build nothing, requests meet its own guard."""
  186      loader = RecordingLoader()
  187      adapter = unitree(loader)
  188      with _client(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), adapter])) as client:
  189          status = client.get(url("unitree_r1", "status")).json()
  190          assert status["robot_id"] == "unitree_r1" and status["active"] is None and status["robot_reported"] is None
  191          assert [p["name"] for p in status["prerequisites"]] == ["Commands enabled", "Initialized", "Armed", "Accepted posture"]
  192          assert [p["ok"] for p in status["prerequisites"]] == [False, False, False, None]  # never faked as met
  193          for response in (request(client, "unitree_r1", body=EXECUTE), request(client, "unitree_r1", "wave_hand_continuous")):
  194              _error(response, "ROBOT_COMMAND_TARGET_MISMATCH")  # Booster is the active robot
  195          _no_unitree_runtime(client)
  196          assert client.get(url("booster_t2", "log")).json() == []
  197      assert loader.calls == [] and adapter.runtime_loaded is False
  198  
  199  
  200  def test_motion_state_and_requests_stay_with_their_robot(two_robots):
  201      client, feed = two_robots
  202      record = request(client, "booster_t2", body={"mode": "dry_run", "request_id": "a-1"}).json()
  203      assert client.post("/api/robots/active/unitree_r1").status_code == 200
  204      # Booster requests after the switch are refused, never redirected.
  205      _error(request(client, "booster_t2", body=EXECUTE), "ROBOT_COMMAND_TARGET_MISMATCH")
  206      # Unitree has no motion path of its own: its status and requests are refused, never Booster's.
  207      for response in (client.get(url("unitree_r1", "status")), request(client, "unitree_r1", body=EXECUTE)):
  208          _error(response, "CAPABILITY_UNAVAILABLE")
  209          assert "a-1" not in response.text
  210      # Booster's last request still belongs to Booster: nothing moved, nothing cancelled.
  211      assert client.get(url("booster_t2", "status")).json()["last"] == record
  212      assert feed.published == []
  213  
  214  
  215  @pytest.mark.parametrize("mode", ["dry_run", "simulate", "physical"])
  216  def test_unknown_robot_is_a_common_404(ros_client, mode):
  217      _error(request(ros_client, "robot_x", body={"mode": mode}), "ROBOT_NOT_FOUND")
  218      _error(ros_client.get(url("robot_x", "status")), "ROBOT_NOT_FOUND")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 16: robot-neutral motion model, common motion service, execution boundary. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The common motion model names no robot; Booster facts travel in | Statement / continuation | Contributes The common motion model names no robot; Booster facts travel in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``extensions``. Every motion read and request goes through | Statement / continuation | Contributes ``extensions``. Every motion read and request goes through to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``MotionRequests`` -&gt; RobotScope -&gt; the robot's MotionPath. Booster has no | Statement / continuation | Contributes ``MotionRequests`` -&gt; RobotScope -&gt; the robot's MotionPath. Booster has no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | action execution authority the dashboard can reach (Stage 16 audit), so a dry | Statement / continuation | Contributes action execution authority the dashboard can reach (Stage 16 audit), so a dry to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | run is validated and recorded (VALIDATED / REJECTED) and an execute request is | Statement / continuation | Contributes run is validated and recorded (VALIDATED / REJECTED) and an execute request is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | refused after the command guard; physical execution stays disabled. | Statement / continuation | Contributes refused after the command guard; physical execution stays disabled. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionStatusResponse | Python import | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.booster_t2.motion_catalog import BY_ID | Python import | from app.robots.booster_t2.motion_catalog import BY_ID | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.booster_t2.motion_service import MotionService | Python import | from app.robots.booster_t2.motion_service import MotionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from tests.test_common_api import _client, _error, _no_unitree_runtime | Python import | from tests.test_common_api import _client, _error, _no_unitree_runtime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from tests.test_runtime_manager import _robot_topics_live, unitree | Python import | from tests.test_runtime_manager import _robot_topics_live, unitree | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 34 | ACTION = "wave_hand" | Assignment / annotation | Updates ACTION from 'wave_hand'. | Evaluated in module / file scope; state changes may affect later calls. | ACTION |
| 35 | EXECUTE = {"mode": "physical"} | Assignment / annotation | Updates EXECUTE from {'mode': 'physical'}. | Evaluated in module / file scope; state changes may affect later calls. | EXECUTE |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def url(robot_id: str, suffix: str) -&gt; str: | Function definition | Binds url with arguments robot_id: str, suffix: str . | Defines the callable during module or class initialization; body runs on invocation. | url |
| 39 | return f"/api/robots/{robot_id}/motions/{suffix}" | Return | Exits with f'/api/robots/{robot_id}/motions/{suffix}'. | Control and any result return to the caller. | Caller |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def request(client, robot_id: str, action: str = ACTION, body: dict \| None = None): | Function definition | Binds request with arguments client, robot_id: str, action: str=ACTION, body: dict \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 43 | return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"}) | Return | Exits with client.post(url(robot_id, f'{action}/request'), json=body or {'mode': 'dry_run'}). | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # ---- robot-neutral model ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def test_common_motion_descriptor_requires_no_robot_specific_field(): | Function definition | Binds test_common_motion_descriptor_requires_no_robot_specific_field with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_motion_descriptor_requires_no_robot_specific_field |
| 50 | required = {name for name, f in MotionActionModel.model_fields.items() if f.is_required()} | Assignment / annotation | Updates required from {name for name, f in MotionActionModel.model_fields.items() if f.is_required()}. | Evaluated in test_common_motion_descriptor_requires_no_robot_specific_field; state changes may affect later calls. | required |
| 51 | assert required == {"id", "label", "category", "group", "description", "availability", "availability_detail"} | Assertion | Checks required == {'id', 'label', 'category', 'group', 'description', 'availability', 'availability_detail'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 52 | for model in (MotionActionModel, MotionCatalogResponse, MotionStatusResponse): | Iteration | Binds model for members of (MotionActionModel, MotionCatalogResponse, MotionStatusResponse). | Repeats the enclosed operations in test_common_motion_descriptor_requires_no_robot_specific_field. | Loop body |
| 53 | assert not {"support", "sdk_call", "section"} & set(model.model_fields), model | Assertion | Checks not {'support', 'sdk_call', 'section'} & set(model.model_fields). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | # Another robot's action needs nothing Booster-specific. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | MotionActionModel(id="wave", label="Wave", category="gesture", group="Greeting", description="", | Function or method call | Applies MotionActionModel to the configured arguments. | Runs when test_common_motion_descriptor_requires_no_robot_specific_field reaches the expression. | MotionActionModel |
| 56 | availability="DRY_RUN", availability_detail="validated only") | Statement / continuation | Contributes availability="DRY_RUN", availability_detail="validated only") to the surrounding expression, declaration or configuration. | Interpreted in test_common_motion_descriptor_requires_no_robot_specific_field; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def test_booster_metadata_stays_available_as_extensions(ros_client): | Function definition | Binds test_booster_metadata_stays_available_as_extensions with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_metadata_stays_available_as_extensions |
| 60 | actions = {a["id"]: a for a in ros_client.get(url("booster_t2", "catalog")).json()["actions"]} | Assignment / annotation | Updates actions from {a['id']: a for a in ros_client.get(url('booster_t2', 'catalog')).json()['actions']}. | Evaluated in test_booster_metadata_stays_available_as_extensions; state changes may affect later calls. | actions |
| 61 | wave, source = actions[ACTION], BY_ID[ACTION] | Assignment / annotation | Updates (wave, source) from (actions[ACTION], BY_ID[ACTION]). | Evaluated in test_booster_metadata_stays_available_as_extensions; state changes may affect later calls. | (wave, source) |
| 62 | assert wave["extensions"] == {"t2_support": source.support.value, "sdk_call": source.sdk_call, "section": source.section} | Assertion | Checks wave['extensions'] == {'t2_support': source.support.value, 'sdk_call': source.sdk_call, 'section': source.section}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | assert not {"support", "sdk_call", "section"} & set(wave) | Assertion | Checks not {'support', 'sdk_call', 'section'} & set(wave). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def test_common_motion_code_names_no_robot_or_sdk(): | Function definition | Binds test_common_motion_code_names_no_robot_or_sdk with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_common_motion_code_names_no_robot_or_sdk |
| 67 | banned = re.compile(r"booster\|unitree\|t2\|sdk\|ros\|r1robot\|b1loco", re.IGNORECASE) | Assignment / annotation | Updates banned from re.compile('booster\|unitree\|t2\|sdk\|ros\|r1robot\|b1loco', re.IGNORECASE). | Evaluated in test_common_motion_code_names_no_robot_or_sdk; state changes may affect later calls. | banned |
| 68 | for module in ("services/motion_requests.py", "models/motions.py"): | Iteration | Binds module for members of ('services/motion_requests.py', 'models/motions.py'). | Repeats the enclosed operations in test_common_motion_code_names_no_robot_or_sdk. | Loop body |
| 69 | tree = ast.parse((APP / module).read_text(encoding="utf-8")) | API call | Invokes (APP / module).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_common_motion_code_names_no_robot_or_sdk. | (APP / module).read_text |
| 70 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_common_motion_code_names_no_robot_or_sdk. | Loop body |
| 71 | if isinstance(node, ast.ImportFrom): | Conditional | Checks isinstance(node, ast.ImportFrom). | Only the matching branch executes in test_common_motion_code_names_no_robot_or_sdk. | Branch body |
| 72 | assert not (node.module or "").startswith("app.robots"), (module, node.module) | Assertion | Checks not (node.module or '').startswith('app.robots'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | if isinstance(node, ast.ClassDef \| ast.FunctionDef \| ast.AnnAssign): | Conditional | Checks isinstance(node, ast.ClassDef \| ast.FunctionDef \| ast.AnnAssign). | Only the matching branch executes in test_common_motion_code_names_no_robot_or_sdk. | Branch body |
| 74 | name = node.name if not isinstance(node, ast.AnnAssign) else ast.unparse(node.target) | Assignment / annotation | Updates name from node.name if not isinstance(node, ast.AnnAssign) else ast.unparse(node.target). | Evaluated in test_common_motion_code_names_no_robot_or_sdk; state changes may affect later calls. | name |
| 75 | assert not banned.search(name), (module, name) | Assertion | Checks not banned.search(name). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | # ---- dry run (unchanged) and execute (refused) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_booster_dry_run_is_unchanged_and_terminal(ros_client, ros_feed): | Function definition | Binds test_booster_dry_run_is_unchanged_and_terminal with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_dry_run_is_unchanged_and_terminal |
| 82 | record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-16"}).json() | Assignment / annotation | Updates record from request(ros_client, 'booster_t2', body={'mode': 'dry_run', 'request_id': 'op-16'}).json(). | Evaluated in test_booster_dry_run_is_unchanged_and_terminal; state changes may affect later calls. | record |
| 83 | assert record["state"] == "VALIDATED" and record["accepted"] is True and record["mode"] == "dry_run" | Assertion | Checks record['state'] == 'VALIDATED' and record['accepted'] is True and (record['mode'] == 'dry_run'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 | assert record["message"] == "Validated only. Nothing was sent to the robot." | Assertion | Checks record['message'] == 'Validated only. Nothing was sent to the robot.'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 85 | assert [c["name"] for c in record["checks"]][0] == "T2 support" and record["checks"][-1]["name"] == "Execution path" | Assertion | Checks [c['name'] for c in record['checks']][0] == 'T2 support' and record['checks'][-1]['name'] == 'Execution path'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 | assert record["finished_at"] == record["requested_at"]  # validation is synchronous | Assertion | Checks record['finished_at'] == record['requested_at']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 | assert ros_feed.published == [] | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def test_validation_failure_is_a_normalized_rejected_record(ros_client): | Function definition | Binds test_validation_failure_is_a_normalized_rejected_record with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_validation_failure_is_a_normalized_rejected_record |
| 91 | rejected = request(ros_client, "booster_t2", "dance").json()  # catalog: not supported on T2 | Assignment / annotation | Updates rejected from request(ros_client, 'booster_t2', 'dance').json(). | Evaluated in test_validation_failure_is_a_normalized_rejected_record; state changes may affect later calls. | rejected |
| 92 | assert rejected["state"] == "REJECTED" and rejected["accepted"] is False and rejected["finished_at"] | Assertion | Checks rejected['state'] == 'REJECTED' and rejected['accepted'] is False and rejected['finished_at']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | assert rejected["message"].startswith("Rejected:") | Assertion | Checks rejected['message'].startswith('Rejected:'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 94 | grasp = request(ros_client, "booster_t2", "hand_grasp_left", {"mode": "dry_run", "closure": 3}).json() | Assignment / annotation | Updates grasp from request(ros_client, 'booster_t2', 'hand_grasp_left', {'mode': 'dry_run', 'closure': 3}).json(). | Evaluated in test_validation_failure_is_a_normalized_rejected_record; state changes may affect later calls. | grasp |
| 95 | assert grasp["state"] == "REJECTED" and grasp["closure"] is None | Assertion | Checks grasp['state'] == 'REJECTED' and grasp['closure'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def test_physical_is_dispatched_to_the_robot_path_and_refused_there(live_ros_client, ros_feed, monkeypatch): | Function definition | Binds test_physical_is_dispatched_to_the_robot_path_and_refused_there with arguments live_ros_client, ros_feed, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_is_dispatched_to_the_robot_path_and_refused_there |
| 99 | modes = [] | Assignment / annotation | Updates modes from []. | Evaluated in test_physical_is_dispatched_to_the_robot_path_and_refused_there; state changes may affect later calls. | modes |
| 100 | original = MotionService.request | Assignment / annotation | Updates original from MotionService.request. | Evaluated in test_physical_is_dispatched_to_the_robot_path_and_refused_there; state changes may affect later calls. | original |
| 101 | monkeypatch.setattr(MotionService, "request", lambda self, a, mode, **k: modes.append(mode.value) or original(self, a, mode, **k)) | Function or method call | Applies monkeypatch.setattr to MotionService, 'request', lambda self, a, mode, **k: modes.append(mode.value) or original(self, a, mode, **k). | Runs when test_physical_is_dispatched_to_the_robot_path_and_refused_there reaches the expression. | monkeypatch.setattr |
| 102 | detail = _error(request(live_ros_client, "booster_t2", body=EXECUTE), "COMMAND_DISABLED") | Assignment / annotation | Updates detail from _error(request(live_ros_client, 'booster_t2', body=EXECUTE), 'COMMAND_DISABLED'). | Evaluated in test_physical_is_dispatched_to_the_robot_path_and_refused_there; state changes may affect later calls. | detail |
| 103 | assert modes == ["physical"]  # the common service dispatched; the Booster path decided | Assertion | Checks modes == ['physical']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | assert detail["details"]["reason"] == "physical_execution_disabled" | Assertion | Checks detail['details']['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | assert detail["details"]["hardware_acceptance"] == "NOT_ACCEPTED" and detail["details"]["physical_backend_configured"] is False | Assertion | Checks detail['details']['hardware_acceptance'] == 'NOT_ACCEPTED' and detail['details']['physical_backend_configured'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | assert {"backend_configured", "policy_enabled", "hardware_accepted"} &lt;= set(detail["details"]["missing"]) | Assertion | Checks {'backend_configured', 'policy_enabled', 'hardware_accepted'} &lt;= set(detail['details']['missing']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | assert live_ros_client.get(url("booster_t2", "log")).json() == []  # nothing recorded | Assertion | Checks live_ros_client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert ros_feed.published == []  # nothing sent | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def test_physical_execution_stays_disabled_everywhere(ros_client): | Function definition | Binds test_physical_execution_stays_disabled_everywhere with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_execution_stays_disabled_everywhere |
| 112 | facts = {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True, | Assignment / annotation | Updates facts from {'dry_run': True, 'software_execution': True, 'simulation': True, 'real_adapter': True, 'physical_execution': False, 'cancel': False}. | Evaluated in test_physical_execution_stays_disabled_everywhere; state changes may affect later calls. | facts |
| 113 | "physical_execution": False, "cancel": False} | Statement / continuation | Contributes "physical_execution": False, "cancel": False} to the surrounding expression, declaration or configuration. | Interpreted in test_physical_execution_stays_disabled_everywhere; effects depend on adjacent lines. | Enclosing construct |
| 114 | execution = ros_client.get(url("booster_t2", "catalog")).json()["execution"] | Assignment / annotation | Updates execution from ros_client.get(url('booster_t2', 'catalog')).json()['execution']. | Evaluated in test_physical_execution_stays_disabled_everywhere; state changes may affect later calls. | execution |
| 115 | assert {k: execution[k] for k in facts} == facts | Assertion | Checks {k: execution[k] for k in facts} == facts. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 116 | assert ros_client.get(url("booster_t2", "status")).json()["execution"] == execution | Assertion | Checks ros_client.get(url('booster_t2', 'status')).json()['execution'] == execution. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert ros_client.get("/api/config").json()["execution"]["physical_execution_enabled"] is False | Assertion | Checks ros_client.get('/api/config').json()['execution']['physical_execution_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | assert ros_client.get("/api/robots/booster_t2/runtime").json()["physical_commands_enabled"] is False | Assertion | Checks ros_client.get('/api/robots/booster_t2/runtime').json()['physical_commands_enabled'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def test_unknown_action_is_404_in_both_modes(live_ros_client): | Function definition | Binds test_unknown_action_is_404_in_both_modes with arguments live_ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_action_is_404_in_both_modes |
| 122 | for body in ({"mode": "dry_run"}, EXECUTE): | Iteration | Binds body for members of ({'mode': 'dry_run'}, EXECUTE). | Repeats the enclosed operations in test_unknown_action_is_404_in_both_modes. | Loop body |
| 123 | assert _error(request(live_ros_client, "booster_t2", "backflip", body), "NOT_FOUND")["details"] == {"action_id": "backflip"} | Assertion | Checks _error(request(live_ros_client, 'booster_t2', 'backflip', body), 'NOT_FOUND')['details'] == {'action_id': 'backflip'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | # ---- explicit robot and guards ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def test_active_is_never_an_execute_or_dry_run_target(ros_client): | Function definition | Binds test_active_is_never_an_execute_or_dry_run_target with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_active_is_never_an_execute_or_dry_run_target |
| 130 | for body in ({"mode": "dry_run"}, EXECUTE): | Iteration | Binds body for members of ({'mode': 'dry_run'}, EXECUTE). | Repeats the enclosed operations in test_active_is_never_an_execute_or_dry_run_target. | Loop body |
| 131 | _error(request(ros_client, "active", body=body), "EXPLICIT_ROBOT_REQUIRED") | Function or method call | Applies _error to request(ros_client, 'active', body=body), 'EXPLICIT_ROBOT_REQUIRED'. | Runs when test_active_is_never_an_execute_or_dry_run_target reaches the expression. | _error |
| 132 | assert ros_client.get(url("active", "status")).json()["robot_id"] == "booster_t2"  # reads may | Assertion | Checks ros_client.get(url('active', 'status')).json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | def test_the_stage10_guard_runs_before_the_execution_refusal(ros_client, ros_feed): | Function definition | Binds test_the_stage10_guard_runs_before_the_execution_refusal with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_the_stage10_guard_runs_before_the_execution_refusal |
| 136 | _robot_topics_live(ros_feed) | Function or method call | Applies _robot_topics_live to ros_feed. | Runs when test_the_stage10_guard_runs_before_the_execution_refusal reaches the expression. | _robot_topics_live |
| 137 | ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Evaluated in test_the_stage10_guard_runs_before_the_execution_refusal; state changes may affect later calls. | ros_feed.link |
| 138 | detail = _error(request(ros_client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(request(ros_client, 'booster_t2', body=EXECUTE), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_the_stage10_guard_runs_before_the_execution_refusal; state changes may affect later calls. | detail |
| 139 | assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"} | Assertion | Checks detail['details'] == {'reason': 'connecting', 'connection_state': 'CONNECTING'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def test_failed_runtime_refuses_execute(): | Function definition | Binds test_failed_runtime_refuses_execute with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_failed_runtime_refuses_execute |
| 143 | class BrokenFeed(FakeRosFeed): | Class definition | Binds BrokenFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | BrokenFeed |
| 144 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 145 | raise OSError("socket exploded") | Exception | Raises OSError('socket exploded'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False). | Evaluated in test_failed_runtime_refuses_execute; state changes may affect later calls. | app |
| 148 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 149 | assert _error(request(client, "booster_t2", body=EXECUTE), "RUNTIME_UNAVAILABLE")["details"]["runtime_state"] == "FAILED" | Assertion | Checks _error(request(client, 'booster_t2', body=EXECUTE), 'RUNTIME_UNAVAILABLE')['details']['runtime_state'] == 'FAILED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | # ---- status and request ids ------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def test_status_is_normalized_and_linked_by_request_id(ros_client, ros_feed): | Function definition | Binds test_status_is_normalized_and_linked_by_request_id with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_status_is_normalized_and_linked_by_request_id |
| 156 | empty = ros_client.get(url("booster_t2", "status")).json() | Assignment / annotation | Updates empty from ros_client.get(url('booster_t2', 'status')).json(). | Evaluated in test_status_is_normalized_and_linked_by_request_id; state changes may affect later calls. | empty |
| 157 | assert empty["robot_id"] == "booster_t2" and empty["active"] is None and empty["last"] is None | Assertion | Checks empty['robot_id'] == 'booster_t2' and empty['active'] is None and (empty['last'] is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | assert empty["robot_reported"] == {"actions": [], "received": False, "stale": True, "detail": empty["robot_reported"]["detail"]} | Assertion | Checks empty['robot_reported'] == {'actions': [], 'received': False, 'stale': True, 'detail': empty['robot_reported']['detail']}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 | _robot_topics_live(ros_feed)  # /robot_states received: the robot's own report | Function or method call | Applies _robot_topics_live to ros_feed. | Runs when test_status_is_normalized_and_linked_by_request_id reaches the expression. | _robot_topics_live |
| 160 | record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-42"}).json() | Assignment / annotation | Updates record from request(ros_client, 'booster_t2', body={'mode': 'dry_run', 'request_id': 'op-42'}).json(). | Evaluated in test_status_is_normalized_and_linked_by_request_id; state changes may affect later calls. | record |
| 161 | status = ros_client.get(url("booster_t2", "status")).json() | Assignment / annotation | Updates status from ros_client.get(url('booster_t2', 'status')).json(). | Evaluated in test_status_is_normalized_and_linked_by_request_id; state changes may affect later calls. | status |
| 162 | assert status["last"] == record and status["last"]["request_id"] == "op-42" | Assertion | Checks status['last'] == record and status['last']['request_id'] == 'op-42'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | assert status["active"] is None  # a dry run is terminal when recorded: no active motion | Assertion | Checks status['active'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 164 | assert ros_client.get(url("booster_t2", "log")).json()[0]["request_id"] == "op-42" | Assertion | Checks ros_client.get(url('booster_t2', 'log')).json()[0]['request_id'] == 'op-42'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 | assert status["robot_reported"]["received"] is True and status["robot_reported"]["actions"] == [] | Assertion | Checks status['robot_reported']['received'] is True and status['robot_reported']['actions'] == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | def test_request_ids_are_always_set_and_robot_scoped(ros_client): | Function definition | Binds test_request_ids_are_always_set_and_robot_scoped with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_request_ids_are_always_set_and_robot_scoped |
| 169 | ids = [request(ros_client, "booster_t2").json()["request_id"] for _ in range(2)] | Assignment / annotation | Updates ids from [request(ros_client, 'booster_t2').json()['request_id'] for _ in range(2)]. | Evaluated in test_request_ids_are_always_set_and_robot_scoped; state changes may affect later calls. | ids |
| 170 | ids.append(ros_client.post(f"/api/motions/{ACTION}/request").json()["request_id"])  # legacy alias too | Function or method call | Applies ids.append to ros_client.post(f'/api/motions/{ACTION}/request').json()['request_id']. | Runs when test_request_ids_are_always_set_and_robot_scoped reaches the expression. | ids.append |
| 171 | assert all(i.startswith("booster_t2-") for i in ids) and len(set(ids)) == 3 | Assertion | Checks all((i.startswith('booster_t2-') for i in ids)) and len(set(ids)) == 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | assert [r["request_id"] for r in ros_client.get(url("booster_t2", "log")).json()] == ids[::-1] | Assertion | Checks [r['request_id'] for r in ros_client.get(url('booster_t2', 'log')).json()] == ids[::-1]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def test_cancel_is_not_offered_because_nothing_can_be_cancelled(ros_client): | Function definition | Binds test_cancel_is_not_offered_because_nothing_can_be_cancelled with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_cancel_is_not_offered_because_nothing_can_be_cancelled |
| 176 | assert ros_client.get(url("booster_t2", "status")).json()["execution"]["cancel"] is False | Assertion | Checks ros_client.get(url('booster_t2', 'status')).json()['execution']['cancel'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 177 | # Navigation cancel (Stage 26) is the robot's own; AI task cancel (Stage 28) stops orchestration, no motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | assert not [p for p in ros_client.get("/openapi.json").json()["paths"] if "cancel" in p and "/navigation/" not in p and "/ai/tasks/" not in p] | Assertion | Checks not [p for p in ros_client.get('/openapi.json').json()['paths'] if 'cancel' in p and '/navigation/' not in p and ('/ai/tasks/' not in p)]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | # ---- Unitree and isolation ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | def test_unitree_motions_answer_without_a_runtime(): | Function definition | Binds test_unitree_motions_answer_without_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_motions_answer_without_a_runtime |
| 185 | """Stage 19: Unitree has its own motions path; reads build nothing, requests meet its own guard.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 186 | loader = RecordingLoader() | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_motions_answer_without_a_runtime; state changes may affect later calls. | loader |
| 187 | adapter = unitree(loader) | Assignment / annotation | Updates adapter from unitree(loader). | Evaluated in test_unitree_motions_answer_without_a_runtime; state changes may affect later calls. | adapter |
| 188 | with _client(FakeRosFeed(), RobotRegistry([BoosterT2Adapter(), adapter])) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 189 | status = client.get(url("unitree_r1", "status")).json() | Assignment / annotation | Updates status from client.get(url('unitree_r1', 'status')).json(). | Evaluated in test_unitree_motions_answer_without_a_runtime; state changes may affect later calls. | status |
| 190 | assert status["robot_id"] == "unitree_r1" and status["active"] is None and status["robot_reported"] is None | Assertion | Checks status['robot_id'] == 'unitree_r1' and status['active'] is None and (status['robot_reported'] is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert [p["name"] for p in status["prerequisites"]] == ["Commands enabled", "Initialized", "Armed", "Accepted posture"] | Assertion | Checks [p['name'] for p in status['prerequisites']] == ['Commands enabled', 'Initialized', 'Armed', 'Accepted posture']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert [p["ok"] for p in status["prerequisites"]] == [False, False, False, None]  # never faked as met | Assertion | Checks [p['ok'] for p in status['prerequisites']] == [False, False, False, None]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 | for response in (request(client, "unitree_r1", body=EXECUTE), request(client, "unitree_r1", "wave_hand_continuous")): | Iteration | Binds response for members of (request(client, 'unitree_r1', body=EXECUTE), request(client, 'unitree_r1', 'wave_hand_continuous')). | Repeats the enclosed operations in test_unitree_motions_answer_without_a_runtime. | Loop body |
| 194 | _error(response, "ROBOT_COMMAND_TARGET_MISMATCH")  # Booster is the active robot | Function or method call | Applies _error to response, 'ROBOT_COMMAND_TARGET_MISMATCH'. | Runs when test_unitree_motions_answer_without_a_runtime reaches the expression. | _error |
| 195 | _no_unitree_runtime(client) | Function or method call | Applies _no_unitree_runtime to client. | Runs when test_unitree_motions_answer_without_a_runtime reaches the expression. | _no_unitree_runtime |
| 196 | assert client.get(url("booster_t2", "log")).json() == [] | Assertion | Checks client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def test_motion_state_and_requests_stay_with_their_robot(two_robots): | Function definition | Binds test_motion_state_and_requests_stay_with_their_robot with arguments two_robots . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_state_and_requests_stay_with_their_robot |
| 201 | client, feed = two_robots | Assignment / annotation | Updates (client, feed) from two_robots. | Evaluated in test_motion_state_and_requests_stay_with_their_robot; state changes may affect later calls. | (client, feed) |
| 202 | record = request(client, "booster_t2", body={"mode": "dry_run", "request_id": "a-1"}).json() | Assignment / annotation | Updates record from request(client, 'booster_t2', body={'mode': 'dry_run', 'request_id': 'a-1'}).json(). | Evaluated in test_motion_state_and_requests_stay_with_their_robot; state changes may affect later calls. | record |
| 203 | assert client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 | # Booster requests after the switch are refused, never redirected. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | _error(request(client, "booster_t2", body=EXECUTE), "ROBOT_COMMAND_TARGET_MISMATCH") | Function or method call | Applies _error to request(client, 'booster_t2', body=EXECUTE), 'ROBOT_COMMAND_TARGET_MISMATCH'. | Runs when test_motion_state_and_requests_stay_with_their_robot reaches the expression. | _error |
| 206 | # Unitree has no motion path of its own: its status and requests are refused, never Booster's. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | for response in (client.get(url("unitree_r1", "status")), request(client, "unitree_r1", body=EXECUTE)): | Iteration | Binds response for members of (client.get(url('unitree_r1', 'status')), request(client, 'unitree_r1', body=EXECUTE)). | Repeats the enclosed operations in test_motion_state_and_requests_stay_with_their_robot. | Loop body |
| 208 | _error(response, "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to response, 'CAPABILITY_UNAVAILABLE'. | Runs when test_motion_state_and_requests_stay_with_their_robot reaches the expression. | _error |
| 209 | assert "a-1" not in response.text | Assertion | Checks 'a-1' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 210 | # Booster's last request still belongs to Booster: nothing moved, nothing cancelled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | assert client.get(url("booster_t2", "status")).json()["last"] == record | Assertion | Checks client.get(url('booster_t2', 'status')).json()['last'] == record. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 212 | assert feed.published == [] | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | @pytest.mark.parametrize("mode", ["dry_run", "simulate", "physical"]) | Function or method call | Applies pytest.mark.parametrize to 'mode', ['dry_run', 'simulate', 'physical']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 216 | def test_unknown_robot_is_a_common_404(ros_client, mode): | Function definition | Binds test_unknown_robot_is_a_common_404 with arguments ros_client, mode . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_is_a_common_404 |
| 217 | _error(request(ros_client, "robot_x", body={"mode": mode}), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to request(ros_client, 'robot_x', body={'mode': mode}), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_is_a_common_404 reaches the expression. | _error |
| 218 | _error(ros_client.get(url("robot_x", "status")), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to ros_client.get(url('robot_x', 'status')), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_is_a_common_404 reaches the expression. | _error |

<a id="f-56fb1e356327f3"></a>

#### 10.417 Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py

- Package and format — · python · test/development. 274 lines.
- Role Stage 20: motion lifecycle, identity, failure and recovery (no hardware)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850).
- Referenced by No incoming static filename match.
- Definitions test_every_transition_is_allowed_or_refused L50, test_terminal_and_initial_states L58, test_the_booster_port_uses_the_same_state_machine L64, _record L70, test_an_inconsistent_record_can_never_be_built L88, test_duplicates_while_running_after_completion_and_after_failure_never_run_again L97, test_same_id_with_a_different_request_is_a_conflict L111, test_concurrent_duplicates_dispatch_once L120, test_a_client_retry_after_a_lost_response_returns_the_original_request L131, _FakePath L139, test_request_ids_are_scoped_per_robot L153, test_a_restart_forgets_requests_and_never_pretends_otherwise L166, test_switching_away_and_back_keeps_the_motion_with_its_robot L178, test_injected_failures_end_truthfully L203, test_an_unexpected_path_error_is_a_common_error_without_internals L211, test_simulation_is_software_only_for_every_runtime_and_connection_state L228, test_every_request_is_audited_with_its_identity_and_outcome L250, test_refusals_never_reach_the_action_port L267, __init__ L140, request L143, get L149, broken L213, evidence L235.

**Original source with line numbers**

```python
    1  """Stage 20: motion lifecycle, identity, failure and recovery (no hardware).
    2  
    3  Deterministic: the Booster action port runs on a fake clock with scripted
    4  simulation scenarios (tests/test_booster_motion_simulation.Sim); the Stage 10
    5  guard is driven through its real code.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import dataclasses
   11  import itertools
   12  import threading
   13  from types import SimpleNamespace
   14  
   15  import pytest
   16  from pydantic import ValidationError
   17  
   18  from app.models.common import ErrorCode
   19  from app.models.motions import (
   20      INITIAL_STATES,
   21      MOTION_TRANSITIONS,
   22      TERMINAL_STATES,
   23      InvalidMotionTransition,
   24      MotionMode,
   25      MotionRequestBody,
   26      MotionRequestRecord,
   27      MotionState,
   28      check_motion_transition,
   29  )
   30  from app.models.runtime import ConnectionState, RuntimeState
   31  from app.robots.booster_t2.actions import load_action_package
   32  from app.robots.booster_t2.motion_service import MotionService
   33  from app.services.motion_requests import MotionRequests
   34  from tests.test_booster_motion_simulation import WAVE, Sim
   35  from tests.test_common_api import _error
   36  
   37  S = MotionState
   38  pkg = load_action_package()
   39  ALLOWED = {
   40      (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT),
   41      (S.ACCEPTED, S.UNCONFIRMED),
   42      (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED),
   43  }
   44  
   45  
   46  # ---- state machine ---------------------------------------------------------------------------------
   47  
   48  
   49  @pytest.mark.parametrize("old,new", list(itertools.product(S, S)))
   50  def test_every_transition_is_allowed_or_refused(old, new):
   51      if (old, new) in ALLOWED:
   52          check_motion_transition(old, new)
   53      else:
   54          with pytest.raises(InvalidMotionTransition):
   55              check_motion_transition(old, new)
   56  
   57  
   58  def test_terminal_and_initial_states():
   59      assert set(S) - TERMINAL_STATES == {S.ACCEPTED, S.RUNNING}
   60      assert all(MOTION_TRANSITIONS[s] == frozenset() for s in TERMINAL_STATES)
   61      assert INITIAL_STATES == set(S) - {S.TIMED_OUT}  # a timeout needs a start
   62  
   63  
   64  def test_the_booster_port_uses_the_same_state_machine():
   65      port_table = {S(k.value): {S(v.value) for v in vs} for k, vs in pkg.TRANSITIONS.items()}
   66      assert port_table == {k: set(v) for k, v in MOTION_TRANSITIONS.items() if k in port_table}
   67      assert set(port_table) == set(S) - {S.VALIDATED}  # VALIDATED is the dashboard's dry-run outcome
   68  
   69  
   70  def _record(**changes):
   71      now = 1.0
   72      base = dict(robot_id="booster_t2", command="motion_request", accepted=True, execution_mode="MOCK", request_id="r",
   73                  message="", seq=1, requested_at=now, action_id="wave_hand", label="Wave Hand", category="builtin",
   74                  mode="simulate", checks=[], source="MOCK", backend="simulation", state="COMPLETED", finished_at=now,
   75                  events=[{"state": "RUNNING", "at": now, "reason": ""}, {"state": "COMPLETED", "at": now, "reason": ""}])
   76      return MotionRequestRecord(**{**base, **changes})
   77  
   78  
   79  @pytest.mark.parametrize("changes", [
   80      {"events": [{"state": "TIMED_OUT", "at": 1, "reason": ""}], "state": "TIMED_OUT"},       # cannot start timed out
   81      {"events": [{"state": "COMPLETED", "at": 1, "reason": ""}, {"state": "RUNNING", "at": 2, "reason": ""}],
   82       "state": "RUNNING", "finished_at": None},                                                 # no way back
   83      {"state": "FAILED"},                                                                       # last event differs
   84      {"finished_at": None},                                                                     # terminal without an end
   85      {"state": "RUNNING", "events": [{"state": "RUNNING", "at": 1, "reason": ""}]},             # active with an end
   86      {"physical": True},                                                                        # simulation is never physical
   87  ])
   88  def test_an_inconsistent_record_can_never_be_built(changes):
   89      with pytest.raises(ValidationError):
   90          _record(**changes)
   91      _record()  # the consistent one is fine
   92  
   93  
   94  # ---- request identity -------------------------------------------------------------------------------
   95  
   96  
   97  def test_duplicates_while_running_after_completion_and_after_failure_never_run_again():
   98      with Sim() as s:
   99          first = s.post(request_id="d").json()
  100          assert s.post(request_id="d").json()["seq"] == first["seq"]                  # while running
  101          s.clock.advance(WAVE.simulated_duration_s + 0.1)
  102          assert s.post(request_id="d").json()["state"] == "COMPLETED"                  # after completion
  103          assert s.backend.starts == [("d", "wave_hand")]
  104      with Sim("fail") as s:
  105          s.post(request_id="f")
  106          s.clock.advance(WAVE.simulated_duration_s + 0.1)
  107          assert s.post(request_id="f").json()["state"] == "FAILED"                     # after failure: no retry run
  108          assert s.backend.starts == [("f", "wave_hand")]
  109  
  110  
  111  def test_same_id_with_a_different_request_is_a_conflict():
  112      with Sim() as s:
  113          s.post(request_id="c")
  114          for body in ({"action": "handshake"}, {"mode": "dry_run"}):
  115              detail = _error(s.post(request_id="c", **body), "REQUEST_ID_CONFLICT")
  116              assert detail["details"] == {"request_id": "c", "action_id": "wave_hand", "mode": "simulate"}
  117          assert len(s.backend.starts) == 1
  118  
  119  
  120  def test_concurrent_duplicates_dispatch_once():
  121      with Sim() as s:
  122          results = []
  123          threads = [threading.Thread(target=lambda: results.append(s.post(request_id="race").json())) for _ in range(8)]
  124          for t in threads:
  125              t.start()
  126          for t in threads:
  127              t.join()
  128          assert len({r["seq"] for r in results}) == 1 and s.backend.starts == [("race", "wave_hand")]
  129  
  130  
  131  def test_a_client_retry_after_a_lost_response_returns_the_original_request():
  132      with Sim() as s:
  133          s.post(request_id="lost")  # the response never reached the client
  134          s.clock.advance(1.0)
  135          retry = s.post(request_id="lost").json()
  136          assert retry["request_id"] == "lost" and retry["state"] == "RUNNING" and len(s.backend.starts) == 1
  137  
  138  
  139  class _FakePath:
  140      def __init__(self, robot_id):
  141          self.robot_id, self.calls, self.records = robot_id, [], {}
  142  
  143      def request(self, action_id, mode, closure=None, request_id=None):
  144          self.calls.append(request_id)
  145          rec = _record(robot_id=self.robot_id, request_id=request_id, action_id=action_id, mode=mode)
  146          self.records[request_id] = rec
  147          return rec
  148  
  149      def get(self, request_id):
  150          return self.records.get(request_id)
  151  
  152  
  153  def test_request_ids_are_scoped_per_robot():
  154      paths = {"booster_t2": _FakePath("booster_t2"), "unitree_r1": _FakePath("unitree_r1")}
  155      service = MotionRequests(SimpleNamespace(motions=lambda robot_id, allow_active=False: paths[robot_id]))
  156      body = MotionRequestBody(mode=MotionMode.SIMULATE, request_id="shared")
  157      a = service.request("booster_t2", "wave_hand", body)
  158      b = service.request("unitree_r1", "stance", body)  # same id, other robot: its own request
  159      assert (a.robot_id, b.robot_id) == ("booster_t2", "unitree_r1")
  160      assert paths["booster_t2"].calls == ["shared"] and paths["unitree_r1"].calls == ["shared"]
  161  
  162  
  163  # ---- restart and robot switch -----------------------------------------------------------------------------
  164  
  165  
  166  def test_a_restart_forgets_requests_and_never_pretends_otherwise():
  167      with Sim() as before:
  168          before.post(request_id="persist-1")
  169      with Sim() as after:  # a new backend process
  170          status = after.status()
  171          assert status["active"] is None and status["last"] is None
  172          assert after.client.get("/api/robots/booster_t2/motions/log").json() == []
  173          assert status["robot_reported"] is not None  # the robot's own report is still read
  174          # Identity lived in the old process: the same id is a new request here.
  175          assert after.post(request_id="persist-1").json()["seq"] == 1 and len(after.backend.starts) == 1
  176  
  177  
  178  def test_switching_away_and_back_keeps_the_motion_with_its_robot():
  179      with Sim(unitree_selectable=True) as s:
  180          s.post("dance_charleston", request_id="A")
  181          assert s.client.post("/api/robots/active/unitree_r1").status_code == 200
  182          _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE")  # B shows nothing of A
  183          s.clock.advance(1.0)
  184          assert s.client.post("/api/robots/active/booster_t2").status_code == 200
  185          back = s.status()
  186          assert back["active"]["request_id"] == "A" and back["active"]["state"] == "RUNNING"  # still A's, untouched
  187          s.clock.advance(pkg.APPROVED["dance_charleston"].simulated_duration_s)
  188          assert s.status()["last"]["state"] == "COMPLETED"
  189          assert s.backend.starts == [("A", "dance_charleston")] and s.feed.published == []  # no cancel, no stop
  190  
  191  
  192  # ---- failure injection --------------------------------------------------------------------------------------
  193  
  194  
  195  @pytest.mark.parametrize("scenario,after,state,events", [
  196      ("error", 0, "UNCONFIRMED", ["UNCONFIRMED"]),
  197      ("malformed", WAVE.simulated_duration_s + 0.1, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]),
  198      ("duplicate_result", WAVE.simulated_duration_s + 0.1, "COMPLETED", ["RUNNING", "COMPLETED"]),
  199      ("late_result", WAVE.timeout_s + 2.0, "TIMED_OUT", ["RUNNING", "TIMED_OUT"]),
  200      ("no_response", 0, "UNCONFIRMED", ["UNCONFIRMED"]),
  201      ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]),
  202  ])
  203  def test_injected_failures_end_truthfully(scenario, after, state, events):
  204      with Sim(scenario) as s:
  205          s.post(request_id="x")
  206          s.clock.advance(after)
  207          last = s.status()["last"]
  208          assert last["state"] == state and [e["state"] for e in last["events"]] == events
  209  
  210  
  211  def test_an_unexpected_path_error_is_a_common_error_without_internals(monkeypatch):
  212      with Sim() as s:
  213          def broken(self, *a, **k):
  214              raise RuntimeError("secret internal detail")
  215  
  216          monkeypatch.setattr(MotionService, "request", broken)
  217          response = s.post(request_id="boom")
  218          detail = _error(response, "RUNTIME_UNAVAILABLE")
  219          assert detail["details"] == {"reason": "motion_path_error", "request_id": "boom"}
  220          assert "secret" not in response.text
  221  
  222  
  223  # ---- the Stage 10 guard as a table --------------------------------------------------------------------------
  224  
  225  
  226  
  227  @pytest.mark.parametrize("runtime_state", list(RuntimeState))
  228  def test_simulation_is_software_only_for_every_runtime_and_connection_state(runtime_state, monkeypatch):
  229      """Stage 21: simulation needs neither the runtime nor the link (the full matrix: test_command_policy.py)."""
  230      with Sim() as s:
  231          manager = s.app.state.services.runtime_manager
  232          adapter = s.app.state.services.registry.adapter("booster_t2")
  233          original = adapter.runtime_evidence
  234          for i, connection in enumerate(ConnectionState):
  235              def evidence(c=connection):
  236                  e = original()
  237                  return e.model_copy(update={"connection": c, "hops": [h.model_copy(update={"state": c}) for h in e.hops]})
  238  
  239              monkeypatch.setattr(adapter, "runtime_evidence", evidence)
  240              manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime_state)
  241              response = s.post("head_center", request_id=f"t{i}")
  242              s.clock.advance(5.0)
  243              assert response.status_code == 200 and response.json()["state"] == "RUNNING", (runtime_state, connection)
  244          manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=RuntimeState.RUNNING)
  245  
  246  
  247  # ---- audit ------------------------------------------------------------------------------------------------------
  248  
  249  
  250  def test_every_request_is_audited_with_its_identity_and_outcome():
  251      with Sim() as s:
  252          dry = s.post(mode="dry_run", request_id="audit-dry").json()
  253          s.post(request_id="audit-sim")
  254          s.clock.advance(WAVE.simulated_duration_s + 0.1)
  255          sim = s.status()["last"]
  256          for record in (dry, sim):
  257              assert {"robot_id", "request_id", "action_id", "mode", "requested_at", "events", "state", "message",
  258                      "backend", "source", "physical", "execution_mode"} <= set(record)
  259              assert record["physical"] is False and record["events"]
  260          messages = [e["message"] for e in s.client.get("/api/logs", params={"subsystem": "motions"}).json()]
  261          assert "booster_t2 dry_run Wave Hand (audit-dry): VALIDATED" in messages
  262          assert "booster_t2 simulate Wave Hand (audit-sim): RUNNING" in messages
  263          assert "booster_t2 simulate Wave Hand (audit-sim): COMPLETED" in messages
  264          assert all(len(m) < 300 for m in messages)  # no raw objects
  265  
  266  
  267  def test_refusals_never_reach_the_action_port():
  268      with Sim() as s:
  269          for action, mode, code in (("wave_hand", "physical", ErrorCode.COMMAND_DISABLED),
  270                                     ("mode_damping", "simulate", ErrorCode.COMMAND_DISABLED),
  271                                     ("backflip", "simulate", ErrorCode.NOT_FOUND)):
  272              _error(s.post(action, mode=mode), code.value)
  273          assert s.backend.starts == []
  274  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 20: motion lifecycle, identity, failure and recovery (no hardware). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Deterministic: the Booster action port runs on a fake clock with scripted | Statement / continuation | Contributes Deterministic: the Booster action port runs on a fake clock with scripted to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | simulation scenarios (tests/test_booster_motion_simulation.Sim); the Stage 10 | Statement / continuation | Contributes simulation scenarios (tests/test_booster_motion_simulation.Sim); the Stage 10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | guard is driven through its real code. | Statement / continuation | Contributes guard is driven through its real code. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import dataclasses | Python import | import dataclasses | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from pydantic import ValidationError | Python import | from pydantic import ValidationError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.motions import ( | Python import | from app.models.motions import INITIAL_STATES, MOTION_TRANSITIONS, TERMINAL_STATES, InvalidMotionTransition, MotionMode, MotionRequestBody, MotionRequestRecord, MotionState, … | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | INITIAL_STATES, | Statement / continuation | Contributes INITIAL_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | MOTION_TRANSITIONS, | Statement / continuation | Contributes MOTION_TRANSITIONS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | TERMINAL_STATES, | Statement / continuation | Contributes TERMINAL_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | InvalidMotionTransition, | Statement / continuation | Contributes InvalidMotionTransition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | MotionMode, | Statement / continuation | Contributes MotionMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | MotionRequestBody, | Statement / continuation | Contributes MotionRequestBody, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | MotionRequestRecord, | Statement / continuation | Contributes MotionRequestRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | MotionState, | Statement / continuation | Contributes MotionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | check_motion_transition, | Statement / continuation | Contributes check_motion_transition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | from app.models.runtime import ConnectionState, RuntimeState | Python import | from app.models.runtime import ConnectionState, RuntimeState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.robots.booster_t2.motion_service import MotionService | Python import | from app.robots.booster_t2.motion_service import MotionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.services.motion_requests import MotionRequests | Python import | from app.services.motion_requests import MotionRequests | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from tests.test_booster_motion_simulation import WAVE, Sim | Python import | from tests.test_booster_motion_simulation import WAVE, Sim | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from tests.test_common_api import _error | Python import | from tests.test_common_api import _error | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | S = MotionState | Assignment / annotation | Updates S from MotionState. | Evaluated in module / file scope; state changes may affect later calls. | S |
| 38 | pkg = load_action_package() | Assignment / annotation | Updates pkg from load_action_package(). | Evaluated in module / file scope; state changes may affect later calls. | pkg |
| 39 | ALLOWED = { | Assignment / annotation | Updates ALLOWED from {(S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), (S.ACCEPTED, S.UNCONFIRMED), (S.RUNNING, S.COMPLETED), …. | Evaluated in module / file scope; state changes may affect later calls. | ALLOWED |
| 40 | (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), | Statement / continuation | Contributes (S.ACCEPTED, S.RUNNING), (S.ACCEPTED, S.COMPLETED), (S.ACCEPTED, S.FAILED), (S.ACCEPTED, S.TIMED_OUT), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | (S.ACCEPTED, S.UNCONFIRMED), | Statement / continuation | Contributes (S.ACCEPTED, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED), | Statement / continuation | Contributes (S.RUNNING, S.COMPLETED), (S.RUNNING, S.FAILED), (S.RUNNING, S.TIMED_OUT), (S.RUNNING, S.UNCONFIRMED), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # ---- state machine --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | @pytest.mark.parametrize("old,new", list(itertools.product(S, S))) | Function or method call | Applies pytest.mark.parametrize to 'old,new', list(itertools.product(S, S)). | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 50 | def test_every_transition_is_allowed_or_refused(old, new): | Function definition | Binds test_every_transition_is_allowed_or_refused with arguments old, new . | Defines the callable during module or class initialization; body runs on invocation. | test_every_transition_is_allowed_or_refused |
| 51 | if (old, new) in ALLOWED: | Conditional | Checks (old, new) in ALLOWED. | Only the matching branch executes in test_every_transition_is_allowed_or_refused. | Branch body |
| 52 | check_motion_transition(old, new) | Function or method call | Applies check_motion_transition to old, new. | Runs when test_every_transition_is_allowed_or_refused reaches the expression. | check_motion_transition |
| 53 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in test_every_transition_is_allowed_or_refused; effects depend on adjacent lines. | Enclosing construct |
| 54 | with pytest.raises(InvalidMotionTransition): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 55 | check_motion_transition(old, new) | Function or method call | Applies check_motion_transition to old, new. | Runs when test_every_transition_is_allowed_or_refused reaches the expression. | check_motion_transition |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def test_terminal_and_initial_states(): | Function definition | Binds test_terminal_and_initial_states with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_terminal_and_initial_states |
| 59 | assert set(S) - TERMINAL_STATES == {S.ACCEPTED, S.RUNNING} | Assertion | Checks set(S) - TERMINAL_STATES == {S.ACCEPTED, S.RUNNING}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | assert all(MOTION_TRANSITIONS[s] == frozenset() for s in TERMINAL_STATES) | Assertion | Checks all((MOTION_TRANSITIONS[s] == frozenset() for s in TERMINAL_STATES)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 | assert INITIAL_STATES == set(S) - {S.TIMED_OUT}  # a timeout needs a start | Assertion | Checks INITIAL_STATES == set(S) - {S.TIMED_OUT}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def test_the_booster_port_uses_the_same_state_machine(): | Function definition | Binds test_the_booster_port_uses_the_same_state_machine with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_booster_port_uses_the_same_state_machine |
| 65 | port_table = {S(k.value): {S(v.value) for v in vs} for k, vs in pkg.TRANSITIONS.items()} | Assignment / annotation | Updates port_table from {S(k.value): {S(v.value) for v in vs} for k, vs in pkg.TRANSITIONS.items()}. | Evaluated in test_the_booster_port_uses_the_same_state_machine; state changes may affect later calls. | port_table |
| 66 | assert port_table == {k: set(v) for k, v in MOTION_TRANSITIONS.items() if k in port_table} | Assertion | Checks port_table == {k: set(v) for k, v in MOTION_TRANSITIONS.items() if k in port_table}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert set(port_table) == set(S) - {S.VALIDATED}  # VALIDATED is the dashboard's dry-run outcome | Assertion | Checks set(port_table) == set(S) - {S.VALIDATED}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def _record(**changes): | Function definition | Binds _record with arguments **changes . | Defines the callable during module or class initialization; body runs on invocation. | _record |
| 71 | now = 1.0 | Assignment / annotation | Updates now from 1.0. | Evaluated in _record; state changes may affect later calls. | now |
| 72 | base = dict(robot_id="booster_t2", command="motion_request", accepted=True, execution_mode="MOCK", request_id="r", | Assignment / annotation | Updates base from dict(robot_id='booster_t2', command='motion_request', accepted=True, execution_mode='MOCK', request_id='r', message='', seq=1, requested_at=now, action_id='wav…. | Evaluated in _record; state changes may affect later calls. | base |
| 73 | message="", seq=1, requested_at=now, action_id="wave_hand", label="Wave Hand", category="builtin", | Statement / continuation | Contributes message="", seq=1, requested_at=now, action_id="wave_hand", label="Wave Hand", category="builtin", to the surrounding expression, declaration or configuration. | Interpreted in _record; effects depend on adjacent lines. | Enclosing construct |
| 74 | mode="simulate", checks=[], source="MOCK", backend="simulation", state="COMPLETED", finished_at=now, | Statement / continuation | Contributes mode="simulate", checks=[], source="MOCK", backend="simulation", state="COMPLETED", finished_at=now, to the surrounding expression, declaration or configuration. | Interpreted in _record; effects depend on adjacent lines. | Enclosing construct |
| 75 | events=[{"state": "RUNNING", "at": now, "reason": ""}, {"state": "COMPLETED", "at": now, "reason": ""}]) | Statement / continuation | Contributes events=[{"state": "RUNNING", "at": now, "reason": ""}, {"state": "COMPLETED", "at": now, "reason": ""}]) to the surrounding expression, declaration or configuration. | Interpreted in _record; effects depend on adjacent lines. | Enclosing construct |
| 76 | return MotionRequestRecord(**{**base, **changes}) | Return | Exits with MotionRequestRecord(**{**base, **changes}). | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | @pytest.mark.parametrize("changes", [ | Function or method call | Applies pytest.mark.parametrize to 'changes', [{'events': [{'state': 'TIMED_OUT', 'at': 1, 'reason': ''}], 'state': 'TIMED_OUT'}, {'events': [{'state': 'COMPLETED', 'at': 1, 'reas…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 80 | {"events": [{"state": "TIMED_OUT", "at": 1, "reason": ""}], "state": "TIMED_OUT"},       # cannot start timed out | Statement / continuation | Contributes {"events": [{"state": "TIMED_OUT", "at": 1, "reason": ""}], "state": "TIMED_OUT"}, # cannot start timed out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | {"events": [{"state": "COMPLETED", "at": 1, "reason": ""}, {"state": "RUNNING", "at": 2, "reason": ""}], | Statement / continuation | Contributes {"events": [{"state": "COMPLETED", "at": 1, "reason": ""}, {"state": "RUNNING", "at": 2, "reason": ""}], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | "state": "RUNNING", "finished_at": None},                                                 # no way back | Statement / continuation | Contributes "state": "RUNNING", "finished_at": None}, # no way back to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | {"state": "FAILED"},                                                                       # last event differs | Statement / continuation | Contributes {"state": "FAILED"}, # last event differs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | {"finished_at": None},                                                                     # terminal without an end | Statement / continuation | Contributes {"finished_at": None}, # terminal without an end to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | {"state": "RUNNING", "events": [{"state": "RUNNING", "at": 1, "reason": ""}]},             # active with an end | Statement / continuation | Contributes {"state": "RUNNING", "events": [{"state": "RUNNING", "at": 1, "reason": ""}]}, # active with an end to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | {"physical": True},                                                                        # simulation is never physical | Statement / continuation | Contributes {"physical": True}, # simulation is never physical to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | def test_an_inconsistent_record_can_never_be_built(changes): | Function definition | Binds test_an_inconsistent_record_can_never_be_built with arguments changes . | Defines the callable during module or class initialization; body runs on invocation. | test_an_inconsistent_record_can_never_be_built |
| 89 | with pytest.raises(ValidationError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 90 | _record(**changes) | Function or method call | Applies _record to the configured arguments. | Runs when test_an_inconsistent_record_can_never_be_built reaches the expression. | _record |
| 91 | _record()  # the consistent one is fine | Function or method call | Applies _record to the configured arguments. | Runs when test_an_inconsistent_record_can_never_be_built reaches the expression. | _record |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | # ---- request identity ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def test_duplicates_while_running_after_completion_and_after_failure_never_run_again(): | Function definition | Binds test_duplicates_while_running_after_completion_and_after_failure_never_run_again with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_duplicates_while_running_after_completion_and_after_failure_never_run_again |
| 98 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 99 | first = s.post(request_id="d").json() | Assignment / annotation | Updates first from s.post(request_id='d').json(). | Evaluated in test_duplicates_while_running_after_completion_and_after_failure_never_run_again; state changes may affect later calls. | first |
| 100 | assert s.post(request_id="d").json()["seq"] == first["seq"]                  # while running | Assertion | Checks s.post(request_id='d').json()['seq'] == first['seq']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | s.clock.advance(WAVE.simulated_duration_s + 0.1) | Function or method call | Applies s.clock.advance to WAVE.simulated_duration_s + 0.1. | Runs when test_duplicates_while_running_after_completion_and_after_failure_never_run_again reaches the expression. | s.clock.advance |
| 102 | assert s.post(request_id="d").json()["state"] == "COMPLETED"                  # after completion | Assertion | Checks s.post(request_id='d').json()['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 | assert s.backend.starts == [("d", "wave_hand")] | Assertion | Checks s.backend.starts == [('d', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | with Sim("fail") as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 105 | s.post(request_id="f") | Function or method call | Applies s.post to the configured arguments. | Runs when test_duplicates_while_running_after_completion_and_after_failure_never_run_again reaches the expression. | s.post |
| 106 | s.clock.advance(WAVE.simulated_duration_s + 0.1) | Function or method call | Applies s.clock.advance to WAVE.simulated_duration_s + 0.1. | Runs when test_duplicates_while_running_after_completion_and_after_failure_never_run_again reaches the expression. | s.clock.advance |
| 107 | assert s.post(request_id="f").json()["state"] == "FAILED"                     # after failure: no retry run | Assertion | Checks s.post(request_id='f').json()['state'] == 'FAILED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert s.backend.starts == [("f", "wave_hand")] | Assertion | Checks s.backend.starts == [('f', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def test_same_id_with_a_different_request_is_a_conflict(): | Function definition | Binds test_same_id_with_a_different_request_is_a_conflict with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_same_id_with_a_different_request_is_a_conflict |
| 112 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 113 | s.post(request_id="c") | Function or method call | Applies s.post to the configured arguments. | Runs when test_same_id_with_a_different_request_is_a_conflict reaches the expression. | s.post |
| 114 | for body in ({"action": "handshake"}, {"mode": "dry_run"}): | Iteration | Binds body for members of ({'action': 'handshake'}, {'mode': 'dry_run'}). | Repeats the enclosed operations in test_same_id_with_a_different_request_is_a_conflict. | Loop body |
| 115 | detail = _error(s.post(request_id="c", **body), "REQUEST_ID_CONFLICT") | Assignment / annotation | Updates detail from _error(s.post(request_id='c', **body), 'REQUEST_ID_CONFLICT'). | Evaluated in test_same_id_with_a_different_request_is_a_conflict; state changes may affect later calls. | detail |
| 116 | assert detail["details"] == {"request_id": "c", "action_id": "wave_hand", "mode": "simulate"} | Assertion | Checks detail['details'] == {'request_id': 'c', 'action_id': 'wave_hand', 'mode': 'simulate'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 | assert len(s.backend.starts) == 1 | Assertion | Checks len(s.backend.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def test_concurrent_duplicates_dispatch_once(): | Function definition | Binds test_concurrent_duplicates_dispatch_once with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_concurrent_duplicates_dispatch_once |
| 121 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 122 | results = [] | Assignment / annotation | Updates results from []. | Evaluated in test_concurrent_duplicates_dispatch_once; state changes may affect later calls. | results |
| 123 | threads = [threading.Thread(target=lambda: results.append(s.post(request_id="race").json())) for _ in range(8)] | Assignment / annotation | Updates threads from [threading.Thread(target=lambda: results.append(s.post(request_id='race').json())) for _ in range(8)]. | Evaluated in test_concurrent_duplicates_dispatch_once; state changes may affect later calls. | threads |
| 124 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_concurrent_duplicates_dispatch_once. | Loop body |
| 125 | t.start() | Function or method call | Applies t.start to the configured arguments. | Runs when test_concurrent_duplicates_dispatch_once reaches the expression. | t.start |
| 126 | for t in threads: | Iteration | Binds t for members of threads. | Repeats the enclosed operations in test_concurrent_duplicates_dispatch_once. | Loop body |
| 127 | t.join() | Function or method call | Applies t.join to the configured arguments. | Runs when test_concurrent_duplicates_dispatch_once reaches the expression. | t.join |
| 128 | assert len({r["seq"] for r in results}) == 1 and s.backend.starts == [("race", "wave_hand")] | Assertion | Checks len({r['seq'] for r in results}) == 1 and s.backend.starts == [('race', 'wave_hand')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def test_a_client_retry_after_a_lost_response_returns_the_original_request(): | Function definition | Binds test_a_client_retry_after_a_lost_response_returns_the_original_request with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_client_retry_after_a_lost_response_returns_the_original_request |
| 132 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 133 | s.post(request_id="lost")  # the response never reached the client | Function or method call | Applies s.post to the configured arguments. | Runs when test_a_client_retry_after_a_lost_response_returns_the_original_request reaches the expression. | s.post |
| 134 | s.clock.advance(1.0) | Function or method call | Applies s.clock.advance to 1.0. | Runs when test_a_client_retry_after_a_lost_response_returns_the_original_request reaches the expression. | s.clock.advance |
| 135 | retry = s.post(request_id="lost").json() | Assignment / annotation | Updates retry from s.post(request_id='lost').json(). | Evaluated in test_a_client_retry_after_a_lost_response_returns_the_original_request; state changes may affect later calls. | retry |
| 136 | assert retry["request_id"] == "lost" and retry["state"] == "RUNNING" and len(s.backend.starts) == 1 | Assertion | Checks retry['request_id'] == 'lost' and retry['state'] == 'RUNNING' and (len(s.backend.starts) == 1). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | class _FakePath: | Class definition | Binds _FakePath with bases object. | Class body is evaluated when the definition is reached. | _FakePath |
| 140 | def __init__(self, robot_id): | Function definition | Binds __init__ with arguments self, robot_id . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 141 | self.robot_id, self.calls, self.records = robot_id, [], {} | Assignment / annotation | Updates (self.robot_id, self.calls, self.records) from (robot_id, [], {}). | Evaluated in _FakePath.__init__; state changes may affect later calls. | (self.robot_id, self.calls, self.records) |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def request(self, action_id, mode, closure=None, request_id=None): | Function definition | Binds request with arguments self, action_id, mode, closure=None, request_id=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 144 | self.calls.append(request_id) | Function or method call | Applies self.calls.append to request_id. | Runs when _FakePath.request reaches the expression. | self.calls.append |
| 145 | rec = _record(robot_id=self.robot_id, request_id=request_id, action_id=action_id, mode=mode) | Assignment / annotation | Updates rec from _record(robot_id=self.robot_id, request_id=request_id, action_id=action_id, mode=mode). | Evaluated in _FakePath.request; state changes may affect later calls. | rec |
| 146 | self.records[request_id] = rec | Assignment / annotation | Updates self.records[request_id] from rec. | Evaluated in _FakePath.request; state changes may affect later calls. | self.records[request_id] |
| 147 | return rec | Return | Exits with rec. | Control and any result return to the caller. | Caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def get(self, request_id): | Function definition | Binds get with arguments self, request_id . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 150 | return self.records.get(request_id) | Return | Exits with self.records.get(request_id). | Control and any result return to the caller. | Caller |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def test_request_ids_are_scoped_per_robot(): | Function definition | Binds test_request_ids_are_scoped_per_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_request_ids_are_scoped_per_robot |
| 154 | paths = {"booster_t2": _FakePath("booster_t2"), "unitree_r1": _FakePath("unitree_r1")} | Assignment / annotation | Updates paths from {'booster_t2': _FakePath('booster_t2'), 'unitree_r1': _FakePath('unitree_r1')}. | Evaluated in test_request_ids_are_scoped_per_robot; state changes may affect later calls. | paths |
| 155 | service = MotionRequests(SimpleNamespace(motions=lambda robot_id, allow_active=False: paths[robot_id])) | Assignment / annotation | Updates service from MotionRequests(SimpleNamespace(motions=lambda robot_id, allow_active=False: paths[robot_id])). | Evaluated in test_request_ids_are_scoped_per_robot; state changes may affect later calls. | service |
| 156 | body = MotionRequestBody(mode=MotionMode.SIMULATE, request_id="shared") | Assignment / annotation | Updates body from MotionRequestBody(mode=MotionMode.SIMULATE, request_id='shared'). | Evaluated in test_request_ids_are_scoped_per_robot; state changes may affect later calls. | body |
| 157 | a = service.request("booster_t2", "wave_hand", body) | Assignment / annotation | Updates a from service.request('booster_t2', 'wave_hand', body). | Evaluated in test_request_ids_are_scoped_per_robot; state changes may affect later calls. | a |
| 158 | b = service.request("unitree_r1", "stance", body)  # same id, other robot: its own request | Assignment / annotation | Updates b from service.request('unitree_r1', 'stance', body). | Evaluated in test_request_ids_are_scoped_per_robot; state changes may affect later calls. | b |
| 159 | assert (a.robot_id, b.robot_id) == ("booster_t2", "unitree_r1") | Assertion | Checks (a.robot_id, b.robot_id) == ('booster_t2', 'unitree_r1'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | assert paths["booster_t2"].calls == ["shared"] and paths["unitree_r1"].calls == ["shared"] | Assertion | Checks paths['booster_t2'].calls == ['shared'] and paths['unitree_r1'].calls == ['shared']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | # ---- restart and robot switch ----------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | def test_a_restart_forgets_requests_and_never_pretends_otherwise(): | Function definition | Binds test_a_restart_forgets_requests_and_never_pretends_otherwise with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_restart_forgets_requests_and_never_pretends_otherwise |
| 167 | with Sim() as before: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 168 | before.post(request_id="persist-1") | Function or method call | Applies before.post to the configured arguments. | Runs when test_a_restart_forgets_requests_and_never_pretends_otherwise reaches the expression. | before.post |
| 169 | with Sim() as after:  # a new backend process | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 170 | status = after.status() | Assignment / annotation | Updates status from after.status(). | Evaluated in test_a_restart_forgets_requests_and_never_pretends_otherwise; state changes may affect later calls. | status |
| 171 | assert status["active"] is None and status["last"] is None | Assertion | Checks status['active'] is None and status['last'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 | assert after.client.get("/api/robots/booster_t2/motions/log").json() == [] | Assertion | Checks after.client.get('/api/robots/booster_t2/motions/log').json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | assert status["robot_reported"] is not None  # the robot's own report is still read | Assertion | Checks status['robot_reported'] is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 | # Identity lived in the old process: the same id is a new request here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | assert after.post(request_id="persist-1").json()["seq"] == 1 and len(after.backend.starts) == 1 | Assertion | Checks after.post(request_id='persist-1').json()['seq'] == 1 and len(after.backend.starts) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | def test_switching_away_and_back_keeps_the_motion_with_its_robot(): | Function definition | Binds test_switching_away_and_back_keeps_the_motion_with_its_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_away_and_back_keeps_the_motion_with_its_robot |
| 179 | with Sim(unitree_selectable=True) as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 180 | s.post("dance_charleston", request_id="A") | Function or method call | Applies s.post to 'dance_charleston'. | Runs when test_switching_away_and_back_keeps_the_motion_with_its_robot reaches the expression. | s.post |
| 181 | assert s.client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks s.client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | _error(s.client.get("/api/robots/unitree_r1/motions/status"), "CAPABILITY_UNAVAILABLE")  # B shows nothing of A | Function or method call | Applies _error to s.client.get('/api/robots/unitree_r1/motions/status'), 'CAPABILITY_UNAVAILABLE'. | Runs when test_switching_away_and_back_keeps_the_motion_with_its_robot reaches the expression. | _error |
| 183 | s.clock.advance(1.0) | Function or method call | Applies s.clock.advance to 1.0. | Runs when test_switching_away_and_back_keeps_the_motion_with_its_robot reaches the expression. | s.clock.advance |
| 184 | assert s.client.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks s.client.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 | back = s.status() | Assignment / annotation | Updates back from s.status(). | Evaluated in test_switching_away_and_back_keeps_the_motion_with_its_robot; state changes may affect later calls. | back |
| 186 | assert back["active"]["request_id"] == "A" and back["active"]["state"] == "RUNNING"  # still A's, untouched | Assertion | Checks back['active']['request_id'] == 'A' and back['active']['state'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 187 | s.clock.advance(pkg.APPROVED["dance_charleston"].simulated_duration_s) | Function or method call | Applies s.clock.advance to pkg.APPROVED['dance_charleston'].simulated_duration_s. | Runs when test_switching_away_and_back_keeps_the_motion_with_its_robot reaches the expression. | s.clock.advance |
| 188 | assert s.status()["last"]["state"] == "COMPLETED" | Assertion | Checks s.status()['last']['state'] == 'COMPLETED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 189 | assert s.backend.starts == [("A", "dance_charleston")] and s.feed.published == []  # no cancel, no stop | Assertion | Checks s.backend.starts == [('A', 'dance_charleston')] and s.feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | # ---- failure injection -------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | @pytest.mark.parametrize("scenario,after,state,events", [ | Function or method call | Applies pytest.mark.parametrize to 'scenario,after,state,events', [('error', 0, 'UNCONFIRMED', ['UNCONFIRMED']), ('malformed', WAVE.simulated_duration_s + 0.1, 'UNCONFIRMED', ['RU…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 196 | ("error", 0, "UNCONFIRMED", ["UNCONFIRMED"]), | Statement / continuation | Contributes ("error", 0, "UNCONFIRMED", ["UNCONFIRMED"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | ("malformed", WAVE.simulated_duration_s + 0.1, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]), | Statement / continuation | Contributes ("malformed", WAVE.simulated_duration_s + 0.1, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ("duplicate_result", WAVE.simulated_duration_s + 0.1, "COMPLETED", ["RUNNING", "COMPLETED"]), | Statement / continuation | Contributes ("duplicate_result", WAVE.simulated_duration_s + 0.1, "COMPLETED", ["RUNNING", "COMPLETED"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | ("late_result", WAVE.timeout_s + 2.0, "TIMED_OUT", ["RUNNING", "TIMED_OUT"]), | Statement / continuation | Contributes ("late_result", WAVE.timeout_s + 2.0, "TIMED_OUT", ["RUNNING", "TIMED_OUT"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | ("no_response", 0, "UNCONFIRMED", ["UNCONFIRMED"]), | Statement / continuation | Contributes ("no_response", 0, "UNCONFIRMED", ["UNCONFIRMED"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]), | Statement / continuation | Contributes ("contact_lost", WAVE.simulated_duration_s, "UNCONFIRMED", ["RUNNING", "UNCONFIRMED"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | def test_injected_failures_end_truthfully(scenario, after, state, events): | Function definition | Binds test_injected_failures_end_truthfully with arguments scenario, after, state, events . | Defines the callable during module or class initialization; body runs on invocation. | test_injected_failures_end_truthfully |
| 204 | with Sim(scenario) as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 205 | s.post(request_id="x") | Function or method call | Applies s.post to the configured arguments. | Runs when test_injected_failures_end_truthfully reaches the expression. | s.post |
| 206 | s.clock.advance(after) | Function or method call | Applies s.clock.advance to after. | Runs when test_injected_failures_end_truthfully reaches the expression. | s.clock.advance |
| 207 | last = s.status()["last"] | Assignment / annotation | Updates last from s.status()['last']. | Evaluated in test_injected_failures_end_truthfully; state changes may affect later calls. | last |
| 208 | assert last["state"] == state and [e["state"] for e in last["events"]] == events | Assertion | Checks last['state'] == state and [e['state'] for e in last['events']] == events. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def test_an_unexpected_path_error_is_a_common_error_without_internals(monkeypatch): | Function definition | Binds test_an_unexpected_path_error_is_a_common_error_without_internals with arguments monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_an_unexpected_path_error_is_a_common_error_without_internals |
| 212 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 213 | def broken(self, *a, **k): | Function definition | Binds broken with arguments self, *a, **k . | Defines the callable during module or class initialization; body runs on invocation. | broken |
| 214 | raise RuntimeError("secret internal detail") | Exception | Raises RuntimeError('secret internal detail'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | monkeypatch.setattr(MotionService, "request", broken) | Function or method call | Applies monkeypatch.setattr to MotionService, 'request', broken. | Runs when test_an_unexpected_path_error_is_a_common_error_without_internals reaches the expression. | monkeypatch.setattr |
| 217 | response = s.post(request_id="boom") | Assignment / annotation | Updates response from s.post(request_id='boom'). | Evaluated in test_an_unexpected_path_error_is_a_common_error_without_internals; state changes may affect later calls. | response |
| 218 | detail = _error(response, "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(response, 'RUNTIME_UNAVAILABLE'). | Evaluated in test_an_unexpected_path_error_is_a_common_error_without_internals; state changes may affect later calls. | detail |
| 219 | assert detail["details"] == {"reason": "motion_path_error", "request_id": "boom"} | Assertion | Checks detail['details'] == {'reason': 'motion_path_error', 'request_id': 'boom'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 | assert "secret" not in response.text | Assertion | Checks 'secret' not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | # ---- the Stage 10 guard as a table -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | @pytest.mark.parametrize("runtime_state", list(RuntimeState)) | Function or method call | Applies pytest.mark.parametrize to 'runtime_state', list(RuntimeState). | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 228 | def test_simulation_is_software_only_for_every_runtime_and_connection_state(runtime_state, monkeypatch): | Function definition | Binds test_simulation_is_software_only_for_every_runtime_and_connection_state with arguments runtime_state, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_simulation_is_software_only_for_every_runtime_and_connection_state |
| 229 | """Stage 21: simulation needs neither the runtime nor the link (the full matrix: test_command_policy.py).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 230 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 231 | manager = s.app.state.services.runtime_manager | Assignment / annotation | Updates manager from s.app.state.services.runtime_manager. | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | manager |
| 232 | adapter = s.app.state.services.registry.adapter("booster_t2") | Assignment / annotation | Updates adapter from s.app.state.services.registry.adapter('booster_t2'). | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | adapter |
| 233 | original = adapter.runtime_evidence | Assignment / annotation | Updates original from adapter.runtime_evidence. | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | original |
| 234 | for i, connection in enumerate(ConnectionState): | Iteration | Binds (i, connection) for members of enumerate(ConnectionState). | Repeats the enclosed operations in test_simulation_is_software_only_for_every_runtime_and_connection_state. | Loop body |
| 235 | def evidence(c=connection): | Function definition | Binds evidence with arguments c=connection . | Defines the callable during module or class initialization; body runs on invocation. | evidence |
| 236 | e = original() | Assignment / annotation | Updates e from original(). | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state.evidence; state changes may affect later calls. | e |
| 237 | return e.model_copy(update={"connection": c, "hops": [h.model_copy(update={"state": c}) for h in e.hops]}) | Return | Exits with e.model_copy(update={'connection': c, 'hops': [h.model_copy(update={'state': c}) for h in e.hops]}). | Control and any result return to the caller. | Caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | monkeypatch.setattr(adapter, "runtime_evidence", evidence) | Function or method call | Applies monkeypatch.setattr to adapter, 'runtime_evidence', evidence. | Runs when test_simulation_is_software_only_for_every_runtime_and_connection_state reaches the expression. | monkeypatch.setattr |
| 240 | manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=runtime_state) | Assignment / annotation | Updates manager._records['booster_t2'] from dataclasses.replace(manager._records['booster_t2'], state=runtime_state). | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | manager._records['booster_t2'] |
| 241 | response = s.post("head_center", request_id=f"t{i}") | Assignment / annotation | Updates response from s.post('head_center', request_id=f't{i}'). | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | response |
| 242 | s.clock.advance(5.0) | Function or method call | Applies s.clock.advance to 5.0. | Runs when test_simulation_is_software_only_for_every_runtime_and_connection_state reaches the expression. | s.clock.advance |
| 243 | assert response.status_code == 200 and response.json()["state"] == "RUNNING", (runtime_state, connection) | Assertion | Checks response.status_code == 200 and response.json()['state'] == 'RUNNING'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 | manager._records["booster_t2"] = dataclasses.replace(manager._records["booster_t2"], state=RuntimeState.RUNNING) | Assignment / annotation | Updates manager._records['booster_t2'] from dataclasses.replace(manager._records['booster_t2'], state=RuntimeState.RUNNING). | Evaluated in test_simulation_is_software_only_for_every_runtime_and_connection_state; state changes may affect later calls. | manager._records['booster_t2'] |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | # ---- audit ------------------------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | def test_every_request_is_audited_with_its_identity_and_outcome(): | Function definition | Binds test_every_request_is_audited_with_its_identity_and_outcome with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_every_request_is_audited_with_its_identity_and_outcome |
| 251 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 252 | dry = s.post(mode="dry_run", request_id="audit-dry").json() | Assignment / annotation | Updates dry from s.post(mode='dry_run', request_id='audit-dry').json(). | Evaluated in test_every_request_is_audited_with_its_identity_and_outcome; state changes may affect later calls. | dry |
| 253 | s.post(request_id="audit-sim") | Function or method call | Applies s.post to the configured arguments. | Runs when test_every_request_is_audited_with_its_identity_and_outcome reaches the expression. | s.post |
| 254 | s.clock.advance(WAVE.simulated_duration_s + 0.1) | Function or method call | Applies s.clock.advance to WAVE.simulated_duration_s + 0.1. | Runs when test_every_request_is_audited_with_its_identity_and_outcome reaches the expression. | s.clock.advance |
| 255 | sim = s.status()["last"] | Assignment / annotation | Updates sim from s.status()['last']. | Evaluated in test_every_request_is_audited_with_its_identity_and_outcome; state changes may affect later calls. | sim |
| 256 | for record in (dry, sim): | Iteration | Binds record for members of (dry, sim). | Repeats the enclosed operations in test_every_request_is_audited_with_its_identity_and_outcome. | Loop body |
| 257 | assert {"robot_id", "request_id", "action_id", "mode", "requested_at", "events", "state", "message", | Assertion | Checks {'robot_id', 'request_id', 'action_id', 'mode', 'requested_at', 'events', 'state', 'message', 'backend', 'source', 'physical', 'execution_mode'} &lt;= s…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 258 | "backend", "source", "physical", "execution_mode"} &lt;= set(record) | Function or method call | Applies set to record. | Runs when test_every_request_is_audited_with_its_identity_and_outcome reaches the expression. | set |
| 259 | assert record["physical"] is False and record["events"] | Assertion | Checks record['physical'] is False and record['events']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 | messages = [e["message"] for e in s.client.get("/api/logs", params={"subsystem": "motions"}).json()] | Assignment / annotation | Updates messages from [e['message'] for e in s.client.get('/api/logs', params={'subsystem': 'motions'}).json()]. | Evaluated in test_every_request_is_audited_with_its_identity_and_outcome; state changes may affect later calls. | messages |
| 261 | assert "booster_t2 dry_run Wave Hand (audit-dry): VALIDATED" in messages | Assertion | Checks 'booster_t2 dry_run Wave Hand (audit-dry): VALIDATED' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 262 | assert "booster_t2 simulate Wave Hand (audit-sim): RUNNING" in messages | Assertion | Checks 'booster_t2 simulate Wave Hand (audit-sim): RUNNING' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 263 | assert "booster_t2 simulate Wave Hand (audit-sim): COMPLETED" in messages | Assertion | Checks 'booster_t2 simulate Wave Hand (audit-sim): COMPLETED' in messages. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | assert all(len(m) &lt; 300 for m in messages)  # no raw objects | Assertion | Checks all((len(m) &lt; 300 for m in messages)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | def test_refusals_never_reach_the_action_port(): | Function definition | Binds test_refusals_never_reach_the_action_port with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_refusals_never_reach_the_action_port |
| 268 | with Sim() as s: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 269 | for action, mode, code in (("wave_hand", "physical", ErrorCode.COMMAND_DISABLED), | Iteration | Binds (action, mode, code) for members of (('wave_hand', 'physical', ErrorCode.COMMAND_DISABLED), ('mode_damping', 'simulate', ErrorCode.COMMAND_DISABLED), ('backflip', 'simulate', …. | Repeats the enclosed operations in test_refusals_never_reach_the_action_port. | Loop body |
| 270 | ("mode_damping", "simulate", ErrorCode.COMMAND_DISABLED), | Statement / continuation | Contributes ("mode_damping", "simulate", ErrorCode.COMMAND_DISABLED), to the surrounding expression, declaration or configuration. | Interpreted in test_refusals_never_reach_the_action_port; effects depend on adjacent lines. | Enclosing construct |
| 271 | ("backflip", "simulate", ErrorCode.NOT_FOUND)): | Statement / continuation | Contributes ("backflip", "simulate", ErrorCode.NOT_FOUND)): to the surrounding expression, declaration or configuration. | Interpreted in test_refusals_never_reach_the_action_port; effects depend on adjacent lines. | Enclosing construct |
| 272 | _error(s.post(action, mode=mode), code.value) | Function or method call | Applies _error to s.post(action, mode=mode), code.value. | Runs when test_refusals_never_reach_the_action_port reaches the expression. | _error |
| 273 | assert s.backend.starts == [] | Assertion | Checks s.backend.starts == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-f87a2d2cf9b2d7"></a>

#### 10.418 Booster_T2/dashboard/backend/tests/test_motions.py

- Package and format — · python · test/development. 120 lines.
- Role Motion catalog integrity, drift against the C++ catalog, dry-run API..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](part_038.md#f-4983490160a7bd).
- Referenced by No incoming static filename match.
- Definitions test_catalog_integrity L14, test_support_states_match_cpp_catalog L26, test_catalog_endpoint L40, test_dry_run_supported_action L53, test_dry_run_unsupported_action_is_rejected L64, test_hazard_and_requirement_reported L70, test_physical_mode_is_refused L77, test_unknown_action_404 L84, test_log_newest_first L88, test_ros_mode_without_robot_reports_link L97, test_custom_grasp_needs_a_valid_closure L105, test_closure_is_ignored_for_actions_without_parameters L115.

**Original source with line numbers**

```python
    1  """Motion catalog integrity, drift against the C++ catalog, dry-run API."""
    2  
    3  import json
    4  import subprocess
    5  from pathlib import Path
    6  
    7  import pytest
    8  
    9  from app.robots.booster_t2.motion_catalog import CATEGORIES, CPP_STATE_TO_SUPPORT, MOTION_CATALOG
   10  
   11  CPP_CATALOG_TOOL = Path(__file__).resolve().parents[3] / "build" / "booster_extended_action_catalog"
   12  
   13  
   14  def test_catalog_integrity():
   15      ids = [a.id for a in MOTION_CATALOG]
   16      assert len(ids) == len(set(ids)), "duplicate action ids"
   17      keys = {k for k, _ in CATEGORIES}
   18      assert {a.category for a in MOTION_CATALOG} <= keys
   19      for key in keys:
   20          assert any(a.category == key for a in MOTION_CATALOG), f"empty category {key}"
   21      for a in MOTION_CATALOG:
   22          assert a.sdk_call and a.section and a.description
   23  
   24  
   25  @pytest.mark.skipif(not CPP_CATALOG_TOOL.exists(), reason="C++ catalog tool not built")
   26  def test_support_states_match_cpp_catalog():
   27      """The dashboard must not claim more (or less) T2 support than Section 24."""
   28      out = subprocess.run([str(CPP_CATALOG_TOOL), "--json"], capture_output=True, text=True, timeout=30, check=True)
   29      cpp = {row["action"]: row["state"] for row in json.loads(out.stdout)}
   30      checked = 0
   31      for action in MOTION_CATALOG:
   32          if action.catalog_key is None:
   33              continue
   34          assert action.catalog_key in cpp, f"{action.id}: {action.catalog_key} missing from C++ catalog"
   35          assert CPP_STATE_TO_SUPPORT[cpp[action.catalog_key]] == action.support, action.id
   36          checked += 1
   37      assert checked >= 20
   38  
   39  
   40  def test_catalog_endpoint(mock_client):
   41      body = mock_client.get("/api/motions/catalog").json()
   42      assert body["execution"] == {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True,
   43                                   "physical_execution": False, "cancel": False, "detail": body["execution"]["detail"]}
   44      assert [c["key"] for c in body["categories"]][0] == "posture"
   45      by_id = {a["id"]: a for a in body["actions"]}
   46      assert by_id["wave_hand"]["availability"] == "DRY_RUN"
   47      assert by_id["dance"]["availability"] == "UNAVAILABLE"
   48      assert by_id["shoot"]["availability"] == "TEST_LATER"
   49      assert by_id["traj_load"]["availability"] == "NOT_CONFIGURED"
   50      assert by_id["mode_damping"]["hazard"]
   51  
   52  
   53  def test_dry_run_supported_action(mock_client):
   54      r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "dry_run"})
   55      assert r.status_code == 200
   56      rec = r.json()
   57      assert rec["state"] == "VALIDATED"
   58      assert "Nothing was sent" in rec["message"]
   59      names = [c["name"] for c in rec["checks"]]
   60      assert names[0] == "T2 support" and "Execution path" in names
   61      assert rec["source"] == "MOCK"
   62  
   63  
   64  def test_dry_run_unsupported_action_is_rejected(mock_client):
   65      rec = mock_client.post("/api/motions/lion_dance/request").json()
   66      assert rec["state"] == "REJECTED"
   67      assert rec["checks"][0]["ok"] is False
   68  
   69  
   70  def test_hazard_and_requirement_reported(mock_client):
   71      damping = mock_client.post("/api/motions/mode_damping/request").json()
   72      assert any(c["name"] == "Hazard" for c in damping["checks"])
   73      gripper = mock_client.post("/api/motions/gripper_open_left/request").json()
   74      assert any(c["name"] == "Requirement" and "not verified" in c["detail"] for c in gripper["checks"])
   75  
   76  
   77  def test_physical_mode_is_refused(mock_client):
   78      r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "physical"})
   79      assert r.status_code == 409
   80      assert r.json()["detail"]["code"] == "COMMAND_DISABLED"
   81      assert r.json()["detail"]["message"].startswith("Physical execution disabled:")
   82  
   83  
   84  def test_unknown_action_404(mock_client):
   85      assert mock_client.post("/api/motions/backflip/request").status_code == 404
   86  
   87  
   88  def test_log_newest_first(mock_client):
   89      mock_client.post("/api/motions/wave_hand/request")
   90      mock_client.post("/api/motions/handshake/request")
   91      log = mock_client.get("/api/motions/log").json()
   92      assert [r["action_id"] for r in log[:2]] == ["handshake", "wave_hand"]
   93      events = mock_client.get("/api/logs", params={"subsystem": "motions"}).json()
   94      assert any(e["message"].startswith("booster_t2 dry_run Handshake (booster_t2-") and e["message"].endswith(": VALIDATED") for e in events)
   95  
   96  
   97  def test_ros_mode_without_robot_reports_link(ros_client):
   98      rec = ros_client.post("/api/motions/wave_hand/request").json()
   99      link = next(c for c in rec["checks"] if c["name"] == "Robot link")
  100      assert link["ok"] is False and "DISCONNECTED" in link["detail"]
  101      mode = next(c for c in rec["checks"] if c["name"] == "Robot mode")
  102      assert mode["detail"].startswith("Unknown")
  103  
  104  
  105  def test_custom_grasp_needs_a_valid_closure(mock_client):
  106      ok = mock_client.post("/api/motions/hand_grasp_left/request", json={"mode": "dry_run", "closure": 0.4}).json()
  107      assert ok["state"] == "VALIDATED" and ok["closure"] == 0.4
  108      assert ok["label"] == "Custom Grasp Left Hand (0.40)"
  109      assert next(c for c in ok["checks"] if c["name"] == "Closure")["ok"] is True
  110      for bad in ({"mode": "dry_run"}, {"mode": "dry_run", "closure": 1.5}, {"mode": "dry_run", "closure": -0.1}):
  111          rec = mock_client.post("/api/motions/hand_grasp_right/request", json=bad).json()
  112          assert rec["state"] == "REJECTED" and rec["closure"] is None, bad
  113  
  114  
  115  def test_closure_is_ignored_for_actions_without_parameters(mock_client):
  116      rec = mock_client.post("/api/motions/hand_open_left/request", json={"mode": "dry_run", "closure": 0.7}).json()
  117      assert rec["state"] == "VALIDATED" and rec["closure"] is None
  118      catalog = mock_client.get("/api/motions/catalog").json()
  119      params = {a["id"]: a["param"] for a in catalog["actions"] if a["param"]}
  120      assert params == {"hand_grasp_left": "closure", "hand_grasp_right": "closure"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Motion catalog integrity, drift against the C++ catalog, dry-run API.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.robots.booster_t2.motion_catalog import CATEGORIES, CPP_STATE_TO_SUPPORT, MOTION_CATALOG | Python import | from app.robots.booster_t2.motion_catalog import CATEGORIES, CPP_STATE_TO_SUPPORT, MOTION_CATALOG | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | CPP_CATALOG_TOOL = Path(__file__).resolve().parents[3] / "build" / "booster_extended_action_catalog" | Assignment / annotation | Updates CPP_CATALOG_TOOL from Path(__file__).resolve().parents[3] / 'build' / 'booster_extended_action_catalog'. | Evaluated in module / file scope; state changes may affect later calls. | CPP_CATALOG_TOOL |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | def test_catalog_integrity(): | Function definition | Binds test_catalog_integrity with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_catalog_integrity |
| 15 | ids = [a.id for a in MOTION_CATALOG] | Assignment / annotation | Updates ids from [a.id for a in MOTION_CATALOG]. | Evaluated in test_catalog_integrity; state changes may affect later calls. | ids |
| 16 | assert len(ids) == len(set(ids)), "duplicate action ids" | Assertion | Checks len(ids) == len(set(ids)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 17 | keys = {k for k, _ in CATEGORIES} | Assignment / annotation | Updates keys from {k for k, _ in CATEGORIES}. | Evaluated in test_catalog_integrity; state changes may affect later calls. | keys |
| 18 | assert {a.category for a in MOTION_CATALOG} &lt;= keys | Assertion | Checks {a.category for a in MOTION_CATALOG} &lt;= keys. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 19 | for key in keys: | Iteration | Binds key for members of keys. | Repeats the enclosed operations in test_catalog_integrity. | Loop body |
| 20 | assert any(a.category == key for a in MOTION_CATALOG), f"empty category {key}" | Assertion | Checks any((a.category == key for a in MOTION_CATALOG)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 21 | for a in MOTION_CATALOG: | Iteration | Binds a for members of MOTION_CATALOG. | Repeats the enclosed operations in test_catalog_integrity. | Loop body |
| 22 | assert a.sdk_call and a.section and a.description | Assertion | Checks a.sdk_call and a.section and a.description. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | @pytest.mark.skipif(not CPP_CATALOG_TOOL.exists(), reason="C++ catalog tool not built") | Function or method call | Applies pytest.mark.skipif to not CPP_CATALOG_TOOL.exists(). | Runs when module / file scope reaches the expression. | pytest.mark.skipif |
| 26 | def test_support_states_match_cpp_catalog(): | Function definition | Binds test_support_states_match_cpp_catalog with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_support_states_match_cpp_catalog |
| 27 | """The dashboard must not claim more (or less) T2 support than Section 24.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 28 | out = subprocess.run([str(CPP_CATALOG_TOOL), "--json"], capture_output=True, text=True, timeout=30, check=True) | API call | Invokes subprocess.run with the resolved arguments. | [str(CPP_CATALOG_TOOL), '--json'], capture_output=True, text=True, timeout=30, check=True. Runs in test_support_states_match_cpp_catalog. | subprocess.run |
| 29 | cpp = {row["action"]: row["state"] for row in json.loads(out.stdout)} | Assignment / annotation | Updates cpp from {row['action']: row['state'] for row in json.loads(out.stdout)}. | Evaluated in test_support_states_match_cpp_catalog; state changes may affect later calls. | cpp |
| 30 | checked = 0 | Assignment / annotation | Updates checked from 0. | Evaluated in test_support_states_match_cpp_catalog; state changes may affect later calls. | checked |
| 31 | for action in MOTION_CATALOG: | Iteration | Binds action for members of MOTION_CATALOG. | Repeats the enclosed operations in test_support_states_match_cpp_catalog. | Loop body |
| 32 | if action.catalog_key is None: | Conditional | Checks action.catalog_key is None. | Only the matching branch executes in test_support_states_match_cpp_catalog. | Branch body |
| 33 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in test_support_states_match_cpp_catalog; effects depend on adjacent lines. | Enclosing construct |
| 34 | assert action.catalog_key in cpp, f"{action.id}: {action.catalog_key} missing from C++ catalog" | Assertion | Checks action.catalog_key in cpp. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 35 | assert CPP_STATE_TO_SUPPORT[cpp[action.catalog_key]] == action.support, action.id | Assertion | Checks CPP_STATE_TO_SUPPORT[cpp[action.catalog_key]] == action.support. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 | checked += 1 | Assignment / annotation | Updates checked from 1. | Evaluated in test_support_states_match_cpp_catalog; state changes may affect later calls. | checked |
| 37 | assert checked &gt;= 20 | Assertion | Checks checked &gt;= 20. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def test_catalog_endpoint(mock_client): | Function definition | Binds test_catalog_endpoint with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_catalog_endpoint |
| 41 | body = mock_client.get("/api/motions/catalog").json() | Assignment / annotation | Updates body from mock_client.get('/api/motions/catalog').json(). | Evaluated in test_catalog_endpoint; state changes may affect later calls. | body |
| 42 | assert body["execution"] == {"dry_run": True, "software_execution": True, "simulation": True, "real_adapter": True, | Assertion | Checks body['execution'] == {'dry_run': True, 'software_execution': True, 'simulation': True, 'real_adapter': True, 'physical_execution': False, 'cancel': F…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 43 | "physical_execution": False, "cancel": False, "detail": body["execution"]["detail"]} | Statement / continuation | Contributes "physical_execution": False, "cancel": False, "detail": body["execution"]["detail"]} to the surrounding expression, declaration or configuration. | Interpreted in test_catalog_endpoint; effects depend on adjacent lines. | Enclosing construct |
| 44 | assert [c["key"] for c in body["categories"]][0] == "posture" | Assertion | Checks [c['key'] for c in body['categories']][0] == 'posture'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 45 | by_id = {a["id"]: a for a in body["actions"]} | Assignment / annotation | Updates by_id from {a['id']: a for a in body['actions']}. | Evaluated in test_catalog_endpoint; state changes may affect later calls. | by_id |
| 46 | assert by_id["wave_hand"]["availability"] == "DRY_RUN" | Assertion | Checks by_id['wave_hand']['availability'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 47 | assert by_id["dance"]["availability"] == "UNAVAILABLE" | Assertion | Checks by_id['dance']['availability'] == 'UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | assert by_id["shoot"]["availability"] == "TEST_LATER" | Assertion | Checks by_id['shoot']['availability'] == 'TEST_LATER'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | assert by_id["traj_load"]["availability"] == "NOT_CONFIGURED" | Assertion | Checks by_id['traj_load']['availability'] == 'NOT_CONFIGURED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | assert by_id["mode_damping"]["hazard"] | Assertion | Checks by_id['mode_damping']['hazard']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_dry_run_supported_action(mock_client): | Function definition | Binds test_dry_run_supported_action with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_dry_run_supported_action |
| 54 | r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "dry_run"}) | Assignment / annotation | Updates r from mock_client.post('/api/motions/wave_hand/request', json={'mode': 'dry_run'}). | Evaluated in test_dry_run_supported_action; state changes may affect later calls. | r |
| 55 | assert r.status_code == 200 | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | rec = r.json() | Assignment / annotation | Updates rec from r.json(). | Evaluated in test_dry_run_supported_action; state changes may affect later calls. | rec |
| 57 | assert rec["state"] == "VALIDATED" | Assertion | Checks rec['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | assert "Nothing was sent" in rec["message"] | Assertion | Checks 'Nothing was sent' in rec['message']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | names = [c["name"] for c in rec["checks"]] | Assignment / annotation | Updates names from [c['name'] for c in rec['checks']]. | Evaluated in test_dry_run_supported_action; state changes may affect later calls. | names |
| 60 | assert names[0] == "T2 support" and "Execution path" in names | Assertion | Checks names[0] == 'T2 support' and 'Execution path' in names. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 | assert rec["source"] == "MOCK" | Assertion | Checks rec['source'] == 'MOCK'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def test_dry_run_unsupported_action_is_rejected(mock_client): | Function definition | Binds test_dry_run_unsupported_action_is_rejected with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_dry_run_unsupported_action_is_rejected |
| 65 | rec = mock_client.post("/api/motions/lion_dance/request").json() | Assignment / annotation | Updates rec from mock_client.post('/api/motions/lion_dance/request').json(). | Evaluated in test_dry_run_unsupported_action_is_rejected; state changes may affect later calls. | rec |
| 66 | assert rec["state"] == "REJECTED" | Assertion | Checks rec['state'] == 'REJECTED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert rec["checks"][0]["ok"] is False | Assertion | Checks rec['checks'][0]['ok'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def test_hazard_and_requirement_reported(mock_client): | Function definition | Binds test_hazard_and_requirement_reported with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_hazard_and_requirement_reported |
| 71 | damping = mock_client.post("/api/motions/mode_damping/request").json() | Assignment / annotation | Updates damping from mock_client.post('/api/motions/mode_damping/request').json(). | Evaluated in test_hazard_and_requirement_reported; state changes may affect later calls. | damping |
| 72 | assert any(c["name"] == "Hazard" for c in damping["checks"]) | Assertion | Checks any((c['name'] == 'Hazard' for c in damping['checks'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | gripper = mock_client.post("/api/motions/gripper_open_left/request").json() | Assignment / annotation | Updates gripper from mock_client.post('/api/motions/gripper_open_left/request').json(). | Evaluated in test_hazard_and_requirement_reported; state changes may affect later calls. | gripper |
| 74 | assert any(c["name"] == "Requirement" and "not verified" in c["detail"] for c in gripper["checks"]) | Assertion | Checks any((c['name'] == 'Requirement' and 'not verified' in c['detail'] for c in gripper['checks'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def test_physical_mode_is_refused(mock_client): | Function definition | Binds test_physical_mode_is_refused with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_mode_is_refused |
| 78 | r = mock_client.post("/api/motions/wave_hand/request", json={"mode": "physical"}) | Assignment / annotation | Updates r from mock_client.post('/api/motions/wave_hand/request', json={'mode': 'physical'}). | Evaluated in test_physical_mode_is_refused; state changes may affect later calls. | r |
| 79 | assert r.status_code == 409 | Assertion | Checks r.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | assert r.json()["detail"]["code"] == "COMMAND_DISABLED" | Assertion | Checks r.json()['detail']['code'] == 'COMMAND_DISABLED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 81 | assert r.json()["detail"]["message"].startswith("Physical execution disabled:") | Assertion | Checks r.json()['detail']['message'].startswith('Physical execution disabled:'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def test_unknown_action_404(mock_client): | Function definition | Binds test_unknown_action_404 with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_action_404 |
| 85 | assert mock_client.post("/api/motions/backflip/request").status_code == 404 | Assertion | Checks mock_client.post('/api/motions/backflip/request').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def test_log_newest_first(mock_client): | Function definition | Binds test_log_newest_first with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_log_newest_first |
| 89 | mock_client.post("/api/motions/wave_hand/request") | Function or method call | Applies mock_client.post to '/api/motions/wave_hand/request'. | Runs when test_log_newest_first reaches the expression. | mock_client.post |
| 90 | mock_client.post("/api/motions/handshake/request") | Function or method call | Applies mock_client.post to '/api/motions/handshake/request'. | Runs when test_log_newest_first reaches the expression. | mock_client.post |
| 91 | log = mock_client.get("/api/motions/log").json() | Assignment / annotation | Updates log from mock_client.get('/api/motions/log').json(). | Evaluated in test_log_newest_first; state changes may affect later calls. | log |
| 92 | assert [r["action_id"] for r in log[:2]] == ["handshake", "wave_hand"] | Assertion | Checks [r['action_id'] for r in log[:2]] == ['handshake', 'wave_hand']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 93 | events = mock_client.get("/api/logs", params={"subsystem": "motions"}).json() | Assignment / annotation | Updates events from mock_client.get('/api/logs', params={'subsystem': 'motions'}).json(). | Evaluated in test_log_newest_first; state changes may affect later calls. | events |
| 94 | assert any(e["message"].startswith("booster_t2 dry_run Handshake (booster_t2-") and e["message"].endswith(": VALIDATED") for e in events) | Assertion | Checks any((e['message'].startswith('booster_t2 dry_run Handshake (booster_t2-') and e['message'].endswith(': VALIDATED') for e in events)). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def test_ros_mode_without_robot_reports_link(ros_client): | Function definition | Binds test_ros_mode_without_robot_reports_link with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_ros_mode_without_robot_reports_link |
| 98 | rec = ros_client.post("/api/motions/wave_hand/request").json() | Assignment / annotation | Updates rec from ros_client.post('/api/motions/wave_hand/request').json(). | Evaluated in test_ros_mode_without_robot_reports_link; state changes may affect later calls. | rec |
| 99 | link = next(c for c in rec["checks"] if c["name"] == "Robot link") | Assignment / annotation | Updates link from next((c for c in rec['checks'] if c['name'] == 'Robot link')). | Evaluated in test_ros_mode_without_robot_reports_link; state changes may affect later calls. | link |
| 100 | assert link["ok"] is False and "DISCONNECTED" in link["detail"] | Assertion | Checks link['ok'] is False and 'DISCONNECTED' in link['detail']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | mode = next(c for c in rec["checks"] if c["name"] == "Robot mode") | Assignment / annotation | Updates mode from next((c for c in rec['checks'] if c['name'] == 'Robot mode')). | Evaluated in test_ros_mode_without_robot_reports_link; state changes may affect later calls. | mode |
| 102 | assert mode["detail"].startswith("Unknown") | Assertion | Checks mode['detail'].startswith('Unknown'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def test_custom_grasp_needs_a_valid_closure(mock_client): | Function definition | Binds test_custom_grasp_needs_a_valid_closure with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_custom_grasp_needs_a_valid_closure |
| 106 | ok = mock_client.post("/api/motions/hand_grasp_left/request", json={"mode": "dry_run", "closure": 0.4}).json() | Assignment / annotation | Updates ok from mock_client.post('/api/motions/hand_grasp_left/request', json={'mode': 'dry_run', 'closure': 0.4}).json(). | Evaluated in test_custom_grasp_needs_a_valid_closure; state changes may affect later calls. | ok |
| 107 | assert ok["state"] == "VALIDATED" and ok["closure"] == 0.4 | Assertion | Checks ok['state'] == 'VALIDATED' and ok['closure'] == 0.4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | assert ok["label"] == "Custom Grasp Left Hand (0.40)" | Assertion | Checks ok['label'] == 'Custom Grasp Left Hand (0.40)'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert next(c for c in ok["checks"] if c["name"] == "Closure")["ok"] is True | Assertion | Checks next((c for c in ok['checks'] if c['name'] == 'Closure'))['ok'] is True. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | for bad in ({"mode": "dry_run"}, {"mode": "dry_run", "closure": 1.5}, {"mode": "dry_run", "closure": -0.1}): | Iteration | Binds bad for members of ({'mode': 'dry_run'}, {'mode': 'dry_run', 'closure': 1.5}, {'mode': 'dry_run', 'closure': -0.1}). | Repeats the enclosed operations in test_custom_grasp_needs_a_valid_closure. | Loop body |
| 111 | rec = mock_client.post("/api/motions/hand_grasp_right/request", json=bad).json() | Assignment / annotation | Updates rec from mock_client.post('/api/motions/hand_grasp_right/request', json=bad).json(). | Evaluated in test_custom_grasp_needs_a_valid_closure; state changes may affect later calls. | rec |
| 112 | assert rec["state"] == "REJECTED" and rec["closure"] is None, bad | Assertion | Checks rec['state'] == 'REJECTED' and rec['closure'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | def test_closure_is_ignored_for_actions_without_parameters(mock_client): | Function definition | Binds test_closure_is_ignored_for_actions_without_parameters with arguments mock_client . | Defines the callable during module or class initialization; body runs on invocation. | test_closure_is_ignored_for_actions_without_parameters |
| 116 | rec = mock_client.post("/api/motions/hand_open_left/request", json={"mode": "dry_run", "closure": 0.7}).json() | Assignment / annotation | Updates rec from mock_client.post('/api/motions/hand_open_left/request', json={'mode': 'dry_run', 'closure': 0.7}).json(). | Evaluated in test_closure_is_ignored_for_actions_without_parameters; state changes may affect later calls. | rec |
| 117 | assert rec["state"] == "VALIDATED" and rec["closure"] is None | Assertion | Checks rec['state'] == 'VALIDATED' and rec['closure'] is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 118 | catalog = mock_client.get("/api/motions/catalog").json() | Assignment / annotation | Updates catalog from mock_client.get('/api/motions/catalog').json(). | Evaluated in test_closure_is_ignored_for_actions_without_parameters; state changes may affect later calls. | catalog |
| 119 | params = {a["id"]: a["param"] for a in catalog["actions"] if a["param"]} | Assignment / annotation | Updates params from {a['id']: a['param'] for a in catalog['actions'] if a['param']}. | Evaluated in test_closure_is_ignored_for_actions_without_parameters; state changes may affect later calls. | params |
| 120 | assert params == {"hand_grasp_left": "closure", "hand_grasp_right": "closure"} | Assertion | Checks params == {'hand_grasp_left': 'closure', 'hand_grasp_right': 'closure'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-93d19be14e52d7"></a>

#### 10.419 Booster_T2/dashboard/backend/tests/test_motions_bridge.py

- Package and format — · python · test/development. 239 lines.
- Role Stage 15: robot-scoped motions..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/unitree_contract.py](part_049.md#f-b0fbb1447a4450).
- Referenced by No incoming static filename match.
- Definitions url L35, request L39, test_booster_catalog_comes_from_its_adapter_motion_path L46, test_explicit_booster_request_reaches_the_existing_motion_service L57, test_active_is_never_a_motion_command_target L70, test_unknown_robot_is_a_common_404 L79, test_unknown_motion_and_execute_keep_their_errors_on_both_routes L85, test_unitree_motions_are_its_own_without_building_a_runtime L97, test_unsupported_motions_capability_is_a_common_501 L113, test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads L122, test_failed_runtime_refuses_physical_requests_not_dry_runs L133, test_switching_refuses_motion_requests L145, test_a_motion_request_for_one_robot_never_runs_on_another L172, test_legacy_aliases_delegate_to_the_canonical_handlers L190, test_legacy_alias_modules_have_no_logic_of_their_own L210, test_motion_routes_know_no_robot_implementation L228, BrokenFeed L134, held_select L151, start L135.

**Original source with line numbers**

```python
    1  """Stage 15: robot-scoped motions.
    2  
    3  Motion reads and requests go through ``/api/robots/{robot_id}/motions/...``:
    4  robot id -> RobotScope -> the robot's adapter -> its own motion path (Booster:
    5  the existing MotionService, dry-run only). The deprecated ``/api/motions/*``
    6  aliases delegate to the same handlers. Guards and motion semantics unchanged.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import ast
   12  import threading
   13  from pathlib import Path
   14  
   15  import pytest
   16  from fastapi.testclient import TestClient
   17  
   18  from app.api import robot_scoped
   19  from app.config.settings import Settings
   20  from app.main import create_app
   21  from app.models.status import Link, LinkState
   22  from app.robots.booster_t2 import BoosterT2Adapter
   23  from app.robots.booster_t2.motion_service import MotionService
   24  from app.robots.registry import RobotRegistry
   25  from tests.conftest import LOCAL, FakeRosFeed
   26  from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime
   27  from tests.test_runtime_manager import _robot_topics_live, unitree
   28  from tests.unitree_contract import RecordingLoader
   29  
   30  API_DIR = Path(__file__).resolve().parents[1] / "app" / "api"
   31  ACTION = "wave_hand"  # a T2-supported built-in action (dry run only)
   32  READS = ("catalog", "log")
   33  
   34  
   35  def url(robot_id: str, suffix: str) -> str:
   36      return f"/api/robots/{robot_id}/motions/{suffix}"
   37  
   38  
   39  def request(client, robot_id: str, action: str = ACTION, body: dict | None = None):
   40      return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"})
   41  
   42  
   43  # ---- explicit robot id -------------------------------------------------------------------------
   44  
   45  
   46  def test_booster_catalog_comes_from_its_adapter_motion_path(ros_client):
   47      services = ros_client.app.state.services
   48      path = services.robots.motions("booster_t2")
   49      assert isinstance(path, MotionService)  # the existing Booster path, not a second implementation
   50      assert path is services.registry.adapter("booster_t2").paths.motions
   51      body = ros_client.get(url("booster_t2", "catalog")).json()
   52      assert body == path.catalog().model_dump(mode="json")
   53      assert body["robot_id"] == "booster_t2" and body["execution"]["physical_execution"] is False
   54      assert {a["id"] for a in body["actions"]} >= {ACTION}
   55  
   56  
   57  def test_explicit_booster_request_reaches_the_existing_motion_service(ros_client, ros_feed, monkeypatch):
   58      calls = []
   59      original = MotionService.request
   60      monkeypatch.setattr(MotionService, "request", lambda self, *a, **k: calls.append((a, k)) or original(self, *a, **k))
   61      record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-15"}).json()
   62      assert calls and calls[0][0][0] == ACTION
   63      assert record["robot_id"] == "booster_t2" and record["request_id"] == "op-15"
   64      assert record["state"] == "VALIDATED" and record["execution_mode"] == "DRY_RUN"
   65      assert record["message"] == "Validated only. Nothing was sent to the robot."
   66      assert ros_client.get(url("booster_t2", "log")).json()[0]["seq"] == record["seq"]
   67      assert ros_feed.published == []  # a dry run publishes nothing
   68  
   69  
   70  def test_active_is_never_a_motion_command_target(ros_client):
   71      detail = _error(request(ros_client, "active"), "EXPLICIT_ROBOT_REQUIRED")
   72      assert detail["details"] == {"robot_id": "active"}
   73      assert ros_client.get(url("booster_t2", "log")).json() == []
   74      for suffix in READS:  # reads may name the selected robot (Stage 06)
   75          assert ros_client.get(url("active", suffix)).status_code == 200
   76      assert ros_client.get(url("active", "catalog")).json()["robot_id"] == "booster_t2"
   77  
   78  
   79  def test_unknown_robot_is_a_common_404(ros_client):
   80      for suffix in READS:
   81          _error(ros_client.get(url("robot_x", suffix)), "ROBOT_NOT_FOUND")
   82      _error(request(ros_client, "robot_x"), "ROBOT_NOT_FOUND")
   83  
   84  
   85  def test_unknown_motion_and_execute_keep_their_errors_on_both_routes(live_ros_client):
   86      canonical = _error(request(live_ros_client, "booster_t2", "backflip"), "NOT_FOUND")
   87      legacy = _error(live_ros_client.post("/api/motions/backflip/request", json={"mode": "dry_run"}), "NOT_FOUND")
   88      assert canonical == legacy and canonical["details"] == {"action_id": "backflip"}
   89      _error(request(live_ros_client, "booster_t2", body={"mode": "physical"}), "COMMAND_DISABLED")
   90      _error(request(live_ros_client, "booster_t2", body={"mode": "fly"}), "INVALID_REQUEST")
   91      assert live_ros_client.get(url("booster_t2", "log")).json() == []
   92  
   93  
   94  # ---- capability and integration ------------------------------------------------------------------
   95  
   96  
   97  def test_unitree_motions_are_its_own_without_building_a_runtime():
   98      """Stage 19: the Unitree catalog comes from its own path; nothing of Booster's, no runtime."""
   99      loader = RecordingLoader()  # fails the test if R1Robot is loaded
  100      adapter = unitree(loader)
  101      feed = FakeRosFeed()
  102      with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client:
  103          catalog = client.get(url("unitree_r1", "catalog")).json()
  104          assert catalog["robot_id"] == "unitree_r1" and "wave_hand" not in {a["id"] for a in catalog["actions"]}
  105          assert client.get(url("unitree_r1", "log")).json() == []
  106          detail = _error(request(client, "unitree_r1", "stance"), "ROBOT_COMMAND_TARGET_MISMATCH")
  107          assert detail["robot_id"] == "unitree_r1"
  108          _no_unitree_runtime(client)
  109          assert client.get(url("booster_t2", "log")).json() == []  # never served by the Booster path
  110      assert loader.calls == [] and adapter.runtime_loaded is False
  111  
  112  
  113  def test_unsupported_motions_capability_is_a_common_501():
  114      with _client(FakeRosFeed(), _available_unitree(motions=False)) as client:
  115          for response in (client.get(url("unitree_r1", "catalog")), request(client, "unitree_r1")):
  116              assert _error(response, "CAPABILITY_UNSUPPORTED")["details"] == {"capability": "motions"}
  117  
  118  
  119  # ---- Stage 10 lifecycle guard (unchanged) --------------------------------------------------------
  120  
  121  
  122  def test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads(ros_client, ros_feed):
  123      """Stage 21: a dry run is software-only; the robot link does not decide it."""
  124      _robot_topics_live(ros_feed)
  125      ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph")
  126      detail = _error(request(ros_client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
  127      assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"}
  128      assert request(ros_client, "booster_t2").json()["state"] == "VALIDATED"
  129      assert ros_client.get(url("booster_t2", "catalog")).status_code == 200
  130      assert [r["mode"] for r in ros_client.get(url("booster_t2", "log")).json()] == ["dry_run"]  # physical left no record
  131  
  132  
  133  def test_failed_runtime_refuses_physical_requests_not_dry_runs():
  134      class BrokenFeed(FakeRosFeed):
  135          async def start(self):
  136              raise OSError("socket exploded")
  137  
  138      app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False)
  139      with TestClient(app, **LOCAL) as client:
  140          detail = _error(request(client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE")
  141          assert detail["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"}
  142          assert request(client, "booster_t2").json()["state"] == "VALIDATED"  # Stage 21: a dry run needs no runtime
  143  
  144  
  145  def test_switching_refuses_motion_requests(two_robots, monkeypatch):
  146      client, _ = two_robots
  147      registry = client.app.state.services.registry
  148      entered, release = threading.Event(), threading.Event()
  149      original = registry.select
  150  
  151      def held_select(robot_id):
  152          entered.set()
  153          assert release.wait(5)
  154          return original(robot_id)
  155  
  156      monkeypatch.setattr(registry, "select", held_select)
  157      switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",))
  158      switcher.start()
  159      assert entered.wait(5)
  160      try:
  161          detail = _error(request(client, "booster_t2"), "RUNTIME_UNAVAILABLE")
  162          assert detail["details"]["reason"] == "switching"
  163      finally:
  164          release.set()
  165          switcher.join()
  166      assert client.get(url("booster_t2", "log")).json() == []
  167  
  168  
  169  # ---- cross-robot isolation -----------------------------------------------------------------------
  170  
  171  
  172  def test_a_motion_request_for_one_robot_never_runs_on_another(two_robots):
  173      client, _ = two_robots
  174      assert client.post("/api/robots/active/unitree_r1").status_code == 200
  175      # Built for Booster before the switch: refused, never redirected to the new robot.
  176      detail = _error(request(client, "booster_t2"), "ROBOT_COMMAND_TARGET_MISMATCH")
  177      assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1"
  178      # Addressed to the new robot: it has no motion path; the Booster catalog never serves it.
  179      for response in (request(client, "unitree_r1"), client.get(url("unitree_r1", "catalog"))):
  180          _error(response, "CAPABILITY_UNAVAILABLE")
  181          assert "booster_t2" not in response.text and ACTION not in response.text
  182      assert client.get(url("booster_t2", "log")).json() == []
  183      assert client.post("/api/robots/active/booster_t2").status_code == 200
  184      assert request(client, "booster_t2").json()["robot_id"] == "booster_t2"
  185  
  186  
  187  # ---- legacy aliases ------------------------------------------------------------------------------
  188  
  189  
  190  def test_legacy_aliases_delegate_to_the_canonical_handlers(ros_client, monkeypatch):
  191      calls = []
  192      for name in ("robot_motion_catalog", "robot_motion_request", "robot_motion_log"):
  193          original = getattr(robot_scoped, name)
  194          monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a))
  195  
  196      assert ros_client.get("/api/motions/catalog").json()["robot_id"] == "booster_t2"
  197      record = ros_client.post(f"/api/motions/{ACTION}/request", json={"request_id": "legacy-1"}).json()
  198      assert record["robot_id"] == "booster_t2" and record["request_id"] == "legacy-1"
  199      assert ros_client.post(f"/api/motions/{ACTION}/request").json()["state"] == "VALIDATED"  # body optional
  200      assert [r["seq"] for r in ros_client.get("/api/motions/log?limit=1").json()] == [2]
  201      assert calls == [
  202          ("robot_motion_catalog", "booster_t2"),
  203          ("robot_motion_request", "booster_t2"),
  204          ("robot_motion_request", "booster_t2"),
  205          ("robot_motion_log", "booster_t2"),
  206      ]
  207  
  208  
  209  @pytest.mark.parametrize("module,handlers", [("motions.py", 3), ("teleop.py", 5)])
  210  def test_legacy_alias_modules_have_no_logic_of_their_own(module, handlers):
  211      tree = ast.parse((API_DIR / module).read_text(encoding="utf-8"))
  212      functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
  213      assert len(functions) == handlers
  214      for fn in functions:
  215          assert len(fn.body) == 1 and isinstance(fn.body[0], ast.Return), fn.name
  216          call = fn.body[0].value
  217          assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), fn.name
  218          assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", fn.name
  219      assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"]
  220  
  221  
  222  # ---- architecture --------------------------------------------------------------------------------
  223  
  224  ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "MotionService", "R1Robot", "R1Command")
  225  
  226  
  227  @pytest.mark.parametrize("module", ["robot_scoped.py", "motions.py"])
  228  def test_motion_routes_know_no_robot_implementation(module):
  229      tree = ast.parse((API_DIR / module).read_text(encoding="utf-8"))
  230      offenders = []
  231      for node in ast.walk(tree):
  232          if isinstance(node, (ast.Import, ast.ImportFrom)):
  233              names = ([node.module or ""] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names]
  234              offenders += [f"{node.lineno}: imports {n}" for n in names
  235                            if n.startswith("app.robots") or any(s.lower() in n.lower() for s in ROBOT_SPECIFIC)]
  236          if isinstance(node, (ast.Name, ast.Attribute)):
  237              ident = node.id if isinstance(node, ast.Name) else node.attr
  238              offenders += [f"{node.lineno}: uses {ident}" for s in ROBOT_SPECIFIC if s.lower() in ident.lower()]
  239      assert offenders == []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 15: robot-scoped motions. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Motion reads and requests go through ``/api/robots/{robot_id}/motions/...``: | Statement / continuation | Contributes Motion reads and requests go through ``/api/robots/{robot_id}/motions/...``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | robot id -&gt; RobotScope -&gt; the robot's adapter -&gt; its own motion path (Booster: | Statement / continuation | Contributes robot id -&gt; RobotScope -&gt; the robot's adapter -&gt; its own motion path (Booster: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | the existing MotionService, dry-run only). The deprecated ``/api/motions/*`` | Statement / continuation | Contributes the existing MotionService, dry-run only). The deprecated ``/api/motions/*`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | aliases delegate to the same handlers. Guards and motion semantics unchanged. | Statement / continuation | Contributes aliases delegate to the same handlers. Guards and motion semantics unchanged. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from app.api import robot_scoped | Python import | from app.api import robot_scoped | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.status import Link, LinkState | Python import | from app.models.status import Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.robots.booster_t2.motion_service import MotionService | Python import | from app.robots.booster_t2.motion_service import MotionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime | Python import | from tests.test_common_api import _available_unitree, _client, _error, _no_unitree_runtime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from tests.test_runtime_manager import _robot_topics_live, unitree | Python import | from tests.test_runtime_manager import _robot_topics_live, unitree | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from tests.unitree_contract import RecordingLoader | Python import | from tests.unitree_contract import RecordingLoader | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | API_DIR = Path(__file__).resolve().parents[1] / "app" / "api" | Assignment / annotation | Updates API_DIR from Path(__file__).resolve().parents[1] / 'app' / 'api'. | Evaluated in module / file scope; state changes may affect later calls. | API_DIR |
| 31 | ACTION = "wave_hand"  # a T2-supported built-in action (dry run only) | Assignment / annotation | Updates ACTION from 'wave_hand'. | Evaluated in module / file scope; state changes may affect later calls. | ACTION |
| 32 | READS = ("catalog", "log") | Assignment / annotation | Updates READS from ('catalog', 'log'). | Evaluated in module / file scope; state changes may affect later calls. | READS |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def url(robot_id: str, suffix: str) -&gt; str: | Function definition | Binds url with arguments robot_id: str, suffix: str . | Defines the callable during module or class initialization; body runs on invocation. | url |
| 36 | return f"/api/robots/{robot_id}/motions/{suffix}" | Return | Exits with f'/api/robots/{robot_id}/motions/{suffix}'. | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def request(client, robot_id: str, action: str = ACTION, body: dict \| None = None): | Function definition | Binds request with arguments client, robot_id: str, action: str=ACTION, body: dict \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 40 | return client.post(url(robot_id, f"{action}/request"), json=body or {"mode": "dry_run"}) | Return | Exits with client.post(url(robot_id, f'{action}/request'), json=body or {'mode': 'dry_run'}). | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # ---- explicit robot id ------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def test_booster_catalog_comes_from_its_adapter_motion_path(ros_client): | Function definition | Binds test_booster_catalog_comes_from_its_adapter_motion_path with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_catalog_comes_from_its_adapter_motion_path |
| 47 | services = ros_client.app.state.services | Assignment / annotation | Updates services from ros_client.app.state.services. | Evaluated in test_booster_catalog_comes_from_its_adapter_motion_path; state changes may affect later calls. | services |
| 48 | path = services.robots.motions("booster_t2") | Assignment / annotation | Updates path from services.robots.motions('booster_t2'). | Evaluated in test_booster_catalog_comes_from_its_adapter_motion_path; state changes may affect later calls. | path |
| 49 | assert isinstance(path, MotionService)  # the existing Booster path, not a second implementation | Assertion | Checks isinstance(path, MotionService). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | assert path is services.registry.adapter("booster_t2").paths.motions | Assertion | Checks path is services.registry.adapter('booster_t2').paths.motions. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 | body = ros_client.get(url("booster_t2", "catalog")).json() | Assignment / annotation | Updates body from ros_client.get(url('booster_t2', 'catalog')).json(). | Evaluated in test_booster_catalog_comes_from_its_adapter_motion_path; state changes may affect later calls. | body |
| 52 | assert body == path.catalog().model_dump(mode="json") | Assertion | Checks body == path.catalog().model_dump(mode='json'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | assert body["robot_id"] == "booster_t2" and body["execution"]["physical_execution"] is False | Assertion | Checks body['robot_id'] == 'booster_t2' and body['execution']['physical_execution'] is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | assert {a["id"] for a in body["actions"]} &gt;= {ACTION} | Assertion | Checks {a['id'] for a in body['actions']} &gt;= {ACTION}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def test_explicit_booster_request_reaches_the_existing_motion_service(ros_client, ros_feed, monkeypatch): | Function definition | Binds test_explicit_booster_request_reaches_the_existing_motion_service with arguments ros_client, ros_feed, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_explicit_booster_request_reaches_the_existing_motion_service |
| 58 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_explicit_booster_request_reaches_the_existing_motion_service; state changes may affect later calls. | calls |
| 59 | original = MotionService.request | Assignment / annotation | Updates original from MotionService.request. | Evaluated in test_explicit_booster_request_reaches_the_existing_motion_service; state changes may affect later calls. | original |
| 60 | monkeypatch.setattr(MotionService, "request", lambda self, *a, **k: calls.append((a, k)) or original(self, *a, **k)) | Function or method call | Applies monkeypatch.setattr to MotionService, 'request', lambda self, *a, **k: calls.append((a, k)) or original(self, *a, **k). | Runs when test_explicit_booster_request_reaches_the_existing_motion_service reaches the expression. | monkeypatch.setattr |
| 61 | record = request(ros_client, "booster_t2", body={"mode": "dry_run", "request_id": "op-15"}).json() | Assignment / annotation | Updates record from request(ros_client, 'booster_t2', body={'mode': 'dry_run', 'request_id': 'op-15'}).json(). | Evaluated in test_explicit_booster_request_reaches_the_existing_motion_service; state changes may affect later calls. | record |
| 62 | assert calls and calls[0][0][0] == ACTION | Assertion | Checks calls and calls[0][0][0] == ACTION. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 63 | assert record["robot_id"] == "booster_t2" and record["request_id"] == "op-15" | Assertion | Checks record['robot_id'] == 'booster_t2' and record['request_id'] == 'op-15'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 | assert record["state"] == "VALIDATED" and record["execution_mode"] == "DRY_RUN" | Assertion | Checks record['state'] == 'VALIDATED' and record['execution_mode'] == 'DRY_RUN'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 65 | assert record["message"] == "Validated only. Nothing was sent to the robot." | Assertion | Checks record['message'] == 'Validated only. Nothing was sent to the robot.'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 | assert ros_client.get(url("booster_t2", "log")).json()[0]["seq"] == record["seq"] | Assertion | Checks ros_client.get(url('booster_t2', 'log')).json()[0]['seq'] == record['seq']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 67 | assert ros_feed.published == []  # a dry run publishes nothing | Assertion | Checks ros_feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def test_active_is_never_a_motion_command_target(ros_client): | Function definition | Binds test_active_is_never_a_motion_command_target with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_active_is_never_a_motion_command_target |
| 71 | detail = _error(request(ros_client, "active"), "EXPLICIT_ROBOT_REQUIRED") | Assignment / annotation | Updates detail from _error(request(ros_client, 'active'), 'EXPLICIT_ROBOT_REQUIRED'). | Evaluated in test_active_is_never_a_motion_command_target; state changes may affect later calls. | detail |
| 72 | assert detail["details"] == {"robot_id": "active"} | Assertion | Checks detail['details'] == {'robot_id': 'active'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | assert ros_client.get(url("booster_t2", "log")).json() == [] | Assertion | Checks ros_client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | for suffix in READS:  # reads may name the selected robot (Stage 06) | Iteration | Binds suffix for members of READS. | Repeats the enclosed operations in test_active_is_never_a_motion_command_target. | Loop body |
| 75 | assert ros_client.get(url("active", suffix)).status_code == 200 | Assertion | Checks ros_client.get(url('active', suffix)).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 | assert ros_client.get(url("active", "catalog")).json()["robot_id"] == "booster_t2" | Assertion | Checks ros_client.get(url('active', 'catalog')).json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def test_unknown_robot_is_a_common_404(ros_client): | Function definition | Binds test_unknown_robot_is_a_common_404 with arguments ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_robot_is_a_common_404 |
| 80 | for suffix in READS: | Iteration | Binds suffix for members of READS. | Repeats the enclosed operations in test_unknown_robot_is_a_common_404. | Loop body |
| 81 | _error(ros_client.get(url("robot_x", suffix)), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to ros_client.get(url('robot_x', suffix)), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_is_a_common_404 reaches the expression. | _error |
| 82 | _error(request(ros_client, "robot_x"), "ROBOT_NOT_FOUND") | Function or method call | Applies _error to request(ros_client, 'robot_x'), 'ROBOT_NOT_FOUND'. | Runs when test_unknown_robot_is_a_common_404 reaches the expression. | _error |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def test_unknown_motion_and_execute_keep_their_errors_on_both_routes(live_ros_client): | Function definition | Binds test_unknown_motion_and_execute_keep_their_errors_on_both_routes with arguments live_ros_client . | Defines the callable during module or class initialization; body runs on invocation. | test_unknown_motion_and_execute_keep_their_errors_on_both_routes |
| 86 | canonical = _error(request(live_ros_client, "booster_t2", "backflip"), "NOT_FOUND") | Assignment / annotation | Updates canonical from _error(request(live_ros_client, 'booster_t2', 'backflip'), 'NOT_FOUND'). | Evaluated in test_unknown_motion_and_execute_keep_their_errors_on_both_routes; state changes may affect later calls. | canonical |
| 87 | legacy = _error(live_ros_client.post("/api/motions/backflip/request", json={"mode": "dry_run"}), "NOT_FOUND") | Assignment / annotation | Updates legacy from _error(live_ros_client.post('/api/motions/backflip/request', json={'mode': 'dry_run'}), 'NOT_FOUND'). | Evaluated in test_unknown_motion_and_execute_keep_their_errors_on_both_routes; state changes may affect later calls. | legacy |
| 88 | assert canonical == legacy and canonical["details"] == {"action_id": "backflip"} | Assertion | Checks canonical == legacy and canonical['details'] == {'action_id': 'backflip'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | _error(request(live_ros_client, "booster_t2", body={"mode": "physical"}), "COMMAND_DISABLED") | Function or method call | Applies _error to request(live_ros_client, 'booster_t2', body={'mode': 'physical'}), 'COMMAND_DISABLED'. | Runs when test_unknown_motion_and_execute_keep_their_errors_on_both_routes reaches the expression. | _error |
| 90 | _error(request(live_ros_client, "booster_t2", body={"mode": "fly"}), "INVALID_REQUEST") | Function or method call | Applies _error to request(live_ros_client, 'booster_t2', body={'mode': 'fly'}), 'INVALID_REQUEST'. | Runs when test_unknown_motion_and_execute_keep_their_errors_on_both_routes reaches the expression. | _error |
| 91 | assert live_ros_client.get(url("booster_t2", "log")).json() == [] | Assertion | Checks live_ros_client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | # ---- capability and integration ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def test_unitree_motions_are_its_own_without_building_a_runtime(): | Function definition | Binds test_unitree_motions_are_its_own_without_building_a_runtime with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_motions_are_its_own_without_building_a_runtime |
| 98 | """Stage 19: the Unitree catalog comes from its own path; nothing of Booster's, no runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 99 | loader = RecordingLoader()  # fails the test if R1Robot is loaded | Assignment / annotation | Updates loader from RecordingLoader(). | Evaluated in test_unitree_motions_are_its_own_without_building_a_runtime; state changes may affect later calls. | loader |
| 100 | adapter = unitree(loader) | Assignment / annotation | Updates adapter from unitree(loader). | Evaluated in test_unitree_motions_are_its_own_without_building_a_runtime; state changes may affect later calls. | adapter |
| 101 | feed = FakeRosFeed() | Assignment / annotation | Updates feed from FakeRosFeed(). | Evaluated in test_unitree_motions_are_its_own_without_building_a_runtime; state changes may affect later calls. | feed |
| 102 | with _client(feed, RobotRegistry([BoosterT2Adapter(), adapter])) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 103 | catalog = client.get(url("unitree_r1", "catalog")).json() | Assignment / annotation | Updates catalog from client.get(url('unitree_r1', 'catalog')).json(). | Evaluated in test_unitree_motions_are_its_own_without_building_a_runtime; state changes may affect later calls. | catalog |
| 104 | assert catalog["robot_id"] == "unitree_r1" and "wave_hand" not in {a["id"] for a in catalog["actions"]} | Assertion | Checks catalog['robot_id'] == 'unitree_r1' and 'wave_hand' not in {a['id'] for a in catalog['actions']}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 105 | assert client.get(url("unitree_r1", "log")).json() == [] | Assertion | Checks client.get(url('unitree_r1', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 | detail = _error(request(client, "unitree_r1", "stance"), "ROBOT_COMMAND_TARGET_MISMATCH") | Assignment / annotation | Updates detail from _error(request(client, 'unitree_r1', 'stance'), 'ROBOT_COMMAND_TARGET_MISMATCH'). | Evaluated in test_unitree_motions_are_its_own_without_building_a_runtime; state changes may affect later calls. | detail |
| 107 | assert detail["robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 108 | _no_unitree_runtime(client) | Function or method call | Applies _no_unitree_runtime to client. | Runs when test_unitree_motions_are_its_own_without_building_a_runtime reaches the expression. | _no_unitree_runtime |
| 109 | assert client.get(url("booster_t2", "log")).json() == []  # never served by the Booster path | Assertion | Checks client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 | assert loader.calls == [] and adapter.runtime_loaded is False | Assertion | Checks loader.calls == [] and adapter.runtime_loaded is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def test_unsupported_motions_capability_is_a_common_501(): | Function definition | Binds test_unsupported_motions_capability_is_a_common_501 with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unsupported_motions_capability_is_a_common_501 |
| 114 | with _client(FakeRosFeed(), _available_unitree(motions=False)) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 115 | for response in (client.get(url("unitree_r1", "catalog")), request(client, "unitree_r1")): | Iteration | Binds response for members of (client.get(url('unitree_r1', 'catalog')), request(client, 'unitree_r1')). | Repeats the enclosed operations in test_unsupported_motions_capability_is_a_common_501. | Loop body |
| 116 | assert _error(response, "CAPABILITY_UNSUPPORTED")["details"] == {"capability": "motions"} | Assertion | Checks _error(response, 'CAPABILITY_UNSUPPORTED')['details'] == {'capability': 'motions'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | # ---- Stage 10 lifecycle guard (unchanged) -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads(ros_client, ros_feed): | Function definition | Binds test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads with arguments ros_client, ros_feed . | Defines the callable during module or class initialization; body runs on invocation. | test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads |
| 123 | """Stage 21: a dry run is software-only; the robot link does not decide it.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 124 | _robot_topics_live(ros_feed) | Function or method call | Applies _robot_topics_live to ros_feed. | Runs when test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads reaches the expression. | _robot_topics_live |
| 125 | ros_feed.link = Link(state=LinkState.UNKNOWN, detail="Discovering ROS graph") | Assignment / annotation | Updates ros_feed.link from Link(state=LinkState.UNKNOWN, detail='Discovering ROS graph'). | Evaluated in test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads; state changes may affect later calls. | ros_feed.link |
| 126 | detail = _error(request(ros_client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(request(ros_client, 'booster_t2', body={'mode': 'physical'}), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_connecting_refuses_physical_requests_but_not_dry_runs_or_reads; state changes may affect later calls. | detail |
| 127 | assert detail["details"] == {"reason": "connecting", "connection_state": "CONNECTING"} | Assertion | Checks detail['details'] == {'reason': 'connecting', 'connection_state': 'CONNECTING'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 128 | assert request(ros_client, "booster_t2").json()["state"] == "VALIDATED" | Assertion | Checks request(ros_client, 'booster_t2').json()['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 129 | assert ros_client.get(url("booster_t2", "catalog")).status_code == 200 | Assertion | Checks ros_client.get(url('booster_t2', 'catalog')).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 130 | assert [r["mode"] for r in ros_client.get(url("booster_t2", "log")).json()] == ["dry_run"]  # physical left no record | Assertion | Checks [r['mode'] for r in ros_client.get(url('booster_t2', 'log')).json()] == ['dry_run']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def test_failed_runtime_refuses_physical_requests_not_dry_runs(): | Function definition | Binds test_failed_runtime_refuses_physical_requests_not_dry_runs with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_failed_runtime_refuses_physical_requests_not_dry_runs |
| 134 | class BrokenFeed(FakeRosFeed): | Class definition | Binds BrokenFeed with bases FakeRosFeed. | Class body is evaluated when the definition is reached. | BrokenFeed |
| 135 | async def start(self): | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 136 | raise OSError("socket exploded") | Exception | Raises OSError('socket exploded'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | app = create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=BrokenFeed(), run_background=False). | Evaluated in test_failed_runtime_refuses_physical_requests_not_dry_runs; state changes may affect later calls. | app |
| 139 | with TestClient(app, **LOCAL) as client: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 140 | detail = _error(request(client, "booster_t2", body={"mode": "physical"}), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(request(client, 'booster_t2', body={'mode': 'physical'}), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_failed_runtime_refuses_physical_requests_not_dry_runs; state changes may affect later calls. | detail |
| 141 | assert detail["details"] == {"reason": "runtime_failed", "runtime_state": "FAILED"} | Assertion | Checks detail['details'] == {'reason': 'runtime_failed', 'runtime_state': 'FAILED'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert request(client, "booster_t2").json()["state"] == "VALIDATED"  # Stage 21: a dry run needs no runtime | Assertion | Checks request(client, 'booster_t2').json()['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def test_switching_refuses_motion_requests(two_robots, monkeypatch): | Function definition | Binds test_switching_refuses_motion_requests with arguments two_robots, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_refuses_motion_requests |
| 146 | client, _ = two_robots | Assignment / annotation | Updates (client, _) from two_robots. | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | (client, _) |
| 147 | registry = client.app.state.services.registry | Assignment / annotation | Updates registry from client.app.state.services.registry. | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | registry |
| 148 | entered, release = threading.Event(), threading.Event() | Assignment / annotation | Updates (entered, release) from (threading.Event(), threading.Event()). | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | (entered, release) |
| 149 | original = registry.select | Assignment / annotation | Updates original from registry.select. | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | original |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | def held_select(robot_id): | Function definition | Binds held_select with arguments robot_id . | Defines the callable during module or class initialization; body runs on invocation. | held_select |
| 152 | entered.set() | Function or method call | Applies entered.set to the configured arguments. | Runs when test_switching_refuses_motion_requests.held_select reaches the expression. | entered.set |
| 153 | assert release.wait(5) | Assertion | Checks release.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | return original(robot_id) | Return | Exits with original(robot_id). | Control and any result return to the caller. | Caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | monkeypatch.setattr(registry, "select", held_select) | Function or method call | Applies monkeypatch.setattr to registry, 'select', held_select. | Runs when test_switching_refuses_motion_requests reaches the expression. | monkeypatch.setattr |
| 157 | switcher = threading.Thread(target=client.post, args=("/api/robots/active/unitree_r1",)) | Assignment / annotation | Updates switcher from threading.Thread(target=client.post, args=('/api/robots/active/unitree_r1',)). | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | switcher |
| 158 | switcher.start() | Function or method call | Applies switcher.start to the configured arguments. | Runs when test_switching_refuses_motion_requests reaches the expression. | switcher.start |
| 159 | assert entered.wait(5) | Assertion | Checks entered.wait(5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in test_switching_refuses_motion_requests; effects depend on adjacent lines. | Enclosing construct |
| 161 | detail = _error(request(client, "booster_t2"), "RUNTIME_UNAVAILABLE") | Assignment / annotation | Updates detail from _error(request(client, 'booster_t2'), 'RUNTIME_UNAVAILABLE'). | Evaluated in test_switching_refuses_motion_requests; state changes may affect later calls. | detail |
| 162 | assert detail["details"]["reason"] == "switching" | Assertion | Checks detail['details']['reason'] == 'switching'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in test_switching_refuses_motion_requests; effects depend on adjacent lines. | Enclosing construct |
| 164 | release.set() | Function or method call | Applies release.set to the configured arguments. | Runs when test_switching_refuses_motion_requests reaches the expression. | release.set |
| 165 | switcher.join() | Function or method call | Applies switcher.join to the configured arguments. | Runs when test_switching_refuses_motion_requests reaches the expression. | switcher.join |
| 166 | assert client.get(url("booster_t2", "log")).json() == [] | Assertion | Checks client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | # ---- cross-robot isolation ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def test_a_motion_request_for_one_robot_never_runs_on_another(two_robots): | Function definition | Binds test_a_motion_request_for_one_robot_never_runs_on_another with arguments two_robots . | Defines the callable during module or class initialization; body runs on invocation. | test_a_motion_request_for_one_robot_never_runs_on_another |
| 173 | client, _ = two_robots | Assignment / annotation | Updates (client, _) from two_robots. | Evaluated in test_a_motion_request_for_one_robot_never_runs_on_another; state changes may affect later calls. | (client, _) |
| 174 | assert client.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks client.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 175 | # Built for Booster before the switch: refused, never redirected to the new robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | detail = _error(request(client, "booster_t2"), "ROBOT_COMMAND_TARGET_MISMATCH") | Assignment / annotation | Updates detail from _error(request(client, 'booster_t2'), 'ROBOT_COMMAND_TARGET_MISMATCH'). | Evaluated in test_a_motion_request_for_one_robot_never_runs_on_another; state changes may affect later calls. | detail |
| 177 | assert detail["robot_id"] == "booster_t2" and detail["details"]["active_robot_id"] == "unitree_r1" | Assertion | Checks detail['robot_id'] == 'booster_t2' and detail['details']['active_robot_id'] == 'unitree_r1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 178 | # Addressed to the new robot: it has no motion path; the Booster catalog never serves it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | for response in (request(client, "unitree_r1"), client.get(url("unitree_r1", "catalog"))): | Iteration | Binds response for members of (request(client, 'unitree_r1'), client.get(url('unitree_r1', 'catalog'))). | Repeats the enclosed operations in test_a_motion_request_for_one_robot_never_runs_on_another. | Loop body |
| 180 | _error(response, "CAPABILITY_UNAVAILABLE") | Function or method call | Applies _error to response, 'CAPABILITY_UNAVAILABLE'. | Runs when test_a_motion_request_for_one_robot_never_runs_on_another reaches the expression. | _error |
| 181 | assert "booster_t2" not in response.text and ACTION not in response.text | Assertion | Checks 'booster_t2' not in response.text and ACTION not in response.text. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | assert client.get(url("booster_t2", "log")).json() == [] | Assertion | Checks client.get(url('booster_t2', 'log')).json() == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 183 | assert client.post("/api/robots/active/booster_t2").status_code == 200 | Assertion | Checks client.post('/api/robots/active/booster_t2').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 184 | assert request(client, "booster_t2").json()["robot_id"] == "booster_t2" | Assertion | Checks request(client, 'booster_t2').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | # ---- legacy aliases ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def test_legacy_aliases_delegate_to_the_canonical_handlers(ros_client, monkeypatch): | Function definition | Binds test_legacy_aliases_delegate_to_the_canonical_handlers with arguments ros_client, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_aliases_delegate_to_the_canonical_handlers |
| 191 | calls = [] | Assignment / annotation | Updates calls from []. | Evaluated in test_legacy_aliases_delegate_to_the_canonical_handlers; state changes may affect later calls. | calls |
| 192 | for name in ("robot_motion_catalog", "robot_motion_request", "robot_motion_log"): | Iteration | Binds name for members of ('robot_motion_catalog', 'robot_motion_request', 'robot_motion_log'). | Repeats the enclosed operations in test_legacy_aliases_delegate_to_the_canonical_handlers. | Loop body |
| 193 | original = getattr(robot_scoped, name) | Assignment / annotation | Updates original from getattr(robot_scoped, name). | Evaluated in test_legacy_aliases_delegate_to_the_canonical_handlers; state changes may affect later calls. | original |
| 194 | monkeypatch.setattr(robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a)) | Function or method call | Applies monkeypatch.setattr to robot_scoped, name, lambda robot_id, *a, _n=name, _o=original: calls.append((_n, robot_id)) or _o(robot_id, *a). | Runs when test_legacy_aliases_delegate_to_the_canonical_handlers reaches the expression. | monkeypatch.setattr |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | assert ros_client.get("/api/motions/catalog").json()["robot_id"] == "booster_t2" | Assertion | Checks ros_client.get('/api/motions/catalog').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | record = ros_client.post(f"/api/motions/{ACTION}/request", json={"request_id": "legacy-1"}).json() | Assignment / annotation | Updates record from ros_client.post(f'/api/motions/{ACTION}/request', json={'request_id': 'legacy-1'}).json(). | Evaluated in test_legacy_aliases_delegate_to_the_canonical_handlers; state changes may affect later calls. | record |
| 198 | assert record["robot_id"] == "booster_t2" and record["request_id"] == "legacy-1" | Assertion | Checks record['robot_id'] == 'booster_t2' and record['request_id'] == 'legacy-1'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 | assert ros_client.post(f"/api/motions/{ACTION}/request").json()["state"] == "VALIDATED"  # body optional | Assertion | Checks ros_client.post(f'/api/motions/{ACTION}/request').json()['state'] == 'VALIDATED'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 200 | assert [r["seq"] for r in ros_client.get("/api/motions/log?limit=1").json()] == [2] | Assertion | Checks [r['seq'] for r in ros_client.get('/api/motions/log?limit=1').json()] == [2]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 201 | assert calls == [ | Assertion | Checks calls == [('robot_motion_catalog', 'booster_t2'), ('robot_motion_request', 'booster_t2'), ('robot_motion_request', 'booster_t2'), ('robot_motion_log'…. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 202 | ("robot_motion_catalog", "booster_t2"), | Statement / continuation | Contributes ("robot_motion_catalog", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 203 | ("robot_motion_request", "booster_t2"), | Statement / continuation | Contributes ("robot_motion_request", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 204 | ("robot_motion_request", "booster_t2"), | Statement / continuation | Contributes ("robot_motion_request", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 205 | ("robot_motion_log", "booster_t2"), | Statement / continuation | Contributes ("robot_motion_log", "booster_t2"), to the surrounding expression, declaration or configuration. | Interpreted in test_legacy_aliases_delegate_to_the_canonical_handlers; effects depend on adjacent lines. | Enclosing construct |
| 206 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | @pytest.mark.parametrize("module,handlers", [("motions.py", 3), ("teleop.py", 5)]) | Function or method call | Applies pytest.mark.parametrize to 'module,handlers', [('motions.py', 3), ('teleop.py', 5)]. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 210 | def test_legacy_alias_modules_have_no_logic_of_their_own(module, handlers): | Function definition | Binds test_legacy_alias_modules_have_no_logic_of_their_own with arguments module, handlers . | Defines the callable during module or class initialization; body runs on invocation. | test_legacy_alias_modules_have_no_logic_of_their_own |
| 211 | tree = ast.parse((API_DIR / module).read_text(encoding="utf-8")) | API call | Invokes (API_DIR / module).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_legacy_alias_modules_have_no_logic_of_their_own. | (API_DIR / module).read_text |
| 212 | functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)] | Assignment / annotation | Updates functions from [n for n in tree.body if isinstance(n, ast.FunctionDef)]. | Evaluated in test_legacy_alias_modules_have_no_logic_of_their_own; state changes may affect later calls. | functions |
| 213 | assert len(functions) == handlers | Assertion | Checks len(functions) == handlers. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 | for fn in functions: | Iteration | Binds fn for members of functions. | Repeats the enclosed operations in test_legacy_alias_modules_have_no_logic_of_their_own. | Loop body |
| 215 | assert len(fn.body) == 1 and isinstance(fn.body[0], ast.Return), fn.name | Assertion | Checks len(fn.body) == 1 and isinstance(fn.body[0], ast.Return). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 216 | call = fn.body[0].value | Assignment / annotation | Updates call from fn.body[0].value. | Evaluated in test_legacy_alias_modules_have_no_logic_of_their_own; state changes may affect later calls. | call |
| 217 | assert isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute), fn.name | Assertion | Checks isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | assert isinstance(call.func.value, ast.Name) and call.func.value.id == "robot_scoped", fn.name | Assertion | Checks isinstance(call.func.value, ast.Name) and call.func.value.id == 'robot_scoped'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 | assert not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "robots"] | Assertion | Checks not [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == 'robots']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | # ---- architecture -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | ROBOT_SPECIFIC = ("booster", "unitree", "rclpy", "cyclonedds", "MotionService", "R1Robot", "R1Command") | Assignment / annotation | Updates ROBOT_SPECIFIC from ('booster', 'unitree', 'rclpy', 'cyclonedds', 'MotionService', 'R1Robot', 'R1Command'). | Evaluated in module / file scope; state changes may affect later calls. | ROBOT_SPECIFIC |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | @pytest.mark.parametrize("module", ["robot_scoped.py", "motions.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['robot_scoped.py', 'motions.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 228 | def test_motion_routes_know_no_robot_implementation(module): | Function definition | Binds test_motion_routes_know_no_robot_implementation with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_motion_routes_know_no_robot_implementation |
| 229 | tree = ast.parse((API_DIR / module).read_text(encoding="utf-8")) | API call | Invokes (API_DIR / module).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_motion_routes_know_no_robot_implementation. | (API_DIR / module).read_text |
| 230 | offenders = [] | Assignment / annotation | Updates offenders from []. | Evaluated in test_motion_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 231 | for node in ast.walk(tree): | Iteration | Binds node for members of ast.walk(tree). | Repeats the enclosed operations in test_motion_routes_know_no_robot_implementation. | Loop body |
| 232 | if isinstance(node, (ast.Import, ast.ImportFrom)): | Conditional | Checks isinstance(node, (ast.Import, ast.ImportFrom)). | Only the matching branch executes in test_motion_routes_know_no_robot_implementation. | Branch body |
| 233 | names = ([node.module or ""] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names] | Assignment / annotation | Updates names from ([node.module or ''] if isinstance(node, ast.ImportFrom) else []) + [a.name for a in node.names]. | Evaluated in test_motion_routes_know_no_robot_implementation; state changes may affect later calls. | names |
| 234 | offenders += [f"{node.lineno}: imports {n}" for n in names | Assignment / annotation | Updates offenders from [f'{node.lineno}: imports {n}' for n in names if n.startswith('app.robots') or any((s.lower() in n.lower() for s in ROBOT_SPECIFIC))]. | Evaluated in test_motion_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 235 | if n.startswith("app.robots") or any(s.lower() in n.lower() for s in ROBOT_SPECIFIC)] | Function or method call | Applies n.startswith to 'app.robots'. | Runs when test_motion_routes_know_no_robot_implementation reaches the expression. | n.startswith |
| 236 | if isinstance(node, (ast.Name, ast.Attribute)): | Conditional | Checks isinstance(node, (ast.Name, ast.Attribute)). | Only the matching branch executes in test_motion_routes_know_no_robot_implementation. | Branch body |
| 237 | ident = node.id if isinstance(node, ast.Name) else node.attr | Assignment / annotation | Updates ident from node.id if isinstance(node, ast.Name) else node.attr. | Evaluated in test_motion_routes_know_no_robot_implementation; state changes may affect later calls. | ident |
| 238 | offenders += [f"{node.lineno}: uses {ident}" for s in ROBOT_SPECIFIC if s.lower() in ident.lower()] | Assignment / annotation | Updates offenders from [f'{node.lineno}: uses {ident}' for s in ROBOT_SPECIFIC if s.lower() in ident.lower()]. | Evaluated in test_motion_routes_know_no_robot_implementation; state changes may affect later calls. | offenders |
| 239 | assert offenders == [] | Assertion | Checks offenders == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-8dc92f328d5e2c"></a>

#### 10.420 Booster_T2/dashboard/backend/tests/test_navigation.py

- Package and format — · python · test/development. 247 lines.
- Role Stage 26: robot-neutral navigation state, robot-scoped commands through the Stage 21/22 guards..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions client L28, nav L35, code L41, test_booster_has_no_navigation_but_shows_its_odometry_pose L48, test_stale_odometry_pose_is_stale L63, test_no_navigation_commands_and_no_teleop_fallback L71, test_unitree_has_no_navigation_and_builds_nothing L81, test_valid_simulated_pose_map_and_goal_state L95, test_map_unavailable_and_stale_pose_from_the_interface L108, test_active_is_never_a_command_target L116, test_invalid_goals_are_refused L128, test_offline_robot_movement_goal_blocked_software_allowed L136, test_physical_navigation_is_refused_by_the_physical_policy L147, test_simulation_only_when_the_robot_offers_a_software_path L157, test_navigation_stop_is_capability_aware_and_never_teleop L167, test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot L186, test_a_result_naming_another_robot_is_refused L201, imported L213, test_common_navigation_code_is_robot_neutral_and_has_no_teleop L221, test_service_runs_the_guard_and_physical_policy_before_the_path L227, test_no_navigation_controller_in_the_dashboard L240.

**Original source with line numbers**

```python
    1  """Stage 26: robot-neutral navigation state, robot-scoped commands through the Stage 21/22 guards."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import json
    7  from pathlib import Path
    8  
    9  import pytest
   10  from fastapi.testclient import TestClient
   11  
   12  from app.config.settings import Settings
   13  from app.main import create_app
   14  from app.models.navigation import NavigationSnapshot, NavigationState
   15  from app.models.sensors import SensorOrigin, SensorState
   16  from app.robots.booster_t2 import BoosterT2Adapter
   17  from app.robots.registry import RobotRegistry
   18  from app.robots.unitree_r1 import UnitreeR1Adapter
   19  from tests.conftest import LOCAL, FakeRosFeed
   20  from tests.navigation_fakes import FakeNavigationPath, NavigatingBooster
   21  from tests.test_robot_state import T, full_cache
   22  from tests.test_sensors import SpyFactory
   23  
   24  APP = Path(__file__).resolve().parents[1] / "app"
   25  GOAL = {"pose": {"frame": "map", "x": 1.0, "y": 2.0, "yaw": 0.5}}
   26  
   27  
   28  def client(feed=None, navigation=None, unitree=None, live=True):
   29      feed = feed if feed is not None else (FakeRosFeed().robot_live() if live else FakeRosFeed())
   30      booster = NavigatingBooster(navigation) if navigation is not None else BoosterT2Adapter()
   31      registry = RobotRegistry([booster, unitree or UnitreeR1Adapter()])
   32      return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed
   33  
   34  
   35  def nav(c, robot="booster_t2") -> NavigationSnapshot:
   36      r = c.get(f"/api/robots/{robot}/navigation")
   37      assert r.status_code == 200, r.text
   38      return NavigationSnapshot.model_validate(r.json())
   39  
   40  
   41  def code(response):
   42      return response.status_code, response.json()["detail"]["code"]
   43  
   44  
   45  # ---- no navigation interface (both robots today) ---------------------------------------------------
   46  
   47  
   48  def test_booster_has_no_navigation_but_shows_its_odometry_pose():
   49      c, feed = client()
   50      feed.cache = full_cache()
   51      with c:
   52          snap = nav(c)
   53      assert (snap.supported, snap.available, snap.state, snap.capability) == (False, False, NavigationState.UNSUPPORTED, "unsupported")
   54      assert snap.pose.state == SensorState.LIVE and snap.pose.values.frame == "odom" and snap.pose.source == T.odometer
   55      assert (snap.pose.values.x, snap.pose.values.y, snap.pose.values.yaw) == (1.0, 2.0, 0.5)
   56      assert "not localization" in snap.pose.reason
   57      for s in (snap.map, snap.localization, snap.path):
   58          assert s.state == SensorState.UNSUPPORTED and s.values is None
   59      assert not snap.commands.goal.supported and not snap.commands.cancel.supported
   60      assert "teleop STOP is not a navigation stop" in snap.commands.cancel.detail
   61  
   62  
   63  def test_stale_odometry_pose_is_stale():
   64      c, feed = client()
   65      feed.cache = full_cache(age_s=5.0)
   66      with c:
   67          snap = nav(c)
   68      assert snap.pose.state == SensorState.STALE and snap.pose.available and snap.pose.freshness.stale
   69  
   70  
   71  def test_no_navigation_commands_and_no_teleop_fallback():
   72      c, feed = client()
   73      with c:
   74          assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED")
   75          for body in (None, {"goal_id": "x"}):
   76              r = c.post("/api/robots/booster_t2/navigation/cancel", json=body) if body else c.post("/api/robots/booster_t2/navigation/cancel")
   77              assert code(r) == (501, "CAPABILITY_UNSUPPORTED")
   78      assert feed.published == []  # navigation STOP never became a teleop STOP
   79  
   80  
   81  def test_unitree_has_no_navigation_and_builds_nothing():
   82      factory = SpyFactory()
   83      c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory))
   84      with c:
   85          snap = nav(c, "unitree_r1")
   86          assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED} and snap.state == NavigationState.UNSUPPORTED
   87          assert code(c.post("/api/robots/unitree_r1/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED")
   88          assert code(c.post("/api/robots/unitree_r1/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED")
   89      assert factory.calls == 0 and feed.published == []
   90  
   91  
   92  # ---- with a navigation interface (adapter double) -----------------------------------------------
   93  
   94  
   95  def test_valid_simulated_pose_map_and_goal_state():
   96      fake = FakeNavigationPath()
   97      c, _ = client(navigation=fake)
   98      with c:
   99          snap = nav(c)
  100          assert snap.supported and snap.available and snap.state == NavigationState.IDLE and snap.origin == SensorOrigin.MOCK
  101          assert snap.pose.values.frame == "map" and snap.map.state == SensorState.LIVE and snap.path.state == SensorState.NO_DATA
  102          r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate", "request_id": "web-1"})
  103          assert r.status_code == 200 and r.json()["state"] == "ACCEPTED" and r.json()["robot_id"] == "booster_t2"
  104          snap = nav(c)
  105      assert snap.state == NavigationState.ACTIVE and snap.goal.request_id == "web-1" and snap.path.values.waypoints == 5
  106  
  107  
  108  def test_map_unavailable_and_stale_pose_from_the_interface():
  109      c, _ = client(navigation=FakeNavigationPath(map_state=SensorState.UNAVAILABLE, pose_age_s=3.0))
  110      with c:
  111          snap = nav(c)
  112      assert snap.map.state == SensorState.UNAVAILABLE and snap.map.values is None and snap.map.reason
  113      assert snap.pose.state == SensorState.STALE and snap.pose.freshness.stale
  114  
  115  
  116  def test_active_is_never_a_command_target():
  117      fake = FakeNavigationPath()
  118      c, _ = client(navigation=fake)
  119      with c:
  120          assert c.get("/api/robots/active/navigation").json()["robot_id"] == "booster_t2"  # reads may use it
  121          assert code(c.post("/api/robots/active/navigation/goal", json=GOAL)) == (400, "EXPLICIT_ROBOT_REQUIRED")
  122          assert code(c.post("/api/robots/active/navigation/cancel")) == (400, "EXPLICIT_ROBOT_REQUIRED")
  123      assert fake.goals == [] and fake.cancels == []
  124  
  125  
  126  @pytest.mark.parametrize("body", [{"pose": {"frame": "map", "x": "nan", "y": 0}}, {"pose": {"frame": "", "x": 0, "y": 0}},
  127                                    {"pose": {"frame": "map", "x": 0}}, {**GOAL, "robot_id": "unitree_r1"}, {**GOAL, "mode": "teleop"}])
  128  def test_invalid_goals_are_refused(body):
  129      fake = FakeNavigationPath()
  130      c, _ = client(navigation=fake)
  131      with c:
  132          assert c.post("/api/robots/booster_t2/navigation/goal", json=body).status_code == 422
  133      assert fake.goals == []
  134  
  135  
  136  def test_offline_robot_movement_goal_blocked_software_allowed():
  137      fake = FakeNavigationPath()
  138      c, _ = client(navigation=fake, live=False)  # robot sends nothing: OFFLINE
  139      with c:
  140          r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"})
  141          assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline"
  142          assert c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "dry_run"}).status_code == 200  # software kind
  143          assert c.post("/api/robots/booster_t2/navigation/cancel").status_code == 200  # stop kind: any link state (Stage 21)
  144      assert [g.mode.value for g in fake.goals if g.state.value != "CANCELED"] == ["dry_run"]
  145  
  146  
  147  def test_physical_navigation_is_refused_by_the_physical_policy():
  148      fake = FakeNavigationPath(modes=["dry_run", "simulate", "physical"])
  149      c, _ = client(navigation=fake)
  150      with c:
  151          r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"})
  152      assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "physical_execution_disabled"
  153      assert "hardware_accepted" in r.json()["detail"]["details"]["missing"]
  154      assert fake.goals == []
  155  
  156  
  157  def test_simulation_only_when_the_robot_offers_a_software_path():
  158      fake = FakeNavigationPath(modes=["dry_run"])
  159      c, _ = client(navigation=fake)
  160      with c:
  161          r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"})
  162          assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered"
  163          ok = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)
  164      assert ok.json()["state"] == "VALIDATED" and ok.json()["backend"] == "validation" and len(fake.goals) == 1
  165  
  166  
  167  def test_navigation_stop_is_capability_aware_and_never_teleop():
  168      fake = FakeNavigationPath(can_cancel=False)
  169      c, feed = client(navigation=fake)
  170      with c:
  171          c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"})
  172          assert code(c.post("/api/robots/booster_t2/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED")
  173      assert fake.cancels == [] and feed.published == []
  174  
  175      fake = FakeNavigationPath()
  176      c, feed = client(navigation=fake)
  177      with c:
  178          goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json()
  179          r = c.post("/api/robots/booster_t2/navigation/cancel", json={"goal_id": goal["goal_id"]})
  180      assert r.json()["state"] == "CANCELED" and fake.cancels == [goal["goal_id"]] and feed.published == []
  181  
  182  
  183  # ---- cross-robot isolation --------------------------------------------------------------------------
  184  
  185  
  186  def test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot():
  187      fake = FakeNavigationPath()
  188      c, _ = client(navigation=fake, unitree=None)
  189      with c:
  190          goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json()
  191          assert c.post("/api/robots/active/unitree_r1").status_code == 200
  192          assert fake.cancels == []  # switching sends no implicit cancel
  193          assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH")
  194          unitree = nav(c, "active")
  195          booster = nav(c, "booster_t2")
  196      assert unitree.robot_id == "unitree_r1" and unitree.goal is None and unitree.pose.values is None
  197      assert booster.goal.goal_id == goal["goal_id"] and booster.goal.robot_id == "booster_t2"
  198      assert "booster" not in json.dumps(unitree.model_dump(mode="json")).replace("booster_t2", "")  # no Booster data on Unitree
  199  
  200  
  201  def test_a_result_naming_another_robot_is_refused():
  202      fake = FakeNavigationPath()
  203      fake.report_robot = "unitree_r1"
  204      c, _ = client(navigation=fake)
  205      with c:
  206          r = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)
  207      assert code(r) == (503, "CAPABILITY_UNAVAILABLE")
  208  
  209  
  210  # ---- architecture ---------------------------------------------------------------------------------
  211  
  212  
  213  def imported(path: Path) -> set[str]:
  214      tree = ast.parse(path.read_text(encoding="utf-8"))
  215      return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
  216          a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
  217      }
  218  
  219  
  220  @pytest.mark.parametrize("module", ["models/navigation.py", "robots/navigation.py", "services/navigation_service.py"])
  221  def test_common_navigation_code_is_robot_neutral_and_has_no_teleop(module):
  222      names = imported(APP / module)
  223      assert not {n for n in names if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "nav2", "unitree"))}
  224      assert "teleop" not in (APP / module).read_text().replace("teleop STOP", "").lower().replace("not the teleop", "")
  225  
  226  
  227  def test_service_runs_the_guard_and_physical_policy_before_the_path():
  228      tree = ast.parse((APP / "services/navigation_service.py").read_text())
  229      for name, first, then in (("goal", "ensure_command_target", "goal"), ("cancel", "ensure_command_target", "cancel")):
  230          fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)
  231          calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call)]
  232          line = lambda attr: min(c.lineno for c in calls if (getattr(c.func, "attr", None) or getattr(c.func, "id", None)) == attr)  # noqa: E731
  233          assert line(first) < max(c.lineno for c in calls if getattr(c.func, "attr", None) == then and ast.unparse(c.func).startswith("path."))
  234      goal = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "goal"))
  235      assert "self._physical.require(" in goal and "command_kind(body.mode)" in goal
  236      cancel = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "cancel"))
  237      assert "CommandKind.STOP" in cancel
  238  
  239  
  240  def test_no_navigation_controller_in_the_dashboard():
  241      words = ("planner", "path_follow", "local_planner", "slam", "pure_pursuit", "pid", "cmd_vel", "velocity_controller")
  242      for module in ("models/navigation.py", "robots/navigation.py", "services/navigation_service.py", "robots/booster_t2/navigation.py"):
  243          tree = ast.parse((APP / module).read_text())
  244          defined = {n.name.lower() for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
  245          assert not {d for d in defined if any(w in d for w in words)}, module
  246          calls = {getattr(n.func, "attr", "") for n in ast.walk(tree) if isinstance(n, ast.Call)}
  247          assert not calls & {"cmd_vel", "publish_cmd_vel", "stop", "execute_command", "set_velocity", "move"}, module
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 26: robot-neutral navigation state, robot-scoped commands through the Stage 21/22 guards.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.navigation import NavigationSnapshot, NavigationState | Python import | from app.models.navigation import NavigationSnapshot, NavigationState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.sensors import SensorOrigin, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from tests.conftest import LOCAL, FakeRosFeed | Python import | from tests.conftest import LOCAL, FakeRosFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.navigation_fakes import FakeNavigationPath, NavigatingBooster | Python import | from tests.navigation_fakes import FakeNavigationPath, NavigatingBooster | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from tests.test_robot_state import T, full_cache | Python import | from tests.test_robot_state import T, full_cache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 25 | GOAL = {"pose": {"frame": "map", "x": 1.0, "y": 2.0, "yaw": 0.5}} | Assignment / annotation | Updates GOAL from {'pose': {'frame': 'map', 'x': 1.0, 'y': 2.0, 'yaw': 0.5}}. | Evaluated in module / file scope; state changes may affect later calls. | GOAL |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def client(feed=None, navigation=None, unitree=None, live=True): | Function definition | Binds client with arguments feed=None, navigation=None, unitree=None, live=True . | Defines the callable during module or class initialization; body runs on invocation. | client |
| 29 | feed = feed if feed is not None else (FakeRosFeed().robot_live() if live else FakeRosFeed()) | Assignment / annotation | Updates feed from feed if feed is not None else FakeRosFeed().robot_live() if live else FakeRosFeed(). | Evaluated in client; state changes may affect later calls. | feed |
| 30 | booster = NavigatingBooster(navigation) if navigation is not None else BoosterT2Adapter() | Assignment / annotation | Updates booster from NavigatingBooster(navigation) if navigation is not None else BoosterT2Adapter(). | Evaluated in client; state changes may affect later calls. | booster |
| 31 | registry = RobotRegistry([booster, unitree or UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from RobotRegistry([booster, unitree or UnitreeR1Adapter()]). | Evaluated in client; state changes may affect later calls. | registry |
| 32 | return TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed | Return | Exits with (TestClient(create_app(Settings(mock_mode=False), feed=feed, run_background=False, registry=registry), **LOCAL), feed). | Control and any result return to the caller. | Caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def nav(c, robot="booster_t2") -&gt; NavigationSnapshot: | Function definition | Binds nav with arguments c, robot='booster_t2' . | Defines the callable during module or class initialization; body runs on invocation. | nav |
| 36 | r = c.get(f"/api/robots/{robot}/navigation") | Assignment / annotation | Updates r from c.get(f'/api/robots/{robot}/navigation'). | Evaluated in nav; state changes may affect later calls. | r |
| 37 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 38 | return NavigationSnapshot.model_validate(r.json()) | Return | Exits with NavigationSnapshot.model_validate(r.json()). | Control and any result return to the caller. | Caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def code(response): | Function definition | Binds code with arguments response . | Defines the callable during module or class initialization; body runs on invocation. | code |
| 42 | return response.status_code, response.json()["detail"]["code"] | Return | Exits with (response.status_code, response.json()['detail']['code']). | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | # ---- no navigation interface (both robots today) --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def test_booster_has_no_navigation_but_shows_its_odometry_pose(): | Function definition | Binds test_booster_has_no_navigation_but_shows_its_odometry_pose with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_has_no_navigation_but_shows_its_odometry_pose |
| 49 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_booster_has_no_navigation_but_shows_its_odometry_pose; state changes may affect later calls. | (c, feed) |
| 50 | feed.cache = full_cache() | Assignment / annotation | Updates feed.cache from full_cache(). | Evaluated in test_booster_has_no_navigation_but_shows_its_odometry_pose; state changes may affect later calls. | feed.cache |
| 51 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 52 | snap = nav(c) | Assignment / annotation | Updates snap from nav(c). | Evaluated in test_booster_has_no_navigation_but_shows_its_odometry_pose; state changes may affect later calls. | snap |
| 53 | assert (snap.supported, snap.available, snap.state, snap.capability) == (False, False, NavigationState.UNSUPPORTED, "unsupported") | Assertion | Checks (snap.supported, snap.available, snap.state, snap.capability) == (False, False, NavigationState.UNSUPPORTED, 'unsupported'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 54 | assert snap.pose.state == SensorState.LIVE and snap.pose.values.frame == "odom" and snap.pose.source == T.odometer | Assertion | Checks snap.pose.state == SensorState.LIVE and snap.pose.values.frame == 'odom' and (snap.pose.source == T.odometer). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 55 | assert (snap.pose.values.x, snap.pose.values.y, snap.pose.values.yaw) == (1.0, 2.0, 0.5) | Assertion | Checks (snap.pose.values.x, snap.pose.values.y, snap.pose.values.yaw) == (1.0, 2.0, 0.5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | assert "not localization" in snap.pose.reason | Assertion | Checks 'not localization' in snap.pose.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | for s in (snap.map, snap.localization, snap.path): | Iteration | Binds s for members of (snap.map, snap.localization, snap.path). | Repeats the enclosed operations in test_booster_has_no_navigation_but_shows_its_odometry_pose. | Loop body |
| 58 | assert s.state == SensorState.UNSUPPORTED and s.values is None | Assertion | Checks s.state == SensorState.UNSUPPORTED and s.values is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 59 | assert not snap.commands.goal.supported and not snap.commands.cancel.supported | Assertion | Checks not snap.commands.goal.supported and (not snap.commands.cancel.supported). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 60 | assert "teleop STOP is not a navigation stop" in snap.commands.cancel.detail | Assertion | Checks 'teleop STOP is not a navigation stop' in snap.commands.cancel.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def test_stale_odometry_pose_is_stale(): | Function definition | Binds test_stale_odometry_pose_is_stale with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_odometry_pose_is_stale |
| 64 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_stale_odometry_pose_is_stale; state changes may affect later calls. | (c, feed) |
| 65 | feed.cache = full_cache(age_s=5.0) | Assignment / annotation | Updates feed.cache from full_cache(age_s=5.0). | Evaluated in test_stale_odometry_pose_is_stale; state changes may affect later calls. | feed.cache |
| 66 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 67 | snap = nav(c) | Assignment / annotation | Updates snap from nav(c). | Evaluated in test_stale_odometry_pose_is_stale; state changes may affect later calls. | snap |
| 68 | assert snap.pose.state == SensorState.STALE and snap.pose.available and snap.pose.freshness.stale | Assertion | Checks snap.pose.state == SensorState.STALE and snap.pose.available and snap.pose.freshness.stale. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def test_no_navigation_commands_and_no_teleop_fallback(): | Function definition | Binds test_no_navigation_commands_and_no_teleop_fallback with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_navigation_commands_and_no_teleop_fallback |
| 72 | c, feed = client() | Assignment / annotation | Updates (c, feed) from client(). | Evaluated in test_no_navigation_commands_and_no_teleop_fallback; state changes may affect later calls. | (c, feed) |
| 73 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 74 | assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(c.post('/api/robots/booster_t2/navigation/goal', json=GOAL)) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 | for body in (None, {"goal_id": "x"}): | Iteration | Binds body for members of (None, {'goal_id': 'x'}). | Repeats the enclosed operations in test_no_navigation_commands_and_no_teleop_fallback. | Loop body |
| 76 | r = c.post("/api/robots/booster_t2/navigation/cancel", json=body) if body else c.post("/api/robots/booster_t2/navigation/cancel") | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/cancel', json=body) if body else c.post('/api/robots/booster_t2/navigation/cancel'). | Evaluated in test_no_navigation_commands_and_no_teleop_fallback; state changes may affect later calls. | r |
| 77 | assert code(r) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(r) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 78 | assert feed.published == []  # navigation STOP never became a teleop STOP | Assertion | Checks feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def test_unitree_has_no_navigation_and_builds_nothing(): | Function definition | Binds test_unitree_has_no_navigation_and_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_has_no_navigation_and_builds_nothing |
| 82 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_has_no_navigation_and_builds_nothing; state changes may affect later calls. | factory |
| 83 | c, feed = client(unitree=UnitreeR1Adapter(runtime_factory=factory)) | Assignment / annotation | Updates (c, feed) from client(unitree=UnitreeR1Adapter(runtime_factory=factory)). | Evaluated in test_unitree_has_no_navigation_and_builds_nothing; state changes may affect later calls. | (c, feed) |
| 84 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 85 | snap = nav(c, "unitree_r1") | Assignment / annotation | Updates snap from nav(c, 'unitree_r1'). | Evaluated in test_unitree_has_no_navigation_and_builds_nothing; state changes may affect later calls. | snap |
| 86 | assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED} and snap.state == NavigationState.UNSUPPORTED | Assertion | Checks {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED} and snap.state == NavigationState.UNSUPPORTED. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 87 | assert code(c.post("/api/robots/unitree_r1/navigation/goal", json=GOAL)) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(c.post('/api/robots/unitree_r1/navigation/goal', json=GOAL)) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 88 | assert code(c.post("/api/robots/unitree_r1/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(c.post('/api/robots/unitree_r1/navigation/cancel')) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 89 | assert factory.calls == 0 and feed.published == [] | Assertion | Checks factory.calls == 0 and feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | # ---- with a navigation interface (adapter double) ----------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def test_valid_simulated_pose_map_and_goal_state(): | Function definition | Binds test_valid_simulated_pose_map_and_goal_state with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_valid_simulated_pose_map_and_goal_state |
| 96 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_valid_simulated_pose_map_and_goal_state; state changes may affect later calls. | fake |
| 97 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_valid_simulated_pose_map_and_goal_state; state changes may affect later calls. | (c, _) |
| 98 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 99 | snap = nav(c) | Assignment / annotation | Updates snap from nav(c). | Evaluated in test_valid_simulated_pose_map_and_goal_state; state changes may affect later calls. | snap |
| 100 | assert snap.supported and snap.available and snap.state == NavigationState.IDLE and snap.origin == SensorOrigin.MOCK | Assertion | Checks snap.supported and snap.available and (snap.state == NavigationState.IDLE) and (snap.origin == SensorOrigin.MOCK). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | assert snap.pose.values.frame == "map" and snap.map.state == SensorState.LIVE and snap.path.state == SensorState.NO_DATA | Assertion | Checks snap.pose.values.frame == 'map' and snap.map.state == SensorState.LIVE and (snap.path.state == SensorState.NO_DATA). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 102 | r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate", "request_id": "web-1"}) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'simulate', 'request_id': 'web-1'}). | Evaluated in test_valid_simulated_pose_map_and_goal_state; state changes may affect later calls. | r |
| 103 | assert r.status_code == 200 and r.json()["state"] == "ACCEPTED" and r.json()["robot_id"] == "booster_t2" | Assertion | Checks r.status_code == 200 and r.json()['state'] == 'ACCEPTED' and (r.json()['robot_id'] == 'booster_t2'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 | snap = nav(c) | Assignment / annotation | Updates snap from nav(c). | Evaluated in test_valid_simulated_pose_map_and_goal_state; state changes may affect later calls. | snap |
| 105 | assert snap.state == NavigationState.ACTIVE and snap.goal.request_id == "web-1" and snap.path.values.waypoints == 5 | Assertion | Checks snap.state == NavigationState.ACTIVE and snap.goal.request_id == 'web-1' and (snap.path.values.waypoints == 5). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def test_map_unavailable_and_stale_pose_from_the_interface(): | Function definition | Binds test_map_unavailable_and_stale_pose_from_the_interface with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_map_unavailable_and_stale_pose_from_the_interface |
| 109 | c, _ = client(navigation=FakeNavigationPath(map_state=SensorState.UNAVAILABLE, pose_age_s=3.0)) | Assignment / annotation | Updates (c, _) from client(navigation=FakeNavigationPath(map_state=SensorState.UNAVAILABLE, pose_age_s=3.0)). | Evaluated in test_map_unavailable_and_stale_pose_from_the_interface; state changes may affect later calls. | (c, _) |
| 110 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 111 | snap = nav(c) | Assignment / annotation | Updates snap from nav(c). | Evaluated in test_map_unavailable_and_stale_pose_from_the_interface; state changes may affect later calls. | snap |
| 112 | assert snap.map.state == SensorState.UNAVAILABLE and snap.map.values is None and snap.map.reason | Assertion | Checks snap.map.state == SensorState.UNAVAILABLE and snap.map.values is None and snap.map.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 113 | assert snap.pose.state == SensorState.STALE and snap.pose.freshness.stale | Assertion | Checks snap.pose.state == SensorState.STALE and snap.pose.freshness.stale. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def test_active_is_never_a_command_target(): | Function definition | Binds test_active_is_never_a_command_target with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_active_is_never_a_command_target |
| 117 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_active_is_never_a_command_target; state changes may affect later calls. | fake |
| 118 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_active_is_never_a_command_target; state changes may affect later calls. | (c, _) |
| 119 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 120 | assert c.get("/api/robots/active/navigation").json()["robot_id"] == "booster_t2"  # reads may use it | Assertion | Checks c.get('/api/robots/active/navigation').json()['robot_id'] == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 121 | assert code(c.post("/api/robots/active/navigation/goal", json=GOAL)) == (400, "EXPLICIT_ROBOT_REQUIRED") | Assertion | Checks code(c.post('/api/robots/active/navigation/goal', json=GOAL)) == (400, 'EXPLICIT_ROBOT_REQUIRED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 122 | assert code(c.post("/api/robots/active/navigation/cancel")) == (400, "EXPLICIT_ROBOT_REQUIRED") | Assertion | Checks code(c.post('/api/robots/active/navigation/cancel')) == (400, 'EXPLICIT_ROBOT_REQUIRED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 123 | assert fake.goals == [] and fake.cancels == [] | Assertion | Checks fake.goals == [] and fake.cancels == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | @pytest.mark.parametrize("body", [{"pose": {"frame": "map", "x": "nan", "y": 0}}, {"pose": {"frame": "", "x": 0, "y": 0}}, | Function or method call | Applies pytest.mark.parametrize to 'body', [{'pose': {'frame': 'map', 'x': 'nan', 'y': 0}}, {'pose': {'frame': '', 'x': 0, 'y': 0}}, {'pose': {'frame': 'map', 'x': 0}}, {**GOAL, '…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 127 | {"pose": {"frame": "map", "x": 0}}, {**GOAL, "robot_id": "unitree_r1"}, {**GOAL, "mode": "teleop"}]) | Statement / continuation | Contributes {"pose": {"frame": "map", "x": 0}}, {**GOAL, "robot_id": "unitree_r1"}, {**GOAL, "mode": "teleop"}]) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | def test_invalid_goals_are_refused(body): | Function definition | Binds test_invalid_goals_are_refused with arguments body . | Defines the callable during module or class initialization; body runs on invocation. | test_invalid_goals_are_refused |
| 129 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_invalid_goals_are_refused; state changes may affect later calls. | fake |
| 130 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_invalid_goals_are_refused; state changes may affect later calls. | (c, _) |
| 131 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 132 | assert c.post("/api/robots/booster_t2/navigation/goal", json=body).status_code == 422 | Assertion | Checks c.post('/api/robots/booster_t2/navigation/goal', json=body).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | assert fake.goals == [] | Assertion | Checks fake.goals == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def test_offline_robot_movement_goal_blocked_software_allowed(): | Function definition | Binds test_offline_robot_movement_goal_blocked_software_allowed with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_offline_robot_movement_goal_blocked_software_allowed |
| 137 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_offline_robot_movement_goal_blocked_software_allowed; state changes may affect later calls. | fake |
| 138 | c, _ = client(navigation=fake, live=False)  # robot sends nothing: OFFLINE | Assignment / annotation | Updates (c, _) from client(navigation=fake, live=False). | Evaluated in test_offline_robot_movement_goal_blocked_software_allowed; state changes may affect later calls. | (c, _) |
| 139 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 140 | r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"}) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'physical'}). | Evaluated in test_offline_robot_movement_goal_blocked_software_allowed; state changes may affect later calls. | r |
| 141 | assert code(r) == (503, "RUNTIME_UNAVAILABLE") and r.json()["detail"]["details"]["reason"] == "robot_offline" | Assertion | Checks code(r) == (503, 'RUNTIME_UNAVAILABLE') and r.json()['detail']['details']['reason'] == 'robot_offline'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 142 | assert c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "dry_run"}).status_code == 200  # software kind | Assertion | Checks c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'dry_run'}).status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 143 | assert c.post("/api/robots/booster_t2/navigation/cancel").status_code == 200  # stop kind: any link state (Stage 21) | Assertion | Checks c.post('/api/robots/booster_t2/navigation/cancel').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 144 | assert [g.mode.value for g in fake.goals if g.state.value != "CANCELED"] == ["dry_run"] | Assertion | Checks [g.mode.value for g in fake.goals if g.state.value != 'CANCELED'] == ['dry_run']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def test_physical_navigation_is_refused_by_the_physical_policy(): | Function definition | Binds test_physical_navigation_is_refused_by_the_physical_policy with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_physical_navigation_is_refused_by_the_physical_policy |
| 148 | fake = FakeNavigationPath(modes=["dry_run", "simulate", "physical"]) | Assignment / annotation | Updates fake from FakeNavigationPath(modes=['dry_run', 'simulate', 'physical']). | Evaluated in test_physical_navigation_is_refused_by_the_physical_policy; state changes may affect later calls. | fake |
| 149 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_physical_navigation_is_refused_by_the_physical_policy; state changes may affect later calls. | (c, _) |
| 150 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 151 | r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "physical"}) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'physical'}). | Evaluated in test_physical_navigation_is_refused_by_the_physical_policy; state changes may affect later calls. | r |
| 152 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "physical_execution_disabled" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['reason'] == 'physical_execution_disabled'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 153 | assert "hardware_accepted" in r.json()["detail"]["details"]["missing"] | Assertion | Checks 'hardware_accepted' in r.json()['detail']['details']['missing']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 | assert fake.goals == [] | Assertion | Checks fake.goals == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | def test_simulation_only_when_the_robot_offers_a_software_path(): | Function definition | Binds test_simulation_only_when_the_robot_offers_a_software_path with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_simulation_only_when_the_robot_offers_a_software_path |
| 158 | fake = FakeNavigationPath(modes=["dry_run"]) | Assignment / annotation | Updates fake from FakeNavigationPath(modes=['dry_run']). | Evaluated in test_simulation_only_when_the_robot_offers_a_software_path; state changes may affect later calls. | fake |
| 159 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_simulation_only_when_the_robot_offers_a_software_path; state changes may affect later calls. | (c, _) |
| 160 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 161 | r = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'simulate'}). | Evaluated in test_simulation_only_when_the_robot_offers_a_software_path; state changes may affect later calls. | r |
| 162 | assert code(r) == (409, "COMMAND_DISABLED") and r.json()["detail"]["details"]["reason"] == "mode_not_offered" | Assertion | Checks code(r) == (409, 'COMMAND_DISABLED') and r.json()['detail']['details']['reason'] == 'mode_not_offered'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 163 | ok = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL) | Assignment / annotation | Updates ok from c.post('/api/robots/booster_t2/navigation/goal', json=GOAL). | Evaluated in test_simulation_only_when_the_robot_offers_a_software_path; state changes may affect later calls. | ok |
| 164 | assert ok.json()["state"] == "VALIDATED" and ok.json()["backend"] == "validation" and len(fake.goals) == 1 | Assertion | Checks ok.json()['state'] == 'VALIDATED' and ok.json()['backend'] == 'validation' and (len(fake.goals) == 1). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def test_navigation_stop_is_capability_aware_and_never_teleop(): | Function definition | Binds test_navigation_stop_is_capability_aware_and_never_teleop with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_navigation_stop_is_capability_aware_and_never_teleop |
| 168 | fake = FakeNavigationPath(can_cancel=False) | Assignment / annotation | Updates fake from FakeNavigationPath(can_cancel=False). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | fake |
| 169 | c, feed = client(navigation=fake) | Assignment / annotation | Updates (c, feed) from client(navigation=fake). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | (c, feed) |
| 170 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 171 | c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}) | Function or method call | Applies c.post to '/api/robots/booster_t2/navigation/goal'. | Runs when test_navigation_stop_is_capability_aware_and_never_teleop reaches the expression. | c.post |
| 172 | assert code(c.post("/api/robots/booster_t2/navigation/cancel")) == (501, "CAPABILITY_UNSUPPORTED") | Assertion | Checks code(c.post('/api/robots/booster_t2/navigation/cancel')) == (501, 'CAPABILITY_UNSUPPORTED'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 | assert fake.cancels == [] and feed.published == [] | Assertion | Checks fake.cancels == [] and feed.published == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | fake |
| 176 | c, feed = client(navigation=fake) | Assignment / annotation | Updates (c, feed) from client(navigation=fake). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | (c, feed) |
| 177 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 178 | goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json() | Assignment / annotation | Updates goal from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'simulate'}).json(). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | goal |
| 179 | r = c.post("/api/robots/booster_t2/navigation/cancel", json={"goal_id": goal["goal_id"]}) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/cancel', json={'goal_id': goal['goal_id']}). | Evaluated in test_navigation_stop_is_capability_aware_and_never_teleop; state changes may affect later calls. | r |
| 180 | assert r.json()["state"] == "CANCELED" and fake.cancels == [goal["goal_id"]] and feed.published == [] | Assertion | Checks r.json()['state'] == 'CANCELED' and fake.cancels == [goal['goal_id']] and (feed.published == []). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | # ---- cross-robot isolation -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot(): | Function definition | Binds test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot |
| 187 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot; state changes may affect later calls. | fake |
| 188 | c, _ = client(navigation=fake, unitree=None) | Assignment / annotation | Updates (c, _) from client(navigation=fake, unitree=None). | Evaluated in test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot; state changes may affect later calls. | (c, _) |
| 189 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 190 | goal = c.post("/api/robots/booster_t2/navigation/goal", json={**GOAL, "mode": "simulate"}).json() | Assignment / annotation | Updates goal from c.post('/api/robots/booster_t2/navigation/goal', json={**GOAL, 'mode': 'simulate'}).json(). | Evaluated in test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot; state changes may affect later calls. | goal |
| 191 | assert c.post("/api/robots/active/unitree_r1").status_code == 200 | Assertion | Checks c.post('/api/robots/active/unitree_r1').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert fake.cancels == []  # switching sends no implicit cancel | Assertion | Checks fake.cancels == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 | assert code(c.post("/api/robots/booster_t2/navigation/goal", json=GOAL)) == (409, "ROBOT_COMMAND_TARGET_MISMATCH") | Assertion | Checks code(c.post('/api/robots/booster_t2/navigation/goal', json=GOAL)) == (409, 'ROBOT_COMMAND_TARGET_MISMATCH'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 194 | unitree = nav(c, "active") | Assignment / annotation | Updates unitree from nav(c, 'active'). | Evaluated in test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot; state changes may affect later calls. | unitree |
| 195 | booster = nav(c, "booster_t2") | Assignment / annotation | Updates booster from nav(c, 'booster_t2'). | Evaluated in test_goal_for_a_robot_that_is_not_active_is_refused_and_bound_to_its_robot; state changes may affect later calls. | booster |
| 196 | assert unitree.robot_id == "unitree_r1" and unitree.goal is None and unitree.pose.values is None | Assertion | Checks unitree.robot_id == 'unitree_r1' and unitree.goal is None and (unitree.pose.values is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 197 | assert booster.goal.goal_id == goal["goal_id"] and booster.goal.robot_id == "booster_t2" | Assertion | Checks booster.goal.goal_id == goal['goal_id'] and booster.goal.robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 198 | assert "booster" not in json.dumps(unitree.model_dump(mode="json")).replace("booster_t2", "")  # no Booster data on Unitree | Assertion | Checks 'booster' not in json.dumps(unitree.model_dump(mode='json')).replace('booster_t2', ''). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | def test_a_result_naming_another_robot_is_refused(): | Function definition | Binds test_a_result_naming_another_robot_is_refused with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_result_naming_another_robot_is_refused |
| 202 | fake = FakeNavigationPath() | Assignment / annotation | Updates fake from FakeNavigationPath(). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | fake |
| 203 | fake.report_robot = "unitree_r1" | Assignment / annotation | Updates fake.report_robot from 'unitree_r1'. | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | fake.report_robot |
| 204 | c, _ = client(navigation=fake) | Assignment / annotation | Updates (c, _) from client(navigation=fake). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | (c, _) |
| 205 | with c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 206 | r = c.post("/api/robots/booster_t2/navigation/goal", json=GOAL) | Assignment / annotation | Updates r from c.post('/api/robots/booster_t2/navigation/goal', json=GOAL). | Evaluated in test_a_result_naming_another_robot_is_refused; state changes may affect later calls. | r |
| 207 | assert code(r) == (503, "CAPABILITY_UNAVAILABLE") | Assertion | Checks code(r) == (503, 'CAPABILITY_UNAVAILABLE'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | # ---- architecture --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | def imported(path: Path) -&gt; set[str]: | Function definition | Binds imported with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | imported |
| 214 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in imported. | path.read_text |
| 215 | return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| { | Return | Exits with {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) …. | Control and any result return to the caller. | Caller |
| 216 | a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names | Function or method call | Applies ast.walk to tree. | Runs when imported reaches the expression. | ast.walk |
| 217 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | @pytest.mark.parametrize("module", ["models/navigation.py", "robots/navigation.py", "services/navigation_service.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['models/navigation.py', 'robots/navigation.py', 'services/navigation_service.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 221 | def test_common_navigation_code_is_robot_neutral_and_has_no_teleop(module): | Function definition | Binds test_common_navigation_code_is_robot_neutral_and_has_no_teleop with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_common_navigation_code_is_robot_neutral_and_has_no_teleop |
| 222 | names = imported(APP / module) | Assignment / annotation | Updates names from imported(APP / module). | Evaluated in test_common_navigation_code_is_robot_neutral_and_has_no_teleop; state changes may affect later calls. | names |
| 223 | assert not {n for n in names if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "nav2", "unitree"))} | Assertion | Checks not {n for n in names if n.startswith(('app.robots.booster_t2', 'app.robots.unitree_r1', 'rclpy', 'nav2', 'unitree'))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 224 | assert "teleop" not in (APP / module).read_text().replace("teleop STOP", "").lower().replace("not the teleop", "") | API call | Invokes (APP / module).read_text with the resolved arguments. | (APP / module).read_text. Runs in test_common_navigation_code_is_robot_neutral_and_has_no_teleop. | (APP / module).read_text |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | def test_service_runs_the_guard_and_physical_policy_before_the_path(): | Function definition | Binds test_service_runs_the_guard_and_physical_policy_before_the_path with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_service_runs_the_guard_and_physical_policy_before_the_path |
| 228 | tree = ast.parse((APP / "services/navigation_service.py").read_text()) | API call | Invokes (APP / 'services/navigation_service.py').read_text with the resolved arguments. | (APP / 'services/navigation_service.py').read_text. Runs in test_service_runs_the_guard_and_physical_policy_before_the_path. | (APP / 'services/navigation_service.py').read_text |
| 229 | for name, first, then in (("goal", "ensure_command_target", "goal"), ("cancel", "ensure_command_target", "cancel")): | Iteration | Binds (name, first, then) for members of (('goal', 'ensure_command_target', 'goal'), ('cancel', 'ensure_command_target', 'cancel')). | Repeats the enclosed operations in test_service_runs_the_guard_and_physical_policy_before_the_path. | Loop body |
| 230 | fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name) | Assignment / annotation | Updates fn from next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)). | Evaluated in test_service_runs_the_guard_and_physical_policy_before_the_path; state changes may affect later calls. | fn |
| 231 | calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call)] | Assignment / annotation | Updates calls from [n for n in ast.walk(fn) if isinstance(n, ast.Call)]. | Evaluated in test_service_runs_the_guard_and_physical_policy_before_the_path; state changes may affect later calls. | calls |
| 232 | line = lambda attr: min(c.lineno for c in calls if (getattr(c.func, "attr", None) or getattr(c.func, "id", None)) == attr)  # noqa: E731 | Assignment / annotation | Updates line from lambda attr: min((c.lineno for c in calls if (getattr(c.func, 'attr', None) or getattr(c.func, 'id', None)) == attr)). | Evaluated in test_service_runs_the_guard_and_physical_policy_before_the_path; state changes may affect later calls. | line |
| 233 | assert line(first) &lt; max(c.lineno for c in calls if getattr(c.func, "attr", None) == then and ast.unparse(c.func).startswith("path.")) | Assertion | Checks line(first) &lt; max((c.lineno for c in calls if getattr(c.func, 'attr', None) == then and ast.unparse(c.func).startswith('path.'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 234 | goal = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "goal")) | Assignment / annotation | Updates goal from ast.unparse(next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'goal'))). | Evaluated in test_service_runs_the_guard_and_physical_policy_before_the_path; state changes may affect later calls. | goal |
| 235 | assert "self._physical.require(" in goal and "command_kind(body.mode)" in goal | Assertion | Checks 'self._physical.require(' in goal and 'command_kind(body.mode)' in goal. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 236 | cancel = ast.unparse(next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "cancel")) | Assignment / annotation | Updates cancel from ast.unparse(next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == 'cancel'))). | Evaluated in test_service_runs_the_guard_and_physical_policy_before_the_path; state changes may affect later calls. | cancel |
| 237 | assert "CommandKind.STOP" in cancel | Assertion | Checks 'CommandKind.STOP' in cancel. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_no_navigation_controller_in_the_dashboard(): | Function definition | Binds test_no_navigation_controller_in_the_dashboard with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_navigation_controller_in_the_dashboard |
| 241 | words = ("planner", "path_follow", "local_planner", "slam", "pure_pursuit", "pid", "cmd_vel", "velocity_controller") | Assignment / annotation | Updates words from ('planner', 'path_follow', 'local_planner', 'slam', 'pure_pursuit', 'pid', 'cmd_vel', 'velocity_controller'). | Evaluated in test_no_navigation_controller_in_the_dashboard; state changes may affect later calls. | words |
| 242 | for module in ("models/navigation.py", "robots/navigation.py", "services/navigation_service.py", "robots/booster_t2/navigation.py"): | Iteration | Binds module for members of ('models/navigation.py', 'robots/navigation.py', 'services/navigation_service.py', 'robots/booster_t2/navigation.py'). | Repeats the enclosed operations in test_no_navigation_controller_in_the_dashboard. | Loop body |
| 243 | tree = ast.parse((APP / module).read_text()) | API call | Invokes (APP / module).read_text with the resolved arguments. | (APP / module).read_text. Runs in test_no_navigation_controller_in_the_dashboard. | (APP / module).read_text |
| 244 | defined = {n.name.lower() for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))} | Assignment / annotation | Updates defined from {n.name.lower() for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}. | Evaluated in test_no_navigation_controller_in_the_dashboard; state changes may affect later calls. | defined |
| 245 | assert not {d for d in defined if any(w in d for w in words)}, module | Assertion | Checks not {d for d in defined if any((w in d for w in words))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 246 | calls = {getattr(n.func, "attr", "") for n in ast.walk(tree) if isinstance(n, ast.Call)} | Assignment / annotation | Updates calls from {getattr(n.func, 'attr', '') for n in ast.walk(tree) if isinstance(n, ast.Call)}. | Evaluated in test_no_navigation_controller_in_the_dashboard; state changes may affect later calls. | calls |
| 247 | assert not calls & {"cmd_vel", "publish_cmd_vel", "stop", "execute_command", "set_velocity", "move"}, module | Assertion | Checks not calls & {'cmd_vel', 'publish_cmd_vel', 'stop', 'execute_command', 'set_velocity', 'move'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-132b66a7112316"></a>

#### 10.421 Booster_T2/dashboard/backend/tests/test_perception.py

- Package and format — · python · test/development. 199 lines.
- Role Stage 25: robot-neutral perception snapshot, deterministic fixtures, isolation, no perception stack..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575).
- Referenced by No incoming static filename match.
- Definitions read L28, test_booster_has_no_perception_source_and_says_why L43, test_unitree_claims_no_perception L53, test_unitree_perception_read_builds_nothing L60, test_no_detections_is_a_live_empty_answer L69, test_one_detection_keeps_detector_fields_as_extensions L77, test_minimal_detection_needs_only_a_label L86, test_many_detections L92, test_stale_frame_keeps_values_marked_stale L98, test_missing_depth_is_no_data_not_zero L106, test_malformed_frame_is_refused_whole L127, test_nothing_received_is_no_data L137, test_integration_pending_is_the_absence_of_a_source L142, test_a_source_of_another_robot_is_refused L150, test_active_unitree_never_shows_the_booster_frame L155, test_a_snapshot_naming_another_robot_is_refused L161, imported L176, test_common_perception_code_is_robot_neutral L184, test_the_backend_runs_no_perception_stack L188, test_detection_model_requires_no_detector_specific_field L195, Leaky L162, perception_snapshot L163.

**Original source with line numbers**

```python
    1  """Stage 25: robot-neutral perception snapshot, deterministic fixtures, isolation, no perception stack."""
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import json
    7  from pathlib import Path
    8  
    9  import pytest
   10  from fastapi.testclient import TestClient
   11  
   12  from app.config.settings import Settings
   13  from app.main import create_app
   14  from app.models.perception import SECTION_MODELS, PerceptionSnapshot
   15  from app.models.sensors import SensorOrigin, SensorState
   16  from app.robots.booster_t2 import BoosterT2Adapter
   17  from app.robots.perception import MalformedFrame, parse_frame, perception_snapshot
   18  from app.robots.registry import RobotRegistry
   19  from app.robots.unitree_r1 import UnitreeR1Adapter
   20  from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry
   21  from tests.perception_fixtures import STAMP_MS, FixturePerceptionSource, PerceivingBooster, frame, scenario
   22  from tests.test_sensors import SpyFactory
   23  
   24  APP = Path(__file__).resolve().parents[1] / "app"
   25  SECTIONS = tuple(SECTION_MODELS)
   26  
   27  
   28  def read(source=None, registry=None, robot="booster_t2", active=None) -> PerceptionSnapshot:
   29      registry = registry or RobotRegistry([PerceivingBooster(perception_source=source) if source else BoosterT2Adapter(), UnitreeR1Adapter()])
   30      app = create_app(Settings(mock_mode=True), run_background=False, registry=registry)
   31      with TestClient(app, **LOCAL) as c:
   32          if active:
   33              assert c.post(f"/api/robots/active/{active}").status_code == 200
   34          r = c.get(f"/api/robots/{robot}/perception")
   35      assert r.status_code == 200, r.text
   36      assert len(r.content) < 64_000  # small payloads, no high-volume data
   37      return PerceptionSnapshot.model_validate(r.json())
   38  
   39  
   40  # ---- production: no perception source exists --------------------------------------------------
   41  
   42  
   43  def test_booster_has_no_perception_source_and_says_why():
   44      snap = read()
   45      assert snap.origin == SensorOrigin.NONE and snap.capability == "unsupported" and snap.sources == []
   46      for s in snap.sections():
   47          assert s.state == SensorState.NOT_REPORTED and s.values is None and not s.available and s.reason, s.key
   48      assert "VisionClient" in snap.detections.reason and "K1 and T1" in snap.detections.reason
   49      assert "shown on the Teleop page" in snap.camera.reason and "no Booster perception source" in snap.camera.reason
   50      assert snap.camera.devices == ["Head stereo camera", "Waist stereo camera"]
   51  
   52  
   53  def test_unitree_claims_no_perception():
   54      snap = read(robot="unitree_r1")
   55      assert snap.capability == "unsupported" and snap.origin == SensorOrigin.NONE
   56      assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED}
   57      assert all(s.values is None and s.devices == [] for s in snap.sections())
   58  
   59  
   60  def test_unitree_perception_read_builds_nothing():
   61      factory = SpyFactory()
   62      snap = read(registry=RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]), robot="unitree_r1")
   63      assert snap.camera.state == SensorState.UNSUPPORTED and factory.calls == 0
   64  
   65  
   66  # ---- deterministic fixtures (mock, labelled) -----------------------------------------------------
   67  
   68  
   69  def test_no_detections_is_a_live_empty_answer():
   70      snap = read(scenario("no_detections"))
   71      assert snap.origin == SensorOrigin.MOCK and snap.detail.startswith("Mock perception fixture")
   72      assert snap.detections.state == SensorState.LIVE and snap.detections.values.detections == []
   73      assert snap.camera.values.width == 1280 and snap.camera.values.image_available is False
   74      assert snap.segmentation.state == SensorState.NOT_REPORTED and "does not publish" in snap.segmentation.reason
   75  
   76  
   77  def test_one_detection_keeps_detector_fields_as_extensions():
   78      d = read(scenario("one_detection")).detections.values.detections
   79      assert len(d) == 1
   80      one = d[0]
   81      assert (one.label, one.confidence, one.track_id, one.source_camera, one.timestamp) == ("person", 0.5, "1", "head_stereo_left", STAMP_MS)
   82      assert one.bbox.width == 32.0 and one.bbox.unit == "px"
   83      assert one.extensions == {"class_id": 0, "obj_conf": 0.97}  # YOLO-style fields: kept, never required
   84  
   85  
   86  def test_minimal_detection_needs_only_a_label():
   87      parsed = parse_frame({"camera": "c", "detections": [{"label": "box"}]})
   88      det = parsed["detections"].detections[0]
   89      assert det.label == "box" and det.confidence is None and det.bbox is None and det.track_id is None
   90  
   91  
   92  def test_many_detections():
   93      snap = read(scenario("many_detections"))
   94      labels = [d.label for d in snap.detections.values.detections]
   95      assert len(labels) == 24 and set(labels) == {"person", "chair", "bottle"}
   96  
   97  
   98  def test_stale_frame_keeps_values_marked_stale():
   99      snap = read(scenario("stale_frame"))
  100      for key in ("camera", "detections", "depth"):
  101          s = getattr(snap, key)
  102          assert s.state == SensorState.STALE and s.freshness.stale and s.available, key
  103      assert "stale after 1000 ms" in snap.camera.reason
  104  
  105  
  106  def test_missing_depth_is_no_data_not_zero():
  107      snap = read(scenario("missing_depth"))
  108      assert snap.depth.state == SensorState.NO_DATA and snap.depth.values is None and "no depth" in snap.depth.reason
  109      assert snap.detections.state == SensorState.LIVE
  110  
  111  
  112  @pytest.mark.parametrize(
  113      "raw",
  114      [
  115          frame(detections=[{"label": "person", "confidence": 1.7}]),
  116          frame(detections=[{"label": "", "confidence": 0.5}]),
  117          frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": 4}}]),
  118          frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": -1, "height": 2}}]),
  119          frame(detections=[{"label": "a", "confidence": float("nan")}]),
  120          frame(detections={"label": "a"}),
  121          frame(width=-5),
  122          frame(depth={"min_range_m": 5.0, "max_range_m": 1.0}),
  123          {"sequence": 1},  # no camera
  124          ["not", "an", "object"],
  125      ],
  126  )
  127  def test_malformed_frame_is_refused_whole(raw):
  128      with pytest.raises(MalformedFrame):
  129          parse_frame(raw)
  130      snap = read(FixturePerceptionSource(raw=raw))
  131      for key in ("camera", "detections", "depth", "tracked_objects"):
  132          s = getattr(snap, key)
  133          assert s.state == SensorState.ERROR and s.values is None and s.reason.startswith("Malformed frame metadata"), key
  134      assert snap.sources[0].error
  135  
  136  
  137  def test_nothing_received_is_no_data():
  138      snap = read(FixturePerceptionSource(raw=None))
  139      assert snap.camera.state == SensorState.NO_DATA and "Nothing received" in snap.camera.reason
  140  
  141  
  142  def test_integration_pending_is_the_absence_of_a_source():
  143      snap = read()  # no source attached
  144      assert all(s.values is None for s in snap.sections())
  145  
  146  
  147  # ---- isolation -------------------------------------------------------------------------------
  148  
  149  
  150  def test_a_source_of_another_robot_is_refused():
  151      with pytest.raises(ValueError):
  152          perception_snapshot("booster_t2", "test_later", FixturePerceptionSource(raw=frame(), robot_id="unitree_r1"))
  153  
  154  
  155  def test_active_unitree_never_shows_the_booster_frame():
  156      snap = read(scenario("one_detection"), robot="active", active="unitree_r1")
  157      assert snap.robot_id == "unitree_r1" and snap.detections.values is None and snap.camera.values is None
  158      assert "head_stereo_left" not in json.dumps(snap.model_dump(mode="json"))
  159  
  160  
  161  def test_a_snapshot_naming_another_robot_is_refused():
  162      class Leaky(UnitreeR1Adapter):
  163          def perception_snapshot(self):
  164              return BoosterT2Adapter().perception_snapshot()
  165  
  166      app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False,
  167                       registry=FixedActiveRegistry("booster_t2", [BoosterT2Adapter(), Leaky()]))
  168      with TestClient(app, **LOCAL) as c:
  169          r = c.get("/api/robots/unitree_r1/perception")
  170      assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE"
  171  
  172  
  173  # ---- architecture: display only, no perception stack ---------------------------------------------------
  174  
  175  
  176  def imported(path: Path) -> set[str]:
  177      tree = ast.parse(path.read_text(encoding="utf-8"))
  178      return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} | {
  179          a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names
  180      }
  181  
  182  
  183  @pytest.mark.parametrize("module", ["models/perception.py", "robots/perception.py", "services/perception_service.py"])
  184  def test_common_perception_code_is_robot_neutral(module):
  185      assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree", "booster"))}
  186  
  187  
  188  def test_the_backend_runs_no_perception_stack():
  189      stacks = ("cv2", "torch", "ultralytics", "onnxruntime", "tensorflow", "yolo", "mediapipe", "open3d", "numpy")
  190      for path in APP.rglob("*.py"):
  191          bad = {n for n in imported(path) if n.split(".")[0].lower().startswith(stacks)}
  192          assert not bad, (path, bad)
  193  
  194  
  195  def test_detection_model_requires_no_detector_specific_field():
  196      from app.models.perception import Detection
  197  
  198      required = {name for name, f in Detection.model_fields.items() if f.is_required()}
  199      assert required == {"label"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stage 25: robot-neutral perception snapshot, deterministic fixtures, isolation, no perception stack.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from fastapi.testclient import TestClient | Python import | from fastapi.testclient import TestClient | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.main import create_app | Python import | from app.main import create_app | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.perception import SECTION_MODELS, PerceptionSnapshot | Python import | from app.models.perception import SECTION_MODELS, PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.sensors import SensorOrigin, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.perception import MalformedFrame, parse_frame, perception_snapshot | Python import | from app.robots.perception import MalformedFrame, parse_frame, perception_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Python import | from tests.conftest import LOCAL, FakeRosFeed, FixedActiveRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from tests.perception_fixtures import STAMP_MS, FixturePerceptionSource, PerceivingBooster, frame, scenario | Python import | from tests.perception_fixtures import STAMP_MS, FixturePerceptionSource, PerceivingBooster, frame, scenario | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from tests.test_sensors import SpyFactory | Python import | from tests.test_sensors import SpyFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | APP = Path(__file__).resolve().parents[1] / "app" | Assignment / annotation | Updates APP from Path(__file__).resolve().parents[1] / 'app'. | Evaluated in module / file scope; state changes may affect later calls. | APP |
| 25 | SECTIONS = tuple(SECTION_MODELS) | Assignment / annotation | Updates SECTIONS from tuple(SECTION_MODELS). | Evaluated in module / file scope; state changes may affect later calls. | SECTIONS |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def read(source=None, registry=None, robot="booster_t2", active=None) -&gt; PerceptionSnapshot: | Function definition | Binds read with arguments source=None, registry=None, robot='booster_t2', active=None . | Defines the callable during module or class initialization; body runs on invocation. | read |
| 29 | registry = registry or RobotRegistry([PerceivingBooster(perception_source=source) if source else BoosterT2Adapter(), UnitreeR1Adapter()]) | Assignment / annotation | Updates registry from registry or RobotRegistry([PerceivingBooster(perception_source=source) if source else BoosterT2Adapter(), UnitreeR1Adapter()]). | Evaluated in read; state changes may affect later calls. | registry |
| 30 | app = create_app(Settings(mock_mode=True), run_background=False, registry=registry) | Assignment / annotation | Updates app from create_app(Settings(mock_mode=True), run_background=False, registry=registry). | Evaluated in read; state changes may affect later calls. | app |
| 31 | with TestClient(app, **LOCAL) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 32 | if active: | Conditional | Checks active. | Only the matching branch executes in read. | Branch body |
| 33 | assert c.post(f"/api/robots/active/{active}").status_code == 200 | Assertion | Checks c.post(f'/api/robots/active/{active}').status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 34 | r = c.get(f"/api/robots/{robot}/perception") | Assignment / annotation | Updates r from c.get(f'/api/robots/{robot}/perception'). | Evaluated in read; state changes may affect later calls. | r |
| 35 | assert r.status_code == 200, r.text | Assertion | Checks r.status_code == 200. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 36 | assert len(r.content) &lt; 64_000  # small payloads, no high-volume data | Assertion | Checks len(r.content) &lt; 64000. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 37 | return PerceptionSnapshot.model_validate(r.json()) | Return | Exits with PerceptionSnapshot.model_validate(r.json()). | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | # ---- production: no perception source exists -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def test_booster_has_no_perception_source_and_says_why(): | Function definition | Binds test_booster_has_no_perception_source_and_says_why with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_booster_has_no_perception_source_and_says_why |
| 44 | snap = read() | Assignment / annotation | Updates snap from read(). | Evaluated in test_booster_has_no_perception_source_and_says_why; state changes may affect later calls. | snap |
| 45 | assert snap.origin == SensorOrigin.NONE and snap.capability == "unsupported" and snap.sources == [] | Assertion | Checks snap.origin == SensorOrigin.NONE and snap.capability == 'unsupported' and (snap.sources == []). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 46 | for s in snap.sections(): | Iteration | Binds s for members of snap.sections(). | Repeats the enclosed operations in test_booster_has_no_perception_source_and_says_why. | Loop body |
| 47 | assert s.state == SensorState.NOT_REPORTED and s.values is None and not s.available and s.reason, s.key | Assertion | Checks s.state == SensorState.NOT_REPORTED and s.values is None and (not s.available) and s.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | assert "VisionClient" in snap.detections.reason and "K1 and T1" in snap.detections.reason | Assertion | Checks 'VisionClient' in snap.detections.reason and 'K1 and T1' in snap.detections.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 | assert "shown on the Teleop page" in snap.camera.reason and "no Booster perception source" in snap.camera.reason | Assertion | Checks 'shown on the Teleop page' in snap.camera.reason and 'no Booster perception source' in snap.camera.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 50 | assert snap.camera.devices == ["Head stereo camera", "Waist stereo camera"] | Assertion | Checks snap.camera.devices == ['Head stereo camera', 'Waist stereo camera']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def test_unitree_claims_no_perception(): | Function definition | Binds test_unitree_claims_no_perception with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_claims_no_perception |
| 54 | snap = read(robot="unitree_r1") | Assignment / annotation | Updates snap from read(robot='unitree_r1'). | Evaluated in test_unitree_claims_no_perception; state changes may affect later calls. | snap |
| 55 | assert snap.capability == "unsupported" and snap.origin == SensorOrigin.NONE | Assertion | Checks snap.capability == 'unsupported' and snap.origin == SensorOrigin.NONE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 56 | assert {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED} | Assertion | Checks {s.state for s in snap.sections()} == {SensorState.UNSUPPORTED}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 57 | assert all(s.values is None and s.devices == [] for s in snap.sections()) | Assertion | Checks all((s.values is None and s.devices == [] for s in snap.sections())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def test_unitree_perception_read_builds_nothing(): | Function definition | Binds test_unitree_perception_read_builds_nothing with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_unitree_perception_read_builds_nothing |
| 61 | factory = SpyFactory() | Assignment / annotation | Updates factory from SpyFactory(). | Evaluated in test_unitree_perception_read_builds_nothing; state changes may affect later calls. | factory |
| 62 | snap = read(registry=RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]), robot="unitree_r1") | Assignment / annotation | Updates snap from read(registry=RobotRegistry([BoosterT2Adapter(), UnitreeR1Adapter(runtime_factory=factory)]), robot='unitree_r1'). | Evaluated in test_unitree_perception_read_builds_nothing; state changes may affect later calls. | snap |
| 63 | assert snap.camera.state == SensorState.UNSUPPORTED and factory.calls == 0 | Assertion | Checks snap.camera.state == SensorState.UNSUPPORTED and factory.calls == 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # ---- deterministic fixtures (mock, labelled) ----------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def test_no_detections_is_a_live_empty_answer(): | Function definition | Binds test_no_detections_is_a_live_empty_answer with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_no_detections_is_a_live_empty_answer |
| 70 | snap = read(scenario("no_detections")) | Assignment / annotation | Updates snap from read(scenario('no_detections')). | Evaluated in test_no_detections_is_a_live_empty_answer; state changes may affect later calls. | snap |
| 71 | assert snap.origin == SensorOrigin.MOCK and snap.detail.startswith("Mock perception fixture") | Assertion | Checks snap.origin == SensorOrigin.MOCK and snap.detail.startswith('Mock perception fixture'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 | assert snap.detections.state == SensorState.LIVE and snap.detections.values.detections == [] | Assertion | Checks snap.detections.state == SensorState.LIVE and snap.detections.values.detections == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 73 | assert snap.camera.values.width == 1280 and snap.camera.values.image_available is False | Assertion | Checks snap.camera.values.width == 1280 and snap.camera.values.image_available is False. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 74 | assert snap.segmentation.state == SensorState.NOT_REPORTED and "does not publish" in snap.segmentation.reason | Assertion | Checks snap.segmentation.state == SensorState.NOT_REPORTED and 'does not publish' in snap.segmentation.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def test_one_detection_keeps_detector_fields_as_extensions(): | Function definition | Binds test_one_detection_keeps_detector_fields_as_extensions with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_one_detection_keeps_detector_fields_as_extensions |
| 78 | d = read(scenario("one_detection")).detections.values.detections | Assignment / annotation | Updates d from read(scenario('one_detection')).detections.values.detections. | Evaluated in test_one_detection_keeps_detector_fields_as_extensions; state changes may affect later calls. | d |
| 79 | assert len(d) == 1 | Assertion | Checks len(d) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 80 | one = d[0] | Assignment / annotation | Updates one from d[0]. | Evaluated in test_one_detection_keeps_detector_fields_as_extensions; state changes may affect later calls. | one |
| 81 | assert (one.label, one.confidence, one.track_id, one.source_camera, one.timestamp) == ("person", 0.5, "1", "head_stereo_left", STAMP_MS) | Assertion | Checks (one.label, one.confidence, one.track_id, one.source_camera, one.timestamp) == ('person', 0.5, '1', 'head_stereo_left', STAMP_MS). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 82 | assert one.bbox.width == 32.0 and one.bbox.unit == "px" | Assertion | Checks one.bbox.width == 32.0 and one.bbox.unit == 'px'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 83 | assert one.extensions == {"class_id": 0, "obj_conf": 0.97}  # YOLO-style fields: kept, never required | Assertion | Checks one.extensions == {'class_id': 0, 'obj_conf': 0.97}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def test_minimal_detection_needs_only_a_label(): | Function definition | Binds test_minimal_detection_needs_only_a_label with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_minimal_detection_needs_only_a_label |
| 87 | parsed = parse_frame({"camera": "c", "detections": [{"label": "box"}]}) | Assignment / annotation | Updates parsed from parse_frame({'camera': 'c', 'detections': [{'label': 'box'}]}). | Evaluated in test_minimal_detection_needs_only_a_label; state changes may affect later calls. | parsed |
| 88 | det = parsed["detections"].detections[0] | Assignment / annotation | Updates det from parsed['detections'].detections[0]. | Evaluated in test_minimal_detection_needs_only_a_label; state changes may affect later calls. | det |
| 89 | assert det.label == "box" and det.confidence is None and det.bbox is None and det.track_id is None | Assertion | Checks det.label == 'box' and det.confidence is None and (det.bbox is None) and (det.track_id is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def test_many_detections(): | Function definition | Binds test_many_detections with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_many_detections |
| 93 | snap = read(scenario("many_detections")) | Assignment / annotation | Updates snap from read(scenario('many_detections')). | Evaluated in test_many_detections; state changes may affect later calls. | snap |
| 94 | labels = [d.label for d in snap.detections.values.detections] | Assignment / annotation | Updates labels from [d.label for d in snap.detections.values.detections]. | Evaluated in test_many_detections; state changes may affect later calls. | labels |
| 95 | assert len(labels) == 24 and set(labels) == {"person", "chair", "bottle"} | Assertion | Checks len(labels) == 24 and set(labels) == {'person', 'chair', 'bottle'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def test_stale_frame_keeps_values_marked_stale(): | Function definition | Binds test_stale_frame_keeps_values_marked_stale with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_stale_frame_keeps_values_marked_stale |
| 99 | snap = read(scenario("stale_frame")) | Assignment / annotation | Updates snap from read(scenario('stale_frame')). | Evaluated in test_stale_frame_keeps_values_marked_stale; state changes may affect later calls. | snap |
| 100 | for key in ("camera", "detections", "depth"): | Iteration | Binds key for members of ('camera', 'detections', 'depth'). | Repeats the enclosed operations in test_stale_frame_keeps_values_marked_stale. | Loop body |
| 101 | s = getattr(snap, key) | Assignment / annotation | Updates s from getattr(snap, key). | Evaluated in test_stale_frame_keeps_values_marked_stale; state changes may affect later calls. | s |
| 102 | assert s.state == SensorState.STALE and s.freshness.stale and s.available, key | Assertion | Checks s.state == SensorState.STALE and s.freshness.stale and s.available. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 103 | assert "stale after 1000 ms" in snap.camera.reason | Assertion | Checks 'stale after 1000 ms' in snap.camera.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | def test_missing_depth_is_no_data_not_zero(): | Function definition | Binds test_missing_depth_is_no_data_not_zero with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_missing_depth_is_no_data_not_zero |
| 107 | snap = read(scenario("missing_depth")) | Assignment / annotation | Updates snap from read(scenario('missing_depth')). | Evaluated in test_missing_depth_is_no_data_not_zero; state changes may affect later calls. | snap |
| 108 | assert snap.depth.state == SensorState.NO_DATA and snap.depth.values is None and "no depth" in snap.depth.reason | Assertion | Checks snap.depth.state == SensorState.NO_DATA and snap.depth.values is None and ('no depth' in snap.depth.reason). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 109 | assert snap.detections.state == SensorState.LIVE | Assertion | Checks snap.detections.state == SensorState.LIVE. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | @pytest.mark.parametrize( | Function or method call | Applies pytest.mark.parametrize to 'raw', [frame(detections=[{'label': 'person', 'confidence': 1.7}]), frame(detections=[{'label': '', 'confidence': 0.5}]), frame(detections=[{'la…. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 113 | "raw", | Statement / continuation | Contributes "raw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | frame(detections=[{"label": "person", "confidence": 1.7}]), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 116 | frame(detections=[{"label": "", "confidence": 0.5}]), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 117 | frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": 4}}]), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 118 | frame(detections=[{"label": "a", "bbox": {"x": 0, "y": 0, "width": -1, "height": 2}}]), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 119 | frame(detections=[{"label": "a", "confidence": float("nan")}]), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 120 | frame(detections={"label": "a"}), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 121 | frame(width=-5), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 122 | frame(depth={"min_range_m": 5.0, "max_range_m": 1.0}), | Function or method call | Applies frame to the configured arguments. | Runs when module / file scope reaches the expression. | frame |
| 123 | {"sequence": 1},  # no camera | Statement / continuation | Contributes {"sequence": 1}, # no camera to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | ["not", "an", "object"], | Statement / continuation | Contributes ["not", "an", "object"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | def test_malformed_frame_is_refused_whole(raw): | Function definition | Binds test_malformed_frame_is_refused_whole with arguments raw . | Defines the callable during module or class initialization; body runs on invocation. | test_malformed_frame_is_refused_whole |
| 128 | with pytest.raises(MalformedFrame): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 129 | parse_frame(raw) | Function or method call | Applies parse_frame to raw. | Runs when test_malformed_frame_is_refused_whole reaches the expression. | parse_frame |
| 130 | snap = read(FixturePerceptionSource(raw=raw)) | Assignment / annotation | Updates snap from read(FixturePerceptionSource(raw=raw)). | Evaluated in test_malformed_frame_is_refused_whole; state changes may affect later calls. | snap |
| 131 | for key in ("camera", "detections", "depth", "tracked_objects"): | Iteration | Binds key for members of ('camera', 'detections', 'depth', 'tracked_objects'). | Repeats the enclosed operations in test_malformed_frame_is_refused_whole. | Loop body |
| 132 | s = getattr(snap, key) | Assignment / annotation | Updates s from getattr(snap, key). | Evaluated in test_malformed_frame_is_refused_whole; state changes may affect later calls. | s |
| 133 | assert s.state == SensorState.ERROR and s.values is None and s.reason.startswith("Malformed frame metadata"), key | Assertion | Checks s.state == SensorState.ERROR and s.values is None and s.reason.startswith('Malformed frame metadata'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 134 | assert snap.sources[0].error | Assertion | Checks snap.sources[0].error. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def test_nothing_received_is_no_data(): | Function definition | Binds test_nothing_received_is_no_data with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_nothing_received_is_no_data |
| 138 | snap = read(FixturePerceptionSource(raw=None)) | Assignment / annotation | Updates snap from read(FixturePerceptionSource(raw=None)). | Evaluated in test_nothing_received_is_no_data; state changes may affect later calls. | snap |
| 139 | assert snap.camera.state == SensorState.NO_DATA and "Nothing received" in snap.camera.reason | Assertion | Checks snap.camera.state == SensorState.NO_DATA and 'Nothing received' in snap.camera.reason. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def test_integration_pending_is_the_absence_of_a_source(): | Function definition | Binds test_integration_pending_is_the_absence_of_a_source with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_integration_pending_is_the_absence_of_a_source |
| 143 | snap = read()  # no source attached | Assignment / annotation | Updates snap from read(). | Evaluated in test_integration_pending_is_the_absence_of_a_source; state changes may affect later calls. | snap |
| 144 | assert all(s.values is None for s in snap.sections()) | Assertion | Checks all((s.values is None for s in snap.sections())). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | # ---- isolation ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def test_a_source_of_another_robot_is_refused(): | Function definition | Binds test_a_source_of_another_robot_is_refused with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_source_of_another_robot_is_refused |
| 151 | with pytest.raises(ValueError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 152 | perception_snapshot("booster_t2", "test_later", FixturePerceptionSource(raw=frame(), robot_id="unitree_r1")) | Function or method call | Applies perception_snapshot to 'booster_t2', 'test_later', FixturePerceptionSource(raw=frame(), robot_id='unitree_r1'). | Runs when test_a_source_of_another_robot_is_refused reaches the expression. | perception_snapshot |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def test_active_unitree_never_shows_the_booster_frame(): | Function definition | Binds test_active_unitree_never_shows_the_booster_frame with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_active_unitree_never_shows_the_booster_frame |
| 156 | snap = read(scenario("one_detection"), robot="active", active="unitree_r1") | Assignment / annotation | Updates snap from read(scenario('one_detection'), robot='active', active='unitree_r1'). | Evaluated in test_active_unitree_never_shows_the_booster_frame; state changes may affect later calls. | snap |
| 157 | assert snap.robot_id == "unitree_r1" and snap.detections.values is None and snap.camera.values is None | Assertion | Checks snap.robot_id == 'unitree_r1' and snap.detections.values is None and (snap.camera.values is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 158 | assert "head_stereo_left" not in json.dumps(snap.model_dump(mode="json")) | Assertion | Checks 'head_stereo_left' not in json.dumps(snap.model_dump(mode='json')). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def test_a_snapshot_naming_another_robot_is_refused(): | Function definition | Binds test_a_snapshot_naming_another_robot_is_refused with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_a_snapshot_naming_another_robot_is_refused |
| 162 | class Leaky(UnitreeR1Adapter): | Class definition | Binds Leaky with bases UnitreeR1Adapter. | Class body is evaluated when the definition is reached. | Leaky |
| 163 | def perception_snapshot(self): | Function definition | Binds perception_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | perception_snapshot |
| 164 | return BoosterT2Adapter().perception_snapshot() | Return | Exits with BoosterT2Adapter().perception_snapshot(). | Control and any result return to the caller. | Caller |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | app = create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, | Assignment / annotation | Updates app from create_app(Settings(mock_mode=False), feed=FakeRosFeed(), run_background=False, registry=FixedActiveRegistry('booster_t2', [BoosterT2Adapter(), Leaky()])). | Evaluated in test_a_snapshot_naming_another_robot_is_refused; state changes may affect later calls. | app |
| 167 | registry=FixedActiveRegistry("booster_t2", [BoosterT2Adapter(), Leaky()])) | Function or method call | Applies FixedActiveRegistry to 'booster_t2', [BoosterT2Adapter(), Leaky()]. | Runs when test_a_snapshot_naming_another_robot_is_refused reaches the expression. | FixedActiveRegistry |
| 168 | with TestClient(app, **LOCAL) as c: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 169 | r = c.get("/api/robots/unitree_r1/perception") | Assignment / annotation | Updates r from c.get('/api/robots/unitree_r1/perception'). | Evaluated in test_a_snapshot_naming_another_robot_is_refused; state changes may affect later calls. | r |
| 170 | assert r.status_code == 503 and r.json()["detail"]["code"] == "CAPABILITY_UNAVAILABLE" | Assertion | Checks r.status_code == 503 and r.json()['detail']['code'] == 'CAPABILITY_UNAVAILABLE'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | # ---- architecture: display only, no perception stack --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | def imported(path: Path) -&gt; set[str]: | Function definition | Binds imported with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | imported |
| 177 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in imported. | path.read_text |
| 178 | return {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| { | Return | Exits with {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} \| {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) …. | Control and any result return to the caller. | Caller |
| 179 | a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names | Function or method call | Applies ast.walk to tree. | Runs when imported reaches the expression. | ast.walk |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | @pytest.mark.parametrize("module", ["models/perception.py", "robots/perception.py", "services/perception_service.py"]) | Function or method call | Applies pytest.mark.parametrize to 'module', ['models/perception.py', 'robots/perception.py', 'services/perception_service.py']. | Runs when module / file scope reaches the expression. | pytest.mark.parametrize |
| 184 | def test_common_perception_code_is_robot_neutral(module): | Function definition | Binds test_common_perception_code_is_robot_neutral with arguments module . | Defines the callable during module or class initialization; body runs on invocation. | test_common_perception_code_is_robot_neutral |
| 185 | assert not {n for n in imported(APP / module) if n.startswith(("app.robots.booster_t2", "app.robots.unitree_r1", "rclpy", "unitree", "booster"))} | Assertion | Checks not {n for n in imported(APP / module) if n.startswith(('app.robots.booster_t2', 'app.robots.unitree_r1', 'rclpy', 'unitree', 'booster'))}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def test_the_backend_runs_no_perception_stack(): | Function definition | Binds test_the_backend_runs_no_perception_stack with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_backend_runs_no_perception_stack |
| 189 | stacks = ("cv2", "torch", "ultralytics", "onnxruntime", "tensorflow", "yolo", "mediapipe", "open3d", "numpy") | Assignment / annotation | Updates stacks from ('cv2', 'torch', 'ultralytics', 'onnxruntime', 'tensorflow', 'yolo', 'mediapipe', 'open3d', 'numpy'). | Evaluated in test_the_backend_runs_no_perception_stack; state changes may affect later calls. | stacks |
| 190 | for path in APP.rglob("*.py"): | Iteration | Binds path for members of APP.rglob('*.py'). | Repeats the enclosed operations in test_the_backend_runs_no_perception_stack. | Loop body |
| 191 | bad = {n for n in imported(path) if n.split(".")[0].lower().startswith(stacks)} | Assignment / annotation | Updates bad from {n for n in imported(path) if n.split('.')[0].lower().startswith(stacks)}. | Evaluated in test_the_backend_runs_no_perception_stack; state changes may affect later calls. | bad |
| 192 | assert not bad, (path, bad) | Assertion | Checks not bad. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def test_detection_model_requires_no_detector_specific_field(): | Function definition | Binds test_detection_model_requires_no_detector_specific_field with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_detection_model_requires_no_detector_specific_field |
| 196 | from app.models.perception import Detection | Python import | from app.models.perception import Detection | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | required = {name for name, f in Detection.model_fields.items() if f.is_required()} | Assignment / annotation | Updates required from {name for name, f in Detection.model_fields.items() if f.is_required()}. | Evaluated in test_detection_model_requires_no_detector_specific_field; state changes may affect later calls. | required |
| 199 | assert required == {"label"} | Assertion | Checks required == {'label'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |

<a id="f-324632eb29fb07"></a>

#### 10.422 Booster_T2/dashboard/backend/tests/test_perception_runtime.py

- Package and format — · python · test/development. 325 lines.
- Role Perception runtime: only the functions switched on are loaded and run..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/perception_runtime.py](part_036.md#f-5142c13f19ad63), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/perception_worker/functions.py](part_044.md#f-6a2e0f490b1551).
- Referenced by No incoming static filename match.
- Definitions stream L33, frame L37, Adapter L42, Registry L56, Scope L68, env L78, calls L95, until L101, states L114, pid_alive L118, test_everything_is_off_at_start_and_no_worker_runs L129, test_only_the_selected_function_is_loaded_and_run L141, test_switching_a_function_off_stops_it_and_all_off_stops_the_worker L154, test_a_frame_is_processed_once L175, test_processed_frames_are_kept_by_result_seq L185, test_obstacles_without_a_depth_stream_wait_with_the_reason L198, test_a_missing_model_is_an_error_and_the_others_still_run L206, test_a_worker_that_cannot_start_is_reported L216, test_only_the_active_robot_can_switch_functions_on L223, test_switching_robots_switches_everything_off L231, test_switching_is_logged L240, test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays L249, test_routes L266, test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker L287, test_obstacles_from_depth_and_zones L303, test_track_ids_follow_a_box L317, __init__ L43, camera_streams L49, camera_frame L52, __init__ L57, active L61, adapter L64, __init__ L69, resolve L72.

**Original source with line numbers**

```python
    1  """Perception runtime: only the functions switched on are loaded and run.
    2  
    3  The runtime is driven against a fake worker (tests/fake_perception_worker.py:
    4  the real protocol, no image stack) that logs every message, so these tests
    5  see exactly what was configured and processed. The real worker's pure parts
    6  (obstacles from depth, track ids) are tested when OpenCV is installed.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import ast
   12  import json
   13  import os
   14  import sys
   15  import time
   16  from pathlib import Path
   17  from types import SimpleNamespace
   18  from typing import Any, Callable
   19  
   20  import pytest
   21  
   22  from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState
   23  from app.models.perception_runtime import FunctionState, PerceptionRuntimeStatus
   24  from app.robots.booster_t2.cameras import CameraFrame
   25  from app.services.errors import ApiProblem
   26  from app.services.log_service import LogService
   27  from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig, pick_sources
   28  
   29  BACKEND = Path(__file__).resolve().parents[1]
   30  FAKE = (sys.executable, str(Path(__file__).with_name("fake_perception_worker.py")))
   31  
   32  
   33  def stream(key: str, kind: str, topic: str, position: str, state: CameraStreamState = CameraStreamState.LIVE) -> CameraStream:
   34      return CameraStream(key=key, label=key, kind=kind, topic=topic, position=position, state=state, detail="", frame_url=f"/f/{key}")
   35  
   36  
   37  def frame(seq: int, encoding: str = "bgr8") -> CameraFrame:
   38      return CameraFrame(seq=seq, media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=bytes(12), width=2,
   39                         height=2, encoding=encoding, step=6)
   40  
   41  
   42  class Adapter:
   43      def __init__(self, rid: str, cameras: list[CameraStream]) -> None:
   44          self.robot_id = rid
   45          self.descriptor = SimpleNamespace(name=rid.upper())
   46          self.cameras = cameras
   47          self.frames: dict[str, CameraFrame] = {}
   48  
   49      def camera_streams(self) -> CameraList:
   50          return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras)
   51  
   52      def camera_frame(self, key: str) -> Any:
   53          return self.frames.get(key)
   54  
   55  
   56  class Registry:
   57      def __init__(self, *adapters: Adapter) -> None:
   58          self.adapters = {a.robot_id: a for a in adapters}
   59          self.active_id = adapters[0].robot_id
   60  
   61      def active(self) -> Any:
   62          return SimpleNamespace(id=self.active_id)
   63  
   64      def adapter(self, rid: str) -> Any:
   65          return self.adapters.get(rid)
   66  
   67  
   68  class Scope:
   69      def __init__(self, registry: Registry) -> None:
   70          self.registry = registry
   71  
   72      def resolve(self, robot_id: str, *, allow_active: bool = False) -> Any:
   73          rid = self.registry.active_id if robot_id == "active" and allow_active else robot_id
   74          return self.registry.adapters[rid]
   75  
   76  
   77  @pytest.fixture
   78  def env(tmp_path, monkeypatch):
   79      log = tmp_path / "worker_calls.jsonl"
   80      monkeypatch.setenv("FAKE_WORKER_LOG", str(log))
   81      monkeypatch.delenv("FAKE_WORKER_MISSING", raising=False)
   82      head = stream("head_color", "color", "/camera/head/color/image_raw", "head")
   83      waist = stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist")
   84      t2 = Adapter("booster_t2", [head, waist])
   85      r1 = Adapter("unitree_r1", [])
   86      registry = Registry(t2, r1)
   87      logs = LogService(200)
   88      config = RuntimeConfig(model_dirs=[str(tmp_path)], faces_dir=str(tmp_path / "faces"), faces_db=str(tmp_path / "faces.db"), max_hz=50.0,
   89                             command=FAKE)
   90      runtime = PerceptionRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type]
   91      yield SimpleNamespace(runtime=runtime, t2=t2, registry=registry, log=log, logs=logs)
   92      runtime.shutdown()
   93  
   94  
   95  def calls(log: Path, op: str) -> list[dict[str, Any]]:
   96      if not log.exists():
   97          return []
   98      return [c for c in map(json.loads, log.read_text().splitlines()) if c["op"] == op]
   99  
  100  
  101  def until(check: Callable[[], Any], timeout: float = 15.0) -> Any:
  102      deadline = time.monotonic() + timeout
  103      while time.monotonic() < deadline:
  104          try:
  105              value = check()
  106          except StopIteration:  # next(...) found nothing yet
  107              value = None
  108          if value:
  109              return value
  110          time.sleep(0.05)
  111      raise AssertionError("condition not met in time")
  112  
  113  
  114  def states(status: PerceptionRuntimeStatus) -> dict[str, FunctionState]:
  115      return {f.key: f.state for f in status.functions}
  116  
  117  
  118  def pid_alive(pid: int) -> bool:
  119      try:
  120          os.kill(pid, 0)
  121      except ProcessLookupError:
  122          return False
  123      return True
  124  
  125  
  126  # ---- nothing on: nothing runs ------------------------------------------------------------------
  127  
  128  
  129  def test_everything_is_off_at_start_and_no_worker_runs(env):
  130      s = env.runtime.status("booster_t2")
  131      assert set(states(s).values()) == {FunctionState.OFF}
  132      assert not s.worker.running and s.worker.pid is None and s.results is None
  133      env.runtime.configure("booster_t2", {"detections": False})
  134      time.sleep(0.3)
  135      assert not env.runtime.status("booster_t2").worker.running and calls(env.log, "configure") == []
  136  
  137  
  138  # ---- one function on: only it loads and runs ---------------------------------------------------
  139  
  140  
  141  def test_only_the_selected_function_is_loaded_and_run(env):
  142      env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")}
  143      env.runtime.configure("booster_t2", {"detections": True})
  144      s = until(lambda: (st := env.runtime.status("booster_t2")).results and st)
  145      assert calls(env.log, "configure")[-1]["functions"] == ["detections"]
  146      assert states(s) == {"detections": FunctionState.RUNNING, "faces": FunctionState.OFF, "poses": FunctionState.OFF,
  147                           "obstacles": FunctionState.OFF}
  148      assert s.results.detections and s.results.faces is None and s.results.poses is None and s.results.obstacles is None
  149      # Obstacles are off: the depth frame is not even sent to the worker.
  150      assert all(c["depth"] is None and c["loaded"] == ["detections"] for c in calls(env.log, "process"))
  151      assert s.worker.running and s.color_source and s.color_source.key == "head_color"
  152  
  153  
  154  def test_switching_a_function_off_stops_it_and_all_off_stops_the_worker(env):
  155      env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")}
  156      env.runtime.configure("booster_t2", {"detections": True, "obstacles": True})
  157      s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.obstacles and st)
  158      pid = s.worker.pid
  159      assert pid and calls(env.log, "process")[-1]["depth"] is not None
  160  
  161      env.runtime.configure("booster_t2", {"detections": False})
  162      until(lambda: calls(env.log, "configure")[-1]["functions"] == ["obstacles"])
  163      env.t2.frames = {"head_color": frame(2), "waist_depth": frame(2, "16uc1")}
  164      s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.detections is None and st)
  165      assert states(s)["detections"] == FunctionState.OFF and s.results.obstacles
  166      # Only obstacles run now: no colour function needs the colour frame.
  167      assert calls(env.log, "process")[-1]["color"] is None and calls(env.log, "process")[-1]["loaded"] == ["obstacles"]
  168  
  169      env.runtime.configure("booster_t2", {"obstacles": False})
  170      until(lambda: not pid_alive(pid))
  171      s = env.runtime.status("booster_t2")
  172      assert not s.worker.running and s.results is None and set(states(s).values()) == {FunctionState.OFF}
  173  
  174  
  175  def test_a_frame_is_processed_once(env):
  176      env.t2.frames = {"head_color": frame(7)}
  177      env.runtime.configure("booster_t2", {"poses": True})
  178      until(lambda: env.runtime.status("booster_t2").results)
  179      time.sleep(0.4)
  180      assert len(calls(env.log, "process")) == 1
  181      env.t2.frames = {"head_color": frame(8)}
  182      until(lambda: len(calls(env.log, "process")) == 2)
  183  
  184  
  185  def test_processed_frames_are_kept_by_result_seq(env):
  186      env.t2.frames = {"head_color": frame(1)}
  187      env.runtime.configure("booster_t2", {"faces": True})
  188      s = until(lambda: env.runtime.status("booster_t2").results)
  189      assert env.runtime.frame("booster_t2", "color", s.seq) == (s.seq, b"\xff\xd8color")
  190      assert env.runtime.frame("booster_t2", "depth", s.seq) is None
  191      assert env.runtime.frame("booster_t2", "color", s.seq + 99) is None
  192      assert s.color and s.color.url == f"/api/robots/booster_t2/perception/runtime/frames/color?seq={s.seq}"
  193  
  194  
  195  # ---- reasons -----------------------------------------------------------------------------------
  196  
  197  
  198  def test_obstacles_without_a_depth_stream_wait_with_the_reason(env):
  199      env.t2.cameras = [env.t2.cameras[0]]
  200      env.t2.frames = {"head_color": frame(1)}
  201      env.runtime.configure("booster_t2", {"obstacles": True})
  202      f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.key == "obstacles" and f.state != "STARTING"))
  203      assert f.state == FunctionState.WAITING and "depth" in f.detail
  204  
  205  
  206  def test_a_missing_model_is_an_error_and_the_others_still_run(env, monkeypatch):
  207      monkeypatch.setenv("FAKE_WORKER_MISSING", "poses")
  208      env.t2.frames = {"head_color": frame(1)}
  209      env.runtime.configure("booster_t2", {"poses": True, "detections": True})
  210      s = until(lambda: (st := env.runtime.status("booster_t2")).results and st)
  211      f = {f.key: f for f in s.functions}
  212      assert f["poses"].state == FunctionState.ERROR and "model not found" in f["poses"].detail
  213      assert f["detections"].state == FunctionState.RUNNING
  214  
  215  
  216  def test_a_worker_that_cannot_start_is_reported(env):
  217      env.runtime.config.command = (sys.executable, "-c", "import sys; sys.exit(3)")
  218      env.runtime.configure("booster_t2", {"detections": True})
  219      f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.state == FunctionState.ERROR))
  220      assert "could not start" in f.detail and "code 3" in f.detail
  221  
  222  
  223  def test_only_the_active_robot_can_switch_functions_on(env):
  224      with pytest.raises(ApiProblem) as err:
  225          env.runtime.configure("unitree_r1", {"detections": True})
  226      assert err.value.status_code == 409
  227      s = env.runtime.status("unitree_r1")
  228      assert not s.active and "not the active robot" in s.detail
  229  
  230  
  231  def test_switching_robots_switches_everything_off(env):
  232      env.t2.frames = {"head_color": frame(1)}
  233      env.runtime.configure("booster_t2", {"detections": True})
  234      pid = until(lambda: env.runtime.status("booster_t2").worker.pid)
  235      env.registry.active_id = "unitree_r1"
  236      until(lambda: not pid_alive(pid))
  237      assert set(states(env.runtime.status("booster_t2")).values()) == {FunctionState.OFF}
  238  
  239  
  240  def test_switching_is_logged(env):
  241      env.runtime.configure("booster_t2", {"detections": True, "faces": True})
  242      entry = env.logs.query(category="perception")[-1]
  243      assert entry.message == "Perception functions on: YOLO Detection, Face Recognition" and entry.robot_id == "booster_t2"
  244  
  245  
  246  # ---- source choice -----------------------------------------------------------------------------
  247  
  248  
  249  def test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays():
  250      cams = CameraList(robot_id="booster_t2", available=True, detail="", cameras=[
  251          stream("debug_image_color", "color", "/perception/debug_image", "other"),
  252          stream("front_color", "color", "/camera/front/color/image_raw", "other"),
  253          stream("head_color", "color", "/camera/color/image_raw", "head"),
  254          stream("head_depth", "depth", "/camera/head/depth/image_raw", "head"),
  255          stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist"),
  256      ])
  257      color, depth = pick_sources(cams)
  258      assert color and color.key == "head_color" and depth and depth.key == "waist_depth"
  259      color, _ = pick_sources(CameraList(robot_id="booster_t2", available=True, detail="", cameras=[cams.cameras[0]]))
  260      assert color is None
  261  
  262  
  263  # ---- API ---------------------------------------------------------------------------------------
  264  
  265  
  266  def test_routes(mock_client, tmp_path, monkeypatch):
  267      monkeypatch.setenv("FAKE_WORKER_LOG", str(tmp_path / "calls.jsonl"))
  268      runtime = mock_client.app.state.services.perception_runtime
  269      runtime.config.command = FAKE
  270      base = "/api/robots/booster_t2/perception/runtime"
  271      body = mock_client.get(base).json()
  272      assert body["robot_id"] == "booster_t2" and [f["state"] for f in body["functions"]] == ["OFF"] * 4
  273      assert body["zones"] == {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0}
  274      assert mock_client.put(base, json={"functions": {"lidar": True}}).status_code == 422
  275      body = mock_client.put(base, json={"functions": {"detections": True}}).json()
  276      assert [f["enabled"] for f in body["functions"]] == [True, False, False, False]
  277      assert mock_client.put("/api/robots/active/perception/runtime", json={"functions": {"detections": False}}).status_code == 400
  278      body = mock_client.put(base, json={"functions": {"detections": False}}).json()
  279      assert not any(f["enabled"] for f in body["functions"])
  280      r = mock_client.get(f"{base}/frames/color")
  281      assert r.status_code == 404 and mock_client.get(f"{base}/frames/thermal").status_code == 404
  282  
  283  
  284  # ---- architecture ------------------------------------------------------------------------------
  285  
  286  
  287  def test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker():
  288      used = set()
  289      for path in (BACKEND / "app").rglob("*.py"):
  290          tree = ast.parse(path.read_text(encoding="utf-8"))
  291          used |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("perception_worker")}
  292      assert used == {"perception_worker.protocol", "perception_worker.face_db"}
  293      for module in ("protocol.py", "face_db.py"):
  294          tree = ast.parse((BACKEND / "perception_worker" / module).read_text(encoding="utf-8"))
  295          imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
  296          imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module != "__future__"}
  297          assert imported <= {"json", "struct", "sqlite3", "time", "unicodedata", "contextlib", "pathlib", "typing"}, (module, imported)
  298  
  299  
  300  # ---- the real worker's pure parts (OpenCV / numpy) ---------------------------------------------
  301  
  302  
  303  def test_obstacles_from_depth_and_zones():
  304      np = pytest.importorskip("numpy")
  305      pytest.importorskip("cv2")
  306      from perception_worker.functions import ZONES, Obstacles
  307  
  308      d = np.full((480, 640), 4.0, np.float32)
  309      d[250:400, 200:350] = 0.8
  310      d[100:300, 450:520] = 1.7
  311      out = Obstacles(dict(ZONES)).run(d)
  312      assert [(o["id"], o["distance_m"], o["zone"]) for o in out["obstacles"]] == [(1, 0.8, "warning"), (2, 1.7, "caution")]
  313      assert (out["warning"], out["caution"], out["safe"], out["closest_m"]) == (1, 1, 0, 0.8)
  314      assert Obstacles(dict(ZONES)).run(np.zeros((48, 64), np.float32))["closest_m"] is None
  315  
  316  
  317  def test_track_ids_follow_a_box():
  318      pytest.importorskip("cv2")
  319      from perception_worker.functions import IouTracker
  320  
  321      t = IouTracker()
  322      a, b = {"x": 0, "y": 0, "width": 10, "height": 10}, {"x": 50, "y": 0, "width": 10, "height": 10}
  323      assert t.update([a, b], 0.0) == [1, 2]
  324      assert t.update([{**b, "x": 51}, {**a, "x": 1}], 0.1) == [2, 1]
  325      assert t.update([a], 5.0) == [3]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Perception runtime: only the functions switched on are loaded and run. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The runtime is driven against a fake worker (tests/fake_perception_worker.py: | Statement / continuation | Contributes The runtime is driven against a fake worker (tests/fake_perception_worker.py: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | the real protocol, no image stack) that logs every message, so these tests | Statement / continuation | Contributes the real protocol, no image stack) that logs every message, so these tests to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | see exactly what was configured and processed. The real worker's pure parts | Statement / continuation | Contributes see exactly what was configured and processed. The real worker's pure parts to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | (obstacles from depth, track ids) are tested when OpenCV is installed. | Statement / continuation | Contributes (obstacles from depth, track ids) are tested when OpenCV is installed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from types import SimpleNamespace | Python import | from types import SimpleNamespace | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Any, Callable | Python import | from typing import Any, Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import pytest | Python import | import pytest | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState | Python import | from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.perception_runtime import FunctionState, PerceptionRuntimeStatus | Python import | from app.models.perception_runtime import FunctionState, PerceptionRuntimeStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.robots.booster_t2.cameras import CameraFrame | Python import | from app.robots.booster_t2.cameras import CameraFrame | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig, pick_sources | Python import | from app.services.perception_runtime import PerceptionRuntime, RuntimeConfig, pick_sources | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | BACKEND = Path(__file__).resolve().parents[1] | Assignment / annotation | Updates BACKEND from Path(__file__).resolve().parents[1]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND |
| 30 | FAKE = (sys.executable, str(Path(__file__).with_name("fake_perception_worker.py"))) | Assignment / annotation | Updates FAKE from (sys.executable, str(Path(__file__).with_name('fake_perception_worker.py'))). | Evaluated in module / file scope; state changes may affect later calls. | FAKE |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def stream(key: str, kind: str, topic: str, position: str, state: CameraStreamState = CameraStreamState.LIVE) -&gt; CameraStream: | Function definition | Binds stream with arguments key: str, kind: str, topic: str, position: str, state: CameraStreamState=CameraStreamState.LIVE . | Defines the callable during module or class initialization; body runs on invocation. | stream |
| 34 | return CameraStream(key=key, label=key, kind=kind, topic=topic, position=position, state=state, detail="", frame_url=f"/f/{key}") | Return | Exits with CameraStream(key=key, label=key, kind=kind, topic=topic, position=position, state=state, detail='', frame_url=f'/f/{key}'). | Control and any result return to the caller. | Caller |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def frame(seq: int, encoding: str = "bgr8") -&gt; CameraFrame: | Function definition | Binds frame with arguments seq: int, encoding: str='bgr8' . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 38 | return CameraFrame(seq=seq, media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=bytes(12), width=2, | Return | Exits with CameraFrame(seq=seq, media=CameraFrameMedia.RAW, content_type='application/octet-stream', data=bytes(12), width=2, height=2, encoding=encoding, …. | Control and any result return to the caller. | Caller |
| 39 | height=2, encoding=encoding, step=6) | Statement / continuation | Contributes height=2, encoding=encoding, step=6) to the surrounding expression, declaration or configuration. | Interpreted in frame; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | class Adapter: | Class definition | Binds Adapter with bases object. | Class body is evaluated when the definition is reached. | Adapter |
| 43 | def __init__(self, rid: str, cameras: list[CameraStream]) -&gt; None: | Function definition | Binds __init__ with arguments self, rid: str, cameras: list[CameraStream] . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 44 | self.robot_id = rid | Assignment / annotation | Updates self.robot_id from rid. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.robot_id |
| 45 | self.descriptor = SimpleNamespace(name=rid.upper()) | Assignment / annotation | Updates self.descriptor from SimpleNamespace(name=rid.upper()). | Evaluated in Adapter.__init__; state changes may affect later calls. | self.descriptor |
| 46 | self.cameras = cameras | Assignment / annotation | Updates self.cameras from cameras. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.cameras |
| 47 | self.frames: dict[str, CameraFrame] = {} | Assignment / annotation | Updates self.frames from {}. | Evaluated in Adapter.__init__; state changes may affect later calls. | self.frames |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def camera_streams(self) -&gt; CameraList: | Function definition | Binds camera_streams with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | camera_streams |
| 50 | return CameraList(robot_id=self.robot_id, available=True, detail="", cameras=self.cameras) | Return | Exits with CameraList(robot_id=self.robot_id, available=True, detail='', cameras=self.cameras). | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def camera_frame(self, key: str) -&gt; Any: | Function definition | Binds camera_frame with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | camera_frame |
| 53 | return self.frames.get(key) | Return | Exits with self.frames.get(key). | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | class Registry: | Class definition | Binds Registry with bases object. | Class body is evaluated when the definition is reached. | Registry |
| 57 | def __init__(self, *adapters: Adapter) -&gt; None: | Function definition | Binds __init__ with arguments self, *adapters: Adapter . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 58 | self.adapters = {a.robot_id: a for a in adapters} | Assignment / annotation | Updates self.adapters from {a.robot_id: a for a in adapters}. | Evaluated in Registry.__init__; state changes may affect later calls. | self.adapters |
| 59 | self.active_id = adapters[0].robot_id | Assignment / annotation | Updates self.active_id from adapters[0].robot_id. | Evaluated in Registry.__init__; state changes may affect later calls. | self.active_id |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def active(self) -&gt; Any: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 62 | return SimpleNamespace(id=self.active_id) | Return | Exits with SimpleNamespace(id=self.active_id). | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def adapter(self, rid: str) -&gt; Any: | Function definition | Binds adapter with arguments self, rid: str . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 65 | return self.adapters.get(rid) | Return | Exits with self.adapters.get(rid). | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class Scope: | Class definition | Binds Scope with bases object. | Class body is evaluated when the definition is reached. | Scope |
| 69 | def __init__(self, registry: Registry) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: Registry . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 70 | self.registry = registry | Assignment / annotation | Updates self.registry from registry. | Evaluated in Scope.__init__; state changes may affect later calls. | self.registry |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def resolve(self, robot_id: str, *, allow_active: bool = False) -&gt; Any: | Function definition | Binds resolve with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | resolve |
| 73 | rid = self.registry.active_id if robot_id == "active" and allow_active else robot_id | Assignment / annotation | Updates rid from self.registry.active_id if robot_id == 'active' and allow_active else robot_id. | Evaluated in Scope.resolve; state changes may affect later calls. | rid |
| 74 | return self.registry.adapters[rid] | Return | Exits with self.registry.adapters[rid]. | Control and any result return to the caller. | Caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | @pytest.fixture | Statement / continuation | Contributes @pytest.fixture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | def env(tmp_path, monkeypatch): | Function definition | Binds env with arguments tmp_path, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | env |
| 79 | log = tmp_path / "worker_calls.jsonl" | Assignment / annotation | Updates log from tmp_path / 'worker_calls.jsonl'. | Evaluated in env; state changes may affect later calls. | log |
| 80 | monkeypatch.setenv("FAKE_WORKER_LOG", str(log)) | Function or method call | Applies monkeypatch.setenv to 'FAKE_WORKER_LOG', str(log). | Runs when env reaches the expression. | monkeypatch.setenv |
| 81 | monkeypatch.delenv("FAKE_WORKER_MISSING", raising=False) | Function or method call | Applies monkeypatch.delenv to 'FAKE_WORKER_MISSING'. | Runs when env reaches the expression. | monkeypatch.delenv |
| 82 | head = stream("head_color", "color", "/camera/head/color/image_raw", "head") | Assignment / annotation | Updates head from stream('head_color', 'color', '/camera/head/color/image_raw', 'head'). | Evaluated in env; state changes may affect later calls. | head |
| 83 | waist = stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist") | Assignment / annotation | Updates waist from stream('waist_depth', 'depth', '/camera/waist/depth/image_raw', 'waist'). | Evaluated in env; state changes may affect later calls. | waist |
| 84 | t2 = Adapter("booster_t2", [head, waist]) | Assignment / annotation | Updates t2 from Adapter('booster_t2', [head, waist]). | Evaluated in env; state changes may affect later calls. | t2 |
| 85 | r1 = Adapter("unitree_r1", []) | Assignment / annotation | Updates r1 from Adapter('unitree_r1', []). | Evaluated in env; state changes may affect later calls. | r1 |
| 86 | registry = Registry(t2, r1) | Assignment / annotation | Updates registry from Registry(t2, r1). | Evaluated in env; state changes may affect later calls. | registry |
| 87 | logs = LogService(200) | Assignment / annotation | Updates logs from LogService(200). | Evaluated in env; state changes may affect later calls. | logs |
| 88 | config = RuntimeConfig(model_dirs=[str(tmp_path)], faces_dir=str(tmp_path / "faces"), faces_db=str(tmp_path / "faces.db"), max_hz=50.0, | Assignment / annotation | Updates config from RuntimeConfig(model_dirs=[str(tmp_path)], faces_dir=str(tmp_path / 'faces'), faces_db=str(tmp_path / 'faces.db'), max_hz=50.0, command=FAKE). | Evaluated in env; state changes may affect later calls. | config |
| 89 | command=FAKE) | Statement / continuation | Contributes command=FAKE) to the surrounding expression, declaration or configuration. | Interpreted in env; effects depend on adjacent lines. | Enclosing construct |
| 90 | runtime = PerceptionRuntime(registry, Scope(registry), logs, config)  # type: ignore[arg-type] | Assignment / annotation | Updates runtime from PerceptionRuntime(registry, Scope(registry), logs, config). | Evaluated in env; state changes may affect later calls. | runtime |
| 91 | yield SimpleNamespace(runtime=runtime, t2=t2, registry=registry, log=log, logs=logs) | Function or method call | Applies SimpleNamespace to the configured arguments. | Runs when env reaches the expression. | SimpleNamespace |
| 92 | runtime.shutdown() | Function or method call | Applies runtime.shutdown to the configured arguments. | Runs when env reaches the expression. | runtime.shutdown |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def calls(log: Path, op: str) -&gt; list[dict[str, Any]]: | Function definition | Binds calls with arguments log: Path, op: str . | Defines the callable during module or class initialization; body runs on invocation. | calls |
| 96 | if not log.exists(): | Conditional | Checks not log.exists(). | Only the matching branch executes in calls. | Branch body |
| 97 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 98 | return [c for c in map(json.loads, log.read_text().splitlines()) if c["op"] == op] | API call | Invokes log.read_text with the resolved arguments. | log.read_text. Runs in calls. | log.read_text |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def until(check: Callable[[], Any], timeout: float = 15.0) -&gt; Any: | Function definition | Binds until with arguments check: Callable[[], Any], timeout: float=15.0 . | Defines the callable during module or class initialization; body runs on invocation. | until |
| 102 | deadline = time.monotonic() + timeout | Assignment / annotation | Updates deadline from time.monotonic() + timeout. | Evaluated in until; state changes may affect later calls. | deadline |
| 103 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 104 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in until; effects depend on adjacent lines. | Enclosing construct |
| 105 | value = check() | Assignment / annotation | Updates value from check(). | Evaluated in until; state changes may affect later calls. | value |
| 106 | except StopIteration:  # next(...) found nothing yet | Statement / continuation | Contributes except StopIteration: # next(...) found nothing yet to the surrounding expression, declaration or configuration. | Interpreted in until; effects depend on adjacent lines. | Enclosing construct |
| 107 | value = None | Assignment / annotation | Updates value from None. | Evaluated in until; state changes may affect later calls. | value |
| 108 | if value: | Conditional | Checks value. | Only the matching branch executes in until. | Branch body |
| 109 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 110 | time.sleep(0.05) | Function or method call | Applies time.sleep to 0.05. | Runs when until reaches the expression. | time.sleep |
| 111 | raise AssertionError("condition not met in time") | Exception | Raises AssertionError('condition not met in time'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | def states(status: PerceptionRuntimeStatus) -&gt; dict[str, FunctionState]: | Function definition | Binds states with arguments status: PerceptionRuntimeStatus . | Defines the callable during module or class initialization; body runs on invocation. | states |
| 115 | return {f.key: f.state for f in status.functions} | Return | Exits with {f.key: f.state for f in status.functions}. | Control and any result return to the caller. | Caller |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | def pid_alive(pid: int) -&gt; bool: | Function definition | Binds pid_alive with arguments pid: int . | Defines the callable during module or class initialization; body runs on invocation. | pid_alive |
| 119 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in pid_alive; effects depend on adjacent lines. | Enclosing construct |
| 120 | os.kill(pid, 0) | Function or method call | Applies os.kill to pid, 0. | Runs when pid_alive reaches the expression. | os.kill |
| 121 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in pid_alive; effects depend on adjacent lines. | Enclosing construct |
| 122 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 123 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | # ---- nothing on: nothing runs ------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def test_everything_is_off_at_start_and_no_worker_runs(env): | Function definition | Binds test_everything_is_off_at_start_and_no_worker_runs with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_everything_is_off_at_start_and_no_worker_runs |
| 130 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_everything_is_off_at_start_and_no_worker_runs; state changes may affect later calls. | s |
| 131 | assert set(states(s).values()) == {FunctionState.OFF} | Assertion | Checks set(states(s).values()) == {FunctionState.OFF}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 132 | assert not s.worker.running and s.worker.pid is None and s.results is None | Assertion | Checks not s.worker.running and s.worker.pid is None and (s.results is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 133 | env.runtime.configure("booster_t2", {"detections": False}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': False}. | Runs when test_everything_is_off_at_start_and_no_worker_runs reaches the expression. | env.runtime.configure |
| 134 | time.sleep(0.3) | Function or method call | Applies time.sleep to 0.3. | Runs when test_everything_is_off_at_start_and_no_worker_runs reaches the expression. | time.sleep |
| 135 | assert not env.runtime.status("booster_t2").worker.running and calls(env.log, "configure") == [] | Assertion | Checks not env.runtime.status('booster_t2').worker.running and calls(env.log, 'configure') == []. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | # ---- one function on: only it loads and runs --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | def test_only_the_selected_function_is_loaded_and_run(env): | Function definition | Binds test_only_the_selected_function_is_loaded_and_run with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_only_the_selected_function_is_loaded_and_run |
| 142 | env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1), 'waist_depth': frame(1, '16uc1')}. | Evaluated in test_only_the_selected_function_is_loaded_and_run; state changes may affect later calls. | env.t2.frames |
| 143 | env.runtime.configure("booster_t2", {"detections": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': True}. | Runs when test_only_the_selected_function_is_loaded_and_run reaches the expression. | env.runtime.configure |
| 144 | s = until(lambda: (st := env.runtime.status("booster_t2")).results and st) | Assignment / annotation | Updates s from until(lambda: (st := env.runtime.status('booster_t2')).results and st). | Evaluated in test_only_the_selected_function_is_loaded_and_run; state changes may affect later calls. | s |
| 145 | assert calls(env.log, "configure")[-1]["functions"] == ["detections"] | Assertion | Checks calls(env.log, 'configure')[-1]['functions'] == ['detections']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 146 | assert states(s) == {"detections": FunctionState.RUNNING, "faces": FunctionState.OFF, "poses": FunctionState.OFF, | Assertion | Checks states(s) == {'detections': FunctionState.RUNNING, 'faces': FunctionState.OFF, 'poses': FunctionState.OFF, 'obstacles': FunctionState.OFF}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 147 | "obstacles": FunctionState.OFF} | Statement / continuation | Contributes "obstacles": FunctionState.OFF} to the surrounding expression, declaration or configuration. | Interpreted in test_only_the_selected_function_is_loaded_and_run; effects depend on adjacent lines. | Enclosing construct |
| 148 | assert s.results.detections and s.results.faces is None and s.results.poses is None and s.results.obstacles is None | Assertion | Checks s.results.detections and s.results.faces is None and (s.results.poses is None) and (s.results.obstacles is None). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | # Obstacles are off: the depth frame is not even sent to the worker. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | assert all(c["depth"] is None and c["loaded"] == ["detections"] for c in calls(env.log, "process")) | Assertion | Checks all((c['depth'] is None and c['loaded'] == ['detections'] for c in calls(env.log, 'process'))). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 151 | assert s.worker.running and s.color_source and s.color_source.key == "head_color" | Assertion | Checks s.worker.running and s.color_source and (s.color_source.key == 'head_color'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | def test_switching_a_function_off_stops_it_and_all_off_stops_the_worker(env): | Function definition | Binds test_switching_a_function_off_stops_it_and_all_off_stops_the_worker with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_a_function_off_stops_it_and_all_off_stops_the_worker |
| 155 | env.t2.frames = {"head_color": frame(1), "waist_depth": frame(1, "16uc1")} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1), 'waist_depth': frame(1, '16uc1')}. | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | env.t2.frames |
| 156 | env.runtime.configure("booster_t2", {"detections": True, "obstacles": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': True, 'obstacles': True}. | Runs when test_switching_a_function_off_stops_it_and_all_off_stops_the_worker reaches the expression. | env.runtime.configure |
| 157 | s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.obstacles and st) | Assignment / annotation | Updates s from until(lambda: (st := env.runtime.status('booster_t2')).results and st.results.obstacles and st). | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | s |
| 158 | pid = s.worker.pid | Assignment / annotation | Updates pid from s.worker.pid. | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | pid |
| 159 | assert pid and calls(env.log, "process")[-1]["depth"] is not None | Assertion | Checks pid and calls(env.log, 'process')[-1]['depth'] is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | env.runtime.configure("booster_t2", {"detections": False}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': False}. | Runs when test_switching_a_function_off_stops_it_and_all_off_stops_the_worker reaches the expression. | env.runtime.configure |
| 162 | until(lambda: calls(env.log, "configure")[-1]["functions"] == ["obstacles"]) | Function or method call | Applies until to lambda: calls(env.log, 'configure')[-1]['functions'] == ['obstacles']. | Runs when test_switching_a_function_off_stops_it_and_all_off_stops_the_worker reaches the expression. | until |
| 163 | env.t2.frames = {"head_color": frame(2), "waist_depth": frame(2, "16uc1")} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(2), 'waist_depth': frame(2, '16uc1')}. | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | env.t2.frames |
| 164 | s = until(lambda: (st := env.runtime.status("booster_t2")).results and st.results.detections is None and st) | Assignment / annotation | Updates s from until(lambda: (st := env.runtime.status('booster_t2')).results and st.results.detections is None and st). | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | s |
| 165 | assert states(s)["detections"] == FunctionState.OFF and s.results.obstacles | Assertion | Checks states(s)['detections'] == FunctionState.OFF and s.results.obstacles. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 166 | # Only obstacles run now: no colour function needs the colour frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | assert calls(env.log, "process")[-1]["color"] is None and calls(env.log, "process")[-1]["loaded"] == ["obstacles"] | Assertion | Checks calls(env.log, 'process')[-1]['color'] is None and calls(env.log, 'process')[-1]['loaded'] == ['obstacles']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | env.runtime.configure("booster_t2", {"obstacles": False}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'obstacles': False}. | Runs when test_switching_a_function_off_stops_it_and_all_off_stops_the_worker reaches the expression. | env.runtime.configure |
| 170 | until(lambda: not pid_alive(pid)) | Function or method call | Applies until to lambda: not pid_alive(pid). | Runs when test_switching_a_function_off_stops_it_and_all_off_stops_the_worker reaches the expression. | until |
| 171 | s = env.runtime.status("booster_t2") | Assignment / annotation | Updates s from env.runtime.status('booster_t2'). | Evaluated in test_switching_a_function_off_stops_it_and_all_off_stops_the_worker; state changes may affect later calls. | s |
| 172 | assert not s.worker.running and s.results is None and set(states(s).values()) == {FunctionState.OFF} | Assertion | Checks not s.worker.running and s.results is None and (set(states(s).values()) == {FunctionState.OFF}). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def test_a_frame_is_processed_once(env): | Function definition | Binds test_a_frame_is_processed_once with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_a_frame_is_processed_once |
| 176 | env.t2.frames = {"head_color": frame(7)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(7)}. | Evaluated in test_a_frame_is_processed_once; state changes may affect later calls. | env.t2.frames |
| 177 | env.runtime.configure("booster_t2", {"poses": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'poses': True}. | Runs when test_a_frame_is_processed_once reaches the expression. | env.runtime.configure |
| 178 | until(lambda: env.runtime.status("booster_t2").results) | Function or method call | Applies until to lambda: env.runtime.status('booster_t2').results. | Runs when test_a_frame_is_processed_once reaches the expression. | until |
| 179 | time.sleep(0.4) | Function or method call | Applies time.sleep to 0.4. | Runs when test_a_frame_is_processed_once reaches the expression. | time.sleep |
| 180 | assert len(calls(env.log, "process")) == 1 | Assertion | Checks len(calls(env.log, 'process')) == 1. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 181 | env.t2.frames = {"head_color": frame(8)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(8)}. | Evaluated in test_a_frame_is_processed_once; state changes may affect later calls. | env.t2.frames |
| 182 | until(lambda: len(calls(env.log, "process")) == 2) | Function or method call | Applies until to lambda: len(calls(env.log, 'process')) == 2. | Runs when test_a_frame_is_processed_once reaches the expression. | until |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def test_processed_frames_are_kept_by_result_seq(env): | Function definition | Binds test_processed_frames_are_kept_by_result_seq with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_processed_frames_are_kept_by_result_seq |
| 186 | env.t2.frames = {"head_color": frame(1)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1)}. | Evaluated in test_processed_frames_are_kept_by_result_seq; state changes may affect later calls. | env.t2.frames |
| 187 | env.runtime.configure("booster_t2", {"faces": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'faces': True}. | Runs when test_processed_frames_are_kept_by_result_seq reaches the expression. | env.runtime.configure |
| 188 | s = until(lambda: env.runtime.status("booster_t2").results) | Assignment / annotation | Updates s from until(lambda: env.runtime.status('booster_t2').results). | Evaluated in test_processed_frames_are_kept_by_result_seq; state changes may affect later calls. | s |
| 189 | assert env.runtime.frame("booster_t2", "color", s.seq) == (s.seq, b"\\xff\\xd8color") | Assertion | Checks env.runtime.frame('booster_t2', 'color', s.seq) == (s.seq, b'\\xff\\xd8color'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 | assert env.runtime.frame("booster_t2", "depth", s.seq) is None | Assertion | Checks env.runtime.frame('booster_t2', 'depth', s.seq) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 | assert env.runtime.frame("booster_t2", "color", s.seq + 99) is None | Assertion | Checks env.runtime.frame('booster_t2', 'color', s.seq + 99) is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 192 | assert s.color and s.color.url == f"/api/robots/booster_t2/perception/runtime/frames/color?seq={s.seq}" | Assertion | Checks s.color and s.color.url == f'/api/robots/booster_t2/perception/runtime/frames/color?seq={s.seq}'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | # ---- reasons ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def test_obstacles_without_a_depth_stream_wait_with_the_reason(env): | Function definition | Binds test_obstacles_without_a_depth_stream_wait_with_the_reason with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_obstacles_without_a_depth_stream_wait_with_the_reason |
| 199 | env.t2.cameras = [env.t2.cameras[0]] | Assignment / annotation | Updates env.t2.cameras from [env.t2.cameras[0]]. | Evaluated in test_obstacles_without_a_depth_stream_wait_with_the_reason; state changes may affect later calls. | env.t2.cameras |
| 200 | env.t2.frames = {"head_color": frame(1)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1)}. | Evaluated in test_obstacles_without_a_depth_stream_wait_with_the_reason; state changes may affect later calls. | env.t2.frames |
| 201 | env.runtime.configure("booster_t2", {"obstacles": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'obstacles': True}. | Runs when test_obstacles_without_a_depth_stream_wait_with_the_reason reaches the expression. | env.runtime.configure |
| 202 | f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.key == "obstacles" and f.state != "STARTING")) | Assignment / annotation | Updates f from until(lambda: next((f for f in env.runtime.status('booster_t2').functions if f.key == 'obstacles' and f.state != 'STARTING'))). | Evaluated in test_obstacles_without_a_depth_stream_wait_with_the_reason; state changes may affect later calls. | f |
| 203 | assert f.state == FunctionState.WAITING and "depth" in f.detail | Assertion | Checks f.state == FunctionState.WAITING and 'depth' in f.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | def test_a_missing_model_is_an_error_and_the_others_still_run(env, monkeypatch): | Function definition | Binds test_a_missing_model_is_an_error_and_the_others_still_run with arguments env, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_a_missing_model_is_an_error_and_the_others_still_run |
| 207 | monkeypatch.setenv("FAKE_WORKER_MISSING", "poses") | Function or method call | Applies monkeypatch.setenv to 'FAKE_WORKER_MISSING', 'poses'. | Runs when test_a_missing_model_is_an_error_and_the_others_still_run reaches the expression. | monkeypatch.setenv |
| 208 | env.t2.frames = {"head_color": frame(1)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1)}. | Evaluated in test_a_missing_model_is_an_error_and_the_others_still_run; state changes may affect later calls. | env.t2.frames |
| 209 | env.runtime.configure("booster_t2", {"poses": True, "detections": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'poses': True, 'detections': True}. | Runs when test_a_missing_model_is_an_error_and_the_others_still_run reaches the expression. | env.runtime.configure |
| 210 | s = until(lambda: (st := env.runtime.status("booster_t2")).results and st) | Assignment / annotation | Updates s from until(lambda: (st := env.runtime.status('booster_t2')).results and st). | Evaluated in test_a_missing_model_is_an_error_and_the_others_still_run; state changes may affect later calls. | s |
| 211 | f = {f.key: f for f in s.functions} | Assignment / annotation | Updates f from {f.key: f for f in s.functions}. | Evaluated in test_a_missing_model_is_an_error_and_the_others_still_run; state changes may affect later calls. | f |
| 212 | assert f["poses"].state == FunctionState.ERROR and "model not found" in f["poses"].detail | Assertion | Checks f['poses'].state == FunctionState.ERROR and 'model not found' in f['poses'].detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 213 | assert f["detections"].state == FunctionState.RUNNING | Assertion | Checks f['detections'].state == FunctionState.RUNNING. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def test_a_worker_that_cannot_start_is_reported(env): | Function definition | Binds test_a_worker_that_cannot_start_is_reported with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_a_worker_that_cannot_start_is_reported |
| 217 | env.runtime.config.command = (sys.executable, "-c", "import sys; sys.exit(3)") | Assignment / annotation | Updates env.runtime.config.command from (sys.executable, '-c', 'import sys; sys.exit(3)'). | Evaluated in test_a_worker_that_cannot_start_is_reported; state changes may affect later calls. | env.runtime.config.command |
| 218 | env.runtime.configure("booster_t2", {"detections": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': True}. | Runs when test_a_worker_that_cannot_start_is_reported reaches the expression. | env.runtime.configure |
| 219 | f = until(lambda: next(f for f in env.runtime.status("booster_t2").functions if f.state == FunctionState.ERROR)) | Assignment / annotation | Updates f from until(lambda: next((f for f in env.runtime.status('booster_t2').functions if f.state == FunctionState.ERROR))). | Evaluated in test_a_worker_that_cannot_start_is_reported; state changes may affect later calls. | f |
| 220 | assert "could not start" in f.detail and "code 3" in f.detail | Assertion | Checks 'could not start' in f.detail and 'code 3' in f.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | def test_only_the_active_robot_can_switch_functions_on(env): | Function definition | Binds test_only_the_active_robot_can_switch_functions_on with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_only_the_active_robot_can_switch_functions_on |
| 224 | with pytest.raises(ApiProblem) as err: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 225 | env.runtime.configure("unitree_r1", {"detections": True}) | Function or method call | Applies env.runtime.configure to 'unitree_r1', {'detections': True}. | Runs when test_only_the_active_robot_can_switch_functions_on reaches the expression. | env.runtime.configure |
| 226 | assert err.value.status_code == 409 | Assertion | Checks err.value.status_code == 409. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 227 | s = env.runtime.status("unitree_r1") | Assignment / annotation | Updates s from env.runtime.status('unitree_r1'). | Evaluated in test_only_the_active_robot_can_switch_functions_on; state changes may affect later calls. | s |
| 228 | assert not s.active and "not the active robot" in s.detail | Assertion | Checks not s.active and 'not the active robot' in s.detail. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | def test_switching_robots_switches_everything_off(env): | Function definition | Binds test_switching_robots_switches_everything_off with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_robots_switches_everything_off |
| 232 | env.t2.frames = {"head_color": frame(1)} | Assignment / annotation | Updates env.t2.frames from {'head_color': frame(1)}. | Evaluated in test_switching_robots_switches_everything_off; state changes may affect later calls. | env.t2.frames |
| 233 | env.runtime.configure("booster_t2", {"detections": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': True}. | Runs when test_switching_robots_switches_everything_off reaches the expression. | env.runtime.configure |
| 234 | pid = until(lambda: env.runtime.status("booster_t2").worker.pid) | Assignment / annotation | Updates pid from until(lambda: env.runtime.status('booster_t2').worker.pid). | Evaluated in test_switching_robots_switches_everything_off; state changes may affect later calls. | pid |
| 235 | env.registry.active_id = "unitree_r1" | Assignment / annotation | Updates env.registry.active_id from 'unitree_r1'. | Evaluated in test_switching_robots_switches_everything_off; state changes may affect later calls. | env.registry.active_id |
| 236 | until(lambda: not pid_alive(pid)) | Function or method call | Applies until to lambda: not pid_alive(pid). | Runs when test_switching_robots_switches_everything_off reaches the expression. | until |
| 237 | assert set(states(env.runtime.status("booster_t2")).values()) == {FunctionState.OFF} | Assertion | Checks set(states(env.runtime.status('booster_t2')).values()) == {FunctionState.OFF}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def test_switching_is_logged(env): | Function definition | Binds test_switching_is_logged with arguments env . | Defines the callable during module or class initialization; body runs on invocation. | test_switching_is_logged |
| 241 | env.runtime.configure("booster_t2", {"detections": True, "faces": True}) | Function or method call | Applies env.runtime.configure to 'booster_t2', {'detections': True, 'faces': True}. | Runs when test_switching_is_logged reaches the expression. | env.runtime.configure |
| 242 | entry = env.logs.query(category="perception")[-1] | Assignment / annotation | Updates entry from env.logs.query(category='perception')[-1]. | Evaluated in test_switching_is_logged; state changes may affect later calls. | entry |
| 243 | assert entry.message == "Perception functions on: YOLO Detection, Face Recognition" and entry.robot_id == "booster_t2" | Assertion | Checks entry.message == 'Perception functions on: YOLO Detection, Face Recognition' and entry.robot_id == 'booster_t2'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | # ---- source choice ----------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | def test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays(): | Function definition | Binds test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays |
| 250 | cams = CameraList(robot_id="booster_t2", available=True, detail="", cameras=[ | Assignment / annotation | Updates cams from CameraList(robot_id='booster_t2', available=True, detail='', cameras=[stream('debug_image_color', 'color', '/perception/debug_image', 'other'), stream('front_c…. | Evaluated in test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays; state changes may affect later calls. | cams |
| 251 | stream("debug_image_color", "color", "/perception/debug_image", "other"), | Function or method call | Applies stream to 'debug_image_color', 'color', '/perception/debug_image', 'other'. | Runs when test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays reaches the expression. | stream |
| 252 | stream("front_color", "color", "/camera/front/color/image_raw", "other"), | Function or method call | Applies stream to 'front_color', 'color', '/camera/front/color/image_raw', 'other'. | Runs when test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays reaches the expression. | stream |
| 253 | stream("head_color", "color", "/camera/color/image_raw", "head"), | Function or method call | Applies stream to 'head_color', 'color', '/camera/color/image_raw', 'head'. | Runs when test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays reaches the expression. | stream |
| 254 | stream("head_depth", "depth", "/camera/head/depth/image_raw", "head"), | Function or method call | Applies stream to 'head_depth', 'depth', '/camera/head/depth/image_raw', 'head'. | Runs when test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays reaches the expression. | stream |
| 255 | stream("waist_depth", "depth", "/camera/waist/depth/image_raw", "waist"), | Function or method call | Applies stream to 'waist_depth', 'depth', '/camera/waist/depth/image_raw', 'waist'. | Runs when test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays reaches the expression. | stream |
| 256 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays; effects depend on adjacent lines. | Enclosing construct |
| 257 | color, depth = pick_sources(cams) | Assignment / annotation | Updates (color, depth) from pick_sources(cams). | Evaluated in test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays; state changes may affect later calls. | (color, depth) |
| 258 | assert color and color.key == "head_color" and depth and depth.key == "waist_depth" | Assertion | Checks color and color.key == 'head_color' and depth and (depth.key == 'waist_depth'). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 259 | color, _ = pick_sources(CameraList(robot_id="booster_t2", available=True, detail="", cameras=[cams.cameras[0]])) | Assignment / annotation | Updates (color, _) from pick_sources(CameraList(robot_id='booster_t2', available=True, detail='', cameras=[cams.cameras[0]])). | Evaluated in test_sources_prefer_the_head_colour_and_waist_depth_and_skip_overlays; state changes may affect later calls. | (color, _) |
| 260 | assert color is None | Assertion | Checks color is None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | # ---- API --------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | def test_routes(mock_client, tmp_path, monkeypatch): | Function definition | Binds test_routes with arguments mock_client, tmp_path, monkeypatch . | Defines the callable during module or class initialization; body runs on invocation. | test_routes |
| 267 | monkeypatch.setenv("FAKE_WORKER_LOG", str(tmp_path / "calls.jsonl")) | Function or method call | Applies monkeypatch.setenv to 'FAKE_WORKER_LOG', str(tmp_path / 'calls.jsonl'). | Runs when test_routes reaches the expression. | monkeypatch.setenv |
| 268 | runtime = mock_client.app.state.services.perception_runtime | Assignment / annotation | Updates runtime from mock_client.app.state.services.perception_runtime. | Evaluated in test_routes; state changes may affect later calls. | runtime |
| 269 | runtime.config.command = FAKE | Assignment / annotation | Updates runtime.config.command from FAKE. | Evaluated in test_routes; state changes may affect later calls. | runtime.config.command |
| 270 | base = "/api/robots/booster_t2/perception/runtime" | Assignment / annotation | Updates base from '/api/robots/booster_t2/perception/runtime'. | Evaluated in test_routes; state changes may affect later calls. | base |
| 271 | body = mock_client.get(base).json() | Assignment / annotation | Updates body from mock_client.get(base).json(). | Evaluated in test_routes; state changes may affect later calls. | body |
| 272 | assert body["robot_id"] == "booster_t2" and [f["state"] for f in body["functions"]] == ["OFF"] * 4 | Assertion | Checks body['robot_id'] == 'booster_t2' and [f['state'] for f in body['functions']] == ['OFF'] * 4. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 273 | assert body["zones"] == {"warning_m": 1.0, "caution_m": 2.0, "min_m": 0.2, "max_m": 5.0} | Assertion | Checks body['zones'] == {'warning_m': 1.0, 'caution_m': 2.0, 'min_m': 0.2, 'max_m': 5.0}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 | assert mock_client.put(base, json={"functions": {"lidar": True}}).status_code == 422 | Assertion | Checks mock_client.put(base, json={'functions': {'lidar': True}}).status_code == 422. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 275 | body = mock_client.put(base, json={"functions": {"detections": True}}).json() | Assignment / annotation | Updates body from mock_client.put(base, json={'functions': {'detections': True}}).json(). | Evaluated in test_routes; state changes may affect later calls. | body |
| 276 | assert [f["enabled"] for f in body["functions"]] == [True, False, False, False] | Assertion | Checks [f['enabled'] for f in body['functions']] == [True, False, False, False]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 277 | assert mock_client.put("/api/robots/active/perception/runtime", json={"functions": {"detections": False}}).status_code == 400 | Assertion | Checks mock_client.put('/api/robots/active/perception/runtime', json={'functions': {'detections': False}}).status_code == 400. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 278 | body = mock_client.put(base, json={"functions": {"detections": False}}).json() | Assignment / annotation | Updates body from mock_client.put(base, json={'functions': {'detections': False}}).json(). | Evaluated in test_routes; state changes may affect later calls. | body |
| 279 | assert not any(f["enabled"] for f in body["functions"]) | Assertion | Checks not any((f['enabled'] for f in body['functions'])). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 280 | r = mock_client.get(f"{base}/frames/color") | Assignment / annotation | Updates r from mock_client.get(f'{base}/frames/color'). | Evaluated in test_routes; state changes may affect later calls. | r |
| 281 | assert r.status_code == 404 and mock_client.get(f"{base}/frames/thermal").status_code == 404 | Assertion | Checks r.status_code == 404 and mock_client.get(f'{base}/frames/thermal').status_code == 404. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | # ---- architecture ------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | def test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker(): | Function definition | Binds test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker |
| 288 | used = set() | Assignment / annotation | Updates used from set(). | Evaluated in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker; state changes may affect later calls. | used |
| 289 | for path in (BACKEND / "app").rglob("*.py"): | Iteration | Binds path for members of (BACKEND / 'app').rglob('*.py'). | Repeats the enclosed operations in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker. | Loop body |
| 290 | tree = ast.parse(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker. | path.read_text |
| 291 | used \|= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("perception_worker")} | Assignment / annotation | Updates used from {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith('perception_worker')}. | Evaluated in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker; state changes may affect later calls. | used |
| 292 | assert used == {"perception_worker.protocol", "perception_worker.face_db"} | Assertion | Checks used == {'perception_worker.protocol', 'perception_worker.face_db'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 293 | for module in ("protocol.py", "face_db.py"): | Iteration | Binds module for members of ('protocol.py', 'face_db.py'). | Repeats the enclosed operations in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker. | Loop body |
| 294 | tree = ast.parse((BACKEND / "perception_worker" / module).read_text(encoding="utf-8")) | API call | Invokes (BACKEND / 'perception_worker' / module).read_text with the resolved arguments. | encoding='utf-8'. Runs in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker. | (BACKEND / 'perception_worker' / module).read_text |
| 295 | imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | Assignment / annotation | Updates imported from {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}. | Evaluated in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker; state changes may affect later calls. | imported |
| 296 | imported \|= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and n.module != "__future__"} | Assignment / annotation | Updates imported from {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module and (n.module != '__future__')}. | Evaluated in test_the_api_process_shares_only_the_protocol_and_face_database_with_the_worker; state changes may affect later calls. | imported |
| 297 | assert imported &lt;= {"json", "struct", "sqlite3", "time", "unicodedata", "contextlib", "pathlib", "typing"}, (module, imported) | Assertion | Checks imported &lt;= {'json', 'struct', 'sqlite3', 'time', 'unicodedata', 'contextlib', 'pathlib', 'typing'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | # ---- the real worker's pure parts (OpenCV / numpy) --------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | def test_obstacles_from_depth_and_zones(): | Function definition | Binds test_obstacles_from_depth_and_zones with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_obstacles_from_depth_and_zones |
| 304 | np = pytest.importorskip("numpy") | Assignment / annotation | Updates np from pytest.importorskip('numpy'). | Evaluated in test_obstacles_from_depth_and_zones; state changes may affect later calls. | np |
| 305 | pytest.importorskip("cv2") | Function or method call | Applies pytest.importorskip to 'cv2'. | Runs when test_obstacles_from_depth_and_zones reaches the expression. | pytest.importorskip |
| 306 | from perception_worker.functions import ZONES, Obstacles | Python import | from perception_worker.functions import ZONES, Obstacles | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | d = np.full((480, 640), 4.0, np.float32) | Assignment / annotation | Updates d from np.full((480, 640), 4.0, np.float32). | Evaluated in test_obstacles_from_depth_and_zones; state changes may affect later calls. | d |
| 309 | d[250:400, 200:350] = 0.8 | Assignment / annotation | Updates d[250:400, 200:350] from 0.8. | Evaluated in test_obstacles_from_depth_and_zones; state changes may affect later calls. | d[250:400, 200:350] |
| 310 | d[100:300, 450:520] = 1.7 | Assignment / annotation | Updates d[100:300, 450:520] from 1.7. | Evaluated in test_obstacles_from_depth_and_zones; state changes may affect later calls. | d[100:300, 450:520] |
| 311 | out = Obstacles(dict(ZONES)).run(d) | API call | Invokes Obstacles(dict(ZONES)).run with the resolved arguments. | d. Runs in test_obstacles_from_depth_and_zones. | Obstacles(dict(ZONES)).run |
| 312 | assert [(o["id"], o["distance_m"], o["zone"]) for o in out["obstacles"]] == [(1, 0.8, "warning"), (2, 1.7, "caution")] | Assertion | Checks [(o['id'], o['distance_m'], o['zone']) for o in out['obstacles']] == [(1, 0.8, 'warning'), (2, 1.7, 'caution')]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 313 | assert (out["warning"], out["caution"], out["safe"], out["closest_m"]) == (1, 1, 0, 0.8) | Assertion | Checks (out['warning'], out['caution'], out['safe'], out['closest_m']) == (1, 1, 0, 0.8). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 314 | assert Obstacles(dict(ZONES)).run(np.zeros((48, 64), np.float32))["closest_m"] is None | API call | Invokes Obstacles(dict(ZONES)).run with the resolved arguments. | np.zeros((48, 64), np.float32). Runs in test_obstacles_from_depth_and_zones. | Obstacles(dict(ZONES)).run |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | def test_track_ids_follow_a_box(): | Function definition | Binds test_track_ids_follow_a_box with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | test_track_ids_follow_a_box |
| 318 | pytest.importorskip("cv2") | Function or method call | Applies pytest.importorskip to 'cv2'. | Runs when test_track_ids_follow_a_box reaches the expression. | pytest.importorskip |
| 319 | from perception_worker.functions import IouTracker | Python import | from perception_worker.functions import IouTracker | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | t = IouTracker() | Assignment / annotation | Updates t from IouTracker(). | Evaluated in test_track_ids_follow_a_box; state changes may affect later calls. | t |
| 322 | a, b = {"x": 0, "y": 0, "width": 10, "height": 10}, {"x": 50, "y": 0, "width": 10, "height": 10} | Assignment / annotation | Updates (a, b) from ({'x': 0, 'y': 0, 'width': 10, 'height': 10}, {'x': 50, 'y': 0, 'width': 10, 'height': 10}). | Evaluated in test_track_ids_follow_a_box; state changes may affect later calls. | (a, b) |
| 323 | assert t.update([a, b], 0.0) == [1, 2] | Assertion | Checks t.update([a, b], 0.0) == [1, 2]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 324 | assert t.update([{**b, "x": 51}, {**a, "x": 1}], 0.1) == [2, 1] | Assertion | Checks t.update([{**b, 'x': 51}, {**a, 'x': 1}], 0.1) == [2, 1]. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 325 | assert t.update([a], 5.0) == [3] | Assertion | Checks t.update([a], 5.0) == [3]. | Raises AssertionError on false when assertions are enabled. | Test/caller |

