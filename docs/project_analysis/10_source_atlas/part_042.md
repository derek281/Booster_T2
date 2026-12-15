# Source atlas · Part 42

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_041.md) · [Next part](part_043.md)

<a id="f-2440b3d56f8622"></a>

#### 10.351 Booster_T2/dashboard/backend/app/services/mapping_runtime.py

- Package and format — · python · dashboard Python service. 808 lines.
- Role RTAB-Map mapping of the active robot (Navigation page): head RGB-D camera + IMU..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/mapping.py](part_036.md#f-d7e49394fcacc4), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/mapping_store.py](#f-a2c0f84de4f29f), [Booster_T2/dashboard/backend/app/services/robot_scope.py](#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d).
- Definitions Picked L77, _published L97, _common_prefix L101, _base L110, pick_inputs L116, launch_arguments L205, MappingConfig L216, pgm L243, map_yaml L250, _write_grid L255, _read_grid L261, _write_json L270, _read_json L276, _size_mb L284, _group_cpu_ticks L291, _Run L316, MappingRuntime L329, _odometry L787, _slam L794, _pose L804, ready L89, missing L93, named L138, row L180, from_settings L227, database L235, maps L239, __init__ L330, status L349, configure L394, grid L404, save L411, delete L438, saved_grid L450, shutdown L454, _start L469, _stop L536, _signal L546, _install_problem L552, _decimation L564, _read_output L575, _watch L589, _sample_cpu L626, _source L637, _working_grid L641, _next_disk_seq L651, _set_disk_grid L656, _database L668, _set_meta L674, _map_folder L682, _maps L688, _grid_info L704, _state L712, _inputs L737.

**Original source with line numbers**

```python
    1  """RTAB-Map mapping of the active robot (Navigation page): head RGB-D camera + IMU.
    2  
    3  The dashboard runs RTAB-Map itself, only while the Navigation page maps:
    4  
    5      Start  -> ``ros2 launch mapping/t2_rtabmap.launch.py`` (own process group), inputs picked
    6                from the ROS 2 graph: the head colour + depth (registered) images, camera info,
    7                the IMU (/imu/data or /low_state)
    8      Stop   -> SIGINT to the group: RTAB-Map writes its database, then exits
    9      Save   -> the stopped map is copied under a name (database + map.pgm / map.yaml for
   10                map_server + the grid the page draws)
   11  
   12  RTAB-Map's outputs reach this process through the robot feed (``MappingStore``:
   13  the T2 node's status JSON and the occupancy grid). Mapping reads the robot's
   14  sensors only; it publishes nothing the robot subscribes to. Data lives in
   15  ``$DASHBOARD_DATA_DIR/mapping`` (never inside a robot project).
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  import json
   21  import math
   22  import os
   23  import re
   24  import shutil
   25  import signal
   26  import subprocess
   27  import threading
   28  import time
   29  from collections import deque
   30  from dataclasses import dataclass, field
   31  from pathlib import Path
   32  from typing import Any, Optional
   33  from urllib.parse import quote
   34  
   35  from app.models.common import ErrorCode
   36  from app.models.mapping import (
   37      MAP_NAME_PATTERN,
   38      BodyStatus,
   39      DatabaseStatus,
   40      GridInfo,
   41      InputState,
   42      MapPose,
   43      MappingInput,
   44      MappingRequest,
   45      MappingState,
   46      MappingStatus,
   47      OdometryStatus,
   48      SavedMap,
   49      SlamStatus,
   50  )
   51  from app.models.status import Severity
   52  from app.robots.registry import RobotRegistry
   53  from app.services.errors import ApiProblem
   54  from app.services.log_service import LogService
   55  from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, Classifier, Grid, GraphTopic, MappingStore, generic_camera, make_grid
   56  from app.services.robot_scope import RobotScope
   57  
   58  BACKEND_DIR = Path(__file__).resolve().parents[2]
   59  LAUNCH_FILE = BACKEND_DIR / "mapping" / "t2_rtabmap.launch.py"
   60  # A status older than this: the mapping node is not running (or not reachable).
   61  STATUS_FRESH_S = 3.0
   62  # RTAB-Map writes its database when it stops; a large map takes a while.
   63  STOP_TIMEOUT_S = 60.0
   64  KILL_TIMEOUT_S = 5.0
   65  LOG_LINES = 300
   66  SHOWN_LOG_LINES = 40
   67  OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated")
   68  ANSI = re.compile(r"\x1b\[[0-9;]*m")
   69  # Lines worth showing: warnings, errors and RTAB-Map's own messages (the nodes log at warn level).
   70  SHOWN = re.compile(r"WARN|ERROR|FATAL|rtabmap:|TF plan|Traceback|Error|error:|process has died|exited", re.IGNORECASE)
   71  
   72  
   73  # ---- inputs ------------------------------------------------------------------------------------
   74  
   75  
   76  @dataclass
   77  class Picked:
   78      """The topics mapping uses, chosen from the ROS 2 graph (publishers > 0)."""
   79  
   80      rgb: Optional[str] = None
   81      rgb_transport: str = "raw"
   82      depth: Optional[str] = None
   83      depth_transport: str = "raw"
   84      info: Optional[str] = None
   85      imu: Optional[str] = None  # "robot" (/imu/data) | "low_state"
   86      rows: list[MappingInput] = field(default_factory=list)
   87  
   88      @property
   89      def ready(self) -> bool:
   90          return all((self.rgb, self.depth, self.info, self.imu))
   91  
   92      @property
   93      def missing(self) -> list[str]:
   94          return [row.detail for row in self.rows if row.state == InputState.MISSING]
   95  
   96  
   97  def _published(graph: list[GraphTopic], type_name: str) -> list[str]:
   98      return sorted(t.name for t in graph if type_name in t.types and t.publishers > 0)
   99  
  100  
  101  def _common_prefix(a: str, b: str) -> int:
  102      n = 0
  103      for x, y in zip(a.split("/"), b.split("/")):
  104          if x != y:
  105              break
  106          n += 1
  107      return n
  108  
  109  
  110  def _base(topic: str, transport: str) -> str:
  111      """The image_transport base topic: /x/image_raw/compressed -> /x/image_raw."""
  112      suffix = f"/{transport}"
  113      return topic[: -len(suffix)] if transport != "raw" and topic.endswith(suffix) else topic
  114  
  115  
  116  def pick_inputs(graph: list[GraphTopic], overrides: Optional[dict[str, str]] = None, low_state: str = "/low_state",
  117                  robot_imu: str = "/imu/data", classify: Classifier = generic_camera) -> Picked:
  118      """Head colour and depth images, camera info and the IMU. Raw images are preferred; compressed ones
  119      are read through image_transport (``compressed`` / ``compressedDepth``). ``classify`` tells which
  120      camera an image topic belongs to (the robot feed's rules)."""
  121      overrides = overrides or {}
  122      classify_topic = classify
  123      picked = Picked()
  124      types = {t.name: t.types for t in graph}
  125      usable = lambda name: not any(h in name.lower() for h in OVERLAY_HINTS)  # noqa: E731
  126  
  127      streams = []  # (topic, transport, spec)
  128      for topic in _published(graph, IMAGE):
  129          spec = classify_topic(topic, IMAGE)
  130          if spec is not None and usable(topic):
  131              streams.append((topic, "raw", spec))
  132      for topic in _published(graph, COMPRESSED):
  133          transport = "compressedDepth" if topic.endswith("/compressedDepth") else "compressed" if topic.endswith("/compressed") else None
  134          spec = classify_topic(topic, COMPRESSED)
  135          if transport and spec is not None and usable(topic):
  136              streams.append((topic, transport, spec))
  137  
  138      def named(name: str) -> tuple[str, str]:
  139          """An override topic, read through image_transport when the graph says it is compressed."""
  140          transport = "raw"
  141          if COMPRESSED in types.get(name, ()):
  142              transport = "compressedDepth" if name.endswith("/compressedDepth") else "compressed"
  143          return _base(name, transport), transport
  144  
  145      # Colour: the head camera, a "color" / "rgb" topic, raw before compressed.
  146      if overrides.get("rgb"):
  147          picked.rgb, picked.rgb_transport = named(overrides["rgb"])
  148          spec = classify_topic(overrides["rgb"], IMAGE)
  149          camera = spec.camera if spec is not None else ""
  150      else:
  151          colors = [s for s in streams if s[2].kind == "color" and s[1] != "compressedDepth"]
  152          colors.sort(key=lambda s: (s[2].position != "head", not any(w in s[0] for w in ("color", "rgb")), s[1] != "raw", s[0]))
  153          camera = colors[0][2].camera if colors else ""
  154          if colors:
  155              picked.rgb, picked.rgb_transport = _base(colors[0][0], colors[0][1]), colors[0][1]
  156      # Depth: registered to the colour image (same camera, "aligned" / "registered"), raw before compressed.
  157      if overrides.get("depth"):
  158          picked.depth, picked.depth_transport = named(overrides["depth"])
  159      elif picked.rgb:
  160          depths = [s for s in streams if s[2].kind == "depth" and s[1] in ("raw", "compressedDepth")]
  161          depths.sort(key=lambda s: (s[2].camera != camera, not any(w in s[0] for w in ("aligned", "registered")),
  162                                     s[1] != "raw", -_common_prefix(s[0], picked.rgb or ""), s[0]))
  163          if depths:
  164              picked.depth, picked.depth_transport = _base(depths[0][0], depths[0][1]), depths[0][1]
  165      # Camera info of the colour image: next to it first.
  166      infos = [t for t in _published(graph, CAMERA_INFO) if usable(t)]
  167      if overrides.get("info"):
  168          picked.info = overrides["info"]
  169      elif picked.rgb:
  170          folder = picked.rgb.rsplit("/", 1)[0]
  171          infos.sort(key=lambda t: (t != f"{folder}/camera_info", t.rsplit("/", 1)[0] != folder,
  172                                    not any(w in t for w in ("color", "rgb")), -_common_prefix(t, picked.rgb or ""), t))
  173          picked.info = infos[0] if infos else None
  174      # IMU: the robot's /imu/data when it has one, else /low_state's IMU (the T2 node converts it).
  175      if any(t.name == robot_imu and IMU in t.types and t.publishers > 0 for t in graph):
  176          picked.imu = "robot"
  177      elif any(t.name == low_state and t.publishers > 0 for t in graph):
  178          picked.imu = "low_state"
  179  
  180      def row(key: str, label: str, topic: Optional[str], transport: str, missing: str, ok_detail: str = "") -> MappingInput:
  181          if topic is None:
  182              return MappingInput(key=key, label=label, state=InputState.MISSING, detail=missing)  # type: ignore[arg-type]
  183          return MappingInput(key=key, label=label, state=InputState.OK, source=topic,  # type: ignore[arg-type]
  184                              value=None if transport == "raw" else transport, detail=ok_detail)
  185  
  186      picked.rows.append(row("color", "Head colour", picked.rgb, picked.rgb_transport,
  187                             "No head colour image (sensor_msgs/Image) with a publisher on the ROS 2 graph"))
  188      depth = row("depth", "Head depth", picked.depth, picked.depth_transport,
  189                  "No depth image with a publisher on the ROS 2 graph: RTAB-Map needs depth registered to the colour image")
  190      if picked.depth and not any(w in picked.depth for w in ("aligned", "registered")):
  191          depth.state = InputState.WARNING
  192          depth.detail = "Used as registered to the colour image (its name does not say aligned / registered): check the camera driver"
  193      picked.rows.append(depth)
  194      picked.rows.append(row("camera_info", "Camera info", picked.info, "raw", "No camera info for the colour image on the ROS 2 graph"))
  195      imu_topic = robot_imu if picked.imu == "robot" else low_state if picked.imu == "low_state" else None
  196      picked.rows.append(row("imu", "IMU", imu_topic, "raw", f"No IMU: neither {robot_imu} nor {low_state} has a publisher",
  197                             "The robot's IMU" if picked.imu == "robot" else "/low_state's IMU, converted by the T2 mapping node"))
  198      picked.rows.append(MappingInput(key="tf", label="Camera TF", state=InputState.WAITING,
  199                                      detail="Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere"))
  200      picked.rows.append(MappingInput(key="clock", label="Robot clock", state=InputState.WAITING,
  201                                      detail="Measured at start from the camera's stamps"))
  202      return picked
  203  
  204  
  205  def launch_arguments(*, rgb: str, depth: str, info: str, database: str, new_map: bool, decimation: int,
  206                       rgb_transport: str = "raw", depth_transport: str = "raw", low_state: str = "/low_state") -> list[str]:
  207      return [f"rgb_topic:={rgb}", f"depth_topic:={depth}", f"camera_info_topic:={info}", f"database_path:={database}",
  208              f"new_map:={'true' if new_map else 'false'}", f"decimation:={decimation}", f"image_transport:={rgb_transport}",
  209              f"depth_transport:={depth_transport}", f"low_state_topic:={low_state}"]
  210  
  211  
  212  # ---- files -------------------------------------------------------------------------------------
  213  
  214  
  215  @dataclass
  216  class MappingConfig:
  217      root: Path  # $DASHBOARD_DATA_DIR/mapping
  218      ros_domain_id: Optional[int] = None
  219      command: tuple[str, ...] = ("ros2", "launch", str(LAUNCH_FILE))
  220      overrides: dict[str, str] = field(default_factory=dict)
  221      low_state_topic: str = "/low_state"
  222      stop_timeout_s: float = STOP_TIMEOUT_S
  223      # None: the ROS 2 tools must be on PATH and RTAB-Map installed (checked at start).
  224      check_install: bool = True
  225  
  226      @classmethod
  227      def from_settings(cls, settings: Any) -> "MappingConfig":
  228          base = Path(settings.data_dir or Path.home() / ".local" / "share" / "robot_dashboard")
  229          overrides = {key: os.environ[f"DASHBOARD_MAPPING_{env}_TOPIC"] for key, env in (("rgb", "RGB"), ("depth", "DEPTH"), ("info", "CAMERA_INFO"))
  230                       if os.environ.get(f"DASHBOARD_MAPPING_{env}_TOPIC")}
  231          return cls(root=base / "mapping", ros_domain_id=settings.ros_domain_id, overrides=overrides,
  232                     low_state_topic=settings.robot_topics.low_state)
  233  
  234      @property
  235      def database(self) -> Path:
  236          return self.root / "rtabmap.db"
  237  
  238      @property
  239      def maps(self) -> Path:
  240          return self.root / "maps"
  241  
  242  
  243  def pgm(grid: Grid) -> bytes:
  244      """map_server image: free 254, occupied 0, unknown 205, top row = the grid's last row."""
  245      lut = bytes(254 if v <= 25 else 0 if 65 <= v <= 100 else 205 for v in range(256))
  246      rows = [grid.data[r * grid.width:(r + 1) * grid.width].translate(lut) for r in range(grid.height - 1, -1, -1)]
  247      return f"P5\n# RTAB-Map (dashboard)\n{grid.width} {grid.height}\n255\n".encode() + b"".join(rows)
  248  
  249  
  250  def map_yaml(grid: Grid, image: str = "map.pgm") -> str:
  251      return (f"image: {image}\nresolution: {grid.resolution:.6f}\norigin: [{grid.origin_x:.6f}, {grid.origin_y:.6f}, 0.0]\n"
  252              "negate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.25\n")
  253  
  254  
  255  def _write_grid(folder: Path, grid: Grid, extra: Optional[dict[str, Any]] = None) -> None:
  256      folder.mkdir(parents=True, exist_ok=True)
  257      (folder / "grid.bin").write_bytes(grid.data)
  258      _write_json(folder / "grid.json", {**grid.meta, **(extra or {})})
  259  
  260  
  261  def _read_grid(folder: Path, seq: int = 0) -> Optional[Grid]:
  262      try:
  263          meta = json.loads((folder / "grid.json").read_text())
  264          return make_grid(seq, int(meta["width"]), int(meta["height"]), float(meta["resolution"]), float(meta["origin_x"]),
  265                           float(meta["origin_y"]), (folder / "grid.bin").read_bytes())
  266      except (OSError, ValueError, KeyError):
  267          return None
  268  
  269  
  270  def _write_json(path: Path, data: dict[str, Any]) -> None:
  271      tmp = path.with_suffix(path.suffix + ".tmp")
  272      tmp.write_text(json.dumps(data, indent=1))
  273      os.replace(tmp, path)
  274  
  275  
  276  def _read_json(path: Path) -> dict[str, Any]:
  277      try:
  278          data = json.loads(path.read_text())
  279          return data if isinstance(data, dict) else {}
  280      except (OSError, ValueError):
  281          return {}
  282  
  283  
  284  def _size_mb(path: Path) -> Optional[float]:
  285      try:
  286          return round(path.stat().st_size / 1e6, 1)
  287      except OSError:
  288          return None
  289  
  290  
  291  def _group_cpu_ticks(pgid: int) -> Optional[int]:
  292      """utime + stime of every process in the group (Linux /proc)."""
  293      total, found = 0, False
  294      try:
  295          entries = os.listdir("/proc")
  296      except OSError:
  297          return None
  298      for entry in entries:
  299          if not entry.isdigit():
  300              continue
  301          try:
  302              with open(f"/proc/{entry}/stat", encoding="ascii", errors="replace") as f:
  303                  fields = f.read().rsplit(")", 1)[1].split()
  304          except (OSError, IndexError):
  305              continue
  306          if len(fields) > 12 and fields[2] == str(pgid):
  307              total += int(fields[11]) + int(fields[12])
  308              found = True
  309      return total if found else None
  310  
  311  
  312  # ---- the runtime -------------------------------------------------------------------------------
  313  
  314  
  315  @dataclass
  316  class _Run:
  317      proc: subprocess.Popen[bytes]
  318      robot_id: str
  319      mode: str
  320      started: float  # monotonic
  321      stop_requested: Optional[float] = None  # monotonic
  322      ended: bool = False
  323      reader: Optional[threading.Thread] = None
  324      cpu_ticks: Optional[int] = None
  325      cpu_at: float = 0.0
  326      cpu_percent: Optional[float] = None
  327  
  328  
  329  class MappingRuntime:
  330      def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: MappingConfig) -> None:
  331          self._registry = registry
  332          self._scope = scope
  333          self._logs = logs
  334          self.config = config
  335          self._lock = threading.RLock()
  336          self._run: Optional[_Run] = None
  337          self._log: deque[str] = deque(maxlen=LOG_LINES)
  338          self._error: Optional[str] = None
  339          # The last run's last status (its trajectory stays on the page after it stops).
  340          self._last: Optional[dict[str, Any]] = None
  341          # The working map's grid as last saved to disk (shown when RTAB-Map has published none).
  342          self._disk: Optional[Grid] = None
  343          self._disk_read = False
  344          # Grids read from disk get their own (negative) numbers, so the page refetches when one replaces another.
  345          self._disk_seq = 0
  346  
  347      # ---- API -----------------------------------------------------------------------------------
  348  
  349      def status(self, robot_id: str) -> MappingStatus:
  350          adapter = self._scope.resolve(robot_id, allow_active=True)
  351          rid = adapter.robot_id
  352          active = rid == self._registry.active().id
  353          source: Optional[MappingStore] = adapter.mapping_source()
  354          now = time.monotonic()
  355          base = dict(robot_id=rid, server_time=time.time() * 1000.0, active=active)
  356          files = dict(database=self._database(), maps=self._maps(rid))
  357          if source is None:
  358              return MappingStatus(**base, **files, available=False, state=MappingState.UNAVAILABLE, detail=adapter.mapping_detail(),
  359                                   grid=self._grid_info(rid, self._working_grid(None, None), now))
  360          with self._lock:
  361              run = self._run if self._run is not None and self._run.robot_id == rid else None
  362              log = [line for line in self._log if SHOWN.search(line)][-SHOWN_LOG_LINES:]
  363              error = self._error
  364              last = self._last
  365          status, age = source.status()
  366          fresh = run is not None and status is not None and age is not None and age < STATUS_FRESH_S
  367          if run is not None and fresh:
  368              with self._lock:
  369                  self._last = status
  370          shown = status if fresh else (last if run is None else None)
  371          graph, _ = source.graph()
  372          picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify)
  373          inputs = self._inputs(picked, status if fresh else None, adapter)
  374          state, detail = self._state(run, status if fresh else None, error, source, picked, active, adapter.descriptor.name)
  375          grid = self._working_grid(source, run)
  376          running = run is not None and not run.ended
  377          return MappingStatus(
  378              **base, **files, available=True, state=state, detail=detail,
  379              mode=run.mode if run else None, elapsed_s=round(now - run.started, 1) if run else None,  # type: ignore[arg-type]
  380              pid=run.proc.pid if running and run else None, cpu_percent=run.cpu_percent if running and run else None,
  381              inputs=inputs,
  382              odometry=_odometry(status) if fresh else None,
  383              slam=_slam(shown, live=fresh) if shown else None,
  384              body=BodyStatus(**(status or {}).get("body", {})) if fresh else None,
  385              pose=_pose(status) if fresh else None,
  386              path=[(float(x), float(y)) for x, y in (shown or {}).get("path", [])],
  387              grid=self._grid_info(rid, grid, now),
  388              log=log,
  389              can_start=active and run is None and picked.ready,
  390              can_stop=running and run is not None and run.stop_requested is None,
  391              can_save=run is None and self.config.database.is_file() and grid is not None,
  392          )
  393  
  394      def configure(self, robot_id: str, request: MappingRequest) -> MappingStatus:
  395          """Start or stop mapping for this robot (it must be the active robot)."""
  396          adapter = self._scope.resolve(robot_id)
  397          rid = adapter.robot_id
  398          if request.run:
  399              self._start(adapter, request)
  400          else:
  401              self._stop(rid, "Mapping stopped")
  402          return self.status(rid)
  403  
  404      def grid(self, robot_id: str, seq: Optional[int]) -> Optional[Grid]:
  405          adapter = self._scope.resolve(robot_id, allow_active=True)
  406          with self._lock:
  407              run = self._run if self._run is not None and self._run.robot_id == adapter.robot_id else None
  408          grid = self._working_grid(adapter.mapping_source(), run)
  409          return grid if grid is not None and (seq is None or grid.seq == seq) else None
  410  
  411      def save(self, robot_id: str, name: str) -> MappingStatus:
  412          adapter = self._scope.resolve(robot_id)
  413          rid = adapter.robot_id
  414          folder = self._map_folder(name)
  415          source = adapter.mapping_source()
  416          with self._lock:
  417              if self._run is not None:
  418                  raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Stop mapping first: RTAB-Map writes its database when it stops", robot_id=rid)
  419              grid = self._working_grid(source, None)
  420              if not self.config.database.is_file() or grid is None:
  421                  raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to save yet", robot_id=rid)
  422              if folder.exists():
  423                  raise ApiProblem(ErrorCode.COMMAND_REJECTED, f"A map named '{name}' already exists", robot_id=rid, details={"name": name})
  424              tmp = folder.with_name(f".{folder.name}.saving")
  425              shutil.rmtree(tmp, ignore_errors=True)
  426              tmp.mkdir(parents=True)
  427              shutil.copy2(self.config.database, tmp / "rtabmap.db")
  428              (tmp / "map.pgm").write_bytes(pgm(grid))
  429              (tmp / "map.yaml").write_text(map_yaml(grid))
  430              nodes = (self._last or {}).get("slam", {}).get("node_id")
  431              _write_grid(tmp, grid, {"created_ms": time.time() * 1000.0, "nodes": nodes, "robot_id": rid})
  432              os.replace(tmp, folder)
  433              self._set_meta(unsaved=False, loaded_from=name)
  434          self._logs.add(Severity.INFO, "navigation", f"Map saved as '{name}'", robot_id=rid, category="navigation", code="mapping_saved",
  435                         details={"folder": str(folder)})
  436          return self.status(rid)
  437  
  438      def delete(self, robot_id: str, name: str) -> MappingStatus:
  439          rid = self._scope.resolve(robot_id).robot_id
  440          folder = self._map_folder(name)
  441          if not folder.is_dir():
  442              raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{name}'", robot_id=rid, details={"name": name})
  443          shutil.rmtree(folder)
  444          meta = _read_json(self.config.root / "state.json")
  445          if meta.get("loaded_from") == name:
  446              self._set_meta(loaded_from=None)
  447          self._logs.add(Severity.INFO, "navigation", f"Saved map '{name}' deleted", robot_id=rid, category="navigation", code="mapping_deleted")
  448          return self.status(rid)
  449  
  450      def saved_grid(self, robot_id: str, name: str) -> Optional[Grid]:
  451          self._scope.resolve(robot_id, allow_active=True)
  452          return _read_grid(self._map_folder(name))
  453  
  454      def shutdown(self) -> None:
  455          with self._lock:
  456              run = self._run
  457          if run is None:
  458              return
  459          self._stop(run.robot_id, "Dashboard shutting down: mapping stopped")
  460          deadline = time.monotonic() + self.config.stop_timeout_s + KILL_TIMEOUT_S + 1.0
  461          while time.monotonic() < deadline:
  462              with self._lock:
  463                  if self._run is None:
  464                      return
  465              time.sleep(0.2)
  466  
  467      # ---- start / stop ----------------------------------------------------------------------------
  468  
  469      def _start(self, adapter: Any, request: MappingRequest) -> None:
  470          rid = adapter.robot_id
  471          active = self._registry.active().id
  472          if rid != active:
  473              raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
  474                               f"Mapping runs on the active robot's sensors only; {adapter.descriptor.name} is not the active robot",
  475                               robot_id=rid, details={"active_robot_id": active})
  476          source: Optional[MappingStore] = adapter.mapping_source()
  477          if source is None:
  478              raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, adapter.mapping_detail(), robot_id=rid)
  479          with self._lock:
  480              if self._run is not None:
  481                  if self._run.stop_requested is not None:
  482                      raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping is still stopping (RTAB-Map is writing its database)", robot_id=rid)
  483                  return  # already mapping
  484          problem = self._install_problem()
  485          if problem:
  486              raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, problem, robot_id=rid)
  487          graph, _ = source.graph()
  488          picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify)
  489          if not picked.ready:
  490              raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping cannot start: " + "; ".join(picked.missing), robot_id=rid,
  491                               details={"missing": [r.key for r in picked.rows if r.state == InputState.MISSING]})
  492          root, db = self.config.root, self.config.database
  493          root.mkdir(parents=True, exist_ok=True)
  494          new_map = request.mode == "new"
  495          loaded_from = _read_json(root / "state.json").get("loaded_from")
  496          if request.map:
  497              saved = self._map_folder(request.map)
  498              if not (saved / "rtabmap.db").is_file():
  499                  raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{request.map}'", robot_id=rid)
  500              shutil.copy2(saved / "rtabmap.db", db)
  501              self._set_disk_grid(_read_grid(saved, seq=self._next_disk_seq()))  # shown until RTAB-Map publishes the loaded map
  502              source.clear_run(keep_grid=False)
  503              new_map, loaded_from = False, request.map
  504          elif not new_map and not db.is_file():
  505              raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to continue: start a new map", robot_id=rid)
  506          else:
  507              source.clear_run(keep_grid=not new_map)
  508          if new_map:
  509              loaded_from = None
  510              self._set_disk_grid(None)  # RTAB-Map deletes the database: the old grid is gone too
  511          args = launch_arguments(rgb=picked.rgb or "", depth=picked.depth or "", info=picked.info or "", database=str(db),
  512                                  new_map=new_map, decimation=self._decimation(adapter, picked), rgb_transport=picked.rgb_transport,
  513                                  depth_transport=picked.depth_transport, low_state=self.config.low_state_topic)
  514          env = dict(os.environ)
  515          if self.config.ros_domain_id is not None:
  516              env["ROS_DOMAIN_ID"] = str(self.config.ros_domain_id)  # the domain the dashboard itself joined
  517          try:
  518              proc = subprocess.Popen([*self.config.command, *args], cwd=str(BACKEND_DIR), env=env, stdin=subprocess.DEVNULL,
  519                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
  520          except OSError as exc:
  521              raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"RTAB-Map could not start: {exc}", robot_id=rid) from exc
  522          mode = "new" if new_map else "continue"
  523          run = _Run(proc=proc, robot_id=rid, mode=mode, started=time.monotonic())
  524          with self._lock:
  525              self._run, self._error, self._last = run, None, None
  526              self._log.clear()
  527              self._set_meta(unsaved=True, loaded_from=loaded_from)
  528          (root / "launch.pid").write_text(str(proc.pid))
  529          run.reader = threading.Thread(target=self._read_output, args=(run,), name="mapping-log", daemon=True)
  530          run.reader.start()
  531          threading.Thread(target=self._watch, args=(run,), name="mapping-watch", daemon=True).start()
  532          what = f"continuing '{loaded_from}'" if loaded_from and mode == "continue" else "continuing the working map" if mode == "continue" else "new map"
  533          self._logs.add(Severity.INFO, "navigation", f"Mapping started ({what})", robot_id=rid, category="navigation", code="mapping_started",
  534                         details={"rgb": picked.rgb, "depth": picked.depth, "camera_info": picked.info, "imu": picked.imu, "pid": proc.pid})
  535  
  536      def _stop(self, robot_id: str, reason: str) -> None:
  537          with self._lock:
  538              run = self._run
  539              if run is None or run.robot_id != robot_id or run.stop_requested is not None:
  540                  return
  541              run.stop_requested = time.monotonic()
  542          self._signal(run, signal.SIGINT)
  543          self._logs.add(Severity.INFO, "navigation", reason, robot_id=robot_id, category="navigation", code="mapping_stopped")
  544  
  545      @staticmethod
  546      def _signal(run: _Run, sig: int) -> None:
  547          try:
  548              os.killpg(run.proc.pid, sig)
  549          except (ProcessLookupError, PermissionError):
  550              pass
  551  
  552      def _install_problem(self) -> Optional[str]:
  553          if not self.config.check_install:
  554              return None
  555          if shutil.which(self.config.command[0]) is None:
  556              return f"'{self.config.command[0]}' is not on PATH: start the dashboard with --ros (ROS 2 sourced)"
  557          prefixes = os.environ.get("AMENT_PREFIX_PATH", "").split(os.pathsep)
  558          for package in ("rtabmap_slam", "rtabmap_odom", "rtabmap_sync"):
  559              if not any((Path(p) / "share" / "ament_index" / "resource_index" / "packages" / package).exists() for p in prefixes if p):
  560                  return f"RTAB-Map is not installed ({package} not found): install ros-humble-rtabmap-ros"
  561          return None
  562  
  563      @staticmethod
  564      def _decimation(adapter: Any, picked: Picked) -> int:
  565          """Half resolution for HD colour images (odometry and the grid do not need more)."""
  566          try:
  567              streams = adapter.camera_streams().cameras
  568          except Exception:  # noqa: BLE001 - only a hint
  569              return 1
  570          for stream in streams:
  571              if stream.topic.startswith(picked.rgb or "\0") and stream.width:
  572                  return 2 if stream.width >= 1280 else 1
  573          return 1
  574  
  575      def _read_output(self, run: _Run) -> None:
  576          log_path = self.config.root / "rtabmap.log"
  577          try:
  578              with open(log_path, "ab") as log_file:
  579                  assert run.proc.stdout is not None
  580                  for raw in iter(run.proc.stdout.readline, b""):
  581                      log_file.write(raw)
  582                      line = ANSI.sub("", raw.decode("utf-8", "replace")).rstrip()
  583                      if line:
  584                          with self._lock:
  585                              self._log.append(line)
  586          except OSError:
  587              pass
  588  
  589      def _watch(self, run: _Run) -> None:
  590          """Ends the run when the process exits; stops it when the active robot changes; kills a stuck stop."""
  591          while run.proc.poll() is None:
  592              time.sleep(0.5)
  593              self._sample_cpu(run)
  594              if run.stop_requested is None and self._registry.active().id != run.robot_id:
  595                  self._stop(run.robot_id, "Active robot changed: mapping stopped")
  596              if run.stop_requested is not None:
  597                  waited = time.monotonic() - run.stop_requested
  598                  if waited > self.config.stop_timeout_s + KILL_TIMEOUT_S:
  599                      self._signal(run, signal.SIGKILL)
  600                  elif waited > self.config.stop_timeout_s:
  601                      self._signal(run, signal.SIGTERM)
  602          code = run.proc.wait()
  603          self._signal(run, signal.SIGTERM)  # nothing of the group may outlive the launch
  604          if run.reader is not None:
  605              run.reader.join(timeout=2.0)  # the last lines (RTAB-Map's save message, the error) are read
  606          error = None
  607          if run.stop_requested is None:
  608              with self._lock:
  609                  last = [line for line in self._log if SHOWN.search(line)][-3:]
  610              error = f"RTAB-Map exited by itself (code {code})" + (f": {last[-1]}" if last else "")
  611          with self._lock:
  612              run.ended = True
  613              if self._run is run:
  614                  self._run, self._error = None, error
  615          source = self._source(run.robot_id)
  616          grid = source.grid() if source is not None else None
  617          if grid is not None:
  618              self._set_disk_grid(grid)
  619          try:
  620              (self.config.root / "launch.pid").unlink()
  621          except OSError:
  622              pass
  623          if error:
  624              self._logs.add(Severity.ERROR, "navigation", error, robot_id=run.robot_id, category="navigation", code="mapping_failed")
  625  
  626      def _sample_cpu(self, run: _Run) -> None:
  627          now = time.monotonic()
  628          if now - run.cpu_at < 2.0:
  629              return
  630          ticks = _group_cpu_ticks(run.proc.pid)
  631          if ticks is not None and run.cpu_ticks is not None:
  632              run.cpu_percent = round(100.0 * (ticks - run.cpu_ticks) / os.sysconf("SC_CLK_TCK") / (now - run.cpu_at), 1)
  633          run.cpu_ticks, run.cpu_at = ticks, now
  634  
  635      # ---- status helpers ------------------------------------------------------------------------
  636  
  637      def _source(self, robot_id: str) -> Optional[MappingStore]:
  638          adapter = self._registry.adapter(robot_id)
  639          return adapter.mapping_source() if adapter is not None else None
  640  
  641      def _working_grid(self, source: Optional[MappingStore], run: Optional[_Run]) -> Optional[Grid]:
  642          """RTAB-Map's latest grid, else the working map's grid on disk (not during a new map's run)."""
  643          grid = source.grid() if source is not None else None
  644          if grid is not None or (run is not None and run.mode == "new"):
  645              return grid
  646          with self._lock:
  647              if not self._disk_read:
  648                  self._disk, self._disk_read = _read_grid(self.config.root, seq=self._next_disk_seq()), True
  649              return self._disk
  650  
  651      def _next_disk_seq(self) -> int:
  652          with self._lock:
  653              self._disk_seq -= 1
  654              return self._disk_seq
  655  
  656      def _set_disk_grid(self, grid: Optional[Grid]) -> None:
  657          with self._lock:
  658              self._disk, self._disk_read = grid, True
  659              try:
  660                  if grid is None:
  661                      for name in ("grid.bin", "grid.json"):
  662                          (self.config.root / name).unlink(missing_ok=True)
  663                  else:
  664                      _write_grid(self.config.root, grid)
  665              except OSError:
  666                  pass
  667  
  668      def _database(self) -> DatabaseStatus:
  669          meta = _read_json(self.config.root / "state.json")
  670          db = self.config.database
  671          return DatabaseStatus(path=str(db), exists=db.is_file(), size_mb=_size_mb(db), unsaved=bool(meta.get("unsaved")),
  672                                loaded_from=meta.get("loaded_from"))
  673  
  674      def _set_meta(self, **changes: Any) -> None:
  675          path = self.config.root / "state.json"
  676          try:
  677              path.parent.mkdir(parents=True, exist_ok=True)
  678              _write_json(path, {**_read_json(path), **changes})
  679          except OSError:
  680              pass
  681  
  682      def _map_folder(self, name: str) -> Path:
  683          if not re.match(MAP_NAME_PATTERN, name) or name.strip() != name:
  684              raise ApiProblem(ErrorCode.INVALID_REQUEST, "Map names use letters, digits, spaces, '-', '_' and '.' (at most 40)",
  685                               details={"name": name})
  686          return self.config.maps / name
  687  
  688      def _maps(self, rid: str) -> list[SavedMap]:
  689          out: list[SavedMap] = []
  690          try:
  691              folders = [f for f in self.config.maps.iterdir() if f.is_dir() and not f.name.startswith(".")]
  692          except OSError:
  693              return out
  694          for folder in folders:
  695              meta = _read_json(folder / "grid.json")
  696              if not meta:
  697                  continue
  698              out.append(SavedMap(name=folder.name, created_ms=float(meta.get("created_ms") or 0.0), size_mb=_size_mb(folder / "rtabmap.db") or 0.0,
  699                                  width=meta.get("width"), height=meta.get("height"), resolution_m=meta.get("resolution"), nodes=meta.get("nodes"),
  700                                  grid_url=f"/api/robots/{rid}/navigation/maps/{quote(folder.name)}/grid"))
  701          return sorted(out, key=lambda m: -m.created_ms)
  702  
  703      @staticmethod
  704      def _grid_info(rid: str, grid: Optional[Grid], now: float) -> Optional[GridInfo]:
  705          if grid is None:
  706              return None
  707          cell = grid.resolution * grid.resolution
  708          return GridInfo(seq=grid.seq, width=grid.width, height=grid.height, resolution_m=grid.resolution, origin_x=grid.origin_x,
  709                          origin_y=grid.origin_y, url=f"/api/robots/{rid}/navigation/mapping/grid?seq={grid.seq}",
  710                          age_s=round(now - grid.received, 1), free_m2=round(grid.free * cell, 2), occupied_m2=round(grid.occupied * cell, 2))
  711  
  712      def _state(self, run: Optional[_Run], status: Optional[dict[str, Any]], error: Optional[str], source: MappingStore,
  713                 picked: Picked, active: bool, name: str) -> tuple[MappingState, str]:
  714          if run is not None and run.stop_requested is not None:
  715              return MappingState.STOPPING, "Stopping: RTAB-Map is writing its database"
  716          if run is not None:
  717              if status is None:
  718                  return MappingState.STARTING, "Starting RTAB-Map…"
  719              if status.get("tf") is None:
  720                  return MappingState.STARTING, "Measuring the robot's clock and /tf before publishing the camera TF and IMU…"
  721              odometry = status.get("odometry", {})
  722              if not odometry.get("rate_hz"):
  723                  return MappingState.STARTING, "Waiting for visual odometry (head colour + depth, IMU)…"
  724              if odometry.get("lost"):
  725                  return MappingState.MAPPING, "Odometry lost: move the head camera back towards a textured, mapped place"
  726              return MappingState.MAPPING, "Mapping: walk the robot slowly; revisit places to close loops"
  727          if error:
  728              return MappingState.ERROR, error
  729          if source.error:
  730              return MappingState.ERROR, source.error
  731          if not active:
  732              return MappingState.IDLE, f"{name} is not the active robot: mapping runs on the active robot's sensors only"
  733          if not picked.ready:
  734              return MappingState.IDLE, "Mapping cannot start: " + "; ".join(picked.missing)
  735          return MappingState.IDLE, "Ready: start a new map, or continue the working map or a saved one"
  736  
  737      def _inputs(self, picked: Picked, status: Optional[dict[str, Any]], adapter: Any) -> list[MappingInput]:
  738          rows = [row.model_copy() for row in picked.rows]
  739          if status is None:
  740              return rows
  741          by_key = {row.key: row for row in rows}
  742          fps = {}
  743          try:
  744              fps = {s.topic: s for s in adapter.camera_streams().cameras}
  745          except Exception:  # noqa: BLE001 - the camera list is only a hint here
  746              pass
  747          info = status.get("camera_info", {})
  748          for key in ("color", "depth"):
  749              row = by_key[key]
  750              stream = next((s for t, s in fps.items() if row.source and t.startswith(row.source)), None)
  751              if stream is not None and stream.width:
  752                  row.value = f"{stream.width}×{stream.height}" + (f" · {stream.fps:.0f} FPS" if stream.fps else "")
  753          row = by_key["camera_info"]
  754          if info.get("rate_hz"):
  755              row.value = f"{info.get('width')}×{info.get('height')} · {info['rate_hz']:.0f} Hz"
  756              row.detail = f"Frame {info.get('frame')}"
  757          else:
  758              row.state, row.detail = InputState.WAITING, "No camera info received yet"
  759          imu = status.get("imu", {})
  760          row = by_key["imu"]
  761          if imu.get("rate_hz"):
  762              row.value = f"{imu['rate_hz']:.0f} Hz"
  763              row.detail = (f"The robot's {imu.get('robot_topic')}" if imu.get("source") == "robot" else
  764                            f"/low_state's IMU, converted ({status.get('low_state', {}).get('rate_hz') or 0:.0f} Hz in)") + f", frame {imu.get('frame')}"
  765              if imu.get("warning"):
  766                  row.state, row.detail = InputState.WARNING, imu["warning"]
  767          elif status.get("tf") is not None:
  768              row.state, row.detail = InputState.WAITING, "No IMU messages yet"
  769          tf = status.get("tf")
  770          row = by_key["tf"]
  771          if tf is not None:
  772              row.source = tf.get("camera_frame")
  773              row.state = InputState.WARNING if tf.get("warnings") else InputState.OK
  774              row.detail = "; ".join([tf.get("detail", "")] + list(tf.get("warnings", [])))
  775          clock = status.get("clock", {})
  776          row = by_key["clock"]
  777          if clock.get("mode") == "synced":
  778              row.state, row.value, row.detail = InputState.OK, "synced", "The robot's clock agrees with this computer's"
  779          elif clock.get("mode") == "offset":
  780              row.state, row.value = InputState.WARNING, f"{clock.get('offset_s', 0):+.2f} s"
  781              row.detail = "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)"
  782          for err in status.get("errors", []):
  783              rows.append(MappingInput(key="clock", label="Mapping node", state=InputState.MISSING, detail=str(err)))
  784          return rows
  785  
  786  
  787  def _odometry(status: dict[str, Any]) -> OdometryStatus:
  788      o = status.get("odometry", {})
  789      tracking = "WAITING" if not o.get("rate_hz") else "LOST" if o.get("lost") else "OK"
  790      return OdometryStatus(tracking=tracking, inliers=o.get("inliers"), features=o.get("features"), time_ms=o.get("time_ms"),  # type: ignore[arg-type]
  791                            rate_hz=o.get("rate_hz"), lost_events=int(o.get("lost_events") or 0))
  792  
  793  
  794  def _slam(status: dict[str, Any], live: bool = True) -> SlamStatus:
  795      """The SLAM graph; after a run only what describes the map (no update time or rate)."""
  796      s = status.get("slam", {})
  797      path = status.get("path", [])
  798      length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])) if len(path) > 1 else None
  799      return SlamStatus(nodes=s.get("node_id"), working_memory=s.get("working_memory"), loop_closures=int(s.get("loop_closures") or 0),
  800                        last_loop_id=s.get("last_loop_id"), time_ms=s.get("time_ms") if live else None, rate_hz=s.get("rate_hz") if live else None,
  801                        path_length_m=round(length, 2) if length is not None else None)
  802  
  803  
  804  def _pose(status: dict[str, Any]) -> Optional[MapPose]:
  805      p = status.get("pose")
  806      if not p or p.get("x") is None or p.get("y") is None:
  807          return None
  808      return MapPose(frame=p.get("frame") or "map", x=p["x"], y=p["y"], z=p.get("z"), yaw=p.get("yaw"))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """RTAB-Map mapping of the active robot (Navigation page): head RGB-D camera + IMU. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The dashboard runs RTAB-Map itself, only while the Navigation page maps: | Statement / continuation | Contributes The dashboard runs RTAB-Map itself, only while the Navigation page maps: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | Start  -&gt; ``ros2 launch mapping/t2_rtabmap.launch.py`` (own process group), inputs picked | Statement / continuation | Contributes Start -&gt; ``ros2 launch mapping/t2_rtabmap.launch.py`` (own process group), inputs picked to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | from the ROS 2 graph: the head colour + depth (registered) images, camera info, | Statement / continuation | Contributes from the ROS 2 graph: the head colour + depth (registered) images, camera info, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | the IMU (/imu/data or /low_state) | Statement / continuation | Contributes the IMU (/imu/data or /low_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Stop   -&gt; SIGINT to the group: RTAB-Map writes its database, then exits | Statement / continuation | Contributes Stop -&gt; SIGINT to the group: RTAB-Map writes its database, then exits to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | Save   -&gt; the stopped map is copied under a name (database + map.pgm / map.yaml for | Statement / continuation | Contributes Save -&gt; the stopped map is copied under a name (database + map.pgm / map.yaml for to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | map_server + the grid the page draws) | Statement / continuation | Contributes map_server + the grid the page draws) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | RTAB-Map's outputs reach this process through the robot feed (``MappingStore``: | Statement / continuation | Contributes RTAB-Map's outputs reach this process through the robot feed (``MappingStore``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | the T2 node's status JSON and the occupancy grid). Mapping reads the robot's | Statement / continuation | Contributes the T2 node's status JSON and the occupancy grid). Mapping reads the robot's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | sensors only; it publishes nothing the robot subscribes to. Data lives in | Statement / continuation | Contributes sensors only; it publishes nothing the robot subscribes to. Data lives in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ``$DASHBOARD_DATA_DIR/mapping`` (never inside a robot project). | Statement / continuation | Contributes ``$DASHBOARD_DATA_DIR/mapping`` (never inside a robot project). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import shutil | Python import | import shutil | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from urllib.parse import quote | Python import | from urllib.parse import quote | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.models.mapping import ( | Python import | from app.models.mapping import MAP_NAME_PATTERN, BodyStatus, DatabaseStatus, GridInfo, InputState, MapPose, MappingInput, MappingRequest, MappingState, MappingStatus, Odometr… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | MAP_NAME_PATTERN, | Statement / continuation | Contributes MAP_NAME_PATTERN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | BodyStatus, | Statement / continuation | Contributes BodyStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | DatabaseStatus, | Statement / continuation | Contributes DatabaseStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | GridInfo, | Statement / continuation | Contributes GridInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | InputState, | Statement / continuation | Contributes InputState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | MapPose, | Statement / continuation | Contributes MapPose, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | MappingInput, | Statement / continuation | Contributes MappingInput, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | MappingRequest, | Statement / continuation | Contributes MappingRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | MappingState, | Statement / continuation | Contributes MappingState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | MappingStatus, | Statement / continuation | Contributes MappingStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | OdometryStatus, | Statement / continuation | Contributes OdometryStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | SavedMap, | Statement / continuation | Contributes SavedMap, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | SlamStatus, | Statement / continuation | Contributes SlamStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 54 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 55 | from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, Classifier, Grid, GraphTopic, MappingStore, generic_camera, make_grid | Python import | from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, Classifier, Grid, GraphTopic, MappingStore, generic_camera, make_grid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | BACKEND_DIR = Path(__file__).resolve().parents[2] | Assignment / annotation | Updates BACKEND_DIR from Path(__file__).resolve().parents[2]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND_DIR |
| 59 | LAUNCH_FILE = BACKEND_DIR / "mapping" / "t2_rtabmap.launch.py" | Assignment / annotation | Updates LAUNCH_FILE from BACKEND_DIR / 'mapping' / 't2_rtabmap.launch.py'. | Evaluated in module / file scope; state changes may affect later calls. | LAUNCH_FILE |
| 60 | # A status older than this: the mapping node is not running (or not reachable). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | STATUS_FRESH_S = 3.0 | Assignment / annotation | Updates STATUS_FRESH_S from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | STATUS_FRESH_S |
| 62 | # RTAB-Map writes its database when it stops; a large map takes a while. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | STOP_TIMEOUT_S = 60.0 | Assignment / annotation | Updates STOP_TIMEOUT_S from 60.0. | Evaluated in module / file scope; state changes may affect later calls. | STOP_TIMEOUT_S |
| 64 | KILL_TIMEOUT_S = 5.0 | Assignment / annotation | Updates KILL_TIMEOUT_S from 5.0. | Evaluated in module / file scope; state changes may affect later calls. | KILL_TIMEOUT_S |
| 65 | LOG_LINES = 300 | Assignment / annotation | Updates LOG_LINES from 300. | Evaluated in module / file scope; state changes may affect later calls. | LOG_LINES |
| 66 | SHOWN_LOG_LINES = 40 | Assignment / annotation | Updates SHOWN_LOG_LINES from 40. | Evaluated in module / file scope; state changes may affect later calls. | SHOWN_LOG_LINES |
| 67 | OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated") | Assignment / annotation | Updates OVERLAY_HINTS from ('perception', 'debug', 'overlay', 'annotated'). | Evaluated in module / file scope; state changes may affect later calls. | OVERLAY_HINTS |
| 68 | ANSI = re.compile(r"\\x1b\\[[0-9;]*m") | Assignment / annotation | Updates ANSI from re.compile('\\\\x1b\\\\[[0-9;]*m'). | Evaluated in module / file scope; state changes may affect later calls. | ANSI |
| 69 | # Lines worth showing: warnings, errors and RTAB-Map's own messages (the nodes log at warn level). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | SHOWN = re.compile(r"WARN\|ERROR\|FATAL\|rtabmap:\|TF plan\|Traceback\|Error\|error:\|process has died\|exited", re.IGNORECASE) | Assignment / annotation | Updates SHOWN from re.compile('WARN\|ERROR\|FATAL\|rtabmap:\|TF plan\|Traceback\|Error\|error:\|process has died\|exited', re.IGNORECASE). | Evaluated in module / file scope; state changes may affect later calls. | SHOWN |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | # ---- inputs ------------------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | class Picked: | Class definition | Binds Picked with bases object. | Class body is evaluated when the definition is reached. | Picked |
| 78 | """The topics mapping uses, chosen from the ROS 2 graph (publishers &gt; 0).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | rgb: Optional[str] = None | Assignment / annotation | Updates rgb from None. | Evaluated in Picked; state changes may affect later calls. | rgb |
| 81 | rgb_transport: str = "raw" | Assignment / annotation | Updates rgb_transport from 'raw'. | Evaluated in Picked; state changes may affect later calls. | rgb_transport |
| 82 | depth: Optional[str] = None | Assignment / annotation | Updates depth from None. | Evaluated in Picked; state changes may affect later calls. | depth |
| 83 | depth_transport: str = "raw" | Assignment / annotation | Updates depth_transport from 'raw'. | Evaluated in Picked; state changes may affect later calls. | depth_transport |
| 84 | info: Optional[str] = None | Assignment / annotation | Updates info from None. | Evaluated in Picked; state changes may affect later calls. | info |
| 85 | imu: Optional[str] = None  # "robot" (/imu/data) \| "low_state" | Assignment / annotation | Updates imu from None. | Evaluated in Picked; state changes may affect later calls. | imu |
| 86 | rows: list[MappingInput] = field(default_factory=list) | Assignment / annotation | Updates rows from field(default_factory=list). | Evaluated in Picked; state changes may affect later calls. | rows |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Picked; effects depend on adjacent lines. | Enclosing construct |
| 89 | def ready(self) -&gt; bool: | Function definition | Binds ready with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ready |
| 90 | return all((self.rgb, self.depth, self.info, self.imu)) | Return | Exits with all((self.rgb, self.depth, self.info, self.imu)). | Control and any result return to the caller. | Caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Picked; effects depend on adjacent lines. | Enclosing construct |
| 93 | def missing(self) -&gt; list[str]: | Function definition | Binds missing with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | missing |
| 94 | return [row.detail for row in self.rows if row.state == InputState.MISSING] | Return | Exits with [row.detail for row in self.rows if row.state == InputState.MISSING]. | Control and any result return to the caller. | Caller |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def _published(graph: list[GraphTopic], type_name: str) -&gt; list[str]: | Function definition | Binds _published with arguments graph: list[GraphTopic], type_name: str . | Defines the callable during module or class initialization; body runs on invocation. | _published |
| 98 | return sorted(t.name for t in graph if type_name in t.types and t.publishers &gt; 0) | Return | Exits with sorted((t.name for t in graph if type_name in t.types and t.publishers &gt; 0)). | Control and any result return to the caller. | Caller |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def _common_prefix(a: str, b: str) -&gt; int: | Function definition | Binds _common_prefix with arguments a: str, b: str . | Defines the callable during module or class initialization; body runs on invocation. | _common_prefix |
| 102 | n = 0 | Assignment / annotation | Updates n from 0. | Evaluated in _common_prefix; state changes may affect later calls. | n |
| 103 | for x, y in zip(a.split("/"), b.split("/")): | Iteration | Binds (x, y) for members of zip(a.split('/'), b.split('/')). | Repeats the enclosed operations in _common_prefix. | Loop body |
| 104 | if x != y: | Conditional | Checks x != y. | Only the matching branch executes in _common_prefix. | Branch body |
| 105 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in _common_prefix; effects depend on adjacent lines. | Enclosing construct |
| 106 | n += 1 | Assignment / annotation | Updates n from 1. | Evaluated in _common_prefix; state changes may affect later calls. | n |
| 107 | return n | Return | Exits with n. | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def _base(topic: str, transport: str) -&gt; str: | Function definition | Binds _base with arguments topic: str, transport: str . | Defines the callable during module or class initialization; body runs on invocation. | _base |
| 111 | """The image_transport base topic: /x/image_raw/compressed -&gt; /x/image_raw.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 112 | suffix = f"/{transport}" | Assignment / annotation | Updates suffix from f'/{transport}'. | Evaluated in _base; state changes may affect later calls. | suffix |
| 113 | return topic[: -len(suffix)] if transport != "raw" and topic.endswith(suffix) else topic | Return | Exits with topic[:-len(suffix)] if transport != 'raw' and topic.endswith(suffix) else topic. | Control and any result return to the caller. | Caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def pick_inputs(graph: list[GraphTopic], overrides: Optional[dict[str, str]] = None, low_state: str = "/low_state", | Function definition | Binds pick_inputs with arguments graph: list[GraphTopic], overrides: Optional[dict[str, str]]=None, low_state: str='/low_state', robot_imu: str='/imu/data', class… . | Defines the callable during module or class initialization; body runs on invocation. | pick_inputs |
| 117 | robot_imu: str = "/imu/data", classify: Classifier = generic_camera) -&gt; Picked: | Statement / continuation | Contributes robot_imu: str = "/imu/data", classify: Classifier = generic_camera) -&gt; Picked: to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 118 | """Head colour and depth images, camera info and the IMU. Raw images are preferred; compressed ones | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 119 | are read through image_transport (``compressed`` / ``compressedDepth``). ``classify`` tells which | Statement / continuation | Contributes are read through image_transport (``compressed`` / ``compressedDepth``). ``classify`` tells which to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 120 | camera an image topic belongs to (the robot feed's rules).""" | Statement / continuation | Contributes camera an image topic belongs to (the robot feed's rules).""" to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 121 | overrides = overrides or {} | Assignment / annotation | Updates overrides from overrides or {}. | Evaluated in pick_inputs; state changes may affect later calls. | overrides |
| 122 | classify_topic = classify | Assignment / annotation | Updates classify_topic from classify. | Evaluated in pick_inputs; state changes may affect later calls. | classify_topic |
| 123 | picked = Picked() | Assignment / annotation | Updates picked from Picked(). | Evaluated in pick_inputs; state changes may affect later calls. | picked |
| 124 | types = {t.name: t.types for t in graph} | Assignment / annotation | Updates types from {t.name: t.types for t in graph}. | Evaluated in pick_inputs; state changes may affect later calls. | types |
| 125 | usable = lambda name: not any(h in name.lower() for h in OVERLAY_HINTS)  # noqa: E731 | Assignment / annotation | Updates usable from lambda name: not any((h in name.lower() for h in OVERLAY_HINTS)). | Evaluated in pick_inputs; state changes may affect later calls. | usable |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | streams = []  # (topic, transport, spec) | Assignment / annotation | Updates streams from []. | Evaluated in pick_inputs; state changes may affect later calls. | streams |
| 128 | for topic in _published(graph, IMAGE): | Iteration | Binds topic for members of _published(graph, IMAGE). | Repeats the enclosed operations in pick_inputs. | Loop body |
| 129 | spec = classify_topic(topic, IMAGE) | Assignment / annotation | Updates spec from classify_topic(topic, IMAGE). | Evaluated in pick_inputs; state changes may affect later calls. | spec |
| 130 | if spec is not None and usable(topic): | Conditional | Checks spec is not None and usable(topic). | Only the matching branch executes in pick_inputs. | Branch body |
| 131 | streams.append((topic, "raw", spec)) | Function or method call | Applies streams.append to (topic, 'raw', spec). | Runs when pick_inputs reaches the expression. | streams.append |
| 132 | for topic in _published(graph, COMPRESSED): | Iteration | Binds topic for members of _published(graph, COMPRESSED). | Repeats the enclosed operations in pick_inputs. | Loop body |
| 133 | transport = "compressedDepth" if topic.endswith("/compressedDepth") else "compressed" if topic.endswith("/compressed") else None | Assignment / annotation | Updates transport from 'compressedDepth' if topic.endswith('/compressedDepth') else 'compressed' if topic.endswith('/compressed') else None. | Evaluated in pick_inputs; state changes may affect later calls. | transport |
| 134 | spec = classify_topic(topic, COMPRESSED) | Assignment / annotation | Updates spec from classify_topic(topic, COMPRESSED). | Evaluated in pick_inputs; state changes may affect later calls. | spec |
| 135 | if transport and spec is not None and usable(topic): | Conditional | Checks transport and spec is not None and usable(topic). | Only the matching branch executes in pick_inputs. | Branch body |
| 136 | streams.append((topic, transport, spec)) | Function or method call | Applies streams.append to (topic, transport, spec). | Runs when pick_inputs reaches the expression. | streams.append |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def named(name: str) -&gt; tuple[str, str]: | Function definition | Binds named with arguments name: str . | Defines the callable during module or class initialization; body runs on invocation. | named |
| 139 | """An override topic, read through image_transport when the graph says it is compressed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 140 | transport = "raw" | Assignment / annotation | Updates transport from 'raw'. | Evaluated in pick_inputs.named; state changes may affect later calls. | transport |
| 141 | if COMPRESSED in types.get(name, ()): | Conditional | Checks COMPRESSED in types.get(name, ()). | Only the matching branch executes in pick_inputs.named. | Branch body |
| 142 | transport = "compressedDepth" if name.endswith("/compressedDepth") else "compressed" | Assignment / annotation | Updates transport from 'compressedDepth' if name.endswith('/compressedDepth') else 'compressed'. | Evaluated in pick_inputs.named; state changes may affect later calls. | transport |
| 143 | return _base(name, transport), transport | Return | Exits with (_base(name, transport), transport). | Control and any result return to the caller. | Caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | # Colour: the head camera, a "color" / "rgb" topic, raw before compressed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | if overrides.get("rgb"): | Conditional | Checks overrides.get('rgb'). | Only the matching branch executes in pick_inputs. | Branch body |
| 147 | picked.rgb, picked.rgb_transport = named(overrides["rgb"]) | Assignment / annotation | Updates (picked.rgb, picked.rgb_transport) from named(overrides['rgb']). | Evaluated in pick_inputs; state changes may affect later calls. | (picked.rgb, picked.rgb_transport) |
| 148 | spec = classify_topic(overrides["rgb"], IMAGE) | Assignment / annotation | Updates spec from classify_topic(overrides['rgb'], IMAGE). | Evaluated in pick_inputs; state changes may affect later calls. | spec |
| 149 | camera = spec.camera if spec is not None else "" | Assignment / annotation | Updates camera from spec.camera if spec is not None else ''. | Evaluated in pick_inputs; state changes may affect later calls. | camera |
| 150 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 151 | colors = [s for s in streams if s[2].kind == "color" and s[1] != "compressedDepth"] | Assignment / annotation | Updates colors from [s for s in streams if s[2].kind == 'color' and s[1] != 'compressedDepth']. | Evaluated in pick_inputs; state changes may affect later calls. | colors |
| 152 | colors.sort(key=lambda s: (s[2].position != "head", not any(w in s[0] for w in ("color", "rgb")), s[1] != "raw", s[0])) | Function or method call | Applies colors.sort to the configured arguments. | Runs when pick_inputs reaches the expression. | colors.sort |
| 153 | camera = colors[0][2].camera if colors else "" | Assignment / annotation | Updates camera from colors[0][2].camera if colors else ''. | Evaluated in pick_inputs; state changes may affect later calls. | camera |
| 154 | if colors: | Conditional | Checks colors. | Only the matching branch executes in pick_inputs. | Branch body |
| 155 | picked.rgb, picked.rgb_transport = _base(colors[0][0], colors[0][1]), colors[0][1] | Assignment / annotation | Updates (picked.rgb, picked.rgb_transport) from (_base(colors[0][0], colors[0][1]), colors[0][1]). | Evaluated in pick_inputs; state changes may affect later calls. | (picked.rgb, picked.rgb_transport) |
| 156 | # Depth: registered to the colour image (same camera, "aligned" / "registered"), raw before compressed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 | if overrides.get("depth"): | Conditional | Checks overrides.get('depth'). | Only the matching branch executes in pick_inputs. | Branch body |
| 158 | picked.depth, picked.depth_transport = named(overrides["depth"]) | Assignment / annotation | Updates (picked.depth, picked.depth_transport) from named(overrides['depth']). | Evaluated in pick_inputs; state changes may affect later calls. | (picked.depth, picked.depth_transport) |
| 159 | elif picked.rgb: | Conditional | Checks picked.rgb. | Only the matching branch executes in pick_inputs. | Branch body |
| 160 | depths = [s for s in streams if s[2].kind == "depth" and s[1] in ("raw", "compressedDepth")] | Assignment / annotation | Updates depths from [s for s in streams if s[2].kind == 'depth' and s[1] in ('raw', 'compressedDepth')]. | Evaluated in pick_inputs; state changes may affect later calls. | depths |
| 161 | depths.sort(key=lambda s: (s[2].camera != camera, not any(w in s[0] for w in ("aligned", "registered")), | Function or method call | Applies depths.sort to the configured arguments. | Runs when pick_inputs reaches the expression. | depths.sort |
| 162 | s[1] != "raw", -_common_prefix(s[0], picked.rgb or ""), s[0])) | Function or method call | Applies _common_prefix to s[0], picked.rgb or ''. | Runs when pick_inputs reaches the expression. | _common_prefix |
| 163 | if depths: | Conditional | Checks depths. | Only the matching branch executes in pick_inputs. | Branch body |
| 164 | picked.depth, picked.depth_transport = _base(depths[0][0], depths[0][1]), depths[0][1] | Assignment / annotation | Updates (picked.depth, picked.depth_transport) from (_base(depths[0][0], depths[0][1]), depths[0][1]). | Evaluated in pick_inputs; state changes may affect later calls. | (picked.depth, picked.depth_transport) |
| 165 | # Camera info of the colour image: next to it first. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | infos = [t for t in _published(graph, CAMERA_INFO) if usable(t)] | Assignment / annotation | Updates infos from [t for t in _published(graph, CAMERA_INFO) if usable(t)]. | Evaluated in pick_inputs; state changes may affect later calls. | infos |
| 167 | if overrides.get("info"): | Conditional | Checks overrides.get('info'). | Only the matching branch executes in pick_inputs. | Branch body |
| 168 | picked.info = overrides["info"] | Assignment / annotation | Updates picked.info from overrides['info']. | Evaluated in pick_inputs; state changes may affect later calls. | picked.info |
| 169 | elif picked.rgb: | Conditional | Checks picked.rgb. | Only the matching branch executes in pick_inputs. | Branch body |
| 170 | folder = picked.rgb.rsplit("/", 1)[0] | Assignment / annotation | Updates folder from picked.rgb.rsplit('/', 1)[0]. | Evaluated in pick_inputs; state changes may affect later calls. | folder |
| 171 | infos.sort(key=lambda t: (t != f"{folder}/camera_info", t.rsplit("/", 1)[0] != folder, | Function or method call | Applies infos.sort to the configured arguments. | Runs when pick_inputs reaches the expression. | infos.sort |
| 172 | not any(w in t for w in ("color", "rgb")), -_common_prefix(t, picked.rgb or ""), t)) | Function or method call | Applies any to (w in t for w in ('color', 'rgb')). | Runs when pick_inputs reaches the expression. | any |
| 173 | picked.info = infos[0] if infos else None | Assignment / annotation | Updates picked.info from infos[0] if infos else None. | Evaluated in pick_inputs; state changes may affect later calls. | picked.info |
| 174 | # IMU: the robot's /imu/data when it has one, else /low_state's IMU (the T2 node converts it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | if any(t.name == robot_imu and IMU in t.types and t.publishers &gt; 0 for t in graph): | Conditional | Checks any((t.name == robot_imu and IMU in t.types and (t.publishers &gt; 0) for t in graph)). | Only the matching branch executes in pick_inputs. | Branch body |
| 176 | picked.imu = "robot" | Assignment / annotation | Updates picked.imu from 'robot'. | Evaluated in pick_inputs; state changes may affect later calls. | picked.imu |
| 177 | elif any(t.name == low_state and t.publishers &gt; 0 for t in graph): | Conditional | Checks any((t.name == low_state and t.publishers &gt; 0 for t in graph)). | Only the matching branch executes in pick_inputs. | Branch body |
| 178 | picked.imu = "low_state" | Assignment / annotation | Updates picked.imu from 'low_state'. | Evaluated in pick_inputs; state changes may affect later calls. | picked.imu |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def row(key: str, label: str, topic: Optional[str], transport: str, missing: str, ok_detail: str = "") -&gt; MappingInput: | Function definition | Binds row with arguments key: str, label: str, topic: Optional[str], transport: str, missing: str, ok_detail: str='' . | Defines the callable during module or class initialization; body runs on invocation. | row |
| 181 | if topic is None: | Conditional | Checks topic is None. | Only the matching branch executes in pick_inputs.row. | Branch body |
| 182 | return MappingInput(key=key, label=label, state=InputState.MISSING, detail=missing)  # type: ignore[arg-type] | Return | Exits with MappingInput(key=key, label=label, state=InputState.MISSING, detail=missing). | Control and any result return to the caller. | Caller |
| 183 | return MappingInput(key=key, label=label, state=InputState.OK, source=topic,  # type: ignore[arg-type] | Return | Exits with MappingInput(key=key, label=label, state=InputState.OK, source=topic, value=None if transport == 'raw' else transport, detail=ok_detail). | Control and any result return to the caller. | Caller |
| 184 | value=None if transport == "raw" else transport, detail=ok_detail) | Statement / continuation | Contributes value=None if transport == "raw" else transport, detail=ok_detail) to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs.row; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | picked.rows.append(row("color", "Head colour", picked.rgb, picked.rgb_transport, | Function or method call | Applies picked.rows.append to row('color', 'Head colour', picked.rgb, picked.rgb_transport, 'No head colour image (sensor_msgs/Image) with a publisher on the ROS 2 graph'). | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 187 | "No head colour image (sensor_msgs/Image) with a publisher on the ROS 2 graph")) | Statement / continuation | Contributes "No head colour image (sensor_msgs/Image) with a publisher on the ROS 2 graph")) to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 188 | depth = row("depth", "Head depth", picked.depth, picked.depth_transport, | Assignment / annotation | Updates depth from row('depth', 'Head depth', picked.depth, picked.depth_transport, 'No depth image with a publisher on the ROS 2 graph: RTAB-Map needs depth registered to the co…. | Evaluated in pick_inputs; state changes may affect later calls. | depth |
| 189 | "No depth image with a publisher on the ROS 2 graph: RTAB-Map needs depth registered to the colour image") | Statement / continuation | Contributes "No depth image with a publisher on the ROS 2 graph: RTAB-Map needs depth registered to the colour image") to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 190 | if picked.depth and not any(w in picked.depth for w in ("aligned", "registered")): | Conditional | Checks picked.depth and (not any((w in picked.depth for w in ('aligned', 'registered')))). | Only the matching branch executes in pick_inputs. | Branch body |
| 191 | depth.state = InputState.WARNING | Assignment / annotation | Updates depth.state from InputState.WARNING. | Evaluated in pick_inputs; state changes may affect later calls. | depth.state |
| 192 | depth.detail = "Used as registered to the colour image (its name does not say aligned / registered): check the camera driver" | Assignment / annotation | Updates depth.detail from 'Used as registered to the colour image (its name does not say aligned / registered): check the camera driver'. | Evaluated in pick_inputs; state changes may affect later calls. | depth.detail |
| 193 | picked.rows.append(depth) | Function or method call | Applies picked.rows.append to depth. | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 194 | picked.rows.append(row("camera_info", "Camera info", picked.info, "raw", "No camera info for the colour image on the ROS 2 graph")) | Function or method call | Applies picked.rows.append to row('camera_info', 'Camera info', picked.info, 'raw', 'No camera info for the colour image on the ROS 2 graph'). | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 195 | imu_topic = robot_imu if picked.imu == "robot" else low_state if picked.imu == "low_state" else None | Assignment / annotation | Updates imu_topic from robot_imu if picked.imu == 'robot' else low_state if picked.imu == 'low_state' else None. | Evaluated in pick_inputs; state changes may affect later calls. | imu_topic |
| 196 | picked.rows.append(row("imu", "IMU", imu_topic, "raw", f"No IMU: neither {robot_imu} nor {low_state} has a publisher", | Function or method call | Applies picked.rows.append to row('imu', 'IMU', imu_topic, 'raw', f'No IMU: neither {robot_imu} nor {low_state} has a publisher', "The robot's IMU" if picked.imu == 'robot' e…. | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 197 | "The robot's IMU" if picked.imu == "robot" else "/low_state's IMU, converted by the T2 mapping node")) | Statement / continuation | Contributes "The robot's IMU" if picked.imu == "robot" else "/low_state's IMU, converted by the T2 mapping node")) to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 198 | picked.rows.append(MappingInput(key="tf", label="Camera TF", state=InputState.WAITING, | Function or method call | Applies picked.rows.append to MappingInput(key='tf', label='Camera TF', state=InputState.WAITING, detail="Decided at start: the robot's /tf where it places the head camera, t…. | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 199 | detail="Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere")) | Statement / continuation | Contributes detail="Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere")) to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 200 | picked.rows.append(MappingInput(key="clock", label="Robot clock", state=InputState.WAITING, | Function or method call | Applies picked.rows.append to MappingInput(key='clock', label='Robot clock', state=InputState.WAITING, detail="Measured at start from the camera's stamps"). | Runs when pick_inputs reaches the expression. | picked.rows.append |
| 201 | detail="Measured at start from the camera's stamps")) | Statement / continuation | Contributes detail="Measured at start from the camera's stamps")) to the surrounding expression, declaration or configuration. | Interpreted in pick_inputs; effects depend on adjacent lines. | Enclosing construct |
| 202 | return picked | Return | Exits with picked. | Control and any result return to the caller. | Caller |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def launch_arguments(*, rgb: str, depth: str, info: str, database: str, new_map: bool, decimation: int, | Function definition | Binds launch_arguments with arguments *, rgb: str, depth: str, info: str, database: str, new_map: bool, decimation: int, rgb_transport: str='raw', depth_transport: str… . | Defines the callable during module or class initialization; body runs on invocation. | launch_arguments |
| 206 | rgb_transport: str = "raw", depth_transport: str = "raw", low_state: str = "/low_state") -&gt; list[str]: | Statement / continuation | Contributes rgb_transport: str = "raw", depth_transport: str = "raw", low_state: str = "/low_state") -&gt; list[str]: to the surrounding expression, declaration or configuration. | Interpreted in launch_arguments; effects depend on adjacent lines. | Enclosing construct |
| 207 | return [f"rgb_topic:={rgb}", f"depth_topic:={depth}", f"camera_info_topic:={info}", f"database_path:={database}", | Return | Exits with [f'rgb_topic:={rgb}', f'depth_topic:={depth}', f'camera_info_topic:={info}', f'database_path:={database}', f'new_map:={('true' if new_map else '…. | Control and any result return to the caller. | Caller |
| 208 | f"new_map:={'true' if new_map else 'false'}", f"decimation:={decimation}", f"image_transport:={rgb_transport}", | Statement / continuation | Contributes f"new_map:={'true' if new_map else 'false'}", f"decimation:={decimation}", f"image_transport:={rgb_transport}", to the surrounding expression, declaration or configuration. | Interpreted in launch_arguments; effects depend on adjacent lines. | Enclosing construct |
| 209 | f"depth_transport:={depth_transport}", f"low_state_topic:={low_state}"] | Statement / continuation | Contributes f"depth_transport:={depth_transport}", f"low_state_topic:={low_state}"] to the surrounding expression, declaration or configuration. | Interpreted in launch_arguments; effects depend on adjacent lines. | Enclosing construct |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | # ---- files ------------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | class MappingConfig: | Class definition | Binds MappingConfig with bases object. | Class body is evaluated when the definition is reached. | MappingConfig |
| 217 | root: Path  # $DASHBOARD_DATA_DIR/mapping | Assignment / annotation | Updates root from (annotation only). | Evaluated in MappingConfig; state changes may affect later calls. | root |
| 218 | ros_domain_id: Optional[int] = None | Assignment / annotation | Updates ros_domain_id from None. | Evaluated in MappingConfig; state changes may affect later calls. | ros_domain_id |
| 219 | command: tuple[str, ...] = ("ros2", "launch", str(LAUNCH_FILE)) | Assignment / annotation | Updates command from ('ros2', 'launch', str(LAUNCH_FILE)). | Evaluated in MappingConfig; state changes may affect later calls. | command |
| 220 | overrides: dict[str, str] = field(default_factory=dict) | Assignment / annotation | Updates overrides from field(default_factory=dict). | Evaluated in MappingConfig; state changes may affect later calls. | overrides |
| 221 | low_state_topic: str = "/low_state" | Assignment / annotation | Updates low_state_topic from '/low_state'. | Evaluated in MappingConfig; state changes may affect later calls. | low_state_topic |
| 222 | stop_timeout_s: float = STOP_TIMEOUT_S | Assignment / annotation | Updates stop_timeout_s from STOP_TIMEOUT_S. | Evaluated in MappingConfig; state changes may affect later calls. | stop_timeout_s |
| 223 | # None: the ROS 2 tools must be on PATH and RTAB-Map installed (checked at start). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 224 | check_install: bool = True | Assignment / annotation | Updates check_install from True. | Evaluated in MappingConfig; state changes may affect later calls. | check_install |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in MappingConfig; effects depend on adjacent lines. | Enclosing construct |
| 227 | def from_settings(cls, settings: Any) -&gt; "MappingConfig": | Function definition | Binds from_settings with arguments cls, settings: Any . | Defines the callable during module or class initialization; body runs on invocation. | from_settings |
| 228 | base = Path(settings.data_dir or Path.home() / ".local" / "share" / "robot_dashboard") | Assignment / annotation | Updates base from Path(settings.data_dir or Path.home() / '.local' / 'share' / 'robot_dashboard'). | Evaluated in MappingConfig.from_settings; state changes may affect later calls. | base |
| 229 | overrides = {key: os.environ[f"DASHBOARD_MAPPING_{env}_TOPIC"] for key, env in (("rgb", "RGB"), ("depth", "DEPTH"), ("info", "CAMERA_INFO")) | Assignment / annotation | Updates overrides from {key: os.environ[f'DASHBOARD_MAPPING_{env}_TOPIC'] for key, env in (('rgb', 'RGB'), ('depth', 'DEPTH'), ('info', 'CAMERA_INFO')) if os.environ.get(f'DASHBOARD_…. | Evaluated in MappingConfig.from_settings; state changes may affect later calls. | overrides |
| 230 | if os.environ.get(f"DASHBOARD_MAPPING_{env}_TOPIC")} | Function or method call | Applies os.environ.get to f'DASHBOARD_MAPPING_{env}_TOPIC'. | Runs when MappingConfig.from_settings reaches the expression. | os.environ.get |
| 231 | return cls(root=base / "mapping", ros_domain_id=settings.ros_domain_id, overrides=overrides, | Return | Exits with cls(root=base / 'mapping', ros_domain_id=settings.ros_domain_id, overrides=overrides, low_state_topic=settings.robot_topics.low_state). | Control and any result return to the caller. | Caller |
| 232 | low_state_topic=settings.robot_topics.low_state) | Statement / continuation | Contributes low_state_topic=settings.robot_topics.low_state) to the surrounding expression, declaration or configuration. | Interpreted in MappingConfig.from_settings; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in MappingConfig; effects depend on adjacent lines. | Enclosing construct |
| 235 | def database(self) -&gt; Path: | Function definition | Binds database with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | database |
| 236 | return self.root / "rtabmap.db" | Return | Exits with self.root / 'rtabmap.db'. | Control and any result return to the caller. | Caller |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in MappingConfig; effects depend on adjacent lines. | Enclosing construct |
| 239 | def maps(self) -&gt; Path: | Function definition | Binds maps with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | maps |
| 240 | return self.root / "maps" | Return | Exits with self.root / 'maps'. | Control and any result return to the caller. | Caller |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def pgm(grid: Grid) -&gt; bytes: | Function definition | Binds pgm with arguments grid: Grid . | Defines the callable during module or class initialization; body runs on invocation. | pgm |
| 244 | """map_server image: free 254, occupied 0, unknown 205, top row = the grid's last row.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 245 | lut = bytes(254 if v &lt;= 25 else 0 if 65 &lt;= v &lt;= 100 else 205 for v in range(256)) | Assignment / annotation | Updates lut from bytes((254 if v &lt;= 25 else 0 if 65 &lt;= v &lt;= 100 else 205 for v in range(256))). | Evaluated in pgm; state changes may affect later calls. | lut |
| 246 | rows = [grid.data[r * grid.width:(r + 1) * grid.width].translate(lut) for r in range(grid.height - 1, -1, -1)] | Assignment / annotation | Updates rows from [grid.data[r * grid.width:(r + 1) * grid.width].translate(lut) for r in range(grid.height - 1, -1, -1)]. | Evaluated in pgm; state changes may affect later calls. | rows |
| 247 | return f"P5\\n# RTAB-Map (dashboard)\\n{grid.width} {grid.height}\\n255\\n".encode() + b"".join(rows) | Return | Exits with f'P5\\n# RTAB-Map (dashboard)\\n{grid.width} {grid.height}\\n255\\n'.encode() + b''.join(rows). | Control and any result return to the caller. | Caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | def map_yaml(grid: Grid, image: str = "map.pgm") -&gt; str: | Function definition | Binds map_yaml with arguments grid: Grid, image: str='map.pgm' . | Defines the callable during module or class initialization; body runs on invocation. | map_yaml |
| 251 | return (f"image: {image}\\nresolution: {grid.resolution:.6f}\\norigin: [{grid.origin_x:.6f}, {grid.origin_y:.6f}, 0.0]\\n" | Return | Exits with f'image: {image}\\nresolution: {grid.resolution:.6f}\\norigin: [{grid.origin_x:.6f}, {grid.origin_y:.6f}, 0.0]\\nnegate: 0\\noccupied_thresh: 0.65\\n…. | Control and any result return to the caller. | Caller |
| 252 | "negate: 0\\noccupied_thresh: 0.65\\nfree_thresh: 0.25\\n") | Statement / continuation | Contributes "negate: 0\\noccupied_thresh: 0.65\\nfree_thresh: 0.25\\n") to the surrounding expression, declaration or configuration. | Interpreted in map_yaml; effects depend on adjacent lines. | Enclosing construct |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | def _write_grid(folder: Path, grid: Grid, extra: Optional[dict[str, Any]] = None) -&gt; None: | Function definition | Binds _write_grid with arguments folder: Path, grid: Grid, extra: Optional[dict[str, Any]]=None . | Defines the callable during module or class initialization; body runs on invocation. | _write_grid |
| 256 | folder.mkdir(parents=True, exist_ok=True) | Function or method call | Applies folder.mkdir to the configured arguments. | Runs when _write_grid reaches the expression. | folder.mkdir |
| 257 | (folder / "grid.bin").write_bytes(grid.data) | Function or method call | Applies (folder / 'grid.bin').write_bytes to grid.data. | Runs when _write_grid reaches the expression. | (folder / 'grid.bin').write_bytes |
| 258 | _write_json(folder / "grid.json", {**grid.meta, **(extra or {})}) | Function or method call | Applies _write_json to folder / 'grid.json', {**grid.meta, **(extra or {})}. | Runs when _write_grid reaches the expression. | _write_json |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | def _read_grid(folder: Path, seq: int = 0) -&gt; Optional[Grid]: | Function definition | Binds _read_grid with arguments folder: Path, seq: int=0 . | Defines the callable during module or class initialization; body runs on invocation. | _read_grid |
| 262 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _read_grid; effects depend on adjacent lines. | Enclosing construct |
| 263 | meta = json.loads((folder / "grid.json").read_text()) | API call | Invokes (folder / 'grid.json').read_text with the resolved arguments. | (folder / 'grid.json').read_text. Runs in _read_grid. | (folder / 'grid.json').read_text |
| 264 | return make_grid(seq, int(meta["width"]), int(meta["height"]), float(meta["resolution"]), float(meta["origin_x"]), | Return | Exits with make_grid(seq, int(meta['width']), int(meta['height']), float(meta['resolution']), float(meta['origin_x']), float(meta['origin_y']), (folder / '…. | Control and any result return to the caller. | Caller |
| 265 | float(meta["origin_y"]), (folder / "grid.bin").read_bytes()) | Function or method call | Applies float to meta['origin_y']. | Runs when _read_grid reaches the expression. | float |
| 266 | except (OSError, ValueError, KeyError): | Statement / continuation | Contributes except (OSError, ValueError, KeyError): to the surrounding expression, declaration or configuration. | Interpreted in _read_grid; effects depend on adjacent lines. | Enclosing construct |
| 267 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | def _write_json(path: Path, data: dict[str, Any]) -&gt; None: | Function definition | Binds _write_json with arguments path: Path, data: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _write_json |
| 271 | tmp = path.with_suffix(path.suffix + ".tmp") | Assignment / annotation | Updates tmp from path.with_suffix(path.suffix + '.tmp'). | Evaluated in _write_json; state changes may affect later calls. | tmp |
| 272 | tmp.write_text(json.dumps(data, indent=1)) | Function or method call | Applies tmp.write_text to json.dumps(data, indent=1). | Runs when _write_json reaches the expression. | tmp.write_text |
| 273 | os.replace(tmp, path) | Function or method call | Applies os.replace to tmp, path. | Runs when _write_json reaches the expression. | os.replace |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | def _read_json(path: Path) -&gt; dict[str, Any]: | Function definition | Binds _read_json with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | _read_json |
| 277 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _read_json; effects depend on adjacent lines. | Enclosing construct |
| 278 | data = json.loads(path.read_text()) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in _read_json. | path.read_text |
| 279 | return data if isinstance(data, dict) else {} | Return | Exits with data if isinstance(data, dict) else {}. | Control and any result return to the caller. | Caller |
| 280 | except (OSError, ValueError): | Statement / continuation | Contributes except (OSError, ValueError): to the surrounding expression, declaration or configuration. | Interpreted in _read_json; effects depend on adjacent lines. | Enclosing construct |
| 281 | return {} | Return | Exits with {}. | Control and any result return to the caller. | Caller |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | def _size_mb(path: Path) -&gt; Optional[float]: | Function definition | Binds _size_mb with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | _size_mb |
| 285 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _size_mb; effects depend on adjacent lines. | Enclosing construct |
| 286 | return round(path.stat().st_size / 1e6, 1) | Return | Exits with round(path.stat().st_size / 1000000.0, 1). | Control and any result return to the caller. | Caller |
| 287 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in _size_mb; effects depend on adjacent lines. | Enclosing construct |
| 288 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | def _group_cpu_ticks(pgid: int) -&gt; Optional[int]: | Function definition | Binds _group_cpu_ticks with arguments pgid: int . | Defines the callable during module or class initialization; body runs on invocation. | _group_cpu_ticks |
| 292 | """utime + stime of every process in the group (Linux /proc).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 293 | total, found = 0, False | Assignment / annotation | Updates (total, found) from (0, False). | Evaluated in _group_cpu_ticks; state changes may affect later calls. | (total, found) |
| 294 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 295 | entries = os.listdir("/proc") | Assignment / annotation | Updates entries from os.listdir('/proc'). | Evaluated in _group_cpu_ticks; state changes may affect later calls. | entries |
| 296 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 297 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 298 | for entry in entries: | Iteration | Binds entry for members of entries. | Repeats the enclosed operations in _group_cpu_ticks. | Loop body |
| 299 | if not entry.isdigit(): | Conditional | Checks not entry.isdigit(). | Only the matching branch executes in _group_cpu_ticks. | Branch body |
| 300 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 301 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 302 | with open(f"/proc/{entry}/stat", encoding="ascii", errors="replace") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 303 | fields = f.read().rsplit(")", 1)[1].split() | Assignment / annotation | Updates fields from f.read().rsplit(')', 1)[1].split(). | Evaluated in _group_cpu_ticks; state changes may affect later calls. | fields |
| 304 | except (OSError, IndexError): | Statement / continuation | Contributes except (OSError, IndexError): to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 305 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _group_cpu_ticks; effects depend on adjacent lines. | Enclosing construct |
| 306 | if len(fields) &gt; 12 and fields[2] == str(pgid): | Conditional | Checks len(fields) &gt; 12 and fields[2] == str(pgid). | Only the matching branch executes in _group_cpu_ticks. | Branch body |
| 307 | total += int(fields[11]) + int(fields[12]) | Assignment / annotation | Updates total from int(fields[11]) + int(fields[12]). | Evaluated in _group_cpu_ticks; state changes may affect later calls. | total |
| 308 | found = True | Assignment / annotation | Updates found from True. | Evaluated in _group_cpu_ticks; state changes may affect later calls. | found |
| 309 | return total if found else None | Return | Exits with total if found else None. | Control and any result return to the caller. | Caller |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | # ---- the runtime ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | class _Run: | Class definition | Binds _Run with bases object. | Class body is evaluated when the definition is reached. | _Run |
| 317 | proc: subprocess.Popen[bytes] | Assignment / annotation | Updates proc from (annotation only). | Evaluated in _Run; state changes may affect later calls. | proc |
| 318 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in _Run; state changes may affect later calls. | robot_id |
| 319 | mode: str | Assignment / annotation | Updates mode from (annotation only). | Evaluated in _Run; state changes may affect later calls. | mode |
| 320 | started: float  # monotonic | Assignment / annotation | Updates started from (annotation only). | Evaluated in _Run; state changes may affect later calls. | started |
| 321 | stop_requested: Optional[float] = None  # monotonic | Assignment / annotation | Updates stop_requested from None. | Evaluated in _Run; state changes may affect later calls. | stop_requested |
| 322 | ended: bool = False | Assignment / annotation | Updates ended from False. | Evaluated in _Run; state changes may affect later calls. | ended |
| 323 | reader: Optional[threading.Thread] = None | Assignment / annotation | Updates reader from None. | Evaluated in _Run; state changes may affect later calls. | reader |
| 324 | cpu_ticks: Optional[int] = None | Assignment / annotation | Updates cpu_ticks from None. | Evaluated in _Run; state changes may affect later calls. | cpu_ticks |
| 325 | cpu_at: float = 0.0 | Assignment / annotation | Updates cpu_at from 0.0. | Evaluated in _Run; state changes may affect later calls. | cpu_at |
| 326 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in _Run; state changes may affect later calls. | cpu_percent |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | class MappingRuntime: | Class definition | Binds MappingRuntime with bases object. | Class body is evaluated when the definition is reached. | MappingRuntime |
| 330 | def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: MappingConfig) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: MappingConfig . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 331 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._registry |
| 332 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._scope |
| 333 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._logs |
| 334 | self.config = config | Assignment / annotation | Updates self.config from config. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self.config |
| 335 | self._lock = threading.RLock() | Assignment / annotation | Updates self._lock from threading.RLock(). | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._lock |
| 336 | self._run: Optional[_Run] = None | Assignment / annotation | Updates self._run from None. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._run |
| 337 | self._log: deque[str] = deque(maxlen=LOG_LINES) | Assignment / annotation | Updates self._log from deque(maxlen=LOG_LINES). | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._log |
| 338 | self._error: Optional[str] = None | Assignment / annotation | Updates self._error from None. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._error |
| 339 | # The last run's last status (its trajectory stays on the page after it stops). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 340 | self._last: Optional[dict[str, Any]] = None | Assignment / annotation | Updates self._last from None. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._last |
| 341 | # The working map's grid as last saved to disk (shown when RTAB-Map has published none). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 342 | self._disk: Optional[Grid] = None | Assignment / annotation | Updates self._disk from None. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._disk |
| 343 | self._disk_read = False | Assignment / annotation | Updates self._disk_read from False. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._disk_read |
| 344 | # Grids read from disk get their own (negative) numbers, so the page refetches when one replaces another. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 345 | self._disk_seq = 0 | Assignment / annotation | Updates self._disk_seq from 0. | Evaluated in MappingRuntime.__init__; state changes may affect later calls. | self._disk_seq |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | # ---- API ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | def status(self, robot_id: str) -&gt; MappingStatus: | Function definition | Binds status with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 350 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in MappingRuntime.status; state changes may affect later calls. | adapter |
| 351 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in MappingRuntime.status; state changes may affect later calls. | rid |
| 352 | active = rid == self._registry.active().id | Assignment / annotation | Updates active from rid == self._registry.active().id. | Evaluated in MappingRuntime.status; state changes may affect later calls. | active |
| 353 | source: Optional[MappingStore] = adapter.mapping_source() | Assignment / annotation | Updates source from adapter.mapping_source(). | Evaluated in MappingRuntime.status; state changes may affect later calls. | source |
| 354 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in MappingRuntime.status; state changes may affect later calls. | now |
| 355 | base = dict(robot_id=rid, server_time=time.time() * 1000.0, active=active) | Assignment / annotation | Updates base from dict(robot_id=rid, server_time=time.time() * 1000.0, active=active). | Evaluated in MappingRuntime.status; state changes may affect later calls. | base |
| 356 | files = dict(database=self._database(), maps=self._maps(rid)) | Assignment / annotation | Updates files from dict(database=self._database(), maps=self._maps(rid)). | Evaluated in MappingRuntime.status; state changes may affect later calls. | files |
| 357 | if source is None: | Conditional | Checks source is None. | Only the matching branch executes in MappingRuntime.status. | Branch body |
| 358 | return MappingStatus(**base, **files, available=False, state=MappingState.UNAVAILABLE, detail=adapter.mapping_detail(), | Return | Exits with MappingStatus(**base, **files, available=False, state=MappingState.UNAVAILABLE, detail=adapter.mapping_detail(), grid=self._grid_info(rid, self.…. | Control and any result return to the caller. | Caller |
| 359 | grid=self._grid_info(rid, self._working_grid(None, None), now)) | Function or method call | Applies self._grid_info to rid, self._working_grid(None, None), now. | Runs when MappingRuntime.status reaches the expression. | self._grid_info |
| 360 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 361 | run = self._run if self._run is not None and self._run.robot_id == rid else None | Assignment / annotation | Updates run from self._run if self._run is not None and self._run.robot_id == rid else None. | Evaluated in MappingRuntime.status; state changes may affect later calls. | run |
| 362 | log = [line for line in self._log if SHOWN.search(line)][-SHOWN_LOG_LINES:] | Assignment / annotation | Updates log from [line for line in self._log if SHOWN.search(line)][-SHOWN_LOG_LINES:]. | Evaluated in MappingRuntime.status; state changes may affect later calls. | log |
| 363 | error = self._error | Assignment / annotation | Updates error from self._error. | Evaluated in MappingRuntime.status; state changes may affect later calls. | error |
| 364 | last = self._last | Assignment / annotation | Updates last from self._last. | Evaluated in MappingRuntime.status; state changes may affect later calls. | last |
| 365 | status, age = source.status() | Assignment / annotation | Updates (status, age) from source.status(). | Evaluated in MappingRuntime.status; state changes may affect later calls. | (status, age) |
| 366 | fresh = run is not None and status is not None and age is not None and age &lt; STATUS_FRESH_S | Assignment / annotation | Updates fresh from run is not None and status is not None and (age is not None) and (age &lt; STATUS_FRESH_S). | Evaluated in MappingRuntime.status; state changes may affect later calls. | fresh |
| 367 | if run is not None and fresh: | Conditional | Checks run is not None and fresh. | Only the matching branch executes in MappingRuntime.status. | Branch body |
| 368 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 369 | self._last = status | Assignment / annotation | Updates self._last from status. | Evaluated in MappingRuntime.status; state changes may affect later calls. | self._last |
| 370 | shown = status if fresh else (last if run is None else None) | Assignment / annotation | Updates shown from status if fresh else last if run is None else None. | Evaluated in MappingRuntime.status; state changes may affect later calls. | shown |
| 371 | graph, _ = source.graph() | Assignment / annotation | Updates (graph, _) from source.graph(). | Evaluated in MappingRuntime.status; state changes may affect later calls. | (graph, _) |
| 372 | picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify) | Assignment / annotation | Updates picked from pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify). | Evaluated in MappingRuntime.status; state changes may affect later calls. | picked |
| 373 | inputs = self._inputs(picked, status if fresh else None, adapter) | Assignment / annotation | Updates inputs from self._inputs(picked, status if fresh else None, adapter). | Evaluated in MappingRuntime.status; state changes may affect later calls. | inputs |
| 374 | state, detail = self._state(run, status if fresh else None, error, source, picked, active, adapter.descriptor.name) | Assignment / annotation | Updates (state, detail) from self._state(run, status if fresh else None, error, source, picked, active, adapter.descriptor.name). | Evaluated in MappingRuntime.status; state changes may affect later calls. | (state, detail) |
| 375 | grid = self._working_grid(source, run) | Assignment / annotation | Updates grid from self._working_grid(source, run). | Evaluated in MappingRuntime.status; state changes may affect later calls. | grid |
| 376 | running = run is not None and not run.ended | Assignment / annotation | Updates running from run is not None and (not run.ended). | Evaluated in MappingRuntime.status; state changes may affect later calls. | running |
| 377 | return MappingStatus( | Return | Exits with MappingStatus(**base, **files, available=True, state=state, detail=detail, mode=run.mode if run else None, elapsed_s=round(now - run.started, 1)…. | Control and any result return to the caller. | Caller |
| 378 | **base, **files, available=True, state=state, detail=detail, | Statement / continuation | Contributes **base, **files, available=True, state=state, detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 379 | mode=run.mode if run else None, elapsed_s=round(now - run.started, 1) if run else None,  # type: ignore[arg-type] | Function or method call | Applies round to now - run.started, 1. | Runs when MappingRuntime.status reaches the expression. | round |
| 380 | pid=run.proc.pid if running and run else None, cpu_percent=run.cpu_percent if running and run else None, | Statement / continuation | Contributes pid=run.proc.pid if running and run else None, cpu_percent=run.cpu_percent if running and run else None, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 381 | inputs=inputs, | Statement / continuation | Contributes inputs=inputs, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 382 | odometry=_odometry(status) if fresh else None, | Function or method call | Applies _odometry to status. | Runs when MappingRuntime.status reaches the expression. | _odometry |
| 383 | slam=_slam(shown, live=fresh) if shown else None, | Function or method call | Applies _slam to shown. | Runs when MappingRuntime.status reaches the expression. | _slam |
| 384 | body=BodyStatus(**(status or {}).get("body", {})) if fresh else None, | Function or method call | Applies BodyStatus to the configured arguments. | Runs when MappingRuntime.status reaches the expression. | BodyStatus |
| 385 | pose=_pose(status) if fresh else None, | Function or method call | Applies _pose to status. | Runs when MappingRuntime.status reaches the expression. | _pose |
| 386 | path=[(float(x), float(y)) for x, y in (shown or {}).get("path", [])], | Function or method call | Applies float to x. | Runs when MappingRuntime.status reaches the expression. | float |
| 387 | grid=self._grid_info(rid, grid, now), | Function or method call | Applies self._grid_info to rid, grid, now. | Runs when MappingRuntime.status reaches the expression. | self._grid_info |
| 388 | log=log, | Statement / continuation | Contributes log=log, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 389 | can_start=active and run is None and picked.ready, | Statement / continuation | Contributes can_start=active and run is None and picked.ready, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 390 | can_stop=running and run is not None and run.stop_requested is None, | Statement / continuation | Contributes can_stop=running and run is not None and run.stop_requested is None, to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 391 | can_save=run is None and self.config.database.is_file() and grid is not None, | Function or method call | Applies self.config.database.is_file to the configured arguments. | Runs when MappingRuntime.status reaches the expression. | self.config.database.is_file |
| 392 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | def configure(self, robot_id: str, request: MappingRequest) -&gt; MappingStatus: | Function definition | Binds configure with arguments self, robot_id: str, request: MappingRequest . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 395 | """Start or stop mapping for this robot (it must be the active robot).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 396 | adapter = self._scope.resolve(robot_id) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id). | Evaluated in MappingRuntime.configure; state changes may affect later calls. | adapter |
| 397 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in MappingRuntime.configure; state changes may affect later calls. | rid |
| 398 | if request.run: | Conditional | Checks request.run. | Only the matching branch executes in MappingRuntime.configure. | Branch body |
| 399 | self._start(adapter, request) | Function or method call | Applies self._start to adapter, request. | Runs when MappingRuntime.configure reaches the expression. | self._start |
| 400 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime.configure; effects depend on adjacent lines. | Enclosing construct |
| 401 | self._stop(rid, "Mapping stopped") | Function or method call | Applies self._stop to rid, 'Mapping stopped'. | Runs when MappingRuntime.configure reaches the expression. | self._stop |
| 402 | return self.status(rid) | Return | Exits with self.status(rid). | Control and any result return to the caller. | Caller |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | def grid(self, robot_id: str, seq: Optional[int]) -&gt; Optional[Grid]: | Function definition | Binds grid with arguments self, robot_id: str, seq: Optional[int] . | Defines the callable during module or class initialization; body runs on invocation. | grid |
| 405 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in MappingRuntime.grid; state changes may affect later calls. | adapter |
| 406 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 407 | run = self._run if self._run is not None and self._run.robot_id == adapter.robot_id else None | Assignment / annotation | Updates run from self._run if self._run is not None and self._run.robot_id == adapter.robot_id else None. | Evaluated in MappingRuntime.grid; state changes may affect later calls. | run |
| 408 | grid = self._working_grid(adapter.mapping_source(), run) | Assignment / annotation | Updates grid from self._working_grid(adapter.mapping_source(), run). | Evaluated in MappingRuntime.grid; state changes may affect later calls. | grid |
| 409 | return grid if grid is not None and (seq is None or grid.seq == seq) else None | Return | Exits with grid if grid is not None and (seq is None or grid.seq == seq) else None. | Control and any result return to the caller. | Caller |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | def save(self, robot_id: str, name: str) -&gt; MappingStatus: | Function definition | Binds save with arguments self, robot_id: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 412 | adapter = self._scope.resolve(robot_id) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id). | Evaluated in MappingRuntime.save; state changes may affect later calls. | adapter |
| 413 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in MappingRuntime.save; state changes may affect later calls. | rid |
| 414 | folder = self._map_folder(name) | Assignment / annotation | Updates folder from self._map_folder(name). | Evaluated in MappingRuntime.save; state changes may affect later calls. | folder |
| 415 | source = adapter.mapping_source() | Assignment / annotation | Updates source from adapter.mapping_source(). | Evaluated in MappingRuntime.save; state changes may affect later calls. | source |
| 416 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 417 | if self._run is not None: | Conditional | Checks self._run is not None. | Only the matching branch executes in MappingRuntime.save. | Branch body |
| 418 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Stop mapping first: RTAB-Map writes its database when it stops", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, 'Stop mapping first: RTAB-Map writes its database when it stops', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 419 | grid = self._working_grid(source, None) | Assignment / annotation | Updates grid from self._working_grid(source, None). | Evaluated in MappingRuntime.save; state changes may affect later calls. | grid |
| 420 | if not self.config.database.is_file() or grid is None: | Conditional | Checks not self.config.database.is_file() or grid is None. | Only the matching branch executes in MappingRuntime.save. | Branch body |
| 421 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to save yet", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, 'There is no map to save yet', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 422 | if folder.exists(): | Conditional | Checks folder.exists(). | Only the matching branch executes in MappingRuntime.save. | Branch body |
| 423 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, f"A map named '{name}' already exists", robot_id=rid, details={"name": name}) | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, f"A map named '{name}' already exists", robot_id=rid, details={'name': name}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 424 | tmp = folder.with_name(f".{folder.name}.saving") | Assignment / annotation | Updates tmp from folder.with_name(f'.{folder.name}.saving'). | Evaluated in MappingRuntime.save; state changes may affect later calls. | tmp |
| 425 | shutil.rmtree(tmp, ignore_errors=True) | Function or method call | Applies shutil.rmtree to tmp. | Runs when MappingRuntime.save reaches the expression. | shutil.rmtree |
| 426 | tmp.mkdir(parents=True) | Function or method call | Applies tmp.mkdir to the configured arguments. | Runs when MappingRuntime.save reaches the expression. | tmp.mkdir |
| 427 | shutil.copy2(self.config.database, tmp / "rtabmap.db") | Function or method call | Applies shutil.copy2 to self.config.database, tmp / 'rtabmap.db'. | Runs when MappingRuntime.save reaches the expression. | shutil.copy2 |
| 428 | (tmp / "map.pgm").write_bytes(pgm(grid)) | Function or method call | Applies (tmp / 'map.pgm').write_bytes to pgm(grid). | Runs when MappingRuntime.save reaches the expression. | (tmp / 'map.pgm').write_bytes |
| 429 | (tmp / "map.yaml").write_text(map_yaml(grid)) | Function or method call | Applies (tmp / 'map.yaml').write_text to map_yaml(grid). | Runs when MappingRuntime.save reaches the expression. | (tmp / 'map.yaml').write_text |
| 430 | nodes = (self._last or {}).get("slam", {}).get("node_id") | Assignment / annotation | Updates nodes from (self._last or {}).get('slam', {}).get('node_id'). | Evaluated in MappingRuntime.save; state changes may affect later calls. | nodes |
| 431 | _write_grid(tmp, grid, {"created_ms": time.time() * 1000.0, "nodes": nodes, "robot_id": rid}) | Function or method call | Applies _write_grid to tmp, grid, {'created_ms': time.time() * 1000.0, 'nodes': nodes, 'robot_id': rid}. | Runs when MappingRuntime.save reaches the expression. | _write_grid |
| 432 | os.replace(tmp, folder) | Function or method call | Applies os.replace to tmp, folder. | Runs when MappingRuntime.save reaches the expression. | os.replace |
| 433 | self._set_meta(unsaved=False, loaded_from=name) | Function or method call | Applies self._set_meta to the configured arguments. | Runs when MappingRuntime.save reaches the expression. | self._set_meta |
| 434 | self._logs.add(Severity.INFO, "navigation", f"Map saved as '{name}'", robot_id=rid, category="navigation", code="mapping_saved", | Function or method call | Applies self._logs.add to Severity.INFO, 'navigation', f"Map saved as '{name}'". | Runs when MappingRuntime.save reaches the expression. | self._logs.add |
| 435 | details={"folder": str(folder)}) | Function or method call | Applies str to folder. | Runs when MappingRuntime.save reaches the expression. | str |
| 436 | return self.status(rid) | Return | Exits with self.status(rid). | Control and any result return to the caller. | Caller |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | def delete(self, robot_id: str, name: str) -&gt; MappingStatus: | Function definition | Binds delete with arguments self, robot_id: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | delete |
| 439 | rid = self._scope.resolve(robot_id).robot_id | Assignment / annotation | Updates rid from self._scope.resolve(robot_id).robot_id. | Evaluated in MappingRuntime.delete; state changes may affect later calls. | rid |
| 440 | folder = self._map_folder(name) | Assignment / annotation | Updates folder from self._map_folder(name). | Evaluated in MappingRuntime.delete; state changes may affect later calls. | folder |
| 441 | if not folder.is_dir(): | Conditional | Checks not folder.is_dir(). | Only the matching branch executes in MappingRuntime.delete. | Branch body |
| 442 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{name}'", robot_id=rid, details={"name": name}) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{name}'", robot_id=rid, details={'name': name}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 443 | shutil.rmtree(folder) | Function or method call | Applies shutil.rmtree to folder. | Runs when MappingRuntime.delete reaches the expression. | shutil.rmtree |
| 444 | meta = _read_json(self.config.root / "state.json") | Assignment / annotation | Updates meta from _read_json(self.config.root / 'state.json'). | Evaluated in MappingRuntime.delete; state changes may affect later calls. | meta |
| 445 | if meta.get("loaded_from") == name: | Conditional | Checks meta.get('loaded_from') == name. | Only the matching branch executes in MappingRuntime.delete. | Branch body |
| 446 | self._set_meta(loaded_from=None) | Function or method call | Applies self._set_meta to the configured arguments. | Runs when MappingRuntime.delete reaches the expression. | self._set_meta |
| 447 | self._logs.add(Severity.INFO, "navigation", f"Saved map '{name}' deleted", robot_id=rid, category="navigation", code="mapping_deleted") | Function or method call | Applies self._logs.add to Severity.INFO, 'navigation', f"Saved map '{name}' deleted". | Runs when MappingRuntime.delete reaches the expression. | self._logs.add |
| 448 | return self.status(rid) | Return | Exits with self.status(rid). | Control and any result return to the caller. | Caller |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | def saved_grid(self, robot_id: str, name: str) -&gt; Optional[Grid]: | Function definition | Binds saved_grid with arguments self, robot_id: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | saved_grid |
| 451 | self._scope.resolve(robot_id, allow_active=True) | Function or method call | Applies self._scope.resolve to robot_id. | Runs when MappingRuntime.saved_grid reaches the expression. | self._scope.resolve |
| 452 | return _read_grid(self._map_folder(name)) | Return | Exits with _read_grid(self._map_folder(name)). | Control and any result return to the caller. | Caller |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | def shutdown(self) -&gt; None: | Function definition | Binds shutdown with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | shutdown |
| 455 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 456 | run = self._run | Assignment / annotation | Updates run from self._run. | Evaluated in MappingRuntime.shutdown; state changes may affect later calls. | run |
| 457 | if run is None: | Conditional | Checks run is None. | Only the matching branch executes in MappingRuntime.shutdown. | Branch body |
| 458 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 459 | self._stop(run.robot_id, "Dashboard shutting down: mapping stopped") | Function or method call | Applies self._stop to run.robot_id, 'Dashboard shutting down: mapping stopped'. | Runs when MappingRuntime.shutdown reaches the expression. | self._stop |
| 460 | deadline = time.monotonic() + self.config.stop_timeout_s + KILL_TIMEOUT_S + 1.0 | Assignment / annotation | Updates deadline from time.monotonic() + self.config.stop_timeout_s + KILL_TIMEOUT_S + 1.0. | Evaluated in MappingRuntime.shutdown; state changes may affect later calls. | deadline |
| 461 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 462 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 463 | if self._run is None: | Conditional | Checks self._run is None. | Only the matching branch executes in MappingRuntime.shutdown. | Branch body |
| 464 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 465 | time.sleep(0.2) | Function or method call | Applies time.sleep to 0.2. | Runs when MappingRuntime.shutdown reaches the expression. | time.sleep |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | # ---- start / stop ---------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 468 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 469 | def _start(self, adapter: Any, request: MappingRequest) -&gt; None: | Function definition | Binds _start with arguments self, adapter: Any, request: MappingRequest . | Defines the callable during module or class initialization; body runs on invocation. | _start |
| 470 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in MappingRuntime._start; state changes may affect later calls. | rid |
| 471 | active = self._registry.active().id | Assignment / annotation | Updates active from self._registry.active().id. | Evaluated in MappingRuntime._start; state changes may affect later calls. | active |
| 472 | if rid != active: | Conditional | Checks rid != active. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 473 | raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, | Exception | Raises ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, f"Mapping runs on the active robot's sensors only; {adapter.descriptor.name} is not the acti…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 474 | f"Mapping runs on the active robot's sensors only; {adapter.descriptor.name} is not the active robot", | Statement / continuation | Contributes f"Mapping runs on the active robot's sensors only; {adapter.descriptor.name} is not the active robot", to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 475 | robot_id=rid, details={"active_robot_id": active}) | Statement / continuation | Contributes robot_id=rid, details={"active_robot_id": active}) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 476 | source: Optional[MappingStore] = adapter.mapping_source() | Assignment / annotation | Updates source from adapter.mapping_source(). | Evaluated in MappingRuntime._start; state changes may affect later calls. | source |
| 477 | if source is None: | Conditional | Checks source is None. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 478 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, adapter.mapping_detail(), robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, adapter.mapping_detail(), robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 479 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 480 | if self._run is not None: | Conditional | Checks self._run is not None. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 481 | if self._run.stop_requested is not None: | Conditional | Checks self._run.stop_requested is not None. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 482 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping is still stopping (RTAB-Map is writing its database)", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, 'Mapping is still stopping (RTAB-Map is writing its database)', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 483 | return  # already mapping | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 484 | problem = self._install_problem() | Assignment / annotation | Updates problem from self._install_problem(). | Evaluated in MappingRuntime._start; state changes may affect later calls. | problem |
| 485 | if problem: | Conditional | Checks problem. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 486 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, problem, robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, problem, robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 487 | graph, _ = source.graph() | Assignment / annotation | Updates (graph, _) from source.graph(). | Evaluated in MappingRuntime._start; state changes may affect later calls. | (graph, _) |
| 488 | picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify) | Assignment / annotation | Updates picked from pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify). | Evaluated in MappingRuntime._start; state changes may affect later calls. | picked |
| 489 | if not picked.ready: | Conditional | Checks not picked.ready. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 490 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping cannot start: " + "; ".join(picked.missing), robot_id=rid, | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, 'Mapping cannot start: ' + '; '.join(picked.missing), robot_id=rid, details={'missing': [r.key for r in p…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 491 | details={"missing": [r.key for r in picked.rows if r.state == InputState.MISSING]}) | Statement / continuation | Contributes details={"missing": [r.key for r in picked.rows if r.state == InputState.MISSING]}) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 492 | root, db = self.config.root, self.config.database | Assignment / annotation | Updates (root, db) from (self.config.root, self.config.database). | Evaluated in MappingRuntime._start; state changes may affect later calls. | (root, db) |
| 493 | root.mkdir(parents=True, exist_ok=True) | Function or method call | Applies root.mkdir to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | root.mkdir |
| 494 | new_map = request.mode == "new" | Assignment / annotation | Updates new_map from request.mode == 'new'. | Evaluated in MappingRuntime._start; state changes may affect later calls. | new_map |
| 495 | loaded_from = _read_json(root / "state.json").get("loaded_from") | Assignment / annotation | Updates loaded_from from _read_json(root / 'state.json').get('loaded_from'). | Evaluated in MappingRuntime._start; state changes may affect later calls. | loaded_from |
| 496 | if request.map: | Conditional | Checks request.map. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 497 | saved = self._map_folder(request.map) | Assignment / annotation | Updates saved from self._map_folder(request.map). | Evaluated in MappingRuntime._start; state changes may affect later calls. | saved |
| 498 | if not (saved / "rtabmap.db").is_file(): | Conditional | Checks not (saved / 'rtabmap.db').is_file(). | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 499 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{request.map}'", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{request.map}'", robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 500 | shutil.copy2(saved / "rtabmap.db", db) | Function or method call | Applies shutil.copy2 to saved / 'rtabmap.db', db. | Runs when MappingRuntime._start reaches the expression. | shutil.copy2 |
| 501 | self._set_disk_grid(_read_grid(saved, seq=self._next_disk_seq()))  # shown until RTAB-Map publishes the loaded map | Function or method call | Applies self._set_disk_grid to _read_grid(saved, seq=self._next_disk_seq()). | Runs when MappingRuntime._start reaches the expression. | self._set_disk_grid |
| 502 | source.clear_run(keep_grid=False) | Function or method call | Applies source.clear_run to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | source.clear_run |
| 503 | new_map, loaded_from = False, request.map | Assignment / annotation | Updates (new_map, loaded_from) from (False, request.map). | Evaluated in MappingRuntime._start; state changes may affect later calls. | (new_map, loaded_from) |
| 504 | elif not new_map and not db.is_file(): | Conditional | Checks not new_map and (not db.is_file()). | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 505 | raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to continue: start a new map", robot_id=rid) | Exception | Raises ApiProblem(ErrorCode.COMMAND_REJECTED, 'There is no map to continue: start a new map', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 506 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 507 | source.clear_run(keep_grid=not new_map) | Function or method call | Applies source.clear_run to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | source.clear_run |
| 508 | if new_map: | Conditional | Checks new_map. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 509 | loaded_from = None | Assignment / annotation | Updates loaded_from from None. | Evaluated in MappingRuntime._start; state changes may affect later calls. | loaded_from |
| 510 | self._set_disk_grid(None)  # RTAB-Map deletes the database: the old grid is gone too | Function or method call | Applies self._set_disk_grid to None. | Runs when MappingRuntime._start reaches the expression. | self._set_disk_grid |
| 511 | args = launch_arguments(rgb=picked.rgb or "", depth=picked.depth or "", info=picked.info or "", database=str(db), | Assignment / annotation | Updates args from launch_arguments(rgb=picked.rgb or '', depth=picked.depth or '', info=picked.info or '', database=str(db), new_map=new_map, decimation=self._decimation(adapter…. | Evaluated in MappingRuntime._start; state changes may affect later calls. | args |
| 512 | new_map=new_map, decimation=self._decimation(adapter, picked), rgb_transport=picked.rgb_transport, | Function or method call | Applies self._decimation to adapter, picked. | Runs when MappingRuntime._start reaches the expression. | self._decimation |
| 513 | depth_transport=picked.depth_transport, low_state=self.config.low_state_topic) | Statement / continuation | Contributes depth_transport=picked.depth_transport, low_state=self.config.low_state_topic) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 514 | env = dict(os.environ) | Assignment / annotation | Updates env from dict(os.environ). | Evaluated in MappingRuntime._start; state changes may affect later calls. | env |
| 515 | if self.config.ros_domain_id is not None: | Conditional | Checks self.config.ros_domain_id is not None. | Only the matching branch executes in MappingRuntime._start. | Branch body |
| 516 | env["ROS_DOMAIN_ID"] = str(self.config.ros_domain_id)  # the domain the dashboard itself joined | Assignment / annotation | Updates env['ROS_DOMAIN_ID'] from str(self.config.ros_domain_id). | Evaluated in MappingRuntime._start; state changes may affect later calls. | env['ROS_DOMAIN_ID'] |
| 517 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 518 | proc = subprocess.Popen([*self.config.command, *args], cwd=str(BACKEND_DIR), env=env, stdin=subprocess.DEVNULL, | API call | Invokes subprocess.Popen with the resolved arguments. | [*self.config.command, *args], cwd=str(BACKEND_DIR), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True. Runs in MappingRuntime._start. | subprocess.Popen |
| 519 | stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True) | Statement / continuation | Contributes stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 520 | except OSError as exc: | Statement / continuation | Contributes except OSError as exc: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 521 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"RTAB-Map could not start: {exc}", robot_id=rid) from exc | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'RTAB-Map could not start: {exc}', robot_id=rid). | Unwinds until a compatible handler catches it. | Exception handlers |
| 522 | mode = "new" if new_map else "continue" | Assignment / annotation | Updates mode from 'new' if new_map else 'continue'. | Evaluated in MappingRuntime._start; state changes may affect later calls. | mode |
| 523 | run = _Run(proc=proc, robot_id=rid, mode=mode, started=time.monotonic()) | Assignment / annotation | Updates run from _Run(proc=proc, robot_id=rid, mode=mode, started=time.monotonic()). | Evaluated in MappingRuntime._start; state changes may affect later calls. | run |
| 524 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 525 | self._run, self._error, self._last = run, None, None | Assignment / annotation | Updates (self._run, self._error, self._last) from (run, None, None). | Evaluated in MappingRuntime._start; state changes may affect later calls. | (self._run, self._error, self._last) |
| 526 | self._log.clear() | Function or method call | Applies self._log.clear to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | self._log.clear |
| 527 | self._set_meta(unsaved=True, loaded_from=loaded_from) | Function or method call | Applies self._set_meta to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | self._set_meta |
| 528 | (root / "launch.pid").write_text(str(proc.pid)) | Function or method call | Applies (root / 'launch.pid').write_text to str(proc.pid). | Runs when MappingRuntime._start reaches the expression. | (root / 'launch.pid').write_text |
| 529 | run.reader = threading.Thread(target=self._read_output, args=(run,), name="mapping-log", daemon=True) | Assignment / annotation | Updates run.reader from threading.Thread(target=self._read_output, args=(run,), name='mapping-log', daemon=True). | Evaluated in MappingRuntime._start; state changes may affect later calls. | run.reader |
| 530 | run.reader.start() | Function or method call | Applies run.reader.start to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | run.reader.start |
| 531 | threading.Thread(target=self._watch, args=(run,), name="mapping-watch", daemon=True).start() | Function or method call | Applies threading.Thread(target=self._watch, args=(run,), name='mapping-watch', daemon=True).start to the configured arguments. | Runs when MappingRuntime._start reaches the expression. | threading.Thread(target=self._watch, args=(run,), name='mapping-watch', daemon=True).start |
| 532 | what = f"continuing '{loaded_from}'" if loaded_from and mode == "continue" else "continuing the working map" if mode == "continue" else "new map" | Assignment / annotation | Updates what from f"continuing '{loaded_from}'" if loaded_from and mode == 'continue' else 'continuing the working map' if mode == 'continue' else 'new map'. | Evaluated in MappingRuntime._start; state changes may affect later calls. | what |
| 533 | self._logs.add(Severity.INFO, "navigation", f"Mapping started ({what})", robot_id=rid, category="navigation", code="mapping_started", | Function or method call | Applies self._logs.add to Severity.INFO, 'navigation', f'Mapping started ({what})'. | Runs when MappingRuntime._start reaches the expression. | self._logs.add |
| 534 | details={"rgb": picked.rgb, "depth": picked.depth, "camera_info": picked.info, "imu": picked.imu, "pid": proc.pid}) | Statement / continuation | Contributes details={"rgb": picked.rgb, "depth": picked.depth, "camera_info": picked.info, "imu": picked.imu, "pid": proc.pid}) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._start; effects depend on adjacent lines. | Enclosing construct |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 | def _stop(self, robot_id: str, reason: str) -&gt; None: | Function definition | Binds _stop with arguments self, robot_id: str, reason: str . | Defines the callable during module or class initialization; body runs on invocation. | _stop |
| 537 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 538 | run = self._run | Assignment / annotation | Updates run from self._run. | Evaluated in MappingRuntime._stop; state changes may affect later calls. | run |
| 539 | if run is None or run.robot_id != robot_id or run.stop_requested is not None: | Conditional | Checks run is None or run.robot_id != robot_id or run.stop_requested is not None. | Only the matching branch executes in MappingRuntime._stop. | Branch body |
| 540 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 541 | run.stop_requested = time.monotonic() | Assignment / annotation | Updates run.stop_requested from time.monotonic(). | Evaluated in MappingRuntime._stop; state changes may affect later calls. | run.stop_requested |
| 542 | self._signal(run, signal.SIGINT) | Function or method call | Applies self._signal to run, signal.SIGINT. | Runs when MappingRuntime._stop reaches the expression. | self._signal |
| 543 | self._logs.add(Severity.INFO, "navigation", reason, robot_id=robot_id, category="navigation", code="mapping_stopped") | Function or method call | Applies self._logs.add to Severity.INFO, 'navigation', reason. | Runs when MappingRuntime._stop reaches the expression. | self._logs.add |
| 544 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 545 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime; effects depend on adjacent lines. | Enclosing construct |
| 546 | def _signal(run: _Run, sig: int) -&gt; None: | Function definition | Binds _signal with arguments run: _Run, sig: int . | Defines the callable during module or class initialization; body runs on invocation. | _signal |
| 547 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._signal; effects depend on adjacent lines. | Enclosing construct |
| 548 | os.killpg(run.proc.pid, sig) | Function or method call | Applies os.killpg to run.proc.pid, sig. | Runs when MappingRuntime._signal reaches the expression. | os.killpg |
| 549 | except (ProcessLookupError, PermissionError): | Statement / continuation | Contributes except (ProcessLookupError, PermissionError): to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._signal; effects depend on adjacent lines. | Enclosing construct |
| 550 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 551 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 552 | def _install_problem(self) -&gt; Optional[str]: | Function definition | Binds _install_problem with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _install_problem |
| 553 | if not self.config.check_install: | Conditional | Checks not self.config.check_install. | Only the matching branch executes in MappingRuntime._install_problem. | Branch body |
| 554 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 555 | if shutil.which(self.config.command[0]) is None: | Conditional | Checks shutil.which(self.config.command[0]) is None. | Only the matching branch executes in MappingRuntime._install_problem. | Branch body |
| 556 | return f"'{self.config.command[0]}' is not on PATH: start the dashboard with --ros (ROS 2 sourced)" | Return | Exits with f"'{self.config.command[0]}' is not on PATH: start the dashboard with --ros (ROS 2 sourced)". | Control and any result return to the caller. | Caller |
| 557 | prefixes = os.environ.get("AMENT_PREFIX_PATH", "").split(os.pathsep) | Assignment / annotation | Updates prefixes from os.environ.get('AMENT_PREFIX_PATH', '').split(os.pathsep). | Evaluated in MappingRuntime._install_problem; state changes may affect later calls. | prefixes |
| 558 | for package in ("rtabmap_slam", "rtabmap_odom", "rtabmap_sync"): | Iteration | Binds package for members of ('rtabmap_slam', 'rtabmap_odom', 'rtabmap_sync'). | Repeats the enclosed operations in MappingRuntime._install_problem. | Loop body |
| 559 | if not any((Path(p) / "share" / "ament_index" / "resource_index" / "packages" / package).exists() for p in prefixes if p): | Conditional | Checks not any(((Path(p) / 'share' / 'ament_index' / 'resource_index' / 'packages' / package).exists() for p in prefixes if p)). | Only the matching branch executes in MappingRuntime._install_problem. | Branch body |
| 560 | return f"RTAB-Map is not installed ({package} not found): install ros-humble-rtabmap-ros" | Return | Exits with f'RTAB-Map is not installed ({package} not found): install ros-humble-rtabmap-ros'. | Control and any result return to the caller. | Caller |
| 561 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 562 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 563 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime; effects depend on adjacent lines. | Enclosing construct |
| 564 | def _decimation(adapter: Any, picked: Picked) -&gt; int: | Function definition | Binds _decimation with arguments adapter: Any, picked: Picked . | Defines the callable during module or class initialization; body runs on invocation. | _decimation |
| 565 | """Half resolution for HD colour images (odometry and the grid do not need more).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 566 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._decimation; effects depend on adjacent lines. | Enclosing construct |
| 567 | streams = adapter.camera_streams().cameras | Assignment / annotation | Updates streams from adapter.camera_streams().cameras. | Evaluated in MappingRuntime._decimation; state changes may affect later calls. | streams |
| 568 | except Exception:  # noqa: BLE001 - only a hint | Statement / continuation | Contributes except Exception: # noqa: BLE001 - only a hint to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._decimation; effects depend on adjacent lines. | Enclosing construct |
| 569 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 570 | for stream in streams: | Iteration | Binds stream for members of streams. | Repeats the enclosed operations in MappingRuntime._decimation. | Loop body |
| 571 | if stream.topic.startswith(picked.rgb or "\\0") and stream.width: | Conditional | Checks stream.topic.startswith(picked.rgb or '\\x00') and stream.width. | Only the matching branch executes in MappingRuntime._decimation. | Branch body |
| 572 | return 2 if stream.width &gt;= 1280 else 1 | Return | Exits with 2 if stream.width &gt;= 1280 else 1. | Control and any result return to the caller. | Caller |
| 573 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 574 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 575 | def _read_output(self, run: _Run) -&gt; None: | Function definition | Binds _read_output with arguments self, run: _Run . | Defines the callable during module or class initialization; body runs on invocation. | _read_output |
| 576 | log_path = self.config.root / "rtabmap.log" | Assignment / annotation | Updates log_path from self.config.root / 'rtabmap.log'. | Evaluated in MappingRuntime._read_output; state changes may affect later calls. | log_path |
| 577 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._read_output; effects depend on adjacent lines. | Enclosing construct |
| 578 | with open(log_path, "ab") as log_file: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 579 | assert run.proc.stdout is not None | Assertion | Checks run.proc.stdout is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 580 | for raw in iter(run.proc.stdout.readline, b""): | Iteration | Binds raw for members of iter(run.proc.stdout.readline, b''). | Repeats the enclosed operations in MappingRuntime._read_output. | Loop body |
| 581 | log_file.write(raw) | Function or method call | Applies log_file.write to raw. | Runs when MappingRuntime._read_output reaches the expression. | log_file.write |
| 582 | line = ANSI.sub("", raw.decode("utf-8", "replace")).rstrip() | Assignment / annotation | Updates line from ANSI.sub('', raw.decode('utf-8', 'replace')).rstrip(). | Evaluated in MappingRuntime._read_output; state changes may affect later calls. | line |
| 583 | if line: | Conditional | Checks line. | Only the matching branch executes in MappingRuntime._read_output. | Branch body |
| 584 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 585 | self._log.append(line) | Function or method call | Applies self._log.append to line. | Runs when MappingRuntime._read_output reaches the expression. | self._log.append |
| 586 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._read_output; effects depend on adjacent lines. | Enclosing construct |
| 587 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 589 | def _watch(self, run: _Run) -&gt; None: | Function definition | Binds _watch with arguments self, run: _Run . | Defines the callable during module or class initialization; body runs on invocation. | _watch |
| 590 | """Ends the run when the process exits; stops it when the active robot changes; kills a stuck stop.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 591 | while run.proc.poll() is None: | Conditional loop | Repeats while run.proc.poll() is None is true. | Runs until the guard changes or control exits. | Loop body |
| 592 | time.sleep(0.5) | Function or method call | Applies time.sleep to 0.5. | Runs when MappingRuntime._watch reaches the expression. | time.sleep |
| 593 | self._sample_cpu(run) | Function or method call | Applies self._sample_cpu to run. | Runs when MappingRuntime._watch reaches the expression. | self._sample_cpu |
| 594 | if run.stop_requested is None and self._registry.active().id != run.robot_id: | Conditional | Checks run.stop_requested is None and self._registry.active().id != run.robot_id. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 595 | self._stop(run.robot_id, "Active robot changed: mapping stopped") | Function or method call | Applies self._stop to run.robot_id, 'Active robot changed: mapping stopped'. | Runs when MappingRuntime._watch reaches the expression. | self._stop |
| 596 | if run.stop_requested is not None: | Conditional | Checks run.stop_requested is not None. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 597 | waited = time.monotonic() - run.stop_requested | Assignment / annotation | Updates waited from time.monotonic() - run.stop_requested. | Evaluated in MappingRuntime._watch; state changes may affect later calls. | waited |
| 598 | if waited &gt; self.config.stop_timeout_s + KILL_TIMEOUT_S: | Conditional | Checks waited &gt; self.config.stop_timeout_s + KILL_TIMEOUT_S. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 599 | self._signal(run, signal.SIGKILL) | Function or method call | Applies self._signal to run, signal.SIGKILL. | Runs when MappingRuntime._watch reaches the expression. | self._signal |
| 600 | elif waited &gt; self.config.stop_timeout_s: | Conditional | Checks waited &gt; self.config.stop_timeout_s. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 601 | self._signal(run, signal.SIGTERM) | Function or method call | Applies self._signal to run, signal.SIGTERM. | Runs when MappingRuntime._watch reaches the expression. | self._signal |
| 602 | code = run.proc.wait() | Assignment / annotation | Updates code from run.proc.wait(). | Evaluated in MappingRuntime._watch; state changes may affect later calls. | code |
| 603 | self._signal(run, signal.SIGTERM)  # nothing of the group may outlive the launch | Function or method call | Applies self._signal to run, signal.SIGTERM. | Runs when MappingRuntime._watch reaches the expression. | self._signal |
| 604 | if run.reader is not None: | Conditional | Checks run.reader is not None. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 605 | run.reader.join(timeout=2.0)  # the last lines (RTAB-Map's save message, the error) are read | Function or method call | Applies run.reader.join to the configured arguments. | Runs when MappingRuntime._watch reaches the expression. | run.reader.join |
| 606 | error = None | Assignment / annotation | Updates error from None. | Evaluated in MappingRuntime._watch; state changes may affect later calls. | error |
| 607 | if run.stop_requested is None: | Conditional | Checks run.stop_requested is None. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 608 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 609 | last = [line for line in self._log if SHOWN.search(line)][-3:] | Assignment / annotation | Updates last from [line for line in self._log if SHOWN.search(line)][-3:]. | Evaluated in MappingRuntime._watch; state changes may affect later calls. | last |
| 610 | error = f"RTAB-Map exited by itself (code {code})" + (f": {last[-1]}" if last else "") | Assignment / annotation | Updates error from f'RTAB-Map exited by itself (code {code})' + (f': {last[-1]}' if last else ''). | Evaluated in MappingRuntime._watch; state changes may affect later calls. | error |
| 611 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 612 | run.ended = True | Assignment / annotation | Updates run.ended from True. | Evaluated in MappingRuntime._watch; state changes may affect later calls. | run.ended |
| 613 | if self._run is run: | Conditional | Checks self._run is run. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 614 | self._run, self._error = None, error | Assignment / annotation | Updates (self._run, self._error) from (None, error). | Evaluated in MappingRuntime._watch; state changes may affect later calls. | (self._run, self._error) |
| 615 | source = self._source(run.robot_id) | Assignment / annotation | Updates source from self._source(run.robot_id). | Evaluated in MappingRuntime._watch; state changes may affect later calls. | source |
| 616 | grid = source.grid() if source is not None else None | Assignment / annotation | Updates grid from source.grid() if source is not None else None. | Evaluated in MappingRuntime._watch; state changes may affect later calls. | grid |
| 617 | if grid is not None: | Conditional | Checks grid is not None. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 618 | self._set_disk_grid(grid) | Function or method call | Applies self._set_disk_grid to grid. | Runs when MappingRuntime._watch reaches the expression. | self._set_disk_grid |
| 619 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._watch; effects depend on adjacent lines. | Enclosing construct |
| 620 | (self.config.root / "launch.pid").unlink() | Function or method call | Applies (self.config.root / 'launch.pid').unlink to the configured arguments. | Runs when MappingRuntime._watch reaches the expression. | (self.config.root / 'launch.pid').unlink |
| 621 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._watch; effects depend on adjacent lines. | Enclosing construct |
| 622 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 623 | if error: | Conditional | Checks error. | Only the matching branch executes in MappingRuntime._watch. | Branch body |
| 624 | self._logs.add(Severity.ERROR, "navigation", error, robot_id=run.robot_id, category="navigation", code="mapping_failed") | Function or method call | Applies self._logs.add to Severity.ERROR, 'navigation', error. | Runs when MappingRuntime._watch reaches the expression. | self._logs.add |
| 625 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 626 | def _sample_cpu(self, run: _Run) -&gt; None: | Function definition | Binds _sample_cpu with arguments self, run: _Run . | Defines the callable during module or class initialization; body runs on invocation. | _sample_cpu |
| 627 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in MappingRuntime._sample_cpu; state changes may affect later calls. | now |
| 628 | if now - run.cpu_at &lt; 2.0: | Conditional | Checks now - run.cpu_at &lt; 2.0. | Only the matching branch executes in MappingRuntime._sample_cpu. | Branch body |
| 629 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 630 | ticks = _group_cpu_ticks(run.proc.pid) | Assignment / annotation | Updates ticks from _group_cpu_ticks(run.proc.pid). | Evaluated in MappingRuntime._sample_cpu; state changes may affect later calls. | ticks |
| 631 | if ticks is not None and run.cpu_ticks is not None: | Conditional | Checks ticks is not None and run.cpu_ticks is not None. | Only the matching branch executes in MappingRuntime._sample_cpu. | Branch body |
| 632 | run.cpu_percent = round(100.0 * (ticks - run.cpu_ticks) / os.sysconf("SC_CLK_TCK") / (now - run.cpu_at), 1) | Assignment / annotation | Updates run.cpu_percent from round(100.0 * (ticks - run.cpu_ticks) / os.sysconf('SC_CLK_TCK') / (now - run.cpu_at), 1). | Evaluated in MappingRuntime._sample_cpu; state changes may affect later calls. | run.cpu_percent |
| 633 | run.cpu_ticks, run.cpu_at = ticks, now | Assignment / annotation | Updates (run.cpu_ticks, run.cpu_at) from (ticks, now). | Evaluated in MappingRuntime._sample_cpu; state changes may affect later calls. | (run.cpu_ticks, run.cpu_at) |
| 634 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 635 | # ---- status helpers ------------------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 636 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 637 | def _source(self, robot_id: str) -&gt; Optional[MappingStore]: | Function definition | Binds _source with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _source |
| 638 | adapter = self._registry.adapter(robot_id) | Assignment / annotation | Updates adapter from self._registry.adapter(robot_id). | Evaluated in MappingRuntime._source; state changes may affect later calls. | adapter |
| 639 | return adapter.mapping_source() if adapter is not None else None | Return | Exits with adapter.mapping_source() if adapter is not None else None. | Control and any result return to the caller. | Caller |
| 640 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 641 | def _working_grid(self, source: Optional[MappingStore], run: Optional[_Run]) -&gt; Optional[Grid]: | Function definition | Binds _working_grid with arguments self, source: Optional[MappingStore], run: Optional[_Run] . | Defines the callable during module or class initialization; body runs on invocation. | _working_grid |
| 642 | """RTAB-Map's latest grid, else the working map's grid on disk (not during a new map's run).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 643 | grid = source.grid() if source is not None else None | Assignment / annotation | Updates grid from source.grid() if source is not None else None. | Evaluated in MappingRuntime._working_grid; state changes may affect later calls. | grid |
| 644 | if grid is not None or (run is not None and run.mode == "new"): | Conditional | Checks grid is not None or (run is not None and run.mode == 'new'). | Only the matching branch executes in MappingRuntime._working_grid. | Branch body |
| 645 | return grid | Return | Exits with grid. | Control and any result return to the caller. | Caller |
| 646 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 647 | if not self._disk_read: | Conditional | Checks not self._disk_read. | Only the matching branch executes in MappingRuntime._working_grid. | Branch body |
| 648 | self._disk, self._disk_read = _read_grid(self.config.root, seq=self._next_disk_seq()), True | Assignment / annotation | Updates (self._disk, self._disk_read) from (_read_grid(self.config.root, seq=self._next_disk_seq()), True). | Evaluated in MappingRuntime._working_grid; state changes may affect later calls. | (self._disk, self._disk_read) |
| 649 | return self._disk | Return | Exits with self._disk. | Control and any result return to the caller. | Caller |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 | def _next_disk_seq(self) -&gt; int: | Function definition | Binds _next_disk_seq with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _next_disk_seq |
| 652 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 653 | self._disk_seq -= 1 | Assignment / annotation | Updates self._disk_seq from 1. | Evaluated in MappingRuntime._next_disk_seq; state changes may affect later calls. | self._disk_seq |
| 654 | return self._disk_seq | Return | Exits with self._disk_seq. | Control and any result return to the caller. | Caller |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | def _set_disk_grid(self, grid: Optional[Grid]) -&gt; None: | Function definition | Binds _set_disk_grid with arguments self, grid: Optional[Grid] . | Defines the callable during module or class initialization; body runs on invocation. | _set_disk_grid |
| 657 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 658 | self._disk, self._disk_read = grid, True | Assignment / annotation | Updates (self._disk, self._disk_read) from (grid, True). | Evaluated in MappingRuntime._set_disk_grid; state changes may affect later calls. | (self._disk, self._disk_read) |
| 659 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._set_disk_grid; effects depend on adjacent lines. | Enclosing construct |
| 660 | if grid is None: | Conditional | Checks grid is None. | Only the matching branch executes in MappingRuntime._set_disk_grid. | Branch body |
| 661 | for name in ("grid.bin", "grid.json"): | Iteration | Binds name for members of ('grid.bin', 'grid.json'). | Repeats the enclosed operations in MappingRuntime._set_disk_grid. | Loop body |
| 662 | (self.config.root / name).unlink(missing_ok=True) | Function or method call | Applies (self.config.root / name).unlink to the configured arguments. | Runs when MappingRuntime._set_disk_grid reaches the expression. | (self.config.root / name).unlink |
| 663 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._set_disk_grid; effects depend on adjacent lines. | Enclosing construct |
| 664 | _write_grid(self.config.root, grid) | Function or method call | Applies _write_grid to self.config.root, grid. | Runs when MappingRuntime._set_disk_grid reaches the expression. | _write_grid |
| 665 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._set_disk_grid; effects depend on adjacent lines. | Enclosing construct |
| 666 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 667 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 668 | def _database(self) -&gt; DatabaseStatus: | Function definition | Binds _database with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _database |
| 669 | meta = _read_json(self.config.root / "state.json") | Assignment / annotation | Updates meta from _read_json(self.config.root / 'state.json'). | Evaluated in MappingRuntime._database; state changes may affect later calls. | meta |
| 670 | db = self.config.database | Assignment / annotation | Updates db from self.config.database. | Evaluated in MappingRuntime._database; state changes may affect later calls. | db |
| 671 | return DatabaseStatus(path=str(db), exists=db.is_file(), size_mb=_size_mb(db), unsaved=bool(meta.get("unsaved")), | Return | Exits with DatabaseStatus(path=str(db), exists=db.is_file(), size_mb=_size_mb(db), unsaved=bool(meta.get('unsaved')), loaded_from=meta.get('loaded_from')). | Control and any result return to the caller. | Caller |
| 672 | loaded_from=meta.get("loaded_from")) | Function or method call | Applies meta.get to 'loaded_from'. | Runs when MappingRuntime._database reaches the expression. | meta.get |
| 673 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 674 | def _set_meta(self, **changes: Any) -&gt; None: | Function definition | Binds _set_meta with arguments self, **changes: Any . | Defines the callable during module or class initialization; body runs on invocation. | _set_meta |
| 675 | path = self.config.root / "state.json" | Assignment / annotation | Updates path from self.config.root / 'state.json'. | Evaluated in MappingRuntime._set_meta; state changes may affect later calls. | path |
| 676 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._set_meta; effects depend on adjacent lines. | Enclosing construct |
| 677 | path.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies path.parent.mkdir to the configured arguments. | Runs when MappingRuntime._set_meta reaches the expression. | path.parent.mkdir |
| 678 | _write_json(path, {**_read_json(path), **changes}) | Function or method call | Applies _write_json to path, {**_read_json(path), **changes}. | Runs when MappingRuntime._set_meta reaches the expression. | _write_json |
| 679 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._set_meta; effects depend on adjacent lines. | Enclosing construct |
| 680 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 682 | def _map_folder(self, name: str) -&gt; Path: | Function definition | Binds _map_folder with arguments self, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _map_folder |
| 683 | if not re.match(MAP_NAME_PATTERN, name) or name.strip() != name: | Conditional | Checks not re.match(MAP_NAME_PATTERN, name) or name.strip() != name. | Only the matching branch executes in MappingRuntime._map_folder. | Branch body |
| 684 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "Map names use letters, digits, spaces, '-', '_' and '.' (at most 40)", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, "Map names use letters, digits, spaces, '-', '_' and '.' (at most 40)", details={'name': name}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 685 | details={"name": name}) | Statement / continuation | Contributes details={"name": name}) to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._map_folder; effects depend on adjacent lines. | Enclosing construct |
| 686 | return self.config.maps / name | Return | Exits with self.config.maps / name. | Control and any result return to the caller. | Caller |
| 687 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 688 | def _maps(self, rid: str) -&gt; list[SavedMap]: | Function definition | Binds _maps with arguments self, rid: str . | Defines the callable during module or class initialization; body runs on invocation. | _maps |
| 689 | out: list[SavedMap] = [] | Assignment / annotation | Updates out from []. | Evaluated in MappingRuntime._maps; state changes may affect later calls. | out |
| 690 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._maps; effects depend on adjacent lines. | Enclosing construct |
| 691 | folders = [f for f in self.config.maps.iterdir() if f.is_dir() and not f.name.startswith(".")] | Assignment / annotation | Updates folders from [f for f in self.config.maps.iterdir() if f.is_dir() and (not f.name.startswith('.'))]. | Evaluated in MappingRuntime._maps; state changes may affect later calls. | folders |
| 692 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._maps; effects depend on adjacent lines. | Enclosing construct |
| 693 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 694 | for folder in folders: | Iteration | Binds folder for members of folders. | Repeats the enclosed operations in MappingRuntime._maps. | Loop body |
| 695 | meta = _read_json(folder / "grid.json") | Assignment / annotation | Updates meta from _read_json(folder / 'grid.json'). | Evaluated in MappingRuntime._maps; state changes may affect later calls. | meta |
| 696 | if not meta: | Conditional | Checks not meta. | Only the matching branch executes in MappingRuntime._maps. | Branch body |
| 697 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._maps; effects depend on adjacent lines. | Enclosing construct |
| 698 | out.append(SavedMap(name=folder.name, created_ms=float(meta.get("created_ms") or 0.0), size_mb=_size_mb(folder / "rtabmap.db") or 0.0, | Function or method call | Applies out.append to SavedMap(name=folder.name, created_ms=float(meta.get('created_ms') or 0.0), size_mb=_size_mb(folder / 'rtabmap.db') or 0.0, width=meta.get('widt…. | Runs when MappingRuntime._maps reaches the expression. | out.append |
| 699 | width=meta.get("width"), height=meta.get("height"), resolution_m=meta.get("resolution"), nodes=meta.get("nodes"), | Function or method call | Applies meta.get to 'width'. | Runs when MappingRuntime._maps reaches the expression. | meta.get |
| 700 | grid_url=f"/api/robots/{rid}/navigation/maps/{quote(folder.name)}/grid")) | Function or method call | Applies quote to folder.name. | Runs when MappingRuntime._maps reaches the expression. | quote |
| 701 | return sorted(out, key=lambda m: -m.created_ms) | Return | Exits with sorted(out, key=lambda m: -m.created_ms). | Control and any result return to the caller. | Caller |
| 702 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 703 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime; effects depend on adjacent lines. | Enclosing construct |
| 704 | def _grid_info(rid: str, grid: Optional[Grid], now: float) -&gt; Optional[GridInfo]: | Function definition | Binds _grid_info with arguments rid: str, grid: Optional[Grid], now: float . | Defines the callable during module or class initialization; body runs on invocation. | _grid_info |
| 705 | if grid is None: | Conditional | Checks grid is None. | Only the matching branch executes in MappingRuntime._grid_info. | Branch body |
| 706 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 707 | cell = grid.resolution * grid.resolution | Assignment / annotation | Updates cell from grid.resolution * grid.resolution. | Evaluated in MappingRuntime._grid_info; state changes may affect later calls. | cell |
| 708 | return GridInfo(seq=grid.seq, width=grid.width, height=grid.height, resolution_m=grid.resolution, origin_x=grid.origin_x, | Return | Exits with GridInfo(seq=grid.seq, width=grid.width, height=grid.height, resolution_m=grid.resolution, origin_x=grid.origin_x, origin_y=grid.origin_y, url=f…. | Control and any result return to the caller. | Caller |
| 709 | origin_y=grid.origin_y, url=f"/api/robots/{rid}/navigation/mapping/grid?seq={grid.seq}", | Statement / continuation | Contributes origin_y=grid.origin_y, url=f"/api/robots/{rid}/navigation/mapping/grid?seq={grid.seq}", to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._grid_info; effects depend on adjacent lines. | Enclosing construct |
| 710 | age_s=round(now - grid.received, 1), free_m2=round(grid.free * cell, 2), occupied_m2=round(grid.occupied * cell, 2)) | Function or method call | Applies round to now - grid.received, 1. | Runs when MappingRuntime._grid_info reaches the expression. | round |
| 711 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 712 | def _state(self, run: Optional[_Run], status: Optional[dict[str, Any]], error: Optional[str], source: MappingStore, | Function definition | Binds _state with arguments self, run: Optional[_Run], status: Optional[dict[str, Any]], error: Optional[str], source: MappingStore, picked: Picked, active: … . | Defines the callable during module or class initialization; body runs on invocation. | _state |
| 713 | picked: Picked, active: bool, name: str) -&gt; tuple[MappingState, str]: | Statement / continuation | Contributes picked: Picked, active: bool, name: str) -&gt; tuple[MappingState, str]: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._state; effects depend on adjacent lines. | Enclosing construct |
| 714 | if run is not None and run.stop_requested is not None: | Conditional | Checks run is not None and run.stop_requested is not None. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 715 | return MappingState.STOPPING, "Stopping: RTAB-Map is writing its database" | Return | Exits with (MappingState.STOPPING, 'Stopping: RTAB-Map is writing its database'). | Control and any result return to the caller. | Caller |
| 716 | if run is not None: | Conditional | Checks run is not None. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 717 | if status is None: | Conditional | Checks status is None. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 718 | return MappingState.STARTING, "Starting RTAB-Map…" | Return | Exits with (MappingState.STARTING, 'Starting RTAB-Map…'). | Control and any result return to the caller. | Caller |
| 719 | if status.get("tf") is None: | Conditional | Checks status.get('tf') is None. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 720 | return MappingState.STARTING, "Measuring the robot's clock and /tf before publishing the camera TF and IMU…" | Return | Exits with (MappingState.STARTING, "Measuring the robot's clock and /tf before publishing the camera TF and IMU…"). | Control and any result return to the caller. | Caller |
| 721 | odometry = status.get("odometry", {}) | Assignment / annotation | Updates odometry from status.get('odometry', {}). | Evaluated in MappingRuntime._state; state changes may affect later calls. | odometry |
| 722 | if not odometry.get("rate_hz"): | Conditional | Checks not odometry.get('rate_hz'). | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 723 | return MappingState.STARTING, "Waiting for visual odometry (head colour + depth, IMU)…" | Return | Exits with (MappingState.STARTING, 'Waiting for visual odometry (head colour + depth, IMU)…'). | Control and any result return to the caller. | Caller |
| 724 | if odometry.get("lost"): | Conditional | Checks odometry.get('lost'). | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 725 | return MappingState.MAPPING, "Odometry lost: move the head camera back towards a textured, mapped place" | Return | Exits with (MappingState.MAPPING, 'Odometry lost: move the head camera back towards a textured, mapped place'). | Control and any result return to the caller. | Caller |
| 726 | return MappingState.MAPPING, "Mapping: walk the robot slowly; revisit places to close loops" | Return | Exits with (MappingState.MAPPING, 'Mapping: walk the robot slowly; revisit places to close loops'). | Control and any result return to the caller. | Caller |
| 727 | if error: | Conditional | Checks error. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 728 | return MappingState.ERROR, error | Return | Exits with (MappingState.ERROR, error). | Control and any result return to the caller. | Caller |
| 729 | if source.error: | Conditional | Checks source.error. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 730 | return MappingState.ERROR, source.error | Return | Exits with (MappingState.ERROR, source.error). | Control and any result return to the caller. | Caller |
| 731 | if not active: | Conditional | Checks not active. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 732 | return MappingState.IDLE, f"{name} is not the active robot: mapping runs on the active robot's sensors only" | Return | Exits with (MappingState.IDLE, f"{name} is not the active robot: mapping runs on the active robot's sensors only"). | Control and any result return to the caller. | Caller |
| 733 | if not picked.ready: | Conditional | Checks not picked.ready. | Only the matching branch executes in MappingRuntime._state. | Branch body |
| 734 | return MappingState.IDLE, "Mapping cannot start: " + "; ".join(picked.missing) | Return | Exits with (MappingState.IDLE, 'Mapping cannot start: ' + '; '.join(picked.missing)). | Control and any result return to the caller. | Caller |
| 735 | return MappingState.IDLE, "Ready: start a new map, or continue the working map or a saved one" | Return | Exits with (MappingState.IDLE, 'Ready: start a new map, or continue the working map or a saved one'). | Control and any result return to the caller. | Caller |
| 736 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 737 | def _inputs(self, picked: Picked, status: Optional[dict[str, Any]], adapter: Any) -&gt; list[MappingInput]: | Function definition | Binds _inputs with arguments self, picked: Picked, status: Optional[dict[str, Any]], adapter: Any . | Defines the callable during module or class initialization; body runs on invocation. | _inputs |
| 738 | rows = [row.model_copy() for row in picked.rows] | Assignment / annotation | Updates rows from [row.model_copy() for row in picked.rows]. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | rows |
| 739 | if status is None: | Conditional | Checks status is None. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 740 | return rows | Return | Exits with rows. | Control and any result return to the caller. | Caller |
| 741 | by_key = {row.key: row for row in rows} | Assignment / annotation | Updates by_key from {row.key: row for row in rows}. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | by_key |
| 742 | fps = {} | Assignment / annotation | Updates fps from {}. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | fps |
| 743 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._inputs; effects depend on adjacent lines. | Enclosing construct |
| 744 | fps = {s.topic: s for s in adapter.camera_streams().cameras} | Assignment / annotation | Updates fps from {s.topic: s for s in adapter.camera_streams().cameras}. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | fps |
| 745 | except Exception:  # noqa: BLE001 - the camera list is only a hint here | Statement / continuation | Contributes except Exception: # noqa: BLE001 - the camera list is only a hint here to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._inputs; effects depend on adjacent lines. | Enclosing construct |
| 746 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 747 | info = status.get("camera_info", {}) | Assignment / annotation | Updates info from status.get('camera_info', {}). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | info |
| 748 | for key in ("color", "depth"): | Iteration | Binds key for members of ('color', 'depth'). | Repeats the enclosed operations in MappingRuntime._inputs. | Loop body |
| 749 | row = by_key[key] | Assignment / annotation | Updates row from by_key[key]. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row |
| 750 | stream = next((s for t, s in fps.items() if row.source and t.startswith(row.source)), None) | Assignment / annotation | Updates stream from next((s for t, s in fps.items() if row.source and t.startswith(row.source)), None). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | stream |
| 751 | if stream is not None and stream.width: | Conditional | Checks stream is not None and stream.width. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 752 | row.value = f"{stream.width}×{stream.height}" + (f" · {stream.fps:.0f} FPS" if stream.fps else "") | Assignment / annotation | Updates row.value from f'{stream.width}×{stream.height}' + (f' · {stream.fps:.0f} FPS' if stream.fps else ''). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.value |
| 753 | row = by_key["camera_info"] | Assignment / annotation | Updates row from by_key['camera_info']. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row |
| 754 | if info.get("rate_hz"): | Conditional | Checks info.get('rate_hz'). | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 755 | row.value = f"{info.get('width')}×{info.get('height')} · {info['rate_hz']:.0f} Hz" | Assignment / annotation | Updates row.value from f'{info.get('width')}×{info.get('height')} · {info['rate_hz']:.0f} Hz'. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.value |
| 756 | row.detail = f"Frame {info.get('frame')}" | Assignment / annotation | Updates row.detail from f'Frame {info.get('frame')}'. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.detail |
| 757 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MappingRuntime._inputs; effects depend on adjacent lines. | Enclosing construct |
| 758 | row.state, row.detail = InputState.WAITING, "No camera info received yet" | Assignment / annotation | Updates (row.state, row.detail) from (InputState.WAITING, 'No camera info received yet'). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | (row.state, row.detail) |
| 759 | imu = status.get("imu", {}) | Assignment / annotation | Updates imu from status.get('imu', {}). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | imu |
| 760 | row = by_key["imu"] | Assignment / annotation | Updates row from by_key['imu']. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row |
| 761 | if imu.get("rate_hz"): | Conditional | Checks imu.get('rate_hz'). | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 762 | row.value = f"{imu['rate_hz']:.0f} Hz" | Assignment / annotation | Updates row.value from f'{imu['rate_hz']:.0f} Hz'. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.value |
| 763 | row.detail = (f"The robot's {imu.get('robot_topic')}" if imu.get("source") == "robot" else | Assignment / annotation | Updates row.detail from (f"The robot's {imu.get('robot_topic')}" if imu.get('source') == 'robot' else f"/low_state's IMU, converted ({status.get('low_state', {}).get('rate_hz') or 0:.…. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.detail |
| 764 | f"/low_state's IMU, converted ({status.get('low_state', {}).get('rate_hz') or 0:.0f} Hz in)") + f", frame {imu.get('frame')}" | Function or method call | Applies imu.get to 'frame'. | Runs when MappingRuntime._inputs reaches the expression. | imu.get |
| 765 | if imu.get("warning"): | Conditional | Checks imu.get('warning'). | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 766 | row.state, row.detail = InputState.WARNING, imu["warning"] | Assignment / annotation | Updates (row.state, row.detail) from (InputState.WARNING, imu['warning']). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | (row.state, row.detail) |
| 767 | elif status.get("tf") is not None: | Conditional | Checks status.get('tf') is not None. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 768 | row.state, row.detail = InputState.WAITING, "No IMU messages yet" | Assignment / annotation | Updates (row.state, row.detail) from (InputState.WAITING, 'No IMU messages yet'). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | (row.state, row.detail) |
| 769 | tf = status.get("tf") | Assignment / annotation | Updates tf from status.get('tf'). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | tf |
| 770 | row = by_key["tf"] | Assignment / annotation | Updates row from by_key['tf']. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row |
| 771 | if tf is not None: | Conditional | Checks tf is not None. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 772 | row.source = tf.get("camera_frame") | Assignment / annotation | Updates row.source from tf.get('camera_frame'). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.source |
| 773 | row.state = InputState.WARNING if tf.get("warnings") else InputState.OK | Assignment / annotation | Updates row.state from InputState.WARNING if tf.get('warnings') else InputState.OK. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.state |
| 774 | row.detail = "; ".join([tf.get("detail", "")] + list(tf.get("warnings", []))) | Assignment / annotation | Updates row.detail from '; '.join([tf.get('detail', '')] + list(tf.get('warnings', []))). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.detail |
| 775 | clock = status.get("clock", {}) | Assignment / annotation | Updates clock from status.get('clock', {}). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | clock |
| 776 | row = by_key["clock"] | Assignment / annotation | Updates row from by_key['clock']. | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row |
| 777 | if clock.get("mode") == "synced": | Conditional | Checks clock.get('mode') == 'synced'. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 778 | row.state, row.value, row.detail = InputState.OK, "synced", "The robot's clock agrees with this computer's" | Assignment / annotation | Updates (row.state, row.value, row.detail) from (InputState.OK, 'synced', "The robot's clock agrees with this computer's"). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | (row.state, row.value, row.detail) |
| 779 | elif clock.get("mode") == "offset": | Conditional | Checks clock.get('mode') == 'offset'. | Only the matching branch executes in MappingRuntime._inputs. | Branch body |
| 780 | row.state, row.value = InputState.WARNING, f"{clock.get('offset_s', 0):+.2f} s" | Assignment / annotation | Updates (row.state, row.value) from (InputState.WARNING, f'{clock.get('offset_s', 0):+.2f} s'). | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | (row.state, row.value) |
| 781 | row.detail = "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)" | Assignment / annotation | Updates row.detail from "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)". | Evaluated in MappingRuntime._inputs; state changes may affect later calls. | row.detail |
| 782 | for err in status.get("errors", []): | Iteration | Binds err for members of status.get('errors', []). | Repeats the enclosed operations in MappingRuntime._inputs. | Loop body |
| 783 | rows.append(MappingInput(key="clock", label="Mapping node", state=InputState.MISSING, detail=str(err))) | Function or method call | Applies rows.append to MappingInput(key='clock', label='Mapping node', state=InputState.MISSING, detail=str(err)). | Runs when MappingRuntime._inputs reaches the expression. | rows.append |
| 784 | return rows | Return | Exits with rows. | Control and any result return to the caller. | Caller |
| 785 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 786 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 787 | def _odometry(status: dict[str, Any]) -&gt; OdometryStatus: | Function definition | Binds _odometry with arguments status: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _odometry |
| 788 | o = status.get("odometry", {}) | Assignment / annotation | Updates o from status.get('odometry', {}). | Evaluated in _odometry; state changes may affect later calls. | o |
| 789 | tracking = "WAITING" if not o.get("rate_hz") else "LOST" if o.get("lost") else "OK" | Assignment / annotation | Updates tracking from 'WAITING' if not o.get('rate_hz') else 'LOST' if o.get('lost') else 'OK'. | Evaluated in _odometry; state changes may affect later calls. | tracking |
| 790 | return OdometryStatus(tracking=tracking, inliers=o.get("inliers"), features=o.get("features"), time_ms=o.get("time_ms"),  # type: ignore[arg-type] | Return | Exits with OdometryStatus(tracking=tracking, inliers=o.get('inliers'), features=o.get('features'), time_ms=o.get('time_ms'), rate_hz=o.get('rate_hz'), lost…. | Control and any result return to the caller. | Caller |
| 791 | rate_hz=o.get("rate_hz"), lost_events=int(o.get("lost_events") or 0)) | Function or method call | Applies o.get to 'rate_hz'. | Runs when _odometry reaches the expression. | o.get |
| 792 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 793 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 794 | def _slam(status: dict[str, Any], live: bool = True) -&gt; SlamStatus: | Function definition | Binds _slam with arguments status: dict[str, Any], live: bool=True . | Defines the callable during module or class initialization; body runs on invocation. | _slam |
| 795 | """The SLAM graph; after a run only what describes the map (no update time or rate).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 796 | s = status.get("slam", {}) | Assignment / annotation | Updates s from status.get('slam', {}). | Evaluated in _slam; state changes may affect later calls. | s |
| 797 | path = status.get("path", []) | Assignment / annotation | Updates path from status.get('path', []). | Evaluated in _slam; state changes may affect later calls. | path |
| 798 | length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])) if len(path) &gt; 1 else None | Assignment / annotation | Updates length from sum((math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:]))) if len(path) &gt; 1 else None. | Evaluated in _slam; state changes may affect later calls. | length |
| 799 | return SlamStatus(nodes=s.get("node_id"), working_memory=s.get("working_memory"), loop_closures=int(s.get("loop_closures") or 0), | Return | Exits with SlamStatus(nodes=s.get('node_id'), working_memory=s.get('working_memory'), loop_closures=int(s.get('loop_closures') or 0), last_loop_id=s.get('l…. | Control and any result return to the caller. | Caller |
| 800 | last_loop_id=s.get("last_loop_id"), time_ms=s.get("time_ms") if live else None, rate_hz=s.get("rate_hz") if live else None, | Function or method call | Applies s.get to 'last_loop_id'. | Runs when _slam reaches the expression. | s.get |
| 801 | path_length_m=round(length, 2) if length is not None else None) | Function or method call | Applies round to length, 2. | Runs when _slam reaches the expression. | round |
| 802 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 803 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 804 | def _pose(status: dict[str, Any]) -&gt; Optional[MapPose]: | Function definition | Binds _pose with arguments status: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _pose |
| 805 | p = status.get("pose") | Assignment / annotation | Updates p from status.get('pose'). | Evaluated in _pose; state changes may affect later calls. | p |
| 806 | if not p or p.get("x") is None or p.get("y") is None: | Conditional | Checks not p or p.get('x') is None or p.get('y') is None. | Only the matching branch executes in _pose. | Branch body |
| 807 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 808 | return MapPose(frame=p.get("frame") or "map", x=p["x"], y=p["y"], z=p.get("z"), yaw=p.get("yaw")) | Return | Exits with MapPose(frame=p.get('frame') or 'map', x=p['x'], y=p['y'], z=p.get('z'), yaw=p.get('yaw')). | Control and any result return to the caller. | Caller |

<a id="f-a2c0f84de4f29f"></a>

#### 10.352 Booster_T2/dashboard/backend/app/services/mapping_store.py

- Package and format — · python · dashboard Python service. 158 lines.
- Role Latest mapping data from the ROS 2 graph, for ``MappingRuntime`` (no ROS imports here)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py](part_038.md#f-ebf66fa17dee1a), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](#f-2440b3d56f8622), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d).
- Definitions GraphTopic L30, Grid L37, make_grid L57, TopicCamera L67, generic_camera L80, MappingStore L98, meta L52, __init__ L99, put_status L113, put_grid L122, set_graph L129, set_setup_error L133, status L138, grid L145, graph L149, clear_run L153.

**Original source with line numbers**

```python
    1  """Latest mapping data from the ROS 2 graph, for ``MappingRuntime`` (no ROS imports here).
    2  
    3  Written by the robot feed's ROS thread (``ros/mapping_bridge.py``, ``RosManager``),
    4  read by the API: the T2 mapping node's status JSON, RTAB-Map's occupancy grid,
    5  and the graph's image / camera-info / IMU topics with their publisher counts
    6  (which topics mapping can use).
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import json
   12  import re
   13  import threading
   14  import time
   15  from dataclasses import dataclass
   16  from typing import Any, Callable, Optional
   17  
   18  # ROS 2 message types mapping reads.
   19  IMAGE = "sensor_msgs/msg/Image"
   20  COMPRESSED = "sensor_msgs/msg/CompressedImage"
   21  CAMERA_INFO = "sensor_msgs/msg/CameraInfo"
   22  IMU = "sensor_msgs/msg/Imu"
   23  LOW_STATE = "booster_interface/msg/LowState"
   24  GRAPH_TYPES = frozenset({IMAGE, COMPRESSED, CAMERA_INFO, IMU, LOW_STATE})
   25  # Cells counted as occupied (occupancy probability 50-100 %).
   26  _OCCUPIED = bytes(1 if 50 <= v <= 100 else 0 for v in range(256))
   27  
   28  
   29  @dataclass(frozen=True)
   30  class GraphTopic:
   31      name: str
   32      types: tuple[str, ...]
   33      publishers: int
   34  
   35  
   36  @dataclass(frozen=True)
   37  class Grid:
   38      """An occupancy grid: one byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown)."""
   39  
   40      seq: int
   41      width: int
   42      height: int
   43      resolution: float
   44      origin_x: float
   45      origin_y: float
   46      data: bytes
   47      received: float  # monotonic
   48      free: int
   49      occupied: int
   50  
   51      @property
   52      def meta(self) -> dict[str, Any]:
   53          return {"width": self.width, "height": self.height, "resolution": self.resolution,
   54                  "origin_x": self.origin_x, "origin_y": self.origin_y}
   55  
   56  
   57  def make_grid(seq: int, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes,
   58                received: Optional[float] = None) -> Grid:
   59      if width <= 0 or height <= 0 or len(data) != width * height or not resolution > 0:
   60          raise ValueError(f"occupancy grid {width}x{height} with {len(data)} cells")
   61      occupied = data.translate(_OCCUPIED).count(1)
   62      return Grid(seq=seq, width=width, height=height, resolution=resolution, origin_x=origin_x, origin_y=origin_y, data=data,
   63                  received=time.monotonic() if received is None else received, free=data.count(0), occupied=occupied)
   64  
   65  
   66  @dataclass(frozen=True)
   67  class TopicCamera:
   68      """Which camera an image topic belongs to: ``kind`` "color" | "depth", ``camera`` id, ``position`` "head" | "waist" | "other"."""
   69  
   70      kind: str
   71      camera: str
   72      position: str
   73  
   74  
   75  # Path segments that name the image inside a camera, not the camera itself.
   76  _IMAGE_SEGMENTS = {"compressed", "compresseddepth", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth",
   77                     "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"}
   78  
   79  
   80  def generic_camera(topic: str, type_name: str) -> Optional[TopicCamera]:
   81      """Camera of an image topic from its path alone: /camera/head/aligned_depth_to_color/image_raw -> head, depth."""
   82      segments = [seg for seg in topic.strip("/").split("/") if seg]
   83      if not segments:
   84          return None
   85      kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color"
   86      path = list(segments)
   87      while len(path) > 1 and path[-1].lower() in _IMAGE_SEGMENTS:
   88          path.pop()
   89      joined = "/".join(path).lower()
   90      position = "head" if "head" in joined else "waist" if "waist" in joined else "other"
   91      return TopicCamera(kind=kind, camera=re.sub(r"[^a-z0-9_]", "_", path[-1].lower()), position=position)
   92  
   93  
   94  # (topic, ROS type) -> an object with kind / camera / position, or None for a non-camera topic.
   95  Classifier = Callable[[str, str], Any]
   96  
   97  
   98  class MappingStore:
   99      def __init__(self, classify: Optional[Classifier] = None) -> None:
  100          # The robot feed's own camera topic rules (which topic is the head camera); generic otherwise.
  101          self.classify: Classifier = classify or generic_camera
  102          self._lock = threading.Lock()
  103          self._status: Optional[dict[str, Any]] = None
  104          self._status_at: Optional[float] = None
  105          self._grid: Optional[Grid] = None
  106          self._seq = 0
  107          self._graph: list[GraphTopic] = []
  108          self._graph_at: Optional[float] = None
  109          self.error: Optional[str] = None  # the bridge could not start (e.g. nav_msgs not importable)
  110  
  111      # ---- written by the ROS thread -------------------------------------------------------------
  112  
  113      def put_status(self, text: str) -> None:
  114          try:
  115              status = json.loads(text)
  116          except ValueError:
  117              return
  118          if isinstance(status, dict):
  119              with self._lock:
  120                  self._status, self._status_at = status, time.monotonic()
  121  
  122      def put_grid(self, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes) -> None:
  123          with self._lock:
  124              seq = self._seq + 1
  125          grid = make_grid(seq, width, height, resolution, origin_x, origin_y, data)
  126          with self._lock:
  127              self._seq, self._grid = seq, grid
  128  
  129      def set_graph(self, topics: list[GraphTopic]) -> None:
  130          with self._lock:
  131              self._graph, self._graph_at = list(topics), time.monotonic()
  132  
  133      def set_setup_error(self, error: str) -> None:
  134          self.error = error
  135  
  136      # ---- read by the runtime --------------------------------------------------------------------
  137  
  138      def status(self) -> tuple[Optional[dict[str, Any]], Optional[float]]:
  139          """The latest status and its age in seconds."""
  140          with self._lock:
  141              if self._status is None or self._status_at is None:
  142                  return None, None
  143              return self._status, time.monotonic() - self._status_at
  144  
  145      def grid(self) -> Optional[Grid]:
  146          with self._lock:
  147              return self._grid
  148  
  149      def graph(self) -> tuple[list[GraphTopic], Optional[float]]:
  150          with self._lock:
  151              return list(self._graph), self._graph_at
  152  
  153      def clear_run(self, keep_grid: bool) -> None:
  154          """A new run starts: the previous run's status (and, for a new map, its grid) no longer apply."""
  155          with self._lock:
  156              self._status = self._status_at = None
  157              if not keep_grid:
  158                  self._grid = None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Latest mapping data from the ROS 2 graph, for ``MappingRuntime`` (no ROS imports here). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Written by the robot feed's ROS thread (``ros/mapping_bridge.py``, ``RosManager``), | Statement / continuation | Contributes Written by the robot feed's ROS thread (``ros/mapping_bridge.py``, ``RosManager``), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | read by the API: the T2 mapping node's status JSON, RTAB-Map's occupancy grid, | Statement / continuation | Contributes read by the API: the T2 mapping node's status JSON, RTAB-Map's occupancy grid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | and the graph's image / camera-info / IMU topics with their publisher counts | Statement / continuation | Contributes and the graph's image / camera-info / IMU topics with their publisher counts to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | (which topics mapping can use). | Statement / continuation | Contributes (which topics mapping can use). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | # ROS 2 message types mapping reads. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | IMAGE = "sensor_msgs/msg/Image" | Assignment / annotation | Updates IMAGE from 'sensor_msgs/msg/Image'. | Evaluated in module / file scope; state changes may affect later calls. | IMAGE |
| 20 | COMPRESSED = "sensor_msgs/msg/CompressedImage" | Assignment / annotation | Updates COMPRESSED from 'sensor_msgs/msg/CompressedImage'. | Evaluated in module / file scope; state changes may affect later calls. | COMPRESSED |
| 21 | CAMERA_INFO = "sensor_msgs/msg/CameraInfo" | Assignment / annotation | Updates CAMERA_INFO from 'sensor_msgs/msg/CameraInfo'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_INFO |
| 22 | IMU = "sensor_msgs/msg/Imu" | Assignment / annotation | Updates IMU from 'sensor_msgs/msg/Imu'. | Evaluated in module / file scope; state changes may affect later calls. | IMU |
| 23 | LOW_STATE = "booster_interface/msg/LowState" | Assignment / annotation | Updates LOW_STATE from 'booster_interface/msg/LowState'. | Evaluated in module / file scope; state changes may affect later calls. | LOW_STATE |
| 24 | GRAPH_TYPES = frozenset({IMAGE, COMPRESSED, CAMERA_INFO, IMU, LOW_STATE}) | Assignment / annotation | Updates GRAPH_TYPES from frozenset({IMAGE, COMPRESSED, CAMERA_INFO, IMU, LOW_STATE}). | Evaluated in module / file scope; state changes may affect later calls. | GRAPH_TYPES |
| 25 | # Cells counted as occupied (occupancy probability 50-100 %). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | _OCCUPIED = bytes(1 if 50 &lt;= v &lt;= 100 else 0 for v in range(256)) | Assignment / annotation | Updates _OCCUPIED from bytes((1 if 50 &lt;= v &lt;= 100 else 0 for v in range(256))). | Evaluated in module / file scope; state changes may affect later calls. | _OCCUPIED |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 30 | class GraphTopic: | Class definition | Binds GraphTopic with bases object. | Class body is evaluated when the definition is reached. | GraphTopic |
| 31 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in GraphTopic; state changes may affect later calls. | name |
| 32 | types: tuple[str, ...] | Assignment / annotation | Updates types from (annotation only). | Evaluated in GraphTopic; state changes may affect later calls. | types |
| 33 | publishers: int | Assignment / annotation | Updates publishers from (annotation only). | Evaluated in GraphTopic; state changes may affect later calls. | publishers |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 37 | class Grid: | Class definition | Binds Grid with bases object. | Class body is evaluated when the definition is reached. | Grid |
| 38 | """An occupancy grid: one byte per cell, row 0 at the origin (0 free, 100 occupied, 255 unknown).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in Grid; state changes may affect later calls. | seq |
| 41 | width: int | Assignment / annotation | Updates width from (annotation only). | Evaluated in Grid; state changes may affect later calls. | width |
| 42 | height: int | Assignment / annotation | Updates height from (annotation only). | Evaluated in Grid; state changes may affect later calls. | height |
| 43 | resolution: float | Assignment / annotation | Updates resolution from (annotation only). | Evaluated in Grid; state changes may affect later calls. | resolution |
| 44 | origin_x: float | Assignment / annotation | Updates origin_x from (annotation only). | Evaluated in Grid; state changes may affect later calls. | origin_x |
| 45 | origin_y: float | Assignment / annotation | Updates origin_y from (annotation only). | Evaluated in Grid; state changes may affect later calls. | origin_y |
| 46 | data: bytes | Assignment / annotation | Updates data from (annotation only). | Evaluated in Grid; state changes may affect later calls. | data |
| 47 | received: float  # monotonic | Assignment / annotation | Updates received from (annotation only). | Evaluated in Grid; state changes may affect later calls. | received |
| 48 | free: int | Assignment / annotation | Updates free from (annotation only). | Evaluated in Grid; state changes may affect later calls. | free |
| 49 | occupied: int | Assignment / annotation | Updates occupied from (annotation only). | Evaluated in Grid; state changes may affect later calls. | occupied |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Grid; effects depend on adjacent lines. | Enclosing construct |
| 52 | def meta(self) -&gt; dict[str, Any]: | Function definition | Binds meta with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | meta |
| 53 | return {"width": self.width, "height": self.height, "resolution": self.resolution, | Return | Exits with {'width': self.width, 'height': self.height, 'resolution': self.resolution, 'origin_x': self.origin_x, 'origin_y': self.origin_y}. | Control and any result return to the caller. | Caller |
| 54 | "origin_x": self.origin_x, "origin_y": self.origin_y} | Statement / continuation | Contributes "origin_x": self.origin_x, "origin_y": self.origin_y} to the surrounding expression, declaration or configuration. | Interpreted in Grid.meta; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | def make_grid(seq: int, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes, | Function definition | Binds make_grid with arguments seq: int, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes, received: Optional[float]=No… . | Defines the callable during module or class initialization; body runs on invocation. | make_grid |
| 58 | received: Optional[float] = None) -&gt; Grid: | Statement / continuation | Contributes received: Optional[float] = None) -&gt; Grid: to the surrounding expression, declaration or configuration. | Interpreted in make_grid; effects depend on adjacent lines. | Enclosing construct |
| 59 | if width &lt;= 0 or height &lt;= 0 or len(data) != width * height or not resolution &gt; 0: | Conditional | Checks width &lt;= 0 or height &lt;= 0 or len(data) != width * height or (not resolution &gt; 0). | Only the matching branch executes in make_grid. | Branch body |
| 60 | raise ValueError(f"occupancy grid {width}x{height} with {len(data)} cells") | Exception | Raises ValueError(f'occupancy grid {width}x{height} with {len(data)} cells'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | occupied = data.translate(_OCCUPIED).count(1) | Assignment / annotation | Updates occupied from data.translate(_OCCUPIED).count(1). | Evaluated in make_grid; state changes may affect later calls. | occupied |
| 62 | return Grid(seq=seq, width=width, height=height, resolution=resolution, origin_x=origin_x, origin_y=origin_y, data=data, | Return | Exits with Grid(seq=seq, width=width, height=height, resolution=resolution, origin_x=origin_x, origin_y=origin_y, data=data, received=time.monotonic() if r…. | Control and any result return to the caller. | Caller |
| 63 | received=time.monotonic() if received is None else received, free=data.count(0), occupied=occupied) | Function or method call | Applies data.count to 0. | Runs when make_grid reaches the expression. | data.count |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 67 | class TopicCamera: | Class definition | Binds TopicCamera with bases object. | Class body is evaluated when the definition is reached. | TopicCamera |
| 68 | """Which camera an image topic belongs to: ``kind`` "color" \| "depth", ``camera`` id, ``position`` "head" \| "waist" \| "other".""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | kind: str | Assignment / annotation | Updates kind from (annotation only). | Evaluated in TopicCamera; state changes may affect later calls. | kind |
| 71 | camera: str | Assignment / annotation | Updates camera from (annotation only). | Evaluated in TopicCamera; state changes may affect later calls. | camera |
| 72 | position: str | Assignment / annotation | Updates position from (annotation only). | Evaluated in TopicCamera; state changes may affect later calls. | position |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | # Path segments that name the image inside a camera, not the camera itself. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | _IMAGE_SEGMENTS = {"compressed", "compresseddepth", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth", | Assignment / annotation | Updates _IMAGE_SEGMENTS from {'compressed', 'compresseddepth', 'image_raw', 'image_rect_raw', 'image_rect', 'image', 'color', 'rgb', 'depth', 'aligned_depth_to_color', 'aligned_depth_to_in…. | Evaluated in module / file scope; state changes may affect later calls. | _IMAGE_SEGMENTS |
| 77 | "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"} | Statement / continuation | Contributes "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def generic_camera(topic: str, type_name: str) -&gt; Optional[TopicCamera]: | Function definition | Binds generic_camera with arguments topic: str, type_name: str . | Defines the callable during module or class initialization; body runs on invocation. | generic_camera |
| 81 | """Camera of an image topic from its path alone: /camera/head/aligned_depth_to_color/image_raw -&gt; head, depth.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 82 | segments = [seg for seg in topic.strip("/").split("/") if seg] | Assignment / annotation | Updates segments from [seg for seg in topic.strip('/').split('/') if seg]. | Evaluated in generic_camera; state changes may affect later calls. | segments |
| 83 | if not segments: | Conditional | Checks not segments. | Only the matching branch executes in generic_camera. | Branch body |
| 84 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 85 | kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color" | Assignment / annotation | Updates kind from 'depth' if any(('depth' in seg.lower() for seg in segments)) else 'color'. | Evaluated in generic_camera; state changes may affect later calls. | kind |
| 86 | path = list(segments) | Assignment / annotation | Updates path from list(segments). | Evaluated in generic_camera; state changes may affect later calls. | path |
| 87 | while len(path) &gt; 1 and path[-1].lower() in _IMAGE_SEGMENTS: | Conditional loop | Repeats while len(path) &gt; 1 and path[-1].lower() in _IMAGE_SEGMENTS is true. | Runs until the guard changes or control exits. | Loop body |
| 88 | path.pop() | Function or method call | Applies path.pop to the configured arguments. | Runs when generic_camera reaches the expression. | path.pop |
| 89 | joined = "/".join(path).lower() | Assignment / annotation | Updates joined from '/'.join(path).lower(). | Evaluated in generic_camera; state changes may affect later calls. | joined |
| 90 | position = "head" if "head" in joined else "waist" if "waist" in joined else "other" | Assignment / annotation | Updates position from 'head' if 'head' in joined else 'waist' if 'waist' in joined else 'other'. | Evaluated in generic_camera; state changes may affect later calls. | position |
| 91 | return TopicCamera(kind=kind, camera=re.sub(r"[^a-z0-9_]", "_", path[-1].lower()), position=position) | Return | Exits with TopicCamera(kind=kind, camera=re.sub('[^a-z0-9_]', '_', path[-1].lower()), position=position). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | # (topic, ROS type) -&gt; an object with kind / camera / position, or None for a non-camera topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | Classifier = Callable[[str, str], Any] | Assignment / annotation | Updates Classifier from Callable[[str, str], Any]. | Evaluated in module / file scope; state changes may affect later calls. | Classifier |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | class MappingStore: | Class definition | Binds MappingStore with bases object. | Class body is evaluated when the definition is reached. | MappingStore |
| 99 | def __init__(self, classify: Optional[Classifier] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, classify: Optional[Classifier]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 100 | # The robot feed's own camera topic rules (which topic is the head camera); generic otherwise. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | self.classify: Classifier = classify or generic_camera | Assignment / annotation | Updates self.classify from classify or generic_camera. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self.classify |
| 102 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._lock |
| 103 | self._status: Optional[dict[str, Any]] = None | Assignment / annotation | Updates self._status from None. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._status |
| 104 | self._status_at: Optional[float] = None | Assignment / annotation | Updates self._status_at from None. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._status_at |
| 105 | self._grid: Optional[Grid] = None | Assignment / annotation | Updates self._grid from None. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._grid |
| 106 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._seq |
| 107 | self._graph: list[GraphTopic] = [] | Assignment / annotation | Updates self._graph from []. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._graph |
| 108 | self._graph_at: Optional[float] = None | Assignment / annotation | Updates self._graph_at from None. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self._graph_at |
| 109 | self.error: Optional[str] = None  # the bridge could not start (e.g. nav_msgs not importable) | Assignment / annotation | Updates self.error from None. | Evaluated in MappingStore.__init__; state changes may affect later calls. | self.error |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | # ---- written by the ROS thread ------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def put_status(self, text: str) -&gt; None: | Function definition | Binds put_status with arguments self, text: str . | Defines the callable during module or class initialization; body runs on invocation. | put_status |
| 114 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingStore.put_status; effects depend on adjacent lines. | Enclosing construct |
| 115 | status = json.loads(text) | Assignment / annotation | Updates status from json.loads(text). | Evaluated in MappingStore.put_status; state changes may affect later calls. | status |
| 116 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in MappingStore.put_status; effects depend on adjacent lines. | Enclosing construct |
| 117 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 118 | if isinstance(status, dict): | Conditional | Checks isinstance(status, dict). | Only the matching branch executes in MappingStore.put_status. | Branch body |
| 119 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 120 | self._status, self._status_at = status, time.monotonic() | Assignment / annotation | Updates (self._status, self._status_at) from (status, time.monotonic()). | Evaluated in MappingStore.put_status; state changes may affect later calls. | (self._status, self._status_at) |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def put_grid(self, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes) -&gt; None: | Function definition | Binds put_grid with arguments self, width: int, height: int, resolution: float, origin_x: float, origin_y: float, data: bytes . | Defines the callable during module or class initialization; body runs on invocation. | put_grid |
| 123 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 124 | seq = self._seq + 1 | Assignment / annotation | Updates seq from self._seq + 1. | Evaluated in MappingStore.put_grid; state changes may affect later calls. | seq |
| 125 | grid = make_grid(seq, width, height, resolution, origin_x, origin_y, data) | Assignment / annotation | Updates grid from make_grid(seq, width, height, resolution, origin_x, origin_y, data). | Evaluated in MappingStore.put_grid; state changes may affect later calls. | grid |
| 126 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 127 | self._seq, self._grid = seq, grid | Assignment / annotation | Updates (self._seq, self._grid) from (seq, grid). | Evaluated in MappingStore.put_grid; state changes may affect later calls. | (self._seq, self._grid) |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def set_graph(self, topics: list[GraphTopic]) -&gt; None: | Function definition | Binds set_graph with arguments self, topics: list[GraphTopic] . | Defines the callable during module or class initialization; body runs on invocation. | set_graph |
| 130 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 131 | self._graph, self._graph_at = list(topics), time.monotonic() | Assignment / annotation | Updates (self._graph, self._graph_at) from (list(topics), time.monotonic()). | Evaluated in MappingStore.set_graph; state changes may affect later calls. | (self._graph, self._graph_at) |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def set_setup_error(self, error: str) -&gt; None: | Function definition | Binds set_setup_error with arguments self, error: str . | Defines the callable during module or class initialization; body runs on invocation. | set_setup_error |
| 134 | self.error = error | Assignment / annotation | Updates self.error from error. | Evaluated in MappingStore.set_setup_error; state changes may affect later calls. | self.error |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | # ---- read by the runtime -------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def status(self) -&gt; tuple[Optional[dict[str, Any]], Optional[float]]: | Function definition | Binds status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 139 | """The latest status and its age in seconds.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 140 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 141 | if self._status is None or self._status_at is None: | Conditional | Checks self._status is None or self._status_at is None. | Only the matching branch executes in MappingStore.status. | Branch body |
| 142 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 143 | return self._status, time.monotonic() - self._status_at | Return | Exits with (self._status, time.monotonic() - self._status_at). | Control and any result return to the caller. | Caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def grid(self) -&gt; Optional[Grid]: | Function definition | Binds grid with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | grid |
| 146 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 147 | return self._grid | Return | Exits with self._grid. | Control and any result return to the caller. | Caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def graph(self) -&gt; tuple[list[GraphTopic], Optional[float]]: | Function definition | Binds graph with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | graph |
| 150 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 151 | return list(self._graph), self._graph_at | Return | Exits with (list(self._graph), self._graph_at). | Control and any result return to the caller. | Caller |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def clear_run(self, keep_grid: bool) -&gt; None: | Function definition | Binds clear_run with arguments self, keep_grid: bool . | Defines the callable during module or class initialization; body runs on invocation. | clear_run |
| 154 | """A new run starts: the previous run's status (and, for a new map, its grid) no longer apply.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 155 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 156 | self._status = self._status_at = None | Assignment / annotation | Updates self._status, self._status_at from None. | Evaluated in MappingStore.clear_run; state changes may affect later calls. | self._status, self._status_at |
| 157 | if not keep_grid: | Conditional | Checks not keep_grid. | Only the matching branch executes in MappingStore.clear_run. | Branch body |
| 158 | self._grid = None | Assignment / annotation | Updates self._grid from None. | Evaluated in MappingStore.clear_run; state changes may affect later calls. | self._grid |

<a id="f-09e0493dae1dcc"></a>

#### 10.353 Booster_T2/dashboard/backend/app/services/motion_requests.py

- Package and format — · python · dashboard Python service. 115 lines.
- Role Common motion service (Stage 16): one place for every motion read and request..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/robot_scope.py](#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions new_request_id L42, MotionRequests L47, __init__ L48, _lock L56, catalog L62, log L65, status L68, request L84, _identified L100.

**Original source with line numbers**

```python
    1  """Common motion service (Stage 16): one place for every motion read and request.
    2  
    3      robot_id ─▶ RobotScope.motions()      explicit id for requests, capability and
    4                                             integration checks (404 / 409 / 501 / 503)
    5               ─▶ the robot's MotionPath     command guard (Stage 05 target, Stage 10
    6                                             lifecycle), validation, its modes
    7  
    8  This service adds what is common to every robot: a request id on every
    9  request (the client's, or a robot-scoped one), request identity (Stage 18:
   10  the same robot and client request id never dispatches twice), and the
   11  normalized motion status built from the path's own facts. It implements no
   12  motion, validation or guard of its own and knows no robot.
   13  
   14  Request identity: within one robot, a client ``request_id`` names one
   15  request. Sending it again with the same action, mode and parameters returns
   16  that request (current state) and dispatches nothing; with anything else it
   17  is 409 ``REQUEST_ID_CONFLICT``. Ids are not shared across robots. Requests
   18  refused before they were recorded (guard, policy) leave no trace, so a retry
   19  is a new attempt. Identity lives in process memory (bounded by each path's
   20  history): it does not survive a backend restart.
   21  """
   22  
   23  from __future__ import annotations
   24  
   25  import threading
   26  import time
   27  import uuid
   28  from typing import Any, Optional
   29  
   30  from app.models.motions import (
   31      TERMINAL_STATES,
   32      MotionCatalogResponse,
   33      MotionRequestBody,
   34      MotionRequestRecord,
   35      MotionStatusResponse,
   36  )
   37  from app.models.common import ErrorCode
   38  from app.services.errors import ApiProblem
   39  from app.services.robot_scope import RobotScope
   40  
   41  
   42  def new_request_id(robot_id: str) -> str:
   43      """A request id for a request that came without one; it names its robot."""
   44      return f"{robot_id}-{uuid.uuid4().hex[:12]}"
   45  
   46  
   47  class MotionRequests:
   48      def __init__(self, robots: RobotScope, physical: Optional[Any] = None) -> None:
   49          self._robots = robots
   50          # Physical execution policy gate (Stage 22); None = not reported.
   51          self._physical = physical
   52          # One lock per robot: identity check and dispatch are one step.
   53          self._locks: dict[str, threading.Lock] = {}
   54          self._locks_guard = threading.Lock()
   55  
   56      def _lock(self, robot_id: str) -> threading.Lock:
   57          with self._locks_guard:
   58              return self._locks.setdefault(robot_id, threading.Lock())
   59  
   60      # ---- reads (``active`` allowed, Stage 06) ----------------------------
   61  
   62      def catalog(self, robot_id: str) -> MotionCatalogResponse:
   63          return self._robots.motions(robot_id, allow_active=True).catalog()
   64  
   65      def log(self, robot_id: str, limit: int = 50) -> list[MotionRequestRecord]:
   66          return self._robots.motions(robot_id, allow_active=True).log(limit)
   67  
   68      def status(self, robot_id: str) -> MotionStatusResponse:
   69          path = self._robots.motions(robot_id, allow_active=True)
   70          records = path.log(50)
   71          return MotionStatusResponse(
   72              robot_id=path.robot_id,
   73              server_time=time.time() * 1000.0,
   74              execution=path.catalog().execution,
   75              active=next((r for r in records if r.state not in TERMINAL_STATES), None),
   76              last=records[0] if records else None,
   77              robot_reported=path.reported_actions(),
   78              prerequisites=path.prerequisites(),
   79              physical=self._physical.evaluate(path.robot_id, path.physical_facts()) if self._physical is not None else None,
   80          )
   81  
   82      # ---- requests (explicit robot id only) -------------------------------
   83  
   84      def request(self, robot_id: str, action_id: str, body: Optional[MotionRequestBody] = None) -> MotionRequestRecord:
   85          body = body or MotionRequestBody()
   86          path = self._robots.motions(robot_id)
   87          request_id = body.request_id or new_request_id(path.robot_id)
   88          try:
   89              return self._identified(path, action_id, body, request_id)
   90          except ApiProblem:
   91              raise
   92          except Exception as exc:  # noqa: BLE001 - never a raw exception; the record (if any) tells what happened
   93              raise ApiProblem(
   94                  ErrorCode.RUNTIME_UNAVAILABLE,
   95                  f"Motion path error ({type(exc).__name__}); check {path.robot_id}'s motion log for request {request_id}",
   96                  robot_id=path.robot_id,
   97                  details={"reason": "motion_path_error", "request_id": request_id},
   98              ) from exc
   99  
  100      def _identified(self, path, action_id: str, body: MotionRequestBody, request_id: str) -> MotionRequestRecord:  # type: ignore[no-untyped-def]
  101          if body.request_id is None:
  102              return path.request(action_id, body.mode, closure=body.closure, request_id=request_id)
  103          with self._lock(path.robot_id):
  104              existing = path.get(body.request_id)
  105              if existing is not None:
  106                  same = (existing.action_id, existing.mode, existing.closure) == (action_id, body.mode, body.closure)
  107                  if not same:
  108                      raise ApiProblem(
  109                          ErrorCode.REQUEST_ID_CONFLICT,
  110                          f"request id {body.request_id} already names another request on {path.robot_id}",
  111                          robot_id=path.robot_id,
  112                          details={"request_id": body.request_id, "action_id": existing.action_id, "mode": existing.mode.value},
  113                      )
  114                  return existing  # the same request: nothing is dispatched again
  115              return path.request(action_id, body.mode, closure=body.closure, request_id=body.request_id)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Common motion service (Stage 16): one place for every motion read and request. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | robot_id ─▶ RobotScope.motions()      explicit id for requests, capability and | Statement / continuation | Contributes robot_id ─▶ RobotScope.motions() explicit id for requests, capability and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | integration checks (404 / 409 / 501 / 503) | Statement / continuation | Contributes integration checks (404 / 409 / 501 / 503) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ─▶ the robot's MotionPath     command guard (Stage 05 target, Stage 10 | Statement / continuation | Contributes ─▶ the robot's MotionPath command guard (Stage 05 target, Stage 10 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | lifecycle), validation, its modes | Statement / continuation | Contributes lifecycle), validation, its modes to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | This service adds what is common to every robot: a request id on every | Statement / continuation | Contributes This service adds what is common to every robot: a request id on every to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | request (the client's, or a robot-scoped one), request identity (Stage 18: | Statement / continuation | Contributes request (the client's, or a robot-scoped one), request identity (Stage 18: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | the same robot and client request id never dispatches twice), and the | Statement / continuation | Contributes the same robot and client request id never dispatches twice), and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | normalized motion status built from the path's own facts. It implements no | Statement / continuation | Contributes normalized motion status built from the path's own facts. It implements no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | motion, validation or guard of its own and knows no robot. | Statement / continuation | Contributes motion, validation or guard of its own and knows no robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | Request identity: within one robot, a client ``request_id`` names one | Statement / continuation | Contributes Request identity: within one robot, a client ``request_id`` names one to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request. Sending it again with the same action, mode and parameters returns | Statement / continuation | Contributes request. Sending it again with the same action, mode and parameters returns to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | that request (current state) and dispatches nothing; with anything else it | Statement / continuation | Contributes that request (current state) and dispatches nothing; with anything else it to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | is 409 ``REQUEST_ID_CONFLICT``. Ids are not shared across robots. Requests | Statement / continuation | Contributes is 409 ``REQUEST_ID_CONFLICT``. Ids are not shared across robots. Requests to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | refused before they were recorded (guard, policy) leave no trace, so a retry | Statement / continuation | Contributes refused before they were recorded (guard, policy) leave no trace, so a retry to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | is a new attempt. Identity lives in process memory (bounded by each path's | Statement / continuation | Contributes is a new attempt. Identity lives in process memory (bounded by each path's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | history): it does not survive a backend restart. | Statement / continuation | Contributes history): it does not survive a backend restart. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import uuid | Python import | import uuid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | from app.models.motions import ( | Python import | from app.models.motions import TERMINAL_STATES, MotionCatalogResponse, MotionRequestBody, MotionRequestRecord, MotionStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | TERMINAL_STATES, | Statement / continuation | Contributes TERMINAL_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | MotionCatalogResponse, | Statement / continuation | Contributes MotionCatalogResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | MotionRequestBody, | Statement / continuation | Contributes MotionRequestBody, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | MotionRequestRecord, | Statement / continuation | Contributes MotionRequestRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | MotionStatusResponse, | Statement / continuation | Contributes MotionStatusResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def new_request_id(robot_id: str) -&gt; str: | Function definition | Binds new_request_id with arguments robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | new_request_id |
| 43 | """A request id for a request that came without one; it names its robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 44 | return f"{robot_id}-{uuid.uuid4().hex[:12]}" | Return | Exits with f'{robot_id}-{uuid.uuid4().hex[:12]}'. | Control and any result return to the caller. | Caller |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | class MotionRequests: | Class definition | Binds MotionRequests with bases object. | Class body is evaluated when the definition is reached. | MotionRequests |
| 48 | def __init__(self, robots: RobotScope, physical: Optional[Any] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, robots: RobotScope, physical: Optional[Any]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 49 | self._robots = robots | Assignment / annotation | Updates self._robots from robots. | Evaluated in MotionRequests.__init__; state changes may affect later calls. | self._robots |
| 50 | # Physical execution policy gate (Stage 22); None = not reported. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | self._physical = physical | Assignment / annotation | Updates self._physical from physical. | Evaluated in MotionRequests.__init__; state changes may affect later calls. | self._physical |
| 52 | # One lock per robot: identity check and dispatch are one step. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | self._locks: dict[str, threading.Lock] = {} | Assignment / annotation | Updates self._locks from {}. | Evaluated in MotionRequests.__init__; state changes may affect later calls. | self._locks |
| 54 | self._locks_guard = threading.Lock() | Assignment / annotation | Updates self._locks_guard from threading.Lock(). | Evaluated in MotionRequests.__init__; state changes may affect later calls. | self._locks_guard |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | def _lock(self, robot_id: str) -&gt; threading.Lock: | Function definition | Binds _lock with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _lock |
| 57 | with self._locks_guard: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 58 | return self._locks.setdefault(robot_id, threading.Lock()) | Return | Exits with self._locks.setdefault(robot_id, threading.Lock()). | Control and any result return to the caller. | Caller |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | # ---- reads (``active`` allowed, Stage 06) ---------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def catalog(self, robot_id: str) -&gt; MotionCatalogResponse: | Function definition | Binds catalog with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 63 | return self._robots.motions(robot_id, allow_active=True).catalog() | Return | Exits with self._robots.motions(robot_id, allow_active=True).catalog(). | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def log(self, robot_id: str, limit: int = 50) -&gt; list[MotionRequestRecord]: | Function definition | Binds log with arguments self, robot_id: str, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 66 | return self._robots.motions(robot_id, allow_active=True).log(limit) | Return | Exits with self._robots.motions(robot_id, allow_active=True).log(limit). | Control and any result return to the caller. | Caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def status(self, robot_id: str) -&gt; MotionStatusResponse: | Function definition | Binds status with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 69 | path = self._robots.motions(robot_id, allow_active=True) | Assignment / annotation | Updates path from self._robots.motions(robot_id, allow_active=True). | Evaluated in MotionRequests.status; state changes may affect later calls. | path |
| 70 | records = path.log(50) | Assignment / annotation | Updates records from path.log(50). | Evaluated in MotionRequests.status; state changes may affect later calls. | records |
| 71 | return MotionStatusResponse( | Return | Exits with MotionStatusResponse(robot_id=path.robot_id, server_time=time.time() * 1000.0, execution=path.catalog().execution, active=next((r for r in recor…. | Control and any result return to the caller. | Caller |
| 72 | robot_id=path.robot_id, | Statement / continuation | Contributes robot_id=path.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.status; effects depend on adjacent lines. | Enclosing construct |
| 73 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when MotionRequests.status reaches the expression. | time.time |
| 74 | execution=path.catalog().execution, | Function or method call | Applies path.catalog to the configured arguments. | Runs when MotionRequests.status reaches the expression. | path.catalog |
| 75 | active=next((r for r in records if r.state not in TERMINAL_STATES), None), | Function or method call | Applies next to (r for r in records if r.state not in TERMINAL_STATES), None. | Runs when MotionRequests.status reaches the expression. | next |
| 76 | last=records[0] if records else None, | Statement / continuation | Contributes last=records[0] if records else None, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.status; effects depend on adjacent lines. | Enclosing construct |
| 77 | robot_reported=path.reported_actions(), | Function or method call | Applies path.reported_actions to the configured arguments. | Runs when MotionRequests.status reaches the expression. | path.reported_actions |
| 78 | prerequisites=path.prerequisites(), | Function or method call | Applies path.prerequisites to the configured arguments. | Runs when MotionRequests.status reaches the expression. | path.prerequisites |
| 79 | physical=self._physical.evaluate(path.robot_id, path.physical_facts()) if self._physical is not None else None, | Function or method call | Applies self._physical.evaluate to path.robot_id, path.physical_facts(). | Runs when MotionRequests.status reaches the expression. | self._physical.evaluate |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | # ---- requests (explicit robot id only) ------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def request(self, robot_id: str, action_id: str, body: Optional[MotionRequestBody] = None) -&gt; MotionRequestRecord: | Function definition | Binds request with arguments self, robot_id: str, action_id: str, body: Optional[MotionRequestBody]=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 85 | body = body or MotionRequestBody() | Assignment / annotation | Updates body from body or MotionRequestBody(). | Evaluated in MotionRequests.request; state changes may affect later calls. | body |
| 86 | path = self._robots.motions(robot_id) | Assignment / annotation | Updates path from self._robots.motions(robot_id). | Evaluated in MotionRequests.request; state changes may affect later calls. | path |
| 87 | request_id = body.request_id or new_request_id(path.robot_id) | Assignment / annotation | Updates request_id from body.request_id or new_request_id(path.robot_id). | Evaluated in MotionRequests.request; state changes may affect later calls. | request_id |
| 88 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 89 | return self._identified(path, action_id, body, request_id) | Return | Exits with self._identified(path, action_id, body, request_id). | Control and any result return to the caller. | Caller |
| 90 | except ApiProblem: | Statement / continuation | Contributes except ApiProblem: to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 91 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 92 | except Exception as exc:  # noqa: BLE001 - never a raw exception; the record (if any) tells what happened | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - never a raw exception; the record (if any) tells what happened to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 93 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, f"Motion path error ({type(exc).__name__}); check {path.robot_id}'s motion log for request {request_id…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 94 | ErrorCode.RUNTIME_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.RUNTIME_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 95 | f"Motion path error ({type(exc).__name__}); check {path.robot_id}'s motion log for request {request_id}", | Function or method call | Applies type to exc. | Runs when MotionRequests.request reaches the expression. | type |
| 96 | robot_id=path.robot_id, | Statement / continuation | Contributes robot_id=path.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 97 | details={"reason": "motion_path_error", "request_id": request_id}, | Statement / continuation | Contributes details={"reason": "motion_path_error", "request_id": request_id}, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 98 | ) from exc | Statement / continuation | Contributes ) from exc to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests.request; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def _identified(self, path, action_id: str, body: MotionRequestBody, request_id: str) -&gt; MotionRequestRecord:  # type: ignore[no-untyped-def] | Function definition | Binds _identified with arguments self, path, action_id: str, body: MotionRequestBody, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _identified |
| 101 | if body.request_id is None: | Conditional | Checks body.request_id is None. | Only the matching branch executes in MotionRequests._identified. | Branch body |
| 102 | return path.request(action_id, body.mode, closure=body.closure, request_id=request_id) | Return | Exits with path.request(action_id, body.mode, closure=body.closure, request_id=request_id). | Control and any result return to the caller. | Caller |
| 103 | with self._lock(path.robot_id): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 104 | existing = path.get(body.request_id) | Assignment / annotation | Updates existing from path.get(body.request_id). | Evaluated in MotionRequests._identified; state changes may affect later calls. | existing |
| 105 | if existing is not None: | Conditional | Checks existing is not None. | Only the matching branch executes in MotionRequests._identified. | Branch body |
| 106 | same = (existing.action_id, existing.mode, existing.closure) == (action_id, body.mode, body.closure) | Assignment / annotation | Updates same from (existing.action_id, existing.mode, existing.closure) == (action_id, body.mode, body.closure). | Evaluated in MotionRequests._identified; state changes may affect later calls. | same |
| 107 | if not same: | Conditional | Checks not same. | Only the matching branch executes in MotionRequests._identified. | Branch body |
| 108 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f'request id {body.request_id} already names another request on {path.robot_id}', robot_id=path.robot_…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 109 | ErrorCode.REQUEST_ID_CONFLICT, | Statement / continuation | Contributes ErrorCode.REQUEST_ID_CONFLICT, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests._identified; effects depend on adjacent lines. | Enclosing construct |
| 110 | f"request id {body.request_id} already names another request on {path.robot_id}", | Statement / continuation | Contributes f"request id {body.request_id} already names another request on {path.robot_id}", to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests._identified; effects depend on adjacent lines. | Enclosing construct |
| 111 | robot_id=path.robot_id, | Statement / continuation | Contributes robot_id=path.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests._identified; effects depend on adjacent lines. | Enclosing construct |
| 112 | details={"request_id": body.request_id, "action_id": existing.action_id, "mode": existing.mode.value}, | Statement / continuation | Contributes details={"request_id": body.request_id, "action_id": existing.action_id, "mode": existing.mode.value}, to the surrounding expression, declaration or configuration. | Interpreted in MotionRequests._identified; effects depend on adjacent lines. | Enclosing construct |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | return existing  # the same request: nothing is dispatched again | Return | Exits with existing. | Control and any result return to the caller. | Caller |
| 115 | return path.request(action_id, body.mode, closure=body.closure, request_id=body.request_id) | Return | Exits with path.request(action_id, body.mode, closure=body.closure, request_id=body.request_id). | Control and any result return to the caller. | Caller |

<a id="f-9d557791aeca0c"></a>

#### 10.354 Booster_T2/dashboard/backend/app/services/navigation_service.py

- Package and format — · python · dashboard Python service. 111 lines.
- Role Robot-neutral navigation (Stage 26): state, goals and cancel, robot-scoped..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/physical_policy.py](#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/robot_scope.py](#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c).
- Definitions NavigationService L34, __init__ L35, _log L41, snapshot L47, goal L53, cancel L79, _same_robot L104.

**Original source with line numbers**

```python
    1  """Robot-neutral navigation (Stage 26): state, goals and cancel, robot-scoped.
    2  
    3      GET  /api/robots/{robot_id}/navigation          RobotAdapter.navigation_snapshot()  ("active" allowed)
    4      POST /api/robots/{robot_id}/navigation/goal     explicit robot only
    5      POST /api/robots/{robot_id}/navigation/cancel   explicit robot only
    6  
    7  A command goes, in order: the robot's navigation path (capability; 501 when the
    8  robot has no navigation interface) → the Stage 21 command guard (goal: kind by
    9  mode, dry run / simulate = software, physical = movement; cancel: stop kind)
   10  → for a physical goal the Stage 22 physical execution policy → the modes the
   11  robot's navigation offers → the path. The robot's navigation does the work;
   12  the dashboard plans, localizes and drives nothing.
   13  
   14  Navigation stop is the robot's navigation cancel. A robot without one refuses
   15  it: it is never replaced by the teleop STOP or sent to another robot.
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  from typing import Any, Optional
   21  
   22  from app.models.common import ErrorCode
   23  from app.models.motions import MotionMode
   24  from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot
   25  from app.services.command_guard import ensure_command_target
   26  from app.services.command_policy import CommandKind, command_kind
   27  from app.models.status import Severity
   28  from app.services.errors import ApiProblem
   29  from app.services.log_service import LogService
   30  from app.services.physical_policy import PhysicalExecutionService
   31  from app.services.robot_scope import RobotScope
   32  
   33  
   34  class NavigationService:
   35      def __init__(self, scope: RobotScope, gate: Any, physical: PhysicalExecutionService, logs: Optional[LogService] = None) -> None:
   36          self._scope = scope
   37          self._gate = gate
   38          self._physical = physical
   39          self._logs = logs
   40  
   41      def _log(self, rid: str, message: str, code: str, request_id: Optional[str], mode: Optional[str], refused: bool = False,
   42               **details: Any) -> None:
   43          if self._logs is not None:
   44              self._logs.add(Severity.WARN if refused else Severity.INFO, "navigation", message, robot_id=rid, category="navigation",
   45                             code=code, request_id=request_id, execution_mode=mode, details=details or None)
   46  
   47      def snapshot(self, robot_id: str) -> NavigationSnapshot:
   48          adapter = self._scope.resolve(robot_id, allow_active=True)
   49          snap = adapter.navigation_snapshot()
   50          self._same_robot(adapter.robot_id, snap.robot_id, adapter.descriptor.name)
   51          return snap
   52  
   53      def goal(self, robot_id: str, body: NavigationGoalRequest) -> NavigationGoalRecord:
   54          try:
   55              path = self._scope.navigation(robot_id)
   56              rid = path.robot_id
   57              ensure_command_target(self._gate, rid, "navigation goal", command_kind(body.mode))
   58              if body.mode == MotionMode.PHYSICAL:
   59                  self._physical.require(rid, path.physical_facts())
   60              offered = path.snapshot().commands.goal
   61              if not offered.supported or body.mode not in offered.modes:
   62                  raise ApiProblem(
   63                      ErrorCode.COMMAND_DISABLED,
   64                      f"The navigation of {rid} does not offer {body.mode.value} goals: {offered.detail}",
   65                      robot_id=rid,
   66                      details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in offered.modes]},
   67                  )
   68              record = path.goal(body.pose, body.mode, body.request_id)
   69              self._same_robot(rid, record.robot_id, rid)
   70          except ApiProblem as exc:
   71              if exc.robot_id:  # every refusal of a named robot's command is audited (Stage 30)
   72                  self._log(exc.robot_id, f"Navigation goal refused: {exc.message}", "command_refused", body.request_id, body.mode.value,
   73                            refused=True, reason=(exc.details or {}).get("reason"))
   74              raise
   75          self._log(rid, f"Navigation goal {record.goal_id} ({record.mode.value}): {record.state.value}", "command_forwarded",
   76                    record.request_id, record.mode.value, goal_id=record.goal_id, frame=record.pose.frame)
   77          return record
   78  
   79      def cancel(self, robot_id: str, body: Optional[NavigationCancelRequest] = None) -> NavigationGoalRecord:
   80          request_id = body.request_id if body else None
   81          try:
   82              path = self._scope.navigation(robot_id)
   83              rid = path.robot_id
   84              offered = path.snapshot().commands.cancel
   85              if not offered.supported:
   86                  raise ApiProblem(
   87                      ErrorCode.CAPABILITY_UNSUPPORTED,
   88                      f"Navigation stop / cancel is not supported for {rid}: {offered.detail}",
   89                      robot_id=rid,
   90                      details={"capability": "navigation", "command": "cancel"},
   91                  )
   92              ensure_command_target(self._gate, rid, "navigation cancel", CommandKind.STOP)
   93              record = path.cancel(body.goal_id if body else None, request_id)
   94              self._same_robot(rid, record.robot_id, rid)
   95          except ApiProblem as exc:
   96              if exc.robot_id:
   97                  self._log(exc.robot_id, f"Navigation cancel refused: {exc.message}", "command_refused", request_id, None, refused=True)
   98              raise
   99          self._log(rid, f"Navigation cancel of {record.goal_id}: {record.state.value}", "command_forwarded", request_id, None,
  100                    goal_id=record.goal_id)
  101          return record
  102  
  103      @staticmethod
  104      def _same_robot(expected: str, reported: str, name: str) -> None:
  105          if reported != expected:
  106              raise ApiProblem(
  107                  ErrorCode.CAPABILITY_UNAVAILABLE,
  108                  f"The navigation path of {name} reported {reported}; refused",
  109                  robot_id=expected,
  110                  details={"capability": "navigation", "served": reported},
  111              )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral navigation (Stage 26): state, goals and cancel, robot-scoped. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | GET  /api/robots/{robot_id}/navigation          RobotAdapter.navigation_snapshot()  ("active" allowed) | Statement / continuation | Contributes GET /api/robots/{robot_id}/navigation RobotAdapter.navigation_snapshot() ("active" allowed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | POST /api/robots/{robot_id}/navigation/goal     explicit robot only | Statement / continuation | Contributes POST /api/robots/{robot_id}/navigation/goal explicit robot only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | POST /api/robots/{robot_id}/navigation/cancel   explicit robot only | Statement / continuation | Contributes POST /api/robots/{robot_id}/navigation/cancel explicit robot only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | A command goes, in order: the robot's navigation path (capability; 501 when the | Statement / continuation | Contributes A command goes, in order: the robot's navigation path (capability; 501 when the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | robot has no navigation interface) → the Stage 21 command guard (goal: kind by | Statement / continuation | Contributes robot has no navigation interface) → the Stage 21 command guard (goal: kind by to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | mode, dry run / simulate = software, physical = movement; cancel: stop kind) | Statement / continuation | Contributes mode, dry run / simulate = software, physical = movement; cancel: stop kind) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | → for a physical goal the Stage 22 physical execution policy → the modes the | Statement / continuation | Contributes → for a physical goal the Stage 22 physical execution policy → the modes the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | robot's navigation offers → the path. The robot's navigation does the work; | Statement / continuation | Contributes robot's navigation offers → the path. The robot's navigation does the work; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | the dashboard plans, localizes and drives nothing. | Statement / continuation | Contributes the dashboard plans, localizes and drives nothing. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | Navigation stop is the robot's navigation cancel. A robot without one refuses | Statement / continuation | Contributes Navigation stop is the robot's navigation cancel. A robot without one refuses to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | it: it is never replaced by the teleop STOP or sent to another robot. | Statement / continuation | Contributes it: it is never replaced by the teleop STOP or sent to another robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from app.models.motions import MotionMode | Python import | from app.models.motions import MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot | Python import | from app.models.navigation import NavigationCancelRequest, NavigationGoalRecord, NavigationGoalRequest, NavigationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.services.command_guard import ensure_command_target | Python import | from app.services.command_guard import ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.services.command_policy import CommandKind, command_kind | Python import | from app.services.command_policy import CommandKind, command_kind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.services.physical_policy import PhysicalExecutionService | Python import | from app.services.physical_policy import PhysicalExecutionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | class NavigationService: | Class definition | Binds NavigationService with bases object. | Class body is evaluated when the definition is reached. | NavigationService |
| 35 | def __init__(self, scope: RobotScope, gate: Any, physical: PhysicalExecutionService, logs: Optional[LogService] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, scope: RobotScope, gate: Any, physical: PhysicalExecutionService, logs: Optional[LogService]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 36 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in NavigationService.__init__; state changes may affect later calls. | self._scope |
| 37 | self._gate = gate | Assignment / annotation | Updates self._gate from gate. | Evaluated in NavigationService.__init__; state changes may affect later calls. | self._gate |
| 38 | self._physical = physical | Assignment / annotation | Updates self._physical from physical. | Evaluated in NavigationService.__init__; state changes may affect later calls. | self._physical |
| 39 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in NavigationService.__init__; state changes may affect later calls. | self._logs |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def _log(self, rid: str, message: str, code: str, request_id: Optional[str], mode: Optional[str], refused: bool = False, | Function definition | Binds _log with arguments self, rid: str, message: str, code: str, request_id: Optional[str], mode: Optional[str], refused: bool=False, **details: Any . | Defines the callable during module or class initialization; body runs on invocation. | _log |
| 42 | **details: Any) -&gt; None: | Statement / continuation | Contributes **details: Any) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._log; effects depend on adjacent lines. | Enclosing construct |
| 43 | if self._logs is not None: | Conditional | Checks self._logs is not None. | Only the matching branch executes in NavigationService._log. | Branch body |
| 44 | self._logs.add(Severity.WARN if refused else Severity.INFO, "navigation", message, robot_id=rid, category="navigation", | Function or method call | Applies self._logs.add to Severity.WARN if refused else Severity.INFO, 'navigation', message. | Runs when NavigationService._log reaches the expression. | self._logs.add |
| 45 | code=code, request_id=request_id, execution_mode=mode, details=details or None) | Statement / continuation | Contributes code=code, request_id=request_id, execution_mode=mode, details=details or None) to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._log; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def snapshot(self, robot_id: str) -&gt; NavigationSnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 48 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in NavigationService.snapshot; state changes may affect later calls. | adapter |
| 49 | snap = adapter.navigation_snapshot() | Assignment / annotation | Updates snap from adapter.navigation_snapshot(). | Evaluated in NavigationService.snapshot; state changes may affect later calls. | snap |
| 50 | self._same_robot(adapter.robot_id, snap.robot_id, adapter.descriptor.name) | Function or method call | Applies self._same_robot to adapter.robot_id, snap.robot_id, adapter.descriptor.name. | Runs when NavigationService.snapshot reaches the expression. | self._same_robot |
| 51 | return snap | Return | Exits with snap. | Control and any result return to the caller. | Caller |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def goal(self, robot_id: str, body: NavigationGoalRequest) -&gt; NavigationGoalRecord: | Function definition | Binds goal with arguments self, robot_id: str, body: NavigationGoalRequest . | Defines the callable during module or class initialization; body runs on invocation. | goal |
| 54 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 55 | path = self._scope.navigation(robot_id) | Assignment / annotation | Updates path from self._scope.navigation(robot_id). | Evaluated in NavigationService.goal; state changes may affect later calls. | path |
| 56 | rid = path.robot_id | Assignment / annotation | Updates rid from path.robot_id. | Evaluated in NavigationService.goal; state changes may affect later calls. | rid |
| 57 | ensure_command_target(self._gate, rid, "navigation goal", command_kind(body.mode)) | Function or method call | Applies ensure_command_target to self._gate, rid, 'navigation goal', command_kind(body.mode). | Runs when NavigationService.goal reaches the expression. | ensure_command_target |
| 58 | if body.mode == MotionMode.PHYSICAL: | Conditional | Checks body.mode == MotionMode.PHYSICAL. | Only the matching branch executes in NavigationService.goal. | Branch body |
| 59 | self._physical.require(rid, path.physical_facts()) | Function or method call | Applies self._physical.require to rid, path.physical_facts(). | Runs when NavigationService.goal reaches the expression. | self._physical.require |
| 60 | offered = path.snapshot().commands.goal | Assignment / annotation | Updates offered from path.snapshot().commands.goal. | Evaluated in NavigationService.goal; state changes may affect later calls. | offered |
| 61 | if not offered.supported or body.mode not in offered.modes: | Conditional | Checks not offered.supported or body.mode not in offered.modes. | Only the matching branch executes in NavigationService.goal. | Branch body |
| 62 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.COMMAND_DISABLED, f'The navigation of {rid} does not offer {body.mode.value} goals: {offered.detail}', robot_id=rid, detail…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 63 | ErrorCode.COMMAND_DISABLED, | Statement / continuation | Contributes ErrorCode.COMMAND_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 64 | f"The navigation of {rid} does not offer {body.mode.value} goals: {offered.detail}", | Statement / continuation | Contributes f"The navigation of {rid} does not offer {body.mode.value} goals: {offered.detail}", to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 65 | robot_id=rid, | Statement / continuation | Contributes robot_id=rid, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 66 | details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in offered.modes]}, | Statement / continuation | Contributes details={"reason": "mode_not_offered", "mode": body.mode.value, "offered": [m.value for m in offered.modes]}, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 67 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | record = path.goal(body.pose, body.mode, body.request_id) | Assignment / annotation | Updates record from path.goal(body.pose, body.mode, body.request_id). | Evaluated in NavigationService.goal; state changes may affect later calls. | record |
| 69 | self._same_robot(rid, record.robot_id, rid) | Function or method call | Applies self._same_robot to rid, record.robot_id, rid. | Runs when NavigationService.goal reaches the expression. | self._same_robot |
| 70 | except ApiProblem as exc: | Statement / continuation | Contributes except ApiProblem as exc: to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 71 | if exc.robot_id:  # every refusal of a named robot's command is audited (Stage 30) | Conditional | Checks exc.robot_id. | Only the matching branch executes in NavigationService.goal. | Branch body |
| 72 | self._log(exc.robot_id, f"Navigation goal refused: {exc.message}", "command_refused", body.request_id, body.mode.value, | Function or method call | Applies self._log to exc.robot_id, f'Navigation goal refused: {exc.message}', 'command_refused', body.request_id, body.mode.value. | Runs when NavigationService.goal reaches the expression. | self._log |
| 73 | refused=True, reason=(exc.details or {}).get("reason")) | Function or method call | Applies (exc.details or {}).get to 'reason'. | Runs when NavigationService.goal reaches the expression. | (exc.details or {}).get |
| 74 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 75 | self._log(rid, f"Navigation goal {record.goal_id} ({record.mode.value}): {record.state.value}", "command_forwarded", | Function or method call | Applies self._log to rid, f'Navigation goal {record.goal_id} ({record.mode.value}): {record.state.value}', 'command_forwarded', record.request_id, record.mode.value. | Runs when NavigationService.goal reaches the expression. | self._log |
| 76 | record.request_id, record.mode.value, goal_id=record.goal_id, frame=record.pose.frame) | Statement / continuation | Contributes record.request_id, record.mode.value, goal_id=record.goal_id, frame=record.pose.frame) to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.goal; effects depend on adjacent lines. | Enclosing construct |
| 77 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def cancel(self, robot_id: str, body: Optional[NavigationCancelRequest] = None) -&gt; NavigationGoalRecord: | Function definition | Binds cancel with arguments self, robot_id: str, body: Optional[NavigationCancelRequest]=None . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 80 | request_id = body.request_id if body else None | Assignment / annotation | Updates request_id from body.request_id if body else None. | Evaluated in NavigationService.cancel; state changes may affect later calls. | request_id |
| 81 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 82 | path = self._scope.navigation(robot_id) | Assignment / annotation | Updates path from self._scope.navigation(robot_id). | Evaluated in NavigationService.cancel; state changes may affect later calls. | path |
| 83 | rid = path.robot_id | Assignment / annotation | Updates rid from path.robot_id. | Evaluated in NavigationService.cancel; state changes may affect later calls. | rid |
| 84 | offered = path.snapshot().commands.cancel | Assignment / annotation | Updates offered from path.snapshot().commands.cancel. | Evaluated in NavigationService.cancel; state changes may affect later calls. | offered |
| 85 | if not offered.supported: | Conditional | Checks not offered.supported. | Only the matching branch executes in NavigationService.cancel. | Branch body |
| 86 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNSUPPORTED, f'Navigation stop / cancel is not supported for {rid}: {offered.detail}', robot_id=rid, details={'c…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 87 | ErrorCode.CAPABILITY_UNSUPPORTED, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNSUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 88 | f"Navigation stop / cancel is not supported for {rid}: {offered.detail}", | Statement / continuation | Contributes f"Navigation stop / cancel is not supported for {rid}: {offered.detail}", to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 89 | robot_id=rid, | Statement / continuation | Contributes robot_id=rid, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 90 | details={"capability": "navigation", "command": "cancel"}, | Statement / continuation | Contributes details={"capability": "navigation", "command": "cancel"}, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 91 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | ensure_command_target(self._gate, rid, "navigation cancel", CommandKind.STOP) | Function or method call | Applies ensure_command_target to self._gate, rid, 'navigation cancel', CommandKind.STOP. | Runs when NavigationService.cancel reaches the expression. | ensure_command_target |
| 93 | record = path.cancel(body.goal_id if body else None, request_id) | Assignment / annotation | Updates record from path.cancel(body.goal_id if body else None, request_id). | Evaluated in NavigationService.cancel; state changes may affect later calls. | record |
| 94 | self._same_robot(rid, record.robot_id, rid) | Function or method call | Applies self._same_robot to rid, record.robot_id, rid. | Runs when NavigationService.cancel reaches the expression. | self._same_robot |
| 95 | except ApiProblem as exc: | Statement / continuation | Contributes except ApiProblem as exc: to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 96 | if exc.robot_id: | Conditional | Checks exc.robot_id. | Only the matching branch executes in NavigationService.cancel. | Branch body |
| 97 | self._log(exc.robot_id, f"Navigation cancel refused: {exc.message}", "command_refused", request_id, None, refused=True) | Function or method call | Applies self._log to exc.robot_id, f'Navigation cancel refused: {exc.message}', 'command_refused', request_id, None. | Runs when NavigationService.cancel reaches the expression. | self._log |
| 98 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 99 | self._log(rid, f"Navigation cancel of {record.goal_id}: {record.state.value}", "command_forwarded", request_id, None, | Function or method call | Applies self._log to rid, f'Navigation cancel of {record.goal_id}: {record.state.value}', 'command_forwarded', request_id, None. | Runs when NavigationService.cancel reaches the expression. | self._log |
| 100 | goal_id=record.goal_id) | Statement / continuation | Contributes goal_id=record.goal_id) to the surrounding expression, declaration or configuration. | Interpreted in NavigationService.cancel; effects depend on adjacent lines. | Enclosing construct |
| 101 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in NavigationService; effects depend on adjacent lines. | Enclosing construct |
| 104 | def _same_robot(expected: str, reported: str, name: str) -&gt; None: | Function definition | Binds _same_robot with arguments expected: str, reported: str, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _same_robot |
| 105 | if reported != expected: | Conditional | Checks reported != expected. | Only the matching branch executes in NavigationService._same_robot. | Branch body |
| 106 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'The navigation path of {name} reported {reported}; refused', robot_id=expected, details={'capabil…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 107 | ErrorCode.CAPABILITY_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 108 | f"The navigation path of {name} reported {reported}; refused", | Statement / continuation | Contributes f"The navigation path of {name} reported {reported}; refused", to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 109 | robot_id=expected, | Statement / continuation | Contributes robot_id=expected, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 110 | details={"capability": "navigation", "served": reported}, | Statement / continuation | Contributes details={"capability": "navigation", "served": reported}, to the surrounding expression, declaration or configuration. | Interpreted in NavigationService._same_robot; effects depend on adjacent lines. | Enclosing construct |
| 111 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0460ab3b35e176"></a>

#### 10.355 Booster_T2/dashboard/backend/app/services/perception_runtime.py

- Package and format — · python · dashboard Python service. 597 lines.
- Role The dashboard's perception runtime: runs only the functions switched on..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/perception_runtime.py](part_036.md#f-5142c13f19ad63), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/robot_scope.py](#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/perception_worker/protocol.py](part_044.md#f-f5d0398378a04d).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07).
- Definitions RuntimeConfig L76, WorkerError L105, Worker L109, _Function L195, _Sources L205, _Usage L213, _use L222, pick_sources L226, _frame_meta L235, PerceptionRuntime L240, from_environment L90, __init__ L112, pid L118, alive L121, start L124, call L138, _read L147, exit_reason L169, stop L174, __init__ L241, configure L269, status L302, worker_cpu_percent L344, frame L349, shutdown L360, _reset_locked L369, _function_status L376, _ensure_thread L396, _drive L403, _wait_for_change L494, _configure_header L503, _pick L508, _set_worker L520, _fail_all L527, _apply_configured L534, _store L544, _sample_usage L581, read L152.

**Original source with line numbers**

```python
    1  """The dashboard's perception runtime: runs only the functions switched on.
    2  
    3  The Perception page switches four functions on and off (detections, faces,
    4  poses, obstacles). This service owns one worker process
    5  (``python -m perception_worker``) and a driver thread:
    6  
    7      nothing switched on   -> no worker process at all (no CPU, no memory)
    8      a function switched on  -> the worker starts and loads only that function's model
    9      a function switched off -> its model is dropped; it no longer runs on any frame
   10  
   11  The driver takes the active robot's latest camera frames (``camera_frame``),
   12  sends each new one to the worker, and keeps the latest results and a few
   13  processed JPEGs. The API process itself imports no image stack. Only the
   14  active robot's cameras are processed; switching robots switches everything off.
   15  """
   16  
   17  from __future__ import annotations
   18  
   19  import os
   20  import select
   21  import subprocess
   22  import sys
   23  import threading
   24  import time
   25  from collections import deque
   26  from dataclasses import dataclass, field
   27  from pathlib import Path
   28  from typing import Any, Callable, Optional
   29  
   30  from app.models.cameras import CameraList, CameraStream, CameraStreamState
   31  from app.models.common import ErrorCode
   32  from app.models.perception_runtime import (
   33      FUNCTION_KEYS,
   34      FUNCTION_LABELS,
   35      DepthZones,
   36      FunctionState,
   37      PerceptionFunctionStatus,
   38      PerceptionResults,
   39      PerceptionRuntimeStatus,
   40      ProcessedFrame,
   41      StreamUse,
   42      WorkerStatus,
   43  )
   44  from app.models.status import Severity
   45  from app.robots.registry import RobotRegistry
   46  from app.services.errors import ApiProblem
   47  from app.services.log_service import LogService
   48  from app.services.robot_scope import RobotScope
   49  from perception_worker.protocol import ProtocolError, read_message, write_message
   50  
   51  BACKEND_DIR = Path(__file__).resolve().parents[2]
   52  WORKER_COMMAND = (sys.executable, "-m", "perception_worker")
   53  
   54  # Obstacle zones and the depth range analysed (metres); sent to the worker.
   55  ZONES = DepthZones(warning_m=1.0, caution_m=2.0, min_m=0.2, max_m=5.0)
   56  COLOR_FUNCTIONS = frozenset({"detections", "faces", "poses"})
   57  
   58  # Worker start (interpreter + torch import) and model loading can take a while.
   59  START_TIMEOUT_S = 90.0
   60  CONFIGURE_TIMEOUT_S = 180.0
   61  PROCESS_TIMEOUT_S = 30.0
   62  # A function that has not run on a frame for this long is WAITING again.
   63  RUNNING_WINDOW_S = 3.0
   64  # Processed JPEGs kept for the page (it asks for the frame of the results it shows).
   65  KEPT_FRAMES = 4
   66  FPS_WINDOW_S = 5.0
   67  # Topics of other perception pipelines' overlay images are never used as a source.
   68  OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated")
   69  
   70  
   71  # The offline bundle (models are never fetched from the network at run time).
   72  OFFLINE_MODELS = Path.home() / "robot_project" / "offline_packages" / "models" / "perception"
   73  
   74  
   75  @dataclass
   76  class RuntimeConfig:
   77      model_dirs: list[str]
   78      faces_dir: str
   79      faces_db: str
   80      threads: int = 4
   81      max_hz: float = 10.0
   82      confidence: float = 0.4
   83      image_size: int = 640
   84      # Face recognition: cosine similarity at or above which a face is a known person.
   85      face_match: float = 0.55
   86      log_path: Optional[str] = None
   87      command: tuple[str, ...] = WORKER_COMMAND
   88  
   89      @classmethod
   90      def from_environment(cls, data_dir: Optional[str]) -> "RuntimeConfig":
   91          base = Path(data_dir or Path.home() / ".local" / "share" / "robot_dashboard") / "perception"
   92          env = os.environ.get("DASHBOARD_PERCEPTION_MODELS", "")
   93          dirs = [d for d in env.split(os.pathsep) if d] or [str(OFFLINE_MODELS), str(base / "models")]
   94          return cls(
   95              model_dirs=dirs,
   96              faces_dir=os.environ.get("DASHBOARD_PERCEPTION_FACES") or str(base / "faces"),
   97              faces_db=os.environ.get("DASHBOARD_PERCEPTION_FACES_DB") or str(base / "faces.db"),
   98              threads=max(1, int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4"))),
   99              max_hz=max(0.5, float(os.environ.get("DASHBOARD_PERCEPTION_MAX_HZ", "10"))),
  100              face_match=float(os.environ.get("DASHBOARD_FACE_MATCH", "0.55")),
  101              log_path=str(base / "worker.log"),
  102          )
  103  
  104  
  105  class WorkerError(RuntimeError):
  106      pass
  107  
  108  
  109  class Worker:
  110      """One worker process and its pipes. Used from the driver thread only."""
  111  
  112      def __init__(self, config: RuntimeConfig) -> None:
  113          self.config = config
  114          self.proc: Optional[subprocess.Popen[bytes]] = None
  115          self._log: Any = None
  116  
  117      @property
  118      def pid(self) -> Optional[int]:
  119          return self.proc.pid if self.proc else None
  120  
  121      def alive(self) -> bool:
  122          return self.proc is not None and self.proc.poll() is None
  123  
  124      def start(self) -> None:
  125          threads = str(self.config.threads)
  126          env = {**os.environ, "OMP_NUM_THREADS": threads, "MKL_NUM_THREADS": threads, "DASHBOARD_PERCEPTION_THREADS": threads,
  127                 "PYTHONPATH": os.pathsep.join(p for p in (str(BACKEND_DIR), os.environ.get("PYTHONPATH", "")) if p)}
  128          if self.config.log_path:
  129              Path(self.config.log_path).parent.mkdir(parents=True, exist_ok=True)
  130              self._log = open(self.config.log_path, "ab")
  131          self.proc = subprocess.Popen(list(self.config.command), cwd=str(BACKEND_DIR), env=env, bufsize=0,
  132                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE,
  133                                       stderr=self._log if self._log else subprocess.DEVNULL)
  134          header, _ = self._read(START_TIMEOUT_S)
  135          if header.get("op") != "ready":
  136              raise WorkerError(f"unexpected first message from the worker: {header.get('op')}")
  137  
  138      def call(self, header: dict[str, Any], blobs: list[bytes], timeout: float) -> tuple[dict[str, Any], list[bytes]]:
  139          if not self.alive() or self.proc is None or self.proc.stdin is None:
  140              raise WorkerError(self.exit_reason())
  141          try:
  142              write_message(self.proc.stdin, header, blobs)  # type: ignore[arg-type]
  143          except (BrokenPipeError, OSError) as exc:
  144              raise WorkerError(f"{self.exit_reason()} ({exc})") from exc
  145          return self._read(timeout)
  146  
  147      def _read(self, timeout: float) -> tuple[dict[str, Any], list[bytes]]:
  148          assert self.proc is not None and self.proc.stdout is not None
  149          fd = self.proc.stdout.fileno()
  150          deadline = time.monotonic() + timeout
  151  
  152          def read(n: int) -> bytes:
  153              buf = bytearray()
  154              while len(buf) < n:
  155                  left = deadline - time.monotonic()
  156                  if left <= 0 or not select.select([fd], [], [], left)[0]:
  157                      raise WorkerError(f"the worker did not answer within {timeout:.0f} s")
  158                  chunk = os.read(fd, n - len(buf))
  159                  if not chunk:
  160                      raise WorkerError(self.exit_reason())
  161                  buf += chunk
  162              return bytes(buf)
  163  
  164          try:
  165              return read_message(read)
  166          except ProtocolError as exc:
  167              raise WorkerError(str(exc)) from exc
  168  
  169      def exit_reason(self) -> str:
  170          code = self.proc.poll() if self.proc else None
  171          where = f"; see {self.config.log_path}" if self.config.log_path else ""
  172          return f"the perception worker exited (code {code}){where}" if code is not None else "the perception worker is not running"
  173  
  174      def stop(self) -> None:
  175          proc, self.proc = self.proc, None
  176          if proc is not None:
  177              try:
  178                  if proc.poll() is None and proc.stdin is not None:
  179                      write_message(proc.stdin, {"op": "quit"})  # type: ignore[arg-type]
  180                      proc.wait(timeout=3)
  181              except (OSError, subprocess.TimeoutExpired):
  182                  pass
  183              if proc.poll() is None:
  184                  proc.kill()
  185                  proc.wait(timeout=3)
  186              for pipe in (proc.stdin, proc.stdout):
  187                  if pipe is not None:
  188                      pipe.close()
  189          if self._log is not None:
  190              self._log.close()
  191              self._log = None
  192  
  193  
  194  @dataclass
  195  class _Function:
  196      loaded: bool = False
  197      error: Optional[str] = None
  198      model: Optional[str] = None
  199      last_ms: Optional[float] = None
  200      avg_ms: Optional[float] = None
  201      last_run: Optional[float] = None  # monotonic
  202  
  203  
  204  @dataclass
  205  class _Sources:
  206      color: Optional[CameraStream] = None
  207      depth: Optional[CameraStream] = None
  208      detail: str = ""
  209      picked_at: float = 0.0
  210  
  211  
  212  @dataclass
  213  class _Usage:
  214      pid: Optional[int] = None
  215      ticks: Optional[int] = None
  216      at: float = 0.0
  217      cpu_percent: Optional[float] = None
  218      rss_mb: Optional[float] = None
  219      history: deque[float] = field(default_factory=deque)
  220  
  221  
  222  def _use(stream: Optional[CameraStream]) -> Optional[StreamUse]:
  223      return None if stream is None else StreamUse(key=stream.key, label=stream.label, topic=stream.topic, kind=stream.kind)
  224  
  225  
  226  def pick_sources(cameras: CameraList) -> tuple[Optional[CameraStream], Optional[CameraStream]]:
  227      """Colour: the head camera first; depth: the waist camera first; live streams before others."""
  228      usable = [c for c in cameras.cameras if not any(h in c.topic.lower() for h in OVERLAY_HINTS)]
  229      live = lambda c: c.state != CameraStreamState.LIVE  # noqa: E731 - False (live) sorts first
  230      color = sorted((c for c in usable if c.kind == "color"), key=lambda c: (c.position != "head", live(c)))
  231      depth = sorted((c for c in usable if c.kind == "depth"), key=lambda c: (c.position != "waist", c.position != "head", live(c)))
  232      return (color[0] if color else None), (depth[0] if depth else None)
  233  
  234  
  235  def _frame_meta(frame: Any, blob: int) -> dict[str, Any]:
  236      return {"media": frame.media.value, "encoding": frame.encoding, "width": frame.width, "height": frame.height,
  237              "step": frame.step, "big_endian": frame.big_endian, "blob": blob}
  238  
  239  
  240  class PerceptionRuntime:
  241      def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: RuntimeConfig,
  242                   people: Optional[Callable[[], int]] = None) -> None:
  243          self._registry = registry
  244          # Known people in the face database (read while Face Names is on).
  245          self._people = people
  246          self._scope = scope
  247          self._logs = logs
  248          self.config = config
  249          self._lock = threading.Lock()
  250          self._wake = threading.Event()
  251          self._stop = threading.Event()
  252          self._thread: Optional[threading.Thread] = None
  253          # Robot whose functions are switched on, and which ones.
  254          self._robot_id: Optional[str] = None
  255          self._enabled: set[str] = set()
  256          self._version = 0
  257          self._functions = {k: _Function() for k in FUNCTION_KEYS}
  258          self._worker_detail = ""
  259          self._worker_pid: Optional[int] = None
  260          self._gallery_people: Optional[int] = None
  261          self._sources = _Sources()
  262          self._results: Optional[PerceptionResults] = None
  263          self._frames: deque[tuple[int, Optional[bytes], Optional[bytes]]] = deque(maxlen=KEPT_FRAMES)
  264          self._seq = 0
  265          self._usage = _Usage()
  266  
  267      # ---- API ---------------------------------------------------------------------------------
  268  
  269      def configure(self, robot_id: str, changes: dict[str, bool]) -> PerceptionRuntimeStatus:
  270          """Switches functions on / off for this robot (it must be the active robot)."""
  271          adapter = self._scope.resolve(robot_id)
  272          rid = adapter.robot_id
  273          active = self._registry.active().id
  274          if rid != active:
  275              raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
  276                               f"Perception runs on the active robot's cameras only; {adapter.descriptor.name} is not the active robot",
  277                               robot_id=rid, details={"active_robot_id": active})
  278          with self._lock:
  279              before = set(self._enabled) if self._robot_id == rid else set()
  280              after = (before | {k for k, on in changes.items() if on}) - {k for k, on in changes.items() if not on}
  281              if self._robot_id != rid:
  282                  self._reset_locked()
  283              self._robot_id = rid if after else None
  284              self._enabled = after
  285              for key in FUNCTION_KEYS:
  286                  if key not in after:
  287                      self._functions[key] = _Function()
  288                  elif key not in before:
  289                      self._functions[key] = _Function()
  290              if not after:
  291                  self._results = None
  292                  self._frames.clear()
  293              self._version += 1
  294          if after != before:
  295              names = ", ".join(FUNCTION_LABELS[k] for k in FUNCTION_KEYS if k in after) or "none"
  296              self._logs.add(Severity.INFO, "perception", f"Perception functions on: {names}", robot_id=rid, category="perception",
  297                             code="perception_functions", details={"on": sorted(after), "off": sorted(set(FUNCTION_KEYS) - after)})
  298          self._ensure_thread()
  299          self._wake.set()
  300          return self.status(rid)
  301  
  302      def status(self, robot_id: str) -> PerceptionRuntimeStatus:
  303          adapter = self._scope.resolve(robot_id, allow_active=True)
  304          rid = adapter.robot_id
  305          active = rid == self._registry.active().id
  306          now = time.monotonic()
  307          with self._lock:
  308              mine = self._robot_id == rid
  309              enabled = set(self._enabled) if mine else set()
  310              sources = self._sources if mine else _Sources()
  311              functions = [self._function_status(k, k in enabled, sources, now) for k in FUNCTION_KEYS]
  312              results = self._results if mine else None
  313              usage = self._usage
  314              running = mine and self._worker_pid is not None
  315              fps = None
  316              if mine and usage.history:
  317                  recent = [t for t in usage.history if now - t <= FPS_WINDOW_S]
  318                  fps = round(len(recent) / FPS_WINDOW_S, 1) if recent else 0.0
  319              worker = WorkerStatus(
  320                  running=running, pid=self._worker_pid if running else None,
  321                  cpu_percent=usage.cpu_percent if running else None, rss_mb=usage.rss_mb if running else None,
  322                  threads=self.config.threads,
  323                  detail=self._worker_detail if mine else "No perception function is on: the worker is not running",
  324              )
  325              gallery = self._gallery_people if mine else None
  326              faces_on = "faces" in enabled
  327          if faces_on and self._people is not None:
  328              try:
  329                  gallery = self._people()
  330              except Exception:  # the database is the worker's to create; a read failure is not fatal here
  331                  pass
  332          if not active:
  333              detail = f"{adapter.descriptor.name} is not the active robot: perception runs on the active robot's cameras only"
  334          elif not enabled:
  335              detail = "Every perception function is off: nothing runs"
  336          else:
  337              detail = f"{len(enabled)} of {len(FUNCTION_KEYS)} perception functions on"
  338          return PerceptionRuntimeStatus(
  339              robot_id=rid, server_time=time.time() * 1000.0, active=active, detail=detail, functions=functions, worker=worker,
  340              color_source=_use(sources.color), depth_source=_use(sources.depth), results=results, fps=fps,
  341              faces_dir=self.config.faces_dir, gallery_people=gallery, zones=ZONES,
  342          )
  343  
  344      def worker_cpu_percent(self) -> Optional[float]:
  345          """The perception worker's CPU share (100 = one core), None when it is not running."""
  346          with self._lock:
  347              return self._usage.cpu_percent if self._worker_pid is not None else None
  348  
  349      def frame(self, robot_id: str, which: str, seq: Optional[int]) -> Optional[tuple[int, bytes]]:
  350          rid = self._scope.resolve(robot_id, allow_active=True).robot_id
  351          with self._lock:
  352              if self._robot_id != rid:
  353                  return None
  354              for n, color, depth in reversed(self._frames):
  355                  if seq is None or n == seq:
  356                      data = color if which == "color" else depth
  357                      return (n, data) if data is not None else None
  358          return None
  359  
  360      def shutdown(self) -> None:
  361          self._stop.set()
  362          self._wake.set()
  363          if self._thread is not None:
  364              self._thread.join(timeout=10)
  365              self._thread = None
  366  
  367      # ---- state -------------------------------------------------------------------------------
  368  
  369      def _reset_locked(self) -> None:
  370          self._functions = {k: _Function() for k in FUNCTION_KEYS}
  371          self._results = None
  372          self._frames.clear()
  373          self._sources = _Sources()
  374          self._gallery_people = None
  375  
  376      def _function_status(self, key: str, enabled: bool, sources: _Sources, now: float) -> PerceptionFunctionStatus:
  377          fn = self._functions[key]
  378          base = dict(key=key, label=FUNCTION_LABELS[key], enabled=enabled, model=fn.model if enabled else None,
  379                      last_ms=fn.last_ms if enabled else None, avg_ms=fn.avg_ms if enabled else None)
  380          source = sources.depth if key == "obstacles" else sources.color
  381          if not enabled:
  382              return PerceptionFunctionStatus(**base, state=FunctionState.OFF, detail="Off: not loaded and not run")
  383          if fn.error:
  384              return PerceptionFunctionStatus(**base, state=FunctionState.ERROR, detail=fn.error)
  385          if not fn.loaded:
  386              return PerceptionFunctionStatus(**base, state=FunctionState.STARTING, detail=self._worker_detail or "Loading the model…")
  387          if source is None:
  388              what = "depth camera stream: obstacles need a depth image" if key == "obstacles" else "colour camera stream"
  389              return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=sources.detail or f"No {what}")
  390          if fn.last_run is not None and now - fn.last_run <= RUNNING_WINDOW_S:
  391              return PerceptionFunctionStatus(**base, state=FunctionState.RUNNING, detail=f"Running on {source.topic}")
  392          return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=f"Waiting for frames on {source.topic}")
  393  
  394      # ---- driver thread -----------------------------------------------------------------------
  395  
  396      def _ensure_thread(self) -> None:
  397          with self._lock:
  398              if self._thread is None or not self._thread.is_alive():
  399                  self._stop.clear()
  400                  self._thread = threading.Thread(target=self._drive, name="perception-runtime", daemon=True)
  401                  self._thread.start()
  402  
  403      def _drive(self) -> None:
  404          worker: Optional[Worker] = None
  405          applied = -1
  406          last_seqs: tuple[Optional[int], Optional[int]] = (None, None)
  407          last_process = 0.0
  408          try:
  409              while not self._stop.is_set():
  410                  with self._lock:
  411                      rid, enabled, version = self._robot_id, set(self._enabled), self._version
  412                  if rid is not None and rid != self._registry.active().id:
  413                      with self._lock:
  414                          if self._robot_id == rid:
  415                              self._robot_id, self._enabled = None, set()
  416                              self._reset_locked()
  417                              self._version += 1
  418                      self._logs.add(Severity.INFO, "perception", "Active robot changed: every perception function switched off",
  419                                     robot_id=rid, category="perception", code="perception_functions")
  420                      continue
  421                  if not enabled or rid is None:
  422                      if worker is not None:
  423                          worker.stop()
  424                          worker, applied = None, -1
  425                          self._set_worker(None, "")
  426                      self._wake.wait(1.0)
  427                      self._wake.clear()
  428                      continue
  429                  if worker is None or not worker.alive():
  430                      if worker is not None:
  431                          self._fail_all(worker.exit_reason())
  432                          worker.stop()
  433                      worker, applied = Worker(self.config), -1
  434                      self._set_worker(None, "Starting the perception worker…")
  435                      try:
  436                          worker.start()
  437                      except (WorkerError, OSError) as exc:
  438                          self._fail_all(f"The perception worker could not start: {exc}")
  439                          worker.stop()
  440                          worker = None
  441                          self._wait_for_change(version, 10.0)
  442                          continue
  443                      self._set_worker(worker.pid, "")
  444                  if version != applied:
  445                      self._set_worker(worker.pid, "Loading models…")
  446                      try:
  447                          reply, _ = worker.call(self._configure_header(enabled), [], CONFIGURE_TIMEOUT_S)
  448                      except WorkerError as exc:
  449                          self._fail_all(str(exc))
  450                          worker.stop()
  451                          worker = None
  452                          self._wait_for_change(version, 10.0)
  453                          continue
  454                      self._apply_configured(version, reply)
  455                      applied = version
  456                      self._set_worker(worker.pid, "")
  457                  self._sample_usage(worker.pid)
  458                  adapter = self._registry.adapter(rid)
  459                  if adapter is None:
  460                      self._wake.wait(1.0)
  461                      continue
  462                  color, depth = self._pick(adapter, enabled)
  463                  needs_color = bool(enabled & COLOR_FUNCTIONS)
  464                  cframe = adapter.camera_frame(color.key) if color is not None and needs_color else None
  465                  dframe = adapter.camera_frame(depth.key) if depth is not None and "obstacles" in enabled else None
  466                  primary = cframe if needs_color else dframe
  467                  seqs = (cframe.seq if cframe else None, dframe.seq if dframe else None)
  468                  wait = 1.0 / self.config.max_hz - (time.monotonic() - last_process)
  469                  if primary is None or seqs == last_seqs or wait > 0:
  470                      self._wake.wait(max(0.02, wait))
  471                      self._wake.clear()
  472                      continue
  473                  header: dict[str, Any] = {"op": "process", "seq": self._seq + 1, "color": None, "depth": None}
  474                  blobs: list[bytes] = []
  475                  for name, frame in (("color", cframe), ("depth", dframe)):
  476                      if frame is not None:
  477                          header[name] = _frame_meta(frame, len(blobs))
  478                          blobs.append(frame.data)
  479                  started = time.monotonic()
  480                  try:
  481                      reply, out = worker.call(header, blobs, PROCESS_TIMEOUT_S)
  482                  except WorkerError as exc:
  483                      self._fail_all(str(exc))
  484                      worker.stop()
  485                      worker = None
  486                      continue
  487                  last_seqs, last_process = seqs, time.monotonic()
  488                  self._store(rid, version, reply, out, cframe, dframe, color, depth, (last_process - started) * 1000.0)
  489          finally:
  490              if worker is not None:
  491                  worker.stop()
  492              self._set_worker(None, "")
  493  
  494      def _wait_for_change(self, version: int, timeout: float) -> None:
  495          deadline = time.monotonic() + timeout
  496          while not self._stop.is_set() and time.monotonic() < deadline:
  497              with self._lock:
  498                  if self._version != version:
  499                      return
  500              self._wake.wait(0.5)
  501              self._wake.clear()
  502  
  503      def _configure_header(self, enabled: set[str]) -> dict[str, Any]:
  504          return {"op": "configure", "functions": [k for k in FUNCTION_KEYS if k in enabled], "model_dirs": self.config.model_dirs,
  505                  "faces_dir": self.config.faces_dir, "faces_db": self.config.faces_db, "face_match": self.config.face_match, "confidence": self.config.confidence, "image_size": self.config.image_size,
  506                  "zones": ZONES.model_dump()}
  507  
  508      def _pick(self, adapter: Any, enabled: set[str]) -> tuple[Optional[CameraStream], Optional[CameraStream]]:
  509          now = time.monotonic()
  510          with self._lock:
  511              sources = self._sources
  512          if now - sources.picked_at < 1.0:
  513              return sources.color, sources.depth
  514          cameras = adapter.camera_streams()
  515          color, depth = pick_sources(cameras)
  516          with self._lock:
  517              self._sources = _Sources(color=color, depth=depth, detail="" if cameras.available else cameras.detail, picked_at=now)
  518          return color, depth
  519  
  520      def _set_worker(self, pid: Optional[int], detail: str) -> None:
  521          with self._lock:
  522              self._worker_pid = pid
  523              self._worker_detail = detail
  524              if pid is None:
  525                  self._usage = _Usage()
  526  
  527      def _fail_all(self, reason: str) -> None:
  528          with self._lock:
  529              for key in self._enabled:
  530                  self._functions[key].error = reason
  531                  self._functions[key].loaded = False
  532          self._logs.add(Severity.ERROR, "perception", reason, robot_id=self._robot_id, category="perception", code="perception_worker")
  533  
  534      def _apply_configured(self, version: int, reply: dict[str, Any]) -> None:
  535          with self._lock:
  536              if self._version != version:
  537                  return
  538              for key, info in reply.get("functions", {}).items():
  539                  if key in self._functions and key in self._enabled:
  540                      fn = self._functions[key]
  541                      fn.loaded, fn.error, fn.model = bool(info.get("loaded")), info.get("error"), info.get("model")
  542              self._gallery_people = reply.get("gallery_people")
  543  
  544      def _store(self, rid: str, version: int, reply: dict[str, Any], out: list[bytes], cframe: Any, dframe: Any,
  545                 color: Optional[CameraStream], depth: Optional[CameraStream], total_ms: float) -> None:
  546          now = time.monotonic()
  547          errors: dict[str, str] = reply.get("errors", {})
  548          timings: dict[str, float] = reply.get("timings_ms", {})
  549          with self._lock:
  550              if self._version != version or self._robot_id != rid:
  551                  return  # switched while this frame was processed: drop it
  552              self._seq += 1
  553              seq = self._seq
  554              prefix = f"/api/robots/{rid}/perception/runtime/frames"
  555              cjpeg = out[reply["color_blob"]] if "color_blob" in reply else None
  556              djpeg = out[reply["depth_blob"]] if "depth_blob" in reply else None
  557              self._frames.append((seq, cjpeg, djpeg))
  558              for key in self._enabled:
  559                  fn = self._functions[key]
  560                  if key in errors:
  561                      fn.error = errors[key]
  562                  elif key in reply:
  563                      fn.error = None
  564                      fn.last_run = now
  565                  if key in timings:
  566                      fn.last_ms = timings[key]
  567                      fn.avg_ms = timings[key] if fn.avg_ms is None else round(0.8 * fn.avg_ms + 0.2 * timings[key], 1)
  568              self._results = PerceptionResults(
  569                  seq=seq, processed_at=time.time() * 1000.0,
  570                  color=ProcessedFrame(stream=color.key, width=cframe.width, height=cframe.height, url=f"{prefix}/color?seq={seq}")
  571                  if cjpeg is not None and color is not None else None,
  572                  depth=ProcessedFrame(stream=depth.key, width=dframe.width, height=dframe.height, url=f"{prefix}/depth?seq={seq}")
  573                  if djpeg is not None and depth is not None else None,
  574                  **{k: reply.get(k) for k in FUNCTION_KEYS if k in self._enabled and k in reply},
  575                  timings_ms=timings, total_ms=round(total_ms, 1),
  576              )
  577              self._usage.history.append(now)
  578              while self._usage.history and now - self._usage.history[0] > FPS_WINDOW_S:
  579                  self._usage.history.popleft()
  580  
  581      def _sample_usage(self, pid: Optional[int]) -> None:
  582          """CPU share and memory of the worker, from /proc (Linux), at most once a second."""
  583          now = time.monotonic()
  584          usage = self._usage
  585          if pid is None or now - usage.at < 1.0:
  586              return
  587          try:
  588              with open(f"/proc/{pid}/stat", encoding="ascii") as f:
  589                  fields = f.read().rsplit(")", 1)[1].split()
  590              ticks = int(fields[11]) + int(fields[12])
  591              rss_mb = int(fields[21]) * os.sysconf("SC_PAGE_SIZE") / 1e6
  592          except (OSError, IndexError, ValueError):
  593              return
  594          with self._lock:
  595              if usage.pid == pid and usage.ticks is not None:
  596                  usage.cpu_percent = round(100.0 * (ticks - usage.ticks) / os.sysconf("SC_CLK_TCK") / (now - usage.at), 1)
  597              usage.pid, usage.ticks, usage.at, usage.rss_mb = pid, ticks, now, round(rss_mb, 1)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The dashboard's perception runtime: runs only the functions switched on. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The Perception page switches four functions on and off (detections, faces, | Statement / continuation | Contributes The Perception page switches four functions on and off (detections, faces, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | poses, obstacles). This service owns one worker process | Statement / continuation | Contributes poses, obstacles). This service owns one worker process to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (``python -m perception_worker``) and a driver thread: | Statement / continuation | Contributes (``python -m perception_worker``) and a driver thread: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | nothing switched on   -&gt; no worker process at all (no CPU, no memory) | Statement / continuation | Contributes nothing switched on -&gt; no worker process at all (no CPU, no memory) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | a function switched on  -&gt; the worker starts and loads only that function's model | Statement / continuation | Contributes a function switched on -&gt; the worker starts and loads only that function's model to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | a function switched off -&gt; its model is dropped; it no longer runs on any frame | Statement / continuation | Contributes a function switched off -&gt; its model is dropped; it no longer runs on any frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | The driver takes the active robot's latest camera frames (``camera_frame``), | Statement / continuation | Contributes The driver takes the active robot's latest camera frames (``camera_frame``), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | sends each new one to the worker, and keeps the latest results and a few | Statement / continuation | Contributes sends each new one to the worker, and keeps the latest results and a few to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | processed JPEGs. The API process itself imports no image stack. Only the | Statement / continuation | Contributes processed JPEGs. The API process itself imports no image stack. Only the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | active robot's cameras are processed; switching robots switches everything off. | Statement / continuation | Contributes active robot's cameras are processed; switching robots switches everything off. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import select | Python import | import select | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Python import | from app.models.cameras import CameraList, CameraStream, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.perception_runtime import ( | Python import | from app.models.perception_runtime import FUNCTION_KEYS, FUNCTION_LABELS, DepthZones, FunctionState, PerceptionFunctionStatus, PerceptionResults, PerceptionRuntimeStatus, Pro… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | FUNCTION_KEYS, | Statement / continuation | Contributes FUNCTION_KEYS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | FUNCTION_LABELS, | Statement / continuation | Contributes FUNCTION_LABELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | DepthZones, | Statement / continuation | Contributes DepthZones, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | FunctionState, | Statement / continuation | Contributes FunctionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | PerceptionFunctionStatus, | Statement / continuation | Contributes PerceptionFunctionStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | PerceptionResults, | Statement / continuation | Contributes PerceptionResults, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | PerceptionRuntimeStatus, | Statement / continuation | Contributes PerceptionRuntimeStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ProcessedFrame, | Statement / continuation | Contributes ProcessedFrame, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | StreamUse, | Statement / continuation | Contributes StreamUse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | WorkerStatus, | Statement / continuation | Contributes WorkerStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 | from perception_worker.protocol import ProtocolError, read_message, write_message | Python import | from perception_worker.protocol import ProtocolError, read_message, write_message | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | BACKEND_DIR = Path(__file__).resolve().parents[2] | Assignment / annotation | Updates BACKEND_DIR from Path(__file__).resolve().parents[2]. | Evaluated in module / file scope; state changes may affect later calls. | BACKEND_DIR |
| 52 | WORKER_COMMAND = (sys.executable, "-m", "perception_worker") | Assignment / annotation | Updates WORKER_COMMAND from (sys.executable, '-m', 'perception_worker'). | Evaluated in module / file scope; state changes may affect later calls. | WORKER_COMMAND |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | # Obstacle zones and the depth range analysed (metres); sent to the worker. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | ZONES = DepthZones(warning_m=1.0, caution_m=2.0, min_m=0.2, max_m=5.0) | Assignment / annotation | Updates ZONES from DepthZones(warning_m=1.0, caution_m=2.0, min_m=0.2, max_m=5.0). | Evaluated in module / file scope; state changes may affect later calls. | ZONES |
| 56 | COLOR_FUNCTIONS = frozenset({"detections", "faces", "poses"}) | Assignment / annotation | Updates COLOR_FUNCTIONS from frozenset({'detections', 'faces', 'poses'}). | Evaluated in module / file scope; state changes may affect later calls. | COLOR_FUNCTIONS |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | # Worker start (interpreter + torch import) and model loading can take a while. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | START_TIMEOUT_S = 90.0 | Assignment / annotation | Updates START_TIMEOUT_S from 90.0. | Evaluated in module / file scope; state changes may affect later calls. | START_TIMEOUT_S |
| 60 | CONFIGURE_TIMEOUT_S = 180.0 | Assignment / annotation | Updates CONFIGURE_TIMEOUT_S from 180.0. | Evaluated in module / file scope; state changes may affect later calls. | CONFIGURE_TIMEOUT_S |
| 61 | PROCESS_TIMEOUT_S = 30.0 | Assignment / annotation | Updates PROCESS_TIMEOUT_S from 30.0. | Evaluated in module / file scope; state changes may affect later calls. | PROCESS_TIMEOUT_S |
| 62 | # A function that has not run on a frame for this long is WAITING again. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | RUNNING_WINDOW_S = 3.0 | Assignment / annotation | Updates RUNNING_WINDOW_S from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | RUNNING_WINDOW_S |
| 64 | # Processed JPEGs kept for the page (it asks for the frame of the results it shows). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | KEPT_FRAMES = 4 | Assignment / annotation | Updates KEPT_FRAMES from 4. | Evaluated in module / file scope; state changes may affect later calls. | KEPT_FRAMES |
| 66 | FPS_WINDOW_S = 5.0 | Assignment / annotation | Updates FPS_WINDOW_S from 5.0. | Evaluated in module / file scope; state changes may affect later calls. | FPS_WINDOW_S |
| 67 | # Topics of other perception pipelines' overlay images are never used as a source. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated") | Assignment / annotation | Updates OVERLAY_HINTS from ('perception', 'debug', 'overlay', 'annotated'). | Evaluated in module / file scope; state changes may affect later calls. | OVERLAY_HINTS |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # The offline bundle (models are never fetched from the network at run time). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | OFFLINE_MODELS = Path.home() / "robot_project" / "offline_packages" / "models" / "perception" | Assignment / annotation | Updates OFFLINE_MODELS from Path.home() / 'robot_project' / 'offline_packages' / 'models' / 'perception'. | Evaluated in module / file scope; state changes may affect later calls. | OFFLINE_MODELS |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | class RuntimeConfig: | Class definition | Binds RuntimeConfig with bases object. | Class body is evaluated when the definition is reached. | RuntimeConfig |
| 77 | model_dirs: list[str] | Assignment / annotation | Updates model_dirs from (annotation only). | Evaluated in RuntimeConfig; state changes may affect later calls. | model_dirs |
| 78 | faces_dir: str | Assignment / annotation | Updates faces_dir from (annotation only). | Evaluated in RuntimeConfig; state changes may affect later calls. | faces_dir |
| 79 | faces_db: str | Assignment / annotation | Updates faces_db from (annotation only). | Evaluated in RuntimeConfig; state changes may affect later calls. | faces_db |
| 80 | threads: int = 4 | Assignment / annotation | Updates threads from 4. | Evaluated in RuntimeConfig; state changes may affect later calls. | threads |
| 81 | max_hz: float = 10.0 | Assignment / annotation | Updates max_hz from 10.0. | Evaluated in RuntimeConfig; state changes may affect later calls. | max_hz |
| 82 | confidence: float = 0.4 | Assignment / annotation | Updates confidence from 0.4. | Evaluated in RuntimeConfig; state changes may affect later calls. | confidence |
| 83 | image_size: int = 640 | Assignment / annotation | Updates image_size from 640. | Evaluated in RuntimeConfig; state changes may affect later calls. | image_size |
| 84 | # Face recognition: cosine similarity at or above which a face is a known person. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | face_match: float = 0.55 | Assignment / annotation | Updates face_match from 0.55. | Evaluated in RuntimeConfig; state changes may affect later calls. | face_match |
| 86 | log_path: Optional[str] = None | Assignment / annotation | Updates log_path from None. | Evaluated in RuntimeConfig; state changes may affect later calls. | log_path |
| 87 | command: tuple[str, ...] = WORKER_COMMAND | Assignment / annotation | Updates command from WORKER_COMMAND. | Evaluated in RuntimeConfig; state changes may affect later calls. | command |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in RuntimeConfig; effects depend on adjacent lines. | Enclosing construct |
| 90 | def from_environment(cls, data_dir: Optional[str]) -&gt; "RuntimeConfig": | Function definition | Binds from_environment with arguments cls, data_dir: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | from_environment |
| 91 | base = Path(data_dir or Path.home() / ".local" / "share" / "robot_dashboard") / "perception" | Assignment / annotation | Updates base from Path(data_dir or Path.home() / '.local' / 'share' / 'robot_dashboard') / 'perception'. | Evaluated in RuntimeConfig.from_environment; state changes may affect later calls. | base |
| 92 | env = os.environ.get("DASHBOARD_PERCEPTION_MODELS", "") | Assignment / annotation | Updates env from os.environ.get('DASHBOARD_PERCEPTION_MODELS', ''). | Evaluated in RuntimeConfig.from_environment; state changes may affect later calls. | env |
| 93 | dirs = [d for d in env.split(os.pathsep) if d] or [str(OFFLINE_MODELS), str(base / "models")] | Assignment / annotation | Updates dirs from [d for d in env.split(os.pathsep) if d] or [str(OFFLINE_MODELS), str(base / 'models')]. | Evaluated in RuntimeConfig.from_environment; state changes may affect later calls. | dirs |
| 94 | return cls( | Return | Exits with cls(model_dirs=dirs, faces_dir=os.environ.get('DASHBOARD_PERCEPTION_FACES') or str(base / 'faces'), faces_db=os.environ.get('DASHBOARD_PERCEPTIO…. | Control and any result return to the caller. | Caller |
| 95 | model_dirs=dirs, | Statement / continuation | Contributes model_dirs=dirs, to the surrounding expression, declaration or configuration. | Interpreted in RuntimeConfig.from_environment; effects depend on adjacent lines. | Enclosing construct |
| 96 | faces_dir=os.environ.get("DASHBOARD_PERCEPTION_FACES") or str(base / "faces"), | Function or method call | Applies os.environ.get to 'DASHBOARD_PERCEPTION_FACES'. | Runs when RuntimeConfig.from_environment reaches the expression. | os.environ.get |
| 97 | faces_db=os.environ.get("DASHBOARD_PERCEPTION_FACES_DB") or str(base / "faces.db"), | Function or method call | Applies os.environ.get to 'DASHBOARD_PERCEPTION_FACES_DB'. | Runs when RuntimeConfig.from_environment reaches the expression. | os.environ.get |
| 98 | threads=max(1, int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4"))), | Function or method call | Applies max to 1, int(os.environ.get('DASHBOARD_PERCEPTION_THREADS', '4')). | Runs when RuntimeConfig.from_environment reaches the expression. | max |
| 99 | max_hz=max(0.5, float(os.environ.get("DASHBOARD_PERCEPTION_MAX_HZ", "10"))), | Function or method call | Applies max to 0.5, float(os.environ.get('DASHBOARD_PERCEPTION_MAX_HZ', '10')). | Runs when RuntimeConfig.from_environment reaches the expression. | max |
| 100 | face_match=float(os.environ.get("DASHBOARD_FACE_MATCH", "0.55")), | Function or method call | Applies float to os.environ.get('DASHBOARD_FACE_MATCH', '0.55'). | Runs when RuntimeConfig.from_environment reaches the expression. | float |
| 101 | log_path=str(base / "worker.log"), | Function or method call | Applies str to base / 'worker.log'. | Runs when RuntimeConfig.from_environment reaches the expression. | str |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | class WorkerError(RuntimeError): | Class definition | Binds WorkerError with bases RuntimeError. | Class body is evaluated when the definition is reached. | WorkerError |
| 106 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | class Worker: | Class definition | Binds Worker with bases object. | Class body is evaluated when the definition is reached. | Worker |
| 110 | """One worker process and its pipes. Used from the driver thread only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def __init__(self, config: RuntimeConfig) -&gt; None: | Function definition | Binds __init__ with arguments self, config: RuntimeConfig . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 113 | self.config = config | Assignment / annotation | Updates self.config from config. | Evaluated in Worker.__init__; state changes may affect later calls. | self.config |
| 114 | self.proc: Optional[subprocess.Popen[bytes]] = None | Assignment / annotation | Updates self.proc from None. | Evaluated in Worker.__init__; state changes may affect later calls. | self.proc |
| 115 | self._log: Any = None | Assignment / annotation | Updates self._log from None. | Evaluated in Worker.__init__; state changes may affect later calls. | self._log |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in Worker; effects depend on adjacent lines. | Enclosing construct |
| 118 | def pid(self) -&gt; Optional[int]: | Function definition | Binds pid with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | pid |
| 119 | return self.proc.pid if self.proc else None | Return | Exits with self.proc.pid if self.proc else None. | Control and any result return to the caller. | Caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | def alive(self) -&gt; bool: | Function definition | Binds alive with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | alive |
| 122 | return self.proc is not None and self.proc.poll() is None | Return | Exits with self.proc is not None and self.proc.poll() is None. | Control and any result return to the caller. | Caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def start(self) -&gt; None: | Function definition | Binds start with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 125 | threads = str(self.config.threads) | Assignment / annotation | Updates threads from str(self.config.threads). | Evaluated in Worker.start; state changes may affect later calls. | threads |
| 126 | env = {**os.environ, "OMP_NUM_THREADS": threads, "MKL_NUM_THREADS": threads, "DASHBOARD_PERCEPTION_THREADS": threads, | Assignment / annotation | Updates env from {**os.environ, 'OMP_NUM_THREADS': threads, 'MKL_NUM_THREADS': threads, 'DASHBOARD_PERCEPTION_THREADS': threads, 'PYTHONPATH': os.pathsep.join((p for p in (str(…. | Evaluated in Worker.start; state changes may affect later calls. | env |
| 127 | "PYTHONPATH": os.pathsep.join(p for p in (str(BACKEND_DIR), os.environ.get("PYTHONPATH", "")) if p)} | Function or method call | Applies os.pathsep.join to (p for p in (str(BACKEND_DIR), os.environ.get('PYTHONPATH', '')) if p). | Runs when Worker.start reaches the expression. | os.pathsep.join |
| 128 | if self.config.log_path: | Conditional | Checks self.config.log_path. | Only the matching branch executes in Worker.start. | Branch body |
| 129 | Path(self.config.log_path).parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies Path(self.config.log_path).parent.mkdir to the configured arguments. | Runs when Worker.start reaches the expression. | Path(self.config.log_path).parent.mkdir |
| 130 | self._log = open(self.config.log_path, "ab") | Assignment / annotation | Updates self._log from open(self.config.log_path, 'ab'). | Evaluated in Worker.start; state changes may affect later calls. | self._log |
| 131 | self.proc = subprocess.Popen(list(self.config.command), cwd=str(BACKEND_DIR), env=env, bufsize=0, | API call | Invokes subprocess.Popen with the resolved arguments. | list(self.config.command), cwd=str(BACKEND_DIR), env=env, bufsize=0, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self._log if self._log else subprocess.DEVNULL. Runs in Worker.start. | subprocess.Popen |
| 132 | stdin=subprocess.PIPE, stdout=subprocess.PIPE, | Statement / continuation | Contributes stdin=subprocess.PIPE, stdout=subprocess.PIPE, to the surrounding expression, declaration or configuration. | Interpreted in Worker.start; effects depend on adjacent lines. | Enclosing construct |
| 133 | stderr=self._log if self._log else subprocess.DEVNULL) | Statement / continuation | Contributes stderr=self._log if self._log else subprocess.DEVNULL) to the surrounding expression, declaration or configuration. | Interpreted in Worker.start; effects depend on adjacent lines. | Enclosing construct |
| 134 | header, _ = self._read(START_TIMEOUT_S) | Assignment / annotation | Updates (header, _) from self._read(START_TIMEOUT_S). | Evaluated in Worker.start; state changes may affect later calls. | (header, _) |
| 135 | if header.get("op") != "ready": | Conditional | Checks header.get('op') != 'ready'. | Only the matching branch executes in Worker.start. | Branch body |
| 136 | raise WorkerError(f"unexpected first message from the worker: {header.get('op')}") | Exception | Raises WorkerError(f'unexpected first message from the worker: {header.get('op')}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def call(self, header: dict[str, Any], blobs: list[bytes], timeout: float) -&gt; tuple[dict[str, Any], list[bytes]]: | Function definition | Binds call with arguments self, header: dict[str, Any], blobs: list[bytes], timeout: float . | Defines the callable during module or class initialization; body runs on invocation. | call |
| 139 | if not self.alive() or self.proc is None or self.proc.stdin is None: | Conditional | Checks not self.alive() or self.proc is None or self.proc.stdin is None. | Only the matching branch executes in Worker.call. | Branch body |
| 140 | raise WorkerError(self.exit_reason()) | Exception | Raises WorkerError(self.exit_reason()). | Unwinds until a compatible handler catches it. | Exception handlers |
| 141 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Worker.call; effects depend on adjacent lines. | Enclosing construct |
| 142 | write_message(self.proc.stdin, header, blobs)  # type: ignore[arg-type] | Function or method call | Applies write_message to self.proc.stdin, header, blobs. | Runs when Worker.call reaches the expression. | write_message |
| 143 | except (BrokenPipeError, OSError) as exc: | Statement / continuation | Contributes except (BrokenPipeError, OSError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in Worker.call; effects depend on adjacent lines. | Enclosing construct |
| 144 | raise WorkerError(f"{self.exit_reason()} ({exc})") from exc | Exception | Raises WorkerError(f'{self.exit_reason()} ({exc})'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 145 | return self._read(timeout) | Return | Exits with self._read(timeout). | Control and any result return to the caller. | Caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def _read(self, timeout: float) -&gt; tuple[dict[str, Any], list[bytes]]: | Function definition | Binds _read with arguments self, timeout: float . | Defines the callable during module or class initialization; body runs on invocation. | _read |
| 148 | assert self.proc is not None and self.proc.stdout is not None | Assertion | Checks self.proc is not None and self.proc.stdout is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 149 | fd = self.proc.stdout.fileno() | Assignment / annotation | Updates fd from self.proc.stdout.fileno(). | Evaluated in Worker._read; state changes may affect later calls. | fd |
| 150 | deadline = time.monotonic() + timeout | Assignment / annotation | Updates deadline from time.monotonic() + timeout. | Evaluated in Worker._read; state changes may affect later calls. | deadline |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | def read(n: int) -&gt; bytes: | Function definition | Binds read with arguments n: int . | Defines the callable during module or class initialization; body runs on invocation. | read |
| 153 | buf = bytearray() | Assignment / annotation | Updates buf from bytearray(). | Evaluated in Worker._read.read; state changes may affect later calls. | buf |
| 154 | while len(buf) &lt; n: | Conditional loop | Repeats while len(buf) &lt; n is true. | Runs until the guard changes or control exits. | Loop body |
| 155 | left = deadline - time.monotonic() | Assignment / annotation | Updates left from deadline - time.monotonic(). | Evaluated in Worker._read.read; state changes may affect later calls. | left |
| 156 | if left &lt;= 0 or not select.select([fd], [], [], left)[0]: | Conditional | Checks left &lt;= 0 or not select.select([fd], [], [], left)[0]. | Only the matching branch executes in Worker._read.read. | Branch body |
| 157 | raise WorkerError(f"the worker did not answer within {timeout:.0f} s") | Exception | Raises WorkerError(f'the worker did not answer within {timeout:.0f} s'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 158 | chunk = os.read(fd, n - len(buf)) | Assignment / annotation | Updates chunk from os.read(fd, n - len(buf)). | Evaluated in Worker._read.read; state changes may affect later calls. | chunk |
| 159 | if not chunk: | Conditional | Checks not chunk. | Only the matching branch executes in Worker._read.read. | Branch body |
| 160 | raise WorkerError(self.exit_reason()) | Exception | Raises WorkerError(self.exit_reason()). | Unwinds until a compatible handler catches it. | Exception handlers |
| 161 | buf += chunk | Assignment / annotation | Updates buf from chunk. | Evaluated in Worker._read.read; state changes may affect later calls. | buf |
| 162 | return bytes(buf) | Return | Exits with bytes(buf). | Control and any result return to the caller. | Caller |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Worker._read; effects depend on adjacent lines. | Enclosing construct |
| 165 | return read_message(read) | Return | Exits with read_message(read). | Control and any result return to the caller. | Caller |
| 166 | except ProtocolError as exc: | Statement / continuation | Contributes except ProtocolError as exc: to the surrounding expression, declaration or configuration. | Interpreted in Worker._read; effects depend on adjacent lines. | Enclosing construct |
| 167 | raise WorkerError(str(exc)) from exc | Exception | Raises WorkerError(str(exc)). | Unwinds until a compatible handler catches it. | Exception handlers |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | def exit_reason(self) -&gt; str: | Function definition | Binds exit_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | exit_reason |
| 170 | code = self.proc.poll() if self.proc else None | Assignment / annotation | Updates code from self.proc.poll() if self.proc else None. | Evaluated in Worker.exit_reason; state changes may affect later calls. | code |
| 171 | where = f"; see {self.config.log_path}" if self.config.log_path else "" | Assignment / annotation | Updates where from f'; see {self.config.log_path}' if self.config.log_path else ''. | Evaluated in Worker.exit_reason; state changes may affect later calls. | where |
| 172 | return f"the perception worker exited (code {code}){where}" if code is not None else "the perception worker is not running" | Return | Exits with f'the perception worker exited (code {code}){where}' if code is not None else 'the perception worker is not running'. | Control and any result return to the caller. | Caller |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | def stop(self) -&gt; None: | Function definition | Binds stop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 175 | proc, self.proc = self.proc, None | Assignment / annotation | Updates (proc, self.proc) from (self.proc, None). | Evaluated in Worker.stop; state changes may affect later calls. | (proc, self.proc) |
| 176 | if proc is not None: | Conditional | Checks proc is not None. | Only the matching branch executes in Worker.stop. | Branch body |
| 177 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Worker.stop; effects depend on adjacent lines. | Enclosing construct |
| 178 | if proc.poll() is None and proc.stdin is not None: | Conditional | Checks proc.poll() is None and proc.stdin is not None. | Only the matching branch executes in Worker.stop. | Branch body |
| 179 | write_message(proc.stdin, {"op": "quit"})  # type: ignore[arg-type] | Function or method call | Applies write_message to proc.stdin, {'op': 'quit'}. | Runs when Worker.stop reaches the expression. | write_message |
| 180 | proc.wait(timeout=3) | Function or method call | Applies proc.wait to the configured arguments. | Runs when Worker.stop reaches the expression. | proc.wait |
| 181 | except (OSError, subprocess.TimeoutExpired): | Statement / continuation | Contributes except (OSError, subprocess.TimeoutExpired): to the surrounding expression, declaration or configuration. | Interpreted in Worker.stop; effects depend on adjacent lines. | Enclosing construct |
| 182 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | if proc.poll() is None: | Conditional | Checks proc.poll() is None. | Only the matching branch executes in Worker.stop. | Branch body |
| 184 | proc.kill() | Function or method call | Applies proc.kill to the configured arguments. | Runs when Worker.stop reaches the expression. | proc.kill |
| 185 | proc.wait(timeout=3) | Function or method call | Applies proc.wait to the configured arguments. | Runs when Worker.stop reaches the expression. | proc.wait |
| 186 | for pipe in (proc.stdin, proc.stdout): | Iteration | Binds pipe for members of (proc.stdin, proc.stdout). | Repeats the enclosed operations in Worker.stop. | Loop body |
| 187 | if pipe is not None: | Conditional | Checks pipe is not None. | Only the matching branch executes in Worker.stop. | Branch body |
| 188 | pipe.close() | Function or method call | Applies pipe.close to the configured arguments. | Runs when Worker.stop reaches the expression. | pipe.close |
| 189 | if self._log is not None: | Conditional | Checks self._log is not None. | Only the matching branch executes in Worker.stop. | Branch body |
| 190 | self._log.close() | Function or method call | Applies self._log.close to the configured arguments. | Runs when Worker.stop reaches the expression. | self._log.close |
| 191 | self._log = None | Assignment / annotation | Updates self._log from None. | Evaluated in Worker.stop; state changes may affect later calls. | self._log |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | class _Function: | Class definition | Binds _Function with bases object. | Class body is evaluated when the definition is reached. | _Function |
| 196 | loaded: bool = False | Assignment / annotation | Updates loaded from False. | Evaluated in _Function; state changes may affect later calls. | loaded |
| 197 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in _Function; state changes may affect later calls. | error |
| 198 | model: Optional[str] = None | Assignment / annotation | Updates model from None. | Evaluated in _Function; state changes may affect later calls. | model |
| 199 | last_ms: Optional[float] = None | Assignment / annotation | Updates last_ms from None. | Evaluated in _Function; state changes may affect later calls. | last_ms |
| 200 | avg_ms: Optional[float] = None | Assignment / annotation | Updates avg_ms from None. | Evaluated in _Function; state changes may affect later calls. | avg_ms |
| 201 | last_run: Optional[float] = None  # monotonic | Assignment / annotation | Updates last_run from None. | Evaluated in _Function; state changes may affect later calls. | last_run |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | class _Sources: | Class definition | Binds _Sources with bases object. | Class body is evaluated when the definition is reached. | _Sources |
| 206 | color: Optional[CameraStream] = None | Assignment / annotation | Updates color from None. | Evaluated in _Sources; state changes may affect later calls. | color |
| 207 | depth: Optional[CameraStream] = None | Assignment / annotation | Updates depth from None. | Evaluated in _Sources; state changes may affect later calls. | depth |
| 208 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in _Sources; state changes may affect later calls. | detail |
| 209 | picked_at: float = 0.0 | Assignment / annotation | Updates picked_at from 0.0. | Evaluated in _Sources; state changes may affect later calls. | picked_at |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | class _Usage: | Class definition | Binds _Usage with bases object. | Class body is evaluated when the definition is reached. | _Usage |
| 214 | pid: Optional[int] = None | Assignment / annotation | Updates pid from None. | Evaluated in _Usage; state changes may affect later calls. | pid |
| 215 | ticks: Optional[int] = None | Assignment / annotation | Updates ticks from None. | Evaluated in _Usage; state changes may affect later calls. | ticks |
| 216 | at: float = 0.0 | Assignment / annotation | Updates at from 0.0. | Evaluated in _Usage; state changes may affect later calls. | at |
| 217 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in _Usage; state changes may affect later calls. | cpu_percent |
| 218 | rss_mb: Optional[float] = None | Assignment / annotation | Updates rss_mb from None. | Evaluated in _Usage; state changes may affect later calls. | rss_mb |
| 219 | history: deque[float] = field(default_factory=deque) | Assignment / annotation | Updates history from field(default_factory=deque). | Evaluated in _Usage; state changes may affect later calls. | history |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def _use(stream: Optional[CameraStream]) -&gt; Optional[StreamUse]: | Function definition | Binds _use with arguments stream: Optional[CameraStream] . | Defines the callable during module or class initialization; body runs on invocation. | _use |
| 223 | return None if stream is None else StreamUse(key=stream.key, label=stream.label, topic=stream.topic, kind=stream.kind) | Return | Exits with None if stream is None else StreamUse(key=stream.key, label=stream.label, topic=stream.topic, kind=stream.kind). | Control and any result return to the caller. | Caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | def pick_sources(cameras: CameraList) -&gt; tuple[Optional[CameraStream], Optional[CameraStream]]: | Function definition | Binds pick_sources with arguments cameras: CameraList . | Defines the callable during module or class initialization; body runs on invocation. | pick_sources |
| 227 | """Colour: the head camera first; depth: the waist camera first; live streams before others.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 228 | usable = [c for c in cameras.cameras if not any(h in c.topic.lower() for h in OVERLAY_HINTS)] | Assignment / annotation | Updates usable from [c for c in cameras.cameras if not any((h in c.topic.lower() for h in OVERLAY_HINTS))]. | Evaluated in pick_sources; state changes may affect later calls. | usable |
| 229 | live = lambda c: c.state != CameraStreamState.LIVE  # noqa: E731 - False (live) sorts first | Assignment / annotation | Updates live from lambda c: c.state != CameraStreamState.LIVE. | Evaluated in pick_sources; state changes may affect later calls. | live |
| 230 | color = sorted((c for c in usable if c.kind == "color"), key=lambda c: (c.position != "head", live(c))) | Assignment / annotation | Updates color from sorted((c for c in usable if c.kind == 'color'), key=lambda c: (c.position != 'head', live(c))). | Evaluated in pick_sources; state changes may affect later calls. | color |
| 231 | depth = sorted((c for c in usable if c.kind == "depth"), key=lambda c: (c.position != "waist", c.position != "head", live(c))) | Assignment / annotation | Updates depth from sorted((c for c in usable if c.kind == 'depth'), key=lambda c: (c.position != 'waist', c.position != 'head', live(c))). | Evaluated in pick_sources; state changes may affect later calls. | depth |
| 232 | return (color[0] if color else None), (depth[0] if depth else None) | Return | Exits with (color[0] if color else None, depth[0] if depth else None). | Control and any result return to the caller. | Caller |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | def _frame_meta(frame: Any, blob: int) -&gt; dict[str, Any]: | Function definition | Binds _frame_meta with arguments frame: Any, blob: int . | Defines the callable during module or class initialization; body runs on invocation. | _frame_meta |
| 236 | return {"media": frame.media.value, "encoding": frame.encoding, "width": frame.width, "height": frame.height, | Return | Exits with {'media': frame.media.value, 'encoding': frame.encoding, 'width': frame.width, 'height': frame.height, 'step': frame.step, 'big_endian': frame.b…. | Control and any result return to the caller. | Caller |
| 237 | "step": frame.step, "big_endian": frame.big_endian, "blob": blob} | Statement / continuation | Contributes "step": frame.step, "big_endian": frame.big_endian, "blob": blob} to the surrounding expression, declaration or configuration. | Interpreted in _frame_meta; effects depend on adjacent lines. | Enclosing construct |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | class PerceptionRuntime: | Class definition | Binds PerceptionRuntime with bases object. | Class body is evaluated when the definition is reached. | PerceptionRuntime |
| 241 | def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: RuntimeConfig, | Function definition | Binds __init__ with arguments self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: RuntimeConfig, people: Optional[Callable[[], int]]=No… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 242 | people: Optional[Callable[[], int]] = None) -&gt; None: | Statement / continuation | Contributes people: Optional[Callable[[], int]] = None) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.__init__; effects depend on adjacent lines. | Enclosing construct |
| 243 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._registry |
| 244 | # Known people in the face database (read while Face Names is on). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 245 | self._people = people | Assignment / annotation | Updates self._people from people. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._people |
| 246 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._scope |
| 247 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._logs |
| 248 | self.config = config | Assignment / annotation | Updates self.config from config. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self.config |
| 249 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._lock |
| 250 | self._wake = threading.Event() | Assignment / annotation | Updates self._wake from threading.Event(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._wake |
| 251 | self._stop = threading.Event() | Assignment / annotation | Updates self._stop from threading.Event(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._stop |
| 252 | self._thread: Optional[threading.Thread] = None | Assignment / annotation | Updates self._thread from None. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._thread |
| 253 | # Robot whose functions are switched on, and which ones. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | self._robot_id: Optional[str] = None | Assignment / annotation | Updates self._robot_id from None. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._robot_id |
| 255 | self._enabled: set[str] = set() | Assignment / annotation | Updates self._enabled from set(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._enabled |
| 256 | self._version = 0 | Assignment / annotation | Updates self._version from 0. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._version |
| 257 | self._functions = {k: _Function() for k in FUNCTION_KEYS} | Assignment / annotation | Updates self._functions from {k: _Function() for k in FUNCTION_KEYS}. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._functions |
| 258 | self._worker_detail = "" | Assignment / annotation | Updates self._worker_detail from ''. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._worker_detail |
| 259 | self._worker_pid: Optional[int] = None | Assignment / annotation | Updates self._worker_pid from None. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._worker_pid |
| 260 | self._gallery_people: Optional[int] = None | Assignment / annotation | Updates self._gallery_people from None. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._gallery_people |
| 261 | self._sources = _Sources() | Assignment / annotation | Updates self._sources from _Sources(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._sources |
| 262 | self._results: Optional[PerceptionResults] = None | Assignment / annotation | Updates self._results from None. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._results |
| 263 | self._frames: deque[tuple[int, Optional[bytes], Optional[bytes]]] = deque(maxlen=KEPT_FRAMES) | Assignment / annotation | Updates self._frames from deque(maxlen=KEPT_FRAMES). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._frames |
| 264 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._seq |
| 265 | self._usage = _Usage() | Assignment / annotation | Updates self._usage from _Usage(). | Evaluated in PerceptionRuntime.__init__; state changes may affect later calls. | self._usage |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | # ---- API --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | def configure(self, robot_id: str, changes: dict[str, bool]) -&gt; PerceptionRuntimeStatus: | Function definition | Binds configure with arguments self, robot_id: str, changes: dict[str, bool] . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 270 | """Switches functions on / off for this robot (it must be the active robot).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 271 | adapter = self._scope.resolve(robot_id) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id). | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | adapter |
| 272 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | rid |
| 273 | active = self._registry.active().id | Assignment / annotation | Updates active from self._registry.active().id. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | active |
| 274 | if rid != active: | Conditional | Checks rid != active. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 275 | raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, | Exception | Raises ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH, f"Perception runs on the active robot's cameras only; {adapter.descriptor.name} is not the a…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 276 | f"Perception runs on the active robot's cameras only; {adapter.descriptor.name} is not the active robot", | Statement / continuation | Contributes f"Perception runs on the active robot's cameras only; {adapter.descriptor.name} is not the active robot", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.configure; effects depend on adjacent lines. | Enclosing construct |
| 277 | robot_id=rid, details={"active_robot_id": active}) | Statement / continuation | Contributes robot_id=rid, details={"active_robot_id": active}) to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.configure; effects depend on adjacent lines. | Enclosing construct |
| 278 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 279 | before = set(self._enabled) if self._robot_id == rid else set() | Assignment / annotation | Updates before from set(self._enabled) if self._robot_id == rid else set(). | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | before |
| 280 | after = (before \| {k for k, on in changes.items() if on}) - {k for k, on in changes.items() if not on} | Assignment / annotation | Updates after from (before \| {k for k, on in changes.items() if on}) - {k for k, on in changes.items() if not on}. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | after |
| 281 | if self._robot_id != rid: | Conditional | Checks self._robot_id != rid. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 282 | self._reset_locked() | Function or method call | Applies self._reset_locked to the configured arguments. | Runs when PerceptionRuntime.configure reaches the expression. | self._reset_locked |
| 283 | self._robot_id = rid if after else None | Assignment / annotation | Updates self._robot_id from rid if after else None. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._robot_id |
| 284 | self._enabled = after | Assignment / annotation | Updates self._enabled from after. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._enabled |
| 285 | for key in FUNCTION_KEYS: | Iteration | Binds key for members of FUNCTION_KEYS. | Repeats the enclosed operations in PerceptionRuntime.configure. | Loop body |
| 286 | if key not in after: | Conditional | Checks key not in after. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 287 | self._functions[key] = _Function() | Assignment / annotation | Updates self._functions[key] from _Function(). | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._functions[key] |
| 288 | elif key not in before: | Conditional | Checks key not in before. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 289 | self._functions[key] = _Function() | Assignment / annotation | Updates self._functions[key] from _Function(). | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._functions[key] |
| 290 | if not after: | Conditional | Checks not after. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 291 | self._results = None | Assignment / annotation | Updates self._results from None. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._results |
| 292 | self._frames.clear() | Function or method call | Applies self._frames.clear to the configured arguments. | Runs when PerceptionRuntime.configure reaches the expression. | self._frames.clear |
| 293 | self._version += 1 | Assignment / annotation | Updates self._version from 1. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | self._version |
| 294 | if after != before: | Conditional | Checks after != before. | Only the matching branch executes in PerceptionRuntime.configure. | Branch body |
| 295 | names = ", ".join(FUNCTION_LABELS[k] for k in FUNCTION_KEYS if k in after) or "none" | Assignment / annotation | Updates names from ', '.join((FUNCTION_LABELS[k] for k in FUNCTION_KEYS if k in after)) or 'none'. | Evaluated in PerceptionRuntime.configure; state changes may affect later calls. | names |
| 296 | self._logs.add(Severity.INFO, "perception", f"Perception functions on: {names}", robot_id=rid, category="perception", | Function or method call | Applies self._logs.add to Severity.INFO, 'perception', f'Perception functions on: {names}'. | Runs when PerceptionRuntime.configure reaches the expression. | self._logs.add |
| 297 | code="perception_functions", details={"on": sorted(after), "off": sorted(set(FUNCTION_KEYS) - after)}) | Function or method call | Applies sorted to after. | Runs when PerceptionRuntime.configure reaches the expression. | sorted |
| 298 | self._ensure_thread() | Function or method call | Applies self._ensure_thread to the configured arguments. | Runs when PerceptionRuntime.configure reaches the expression. | self._ensure_thread |
| 299 | self._wake.set() | Function or method call | Applies self._wake.set to the configured arguments. | Runs when PerceptionRuntime.configure reaches the expression. | self._wake.set |
| 300 | return self.status(rid) | Return | Exits with self.status(rid). | Control and any result return to the caller. | Caller |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | def status(self, robot_id: str) -&gt; PerceptionRuntimeStatus: | Function definition | Binds status with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 303 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | adapter |
| 304 | rid = adapter.robot_id | Assignment / annotation | Updates rid from adapter.robot_id. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | rid |
| 305 | active = rid == self._registry.active().id | Assignment / annotation | Updates active from rid == self._registry.active().id. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | active |
| 306 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | now |
| 307 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 308 | mine = self._robot_id == rid | Assignment / annotation | Updates mine from self._robot_id == rid. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | mine |
| 309 | enabled = set(self._enabled) if mine else set() | Assignment / annotation | Updates enabled from set(self._enabled) if mine else set(). | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | enabled |
| 310 | sources = self._sources if mine else _Sources() | Assignment / annotation | Updates sources from self._sources if mine else _Sources(). | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | sources |
| 311 | functions = [self._function_status(k, k in enabled, sources, now) for k in FUNCTION_KEYS] | Assignment / annotation | Updates functions from [self._function_status(k, k in enabled, sources, now) for k in FUNCTION_KEYS]. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | functions |
| 312 | results = self._results if mine else None | Assignment / annotation | Updates results from self._results if mine else None. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | results |
| 313 | usage = self._usage | Assignment / annotation | Updates usage from self._usage. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | usage |
| 314 | running = mine and self._worker_pid is not None | Assignment / annotation | Updates running from mine and self._worker_pid is not None. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | running |
| 315 | fps = None | Assignment / annotation | Updates fps from None. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | fps |
| 316 | if mine and usage.history: | Conditional | Checks mine and usage.history. | Only the matching branch executes in PerceptionRuntime.status. | Branch body |
| 317 | recent = [t for t in usage.history if now - t &lt;= FPS_WINDOW_S] | Assignment / annotation | Updates recent from [t for t in usage.history if now - t &lt;= FPS_WINDOW_S]. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | recent |
| 318 | fps = round(len(recent) / FPS_WINDOW_S, 1) if recent else 0.0 | Assignment / annotation | Updates fps from round(len(recent) / FPS_WINDOW_S, 1) if recent else 0.0. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | fps |
| 319 | worker = WorkerStatus( | Assignment / annotation | Updates worker from WorkerStatus(running=running, pid=self._worker_pid if running else None, cpu_percent=usage.cpu_percent if running else None, rss_mb=usage.rss_mb if running els…. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | worker |
| 320 | running=running, pid=self._worker_pid if running else None, | Statement / continuation | Contributes running=running, pid=self._worker_pid if running else None, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 321 | cpu_percent=usage.cpu_percent if running else None, rss_mb=usage.rss_mb if running else None, | Statement / continuation | Contributes cpu_percent=usage.cpu_percent if running else None, rss_mb=usage.rss_mb if running else None, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 322 | threads=self.config.threads, | Statement / continuation | Contributes threads=self.config.threads, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 323 | detail=self._worker_detail if mine else "No perception function is on: the worker is not running", | Statement / continuation | Contributes detail=self._worker_detail if mine else "No perception function is on: the worker is not running", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 324 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 | gallery = self._gallery_people if mine else None | Assignment / annotation | Updates gallery from self._gallery_people if mine else None. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | gallery |
| 326 | faces_on = "faces" in enabled | Assignment / annotation | Updates faces_on from 'faces' in enabled. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | faces_on |
| 327 | if faces_on and self._people is not None: | Conditional | Checks faces_on and self._people is not None. | Only the matching branch executes in PerceptionRuntime.status. | Branch body |
| 328 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 329 | gallery = self._people() | Assignment / annotation | Updates gallery from self._people(). | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | gallery |
| 330 | except Exception:  # the database is the worker's to create; a read failure is not fatal here | Statement / continuation | Contributes except Exception: # the database is the worker's to create; a read failure is not fatal here to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 331 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | if not active: | Conditional | Checks not active. | Only the matching branch executes in PerceptionRuntime.status. | Branch body |
| 333 | detail = f"{adapter.descriptor.name} is not the active robot: perception runs on the active robot's cameras only" | Assignment / annotation | Updates detail from f"{adapter.descriptor.name} is not the active robot: perception runs on the active robot's cameras only". | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | detail |
| 334 | elif not enabled: | Conditional | Checks not enabled. | Only the matching branch executes in PerceptionRuntime.status. | Branch body |
| 335 | detail = "Every perception function is off: nothing runs" | Assignment / annotation | Updates detail from 'Every perception function is off: nothing runs'. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | detail |
| 336 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 337 | detail = f"{len(enabled)} of {len(FUNCTION_KEYS)} perception functions on" | Assignment / annotation | Updates detail from f'{len(enabled)} of {len(FUNCTION_KEYS)} perception functions on'. | Evaluated in PerceptionRuntime.status; state changes may affect later calls. | detail |
| 338 | return PerceptionRuntimeStatus( | Return | Exits with PerceptionRuntimeStatus(robot_id=rid, server_time=time.time() * 1000.0, active=active, detail=detail, functions=functions, worker=worker, color_…. | Control and any result return to the caller. | Caller |
| 339 | robot_id=rid, server_time=time.time() * 1000.0, active=active, detail=detail, functions=functions, worker=worker, | Function or method call | Applies time.time to the configured arguments. | Runs when PerceptionRuntime.status reaches the expression. | time.time |
| 340 | color_source=_use(sources.color), depth_source=_use(sources.depth), results=results, fps=fps, | Function or method call | Applies _use to sources.color. | Runs when PerceptionRuntime.status reaches the expression. | _use |
| 341 | faces_dir=self.config.faces_dir, gallery_people=gallery, zones=ZONES, | Statement / continuation | Contributes faces_dir=self.config.faces_dir, gallery_people=gallery, zones=ZONES, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime.status; effects depend on adjacent lines. | Enclosing construct |
| 342 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | def worker_cpu_percent(self) -&gt; Optional[float]: | Function definition | Binds worker_cpu_percent with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | worker_cpu_percent |
| 345 | """The perception worker's CPU share (100 = one core), None when it is not running.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 346 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 347 | return self._usage.cpu_percent if self._worker_pid is not None else None | Return | Exits with self._usage.cpu_percent if self._worker_pid is not None else None. | Control and any result return to the caller. | Caller |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | def frame(self, robot_id: str, which: str, seq: Optional[int]) -&gt; Optional[tuple[int, bytes]]: | Function definition | Binds frame with arguments self, robot_id: str, which: str, seq: Optional[int] . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 350 | rid = self._scope.resolve(robot_id, allow_active=True).robot_id | Assignment / annotation | Updates rid from self._scope.resolve(robot_id, allow_active=True).robot_id. | Evaluated in PerceptionRuntime.frame; state changes may affect later calls. | rid |
| 351 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 352 | if self._robot_id != rid: | Conditional | Checks self._robot_id != rid. | Only the matching branch executes in PerceptionRuntime.frame. | Branch body |
| 353 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 354 | for n, color, depth in reversed(self._frames): | Iteration | Binds (n, color, depth) for members of reversed(self._frames). | Repeats the enclosed operations in PerceptionRuntime.frame. | Loop body |
| 355 | if seq is None or n == seq: | Conditional | Checks seq is None or n == seq. | Only the matching branch executes in PerceptionRuntime.frame. | Branch body |
| 356 | data = color if which == "color" else depth | Assignment / annotation | Updates data from color if which == 'color' else depth. | Evaluated in PerceptionRuntime.frame; state changes may affect later calls. | data |
| 357 | return (n, data) if data is not None else None | Return | Exits with (n, data) if data is not None else None. | Control and any result return to the caller. | Caller |
| 358 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | def shutdown(self) -&gt; None: | Function definition | Binds shutdown with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | shutdown |
| 361 | self._stop.set() | Function or method call | Applies self._stop.set to the configured arguments. | Runs when PerceptionRuntime.shutdown reaches the expression. | self._stop.set |
| 362 | self._wake.set() | Function or method call | Applies self._wake.set to the configured arguments. | Runs when PerceptionRuntime.shutdown reaches the expression. | self._wake.set |
| 363 | if self._thread is not None: | Conditional | Checks self._thread is not None. | Only the matching branch executes in PerceptionRuntime.shutdown. | Branch body |
| 364 | self._thread.join(timeout=10) | Function or method call | Applies self._thread.join to the configured arguments. | Runs when PerceptionRuntime.shutdown reaches the expression. | self._thread.join |
| 365 | self._thread = None | Assignment / annotation | Updates self._thread from None. | Evaluated in PerceptionRuntime.shutdown; state changes may affect later calls. | self._thread |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | # ---- state ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | def _reset_locked(self) -&gt; None: | Function definition | Binds _reset_locked with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _reset_locked |
| 370 | self._functions = {k: _Function() for k in FUNCTION_KEYS} | Assignment / annotation | Updates self._functions from {k: _Function() for k in FUNCTION_KEYS}. | Evaluated in PerceptionRuntime._reset_locked; state changes may affect later calls. | self._functions |
| 371 | self._results = None | Assignment / annotation | Updates self._results from None. | Evaluated in PerceptionRuntime._reset_locked; state changes may affect later calls. | self._results |
| 372 | self._frames.clear() | Function or method call | Applies self._frames.clear to the configured arguments. | Runs when PerceptionRuntime._reset_locked reaches the expression. | self._frames.clear |
| 373 | self._sources = _Sources() | Assignment / annotation | Updates self._sources from _Sources(). | Evaluated in PerceptionRuntime._reset_locked; state changes may affect later calls. | self._sources |
| 374 | self._gallery_people = None | Assignment / annotation | Updates self._gallery_people from None. | Evaluated in PerceptionRuntime._reset_locked; state changes may affect later calls. | self._gallery_people |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | def _function_status(self, key: str, enabled: bool, sources: _Sources, now: float) -&gt; PerceptionFunctionStatus: | Function definition | Binds _function_status with arguments self, key: str, enabled: bool, sources: _Sources, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _function_status |
| 377 | fn = self._functions[key] | Assignment / annotation | Updates fn from self._functions[key]. | Evaluated in PerceptionRuntime._function_status; state changes may affect later calls. | fn |
| 378 | base = dict(key=key, label=FUNCTION_LABELS[key], enabled=enabled, model=fn.model if enabled else None, | Assignment / annotation | Updates base from dict(key=key, label=FUNCTION_LABELS[key], enabled=enabled, model=fn.model if enabled else None, last_ms=fn.last_ms if enabled else None, avg_ms=fn.avg_ms if en…. | Evaluated in PerceptionRuntime._function_status; state changes may affect later calls. | base |
| 379 | last_ms=fn.last_ms if enabled else None, avg_ms=fn.avg_ms if enabled else None) | Statement / continuation | Contributes last_ms=fn.last_ms if enabled else None, avg_ms=fn.avg_ms if enabled else None) to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._function_status; effects depend on adjacent lines. | Enclosing construct |
| 380 | source = sources.depth if key == "obstacles" else sources.color | Assignment / annotation | Updates source from sources.depth if key == 'obstacles' else sources.color. | Evaluated in PerceptionRuntime._function_status; state changes may affect later calls. | source |
| 381 | if not enabled: | Conditional | Checks not enabled. | Only the matching branch executes in PerceptionRuntime._function_status. | Branch body |
| 382 | return PerceptionFunctionStatus(**base, state=FunctionState.OFF, detail="Off: not loaded and not run") | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.OFF, detail='Off: not loaded and not run'). | Control and any result return to the caller. | Caller |
| 383 | if fn.error: | Conditional | Checks fn.error. | Only the matching branch executes in PerceptionRuntime._function_status. | Branch body |
| 384 | return PerceptionFunctionStatus(**base, state=FunctionState.ERROR, detail=fn.error) | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.ERROR, detail=fn.error). | Control and any result return to the caller. | Caller |
| 385 | if not fn.loaded: | Conditional | Checks not fn.loaded. | Only the matching branch executes in PerceptionRuntime._function_status. | Branch body |
| 386 | return PerceptionFunctionStatus(**base, state=FunctionState.STARTING, detail=self._worker_detail or "Loading the model…") | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.STARTING, detail=self._worker_detail or 'Loading the model…'). | Control and any result return to the caller. | Caller |
| 387 | if source is None: | Conditional | Checks source is None. | Only the matching branch executes in PerceptionRuntime._function_status. | Branch body |
| 388 | what = "depth camera stream: obstacles need a depth image" if key == "obstacles" else "colour camera stream" | Assignment / annotation | Updates what from 'depth camera stream: obstacles need a depth image' if key == 'obstacles' else 'colour camera stream'. | Evaluated in PerceptionRuntime._function_status; state changes may affect later calls. | what |
| 389 | return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=sources.detail or f"No {what}") | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=sources.detail or f'No {what}'). | Control and any result return to the caller. | Caller |
| 390 | if fn.last_run is not None and now - fn.last_run &lt;= RUNNING_WINDOW_S: | Conditional | Checks fn.last_run is not None and now - fn.last_run &lt;= RUNNING_WINDOW_S. | Only the matching branch executes in PerceptionRuntime._function_status. | Branch body |
| 391 | return PerceptionFunctionStatus(**base, state=FunctionState.RUNNING, detail=f"Running on {source.topic}") | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.RUNNING, detail=f'Running on {source.topic}'). | Control and any result return to the caller. | Caller |
| 392 | return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=f"Waiting for frames on {source.topic}") | Return | Exits with PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=f'Waiting for frames on {source.topic}'). | Control and any result return to the caller. | Caller |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | # ---- driver thread ----------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | def _ensure_thread(self) -&gt; None: | Function definition | Binds _ensure_thread with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _ensure_thread |
| 397 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 398 | if self._thread is None or not self._thread.is_alive(): | Conditional | Checks self._thread is None or not self._thread.is_alive(). | Only the matching branch executes in PerceptionRuntime._ensure_thread. | Branch body |
| 399 | self._stop.clear() | Function or method call | Applies self._stop.clear to the configured arguments. | Runs when PerceptionRuntime._ensure_thread reaches the expression. | self._stop.clear |
| 400 | self._thread = threading.Thread(target=self._drive, name="perception-runtime", daemon=True) | Assignment / annotation | Updates self._thread from threading.Thread(target=self._drive, name='perception-runtime', daemon=True). | Evaluated in PerceptionRuntime._ensure_thread; state changes may affect later calls. | self._thread |
| 401 | self._thread.start() | Function or method call | Applies self._thread.start to the configured arguments. | Runs when PerceptionRuntime._ensure_thread reaches the expression. | self._thread.start |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | def _drive(self) -&gt; None: | Function definition | Binds _drive with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _drive |
| 404 | worker: Optional[Worker] = None | Assignment / annotation | Updates worker from None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | worker |
| 405 | applied = -1 | Assignment / annotation | Updates applied from -1. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | applied |
| 406 | last_seqs: tuple[Optional[int], Optional[int]] = (None, None) | Assignment / annotation | Updates last_seqs from (None, None). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | last_seqs |
| 407 | last_process = 0.0 | Assignment / annotation | Updates last_process from 0.0. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | last_process |
| 408 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 409 | while not self._stop.is_set(): | Conditional loop | Repeats while not self._stop.is_set() is true. | Runs until the guard changes or control exits. | Loop body |
| 410 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 411 | rid, enabled, version = self._robot_id, set(self._enabled), self._version | Assignment / annotation | Updates (rid, enabled, version) from (self._robot_id, set(self._enabled), self._version). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (rid, enabled, version) |
| 412 | if rid is not None and rid != self._registry.active().id: | Conditional | Checks rid is not None and rid != self._registry.active().id. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 413 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 414 | if self._robot_id == rid: | Conditional | Checks self._robot_id == rid. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 415 | self._robot_id, self._enabled = None, set() | Assignment / annotation | Updates (self._robot_id, self._enabled) from (None, set()). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (self._robot_id, self._enabled) |
| 416 | self._reset_locked() | Function or method call | Applies self._reset_locked to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | self._reset_locked |
| 417 | self._version += 1 | Assignment / annotation | Updates self._version from 1. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | self._version |
| 418 | self._logs.add(Severity.INFO, "perception", "Active robot changed: every perception function switched off", | Function or method call | Applies self._logs.add to Severity.INFO, 'perception', 'Active robot changed: every perception function switched off'. | Runs when PerceptionRuntime._drive reaches the expression. | self._logs.add |
| 419 | robot_id=rid, category="perception", code="perception_functions") | Statement / continuation | Contributes robot_id=rid, category="perception", code="perception_functions") to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 420 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 421 | if not enabled or rid is None: | Conditional | Checks not enabled or rid is None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 422 | if worker is not None: | Conditional | Checks worker is not None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 423 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 424 | worker, applied = None, -1 | Assignment / annotation | Updates (worker, applied) from (None, -1). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (worker, applied) |
| 425 | self._set_worker(None, "") | Function or method call | Applies self._set_worker to None, ''. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 426 | self._wake.wait(1.0) | Function or method call | Applies self._wake.wait to 1.0. | Runs when PerceptionRuntime._drive reaches the expression. | self._wake.wait |
| 427 | self._wake.clear() | Function or method call | Applies self._wake.clear to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | self._wake.clear |
| 428 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 429 | if worker is None or not worker.alive(): | Conditional | Checks worker is None or not worker.alive(). | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 430 | if worker is not None: | Conditional | Checks worker is not None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 431 | self._fail_all(worker.exit_reason()) | Function or method call | Applies self._fail_all to worker.exit_reason(). | Runs when PerceptionRuntime._drive reaches the expression. | self._fail_all |
| 432 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 433 | worker, applied = Worker(self.config), -1 | Assignment / annotation | Updates (worker, applied) from (Worker(self.config), -1). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (worker, applied) |
| 434 | self._set_worker(None, "Starting the perception worker…") | Function or method call | Applies self._set_worker to None, 'Starting the perception worker…'. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 435 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 436 | worker.start() | Function or method call | Applies worker.start to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.start |
| 437 | except (WorkerError, OSError) as exc: | Statement / continuation | Contributes except (WorkerError, OSError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 438 | self._fail_all(f"The perception worker could not start: {exc}") | Function or method call | Applies self._fail_all to f'The perception worker could not start: {exc}'. | Runs when PerceptionRuntime._drive reaches the expression. | self._fail_all |
| 439 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 440 | worker = None | Assignment / annotation | Updates worker from None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | worker |
| 441 | self._wait_for_change(version, 10.0) | Function or method call | Applies self._wait_for_change to version, 10.0. | Runs when PerceptionRuntime._drive reaches the expression. | self._wait_for_change |
| 442 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 443 | self._set_worker(worker.pid, "") | Function or method call | Applies self._set_worker to worker.pid, ''. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 444 | if version != applied: | Conditional | Checks version != applied. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 445 | self._set_worker(worker.pid, "Loading models…") | Function or method call | Applies self._set_worker to worker.pid, 'Loading models…'. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 446 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 447 | reply, _ = worker.call(self._configure_header(enabled), [], CONFIGURE_TIMEOUT_S) | Assignment / annotation | Updates (reply, _) from worker.call(self._configure_header(enabled), [], CONFIGURE_TIMEOUT_S). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (reply, _) |
| 448 | except WorkerError as exc: | Statement / continuation | Contributes except WorkerError as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 449 | self._fail_all(str(exc)) | Function or method call | Applies self._fail_all to str(exc). | Runs when PerceptionRuntime._drive reaches the expression. | self._fail_all |
| 450 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 451 | worker = None | Assignment / annotation | Updates worker from None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | worker |
| 452 | self._wait_for_change(version, 10.0) | Function or method call | Applies self._wait_for_change to version, 10.0. | Runs when PerceptionRuntime._drive reaches the expression. | self._wait_for_change |
| 453 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 454 | self._apply_configured(version, reply) | Function or method call | Applies self._apply_configured to version, reply. | Runs when PerceptionRuntime._drive reaches the expression. | self._apply_configured |
| 455 | applied = version | Assignment / annotation | Updates applied from version. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | applied |
| 456 | self._set_worker(worker.pid, "") | Function or method call | Applies self._set_worker to worker.pid, ''. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 457 | self._sample_usage(worker.pid) | Function or method call | Applies self._sample_usage to worker.pid. | Runs when PerceptionRuntime._drive reaches the expression. | self._sample_usage |
| 458 | adapter = self._registry.adapter(rid) | Assignment / annotation | Updates adapter from self._registry.adapter(rid). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | adapter |
| 459 | if adapter is None: | Conditional | Checks adapter is None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 460 | self._wake.wait(1.0) | Function or method call | Applies self._wake.wait to 1.0. | Runs when PerceptionRuntime._drive reaches the expression. | self._wake.wait |
| 461 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 462 | color, depth = self._pick(adapter, enabled) | Assignment / annotation | Updates (color, depth) from self._pick(adapter, enabled). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (color, depth) |
| 463 | needs_color = bool(enabled & COLOR_FUNCTIONS) | Assignment / annotation | Updates needs_color from bool(enabled & COLOR_FUNCTIONS). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | needs_color |
| 464 | cframe = adapter.camera_frame(color.key) if color is not None and needs_color else None | Assignment / annotation | Updates cframe from adapter.camera_frame(color.key) if color is not None and needs_color else None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | cframe |
| 465 | dframe = adapter.camera_frame(depth.key) if depth is not None and "obstacles" in enabled else None | Assignment / annotation | Updates dframe from adapter.camera_frame(depth.key) if depth is not None and 'obstacles' in enabled else None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | dframe |
| 466 | primary = cframe if needs_color else dframe | Assignment / annotation | Updates primary from cframe if needs_color else dframe. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | primary |
| 467 | seqs = (cframe.seq if cframe else None, dframe.seq if dframe else None) | Assignment / annotation | Updates seqs from (cframe.seq if cframe else None, dframe.seq if dframe else None). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | seqs |
| 468 | wait = 1.0 / self.config.max_hz - (time.monotonic() - last_process) | Assignment / annotation | Updates wait from 1.0 / self.config.max_hz - (time.monotonic() - last_process). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | wait |
| 469 | if primary is None or seqs == last_seqs or wait &gt; 0: | Conditional | Checks primary is None or seqs == last_seqs or wait &gt; 0. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 470 | self._wake.wait(max(0.02, wait)) | Function or method call | Applies self._wake.wait to max(0.02, wait). | Runs when PerceptionRuntime._drive reaches the expression. | self._wake.wait |
| 471 | self._wake.clear() | Function or method call | Applies self._wake.clear to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | self._wake.clear |
| 472 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 473 | header: dict[str, Any] = {"op": "process", "seq": self._seq + 1, "color": None, "depth": None} | Assignment / annotation | Updates header from {'op': 'process', 'seq': self._seq + 1, 'color': None, 'depth': None}. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | header |
| 474 | blobs: list[bytes] = [] | Assignment / annotation | Updates blobs from []. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | blobs |
| 475 | for name, frame in (("color", cframe), ("depth", dframe)): | Iteration | Binds (name, frame) for members of (('color', cframe), ('depth', dframe)). | Repeats the enclosed operations in PerceptionRuntime._drive. | Loop body |
| 476 | if frame is not None: | Conditional | Checks frame is not None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 477 | header[name] = _frame_meta(frame, len(blobs)) | Assignment / annotation | Updates header[name] from _frame_meta(frame, len(blobs)). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | header[name] |
| 478 | blobs.append(frame.data) | Function or method call | Applies blobs.append to frame.data. | Runs when PerceptionRuntime._drive reaches the expression. | blobs.append |
| 479 | started = time.monotonic() | Assignment / annotation | Updates started from time.monotonic(). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | started |
| 480 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 481 | reply, out = worker.call(header, blobs, PROCESS_TIMEOUT_S) | Assignment / annotation | Updates (reply, out) from worker.call(header, blobs, PROCESS_TIMEOUT_S). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (reply, out) |
| 482 | except WorkerError as exc: | Statement / continuation | Contributes except WorkerError as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 483 | self._fail_all(str(exc)) | Function or method call | Applies self._fail_all to str(exc). | Runs when PerceptionRuntime._drive reaches the expression. | self._fail_all |
| 484 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 485 | worker = None | Assignment / annotation | Updates worker from None. | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | worker |
| 486 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 487 | last_seqs, last_process = seqs, time.monotonic() | Assignment / annotation | Updates (last_seqs, last_process) from (seqs, time.monotonic()). | Evaluated in PerceptionRuntime._drive; state changes may affect later calls. | (last_seqs, last_process) |
| 488 | self._store(rid, version, reply, out, cframe, dframe, color, depth, (last_process - started) * 1000.0) | Function or method call | Applies self._store to rid, version, reply, out, cframe, dframe, color, depth, (last_process - started) * 1000.0. | Runs when PerceptionRuntime._drive reaches the expression. | self._store |
| 489 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._drive; effects depend on adjacent lines. | Enclosing construct |
| 490 | if worker is not None: | Conditional | Checks worker is not None. | Only the matching branch executes in PerceptionRuntime._drive. | Branch body |
| 491 | worker.stop() | Function or method call | Applies worker.stop to the configured arguments. | Runs when PerceptionRuntime._drive reaches the expression. | worker.stop |
| 492 | self._set_worker(None, "") | Function or method call | Applies self._set_worker to None, ''. | Runs when PerceptionRuntime._drive reaches the expression. | self._set_worker |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | def _wait_for_change(self, version: int, timeout: float) -&gt; None: | Function definition | Binds _wait_for_change with arguments self, version: int, timeout: float . | Defines the callable during module or class initialization; body runs on invocation. | _wait_for_change |
| 495 | deadline = time.monotonic() + timeout | Assignment / annotation | Updates deadline from time.monotonic() + timeout. | Evaluated in PerceptionRuntime._wait_for_change; state changes may affect later calls. | deadline |
| 496 | while not self._stop.is_set() and time.monotonic() &lt; deadline: | Conditional loop | Repeats while not self._stop.is_set() and time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 497 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 498 | if self._version != version: | Conditional | Checks self._version != version. | Only the matching branch executes in PerceptionRuntime._wait_for_change. | Branch body |
| 499 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 500 | self._wake.wait(0.5) | Function or method call | Applies self._wake.wait to 0.5. | Runs when PerceptionRuntime._wait_for_change reaches the expression. | self._wake.wait |
| 501 | self._wake.clear() | Function or method call | Applies self._wake.clear to the configured arguments. | Runs when PerceptionRuntime._wait_for_change reaches the expression. | self._wake.clear |
| 502 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 503 | def _configure_header(self, enabled: set[str]) -&gt; dict[str, Any]: | Function definition | Binds _configure_header with arguments self, enabled: set[str] . | Defines the callable during module or class initialization; body runs on invocation. | _configure_header |
| 504 | return {"op": "configure", "functions": [k for k in FUNCTION_KEYS if k in enabled], "model_dirs": self.config.model_dirs, | Return | Exits with {'op': 'configure', 'functions': [k for k in FUNCTION_KEYS if k in enabled], 'model_dirs': self.config.model_dirs, 'faces_dir': self.config.face…. | Control and any result return to the caller. | Caller |
| 505 | "faces_dir": self.config.faces_dir, "faces_db": self.config.faces_db, "face_match": self.config.face_match, "confidence": self.config.confidence, "image_size": self.config.image_size, | Statement / continuation | Contributes "faces_dir": self.config.faces_dir, "faces_db": self.config.faces_db, "face_match": self.config.face_match, "confidence": self.config.confidence, "im… to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._configure_header; effects depend on adjacent lines. | Enclosing construct |
| 506 | "zones": ZONES.model_dump()} | Function or method call | Applies ZONES.model_dump to the configured arguments. | Runs when PerceptionRuntime._configure_header reaches the expression. | ZONES.model_dump |
| 507 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 508 | def _pick(self, adapter: Any, enabled: set[str]) -&gt; tuple[Optional[CameraStream], Optional[CameraStream]]: | Function definition | Binds _pick with arguments self, adapter: Any, enabled: set[str] . | Defines the callable during module or class initialization; body runs on invocation. | _pick |
| 509 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in PerceptionRuntime._pick; state changes may affect later calls. | now |
| 510 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 511 | sources = self._sources | Assignment / annotation | Updates sources from self._sources. | Evaluated in PerceptionRuntime._pick; state changes may affect later calls. | sources |
| 512 | if now - sources.picked_at &lt; 1.0: | Conditional | Checks now - sources.picked_at &lt; 1.0. | Only the matching branch executes in PerceptionRuntime._pick. | Branch body |
| 513 | return sources.color, sources.depth | Return | Exits with (sources.color, sources.depth). | Control and any result return to the caller. | Caller |
| 514 | cameras = adapter.camera_streams() | Assignment / annotation | Updates cameras from adapter.camera_streams(). | Evaluated in PerceptionRuntime._pick; state changes may affect later calls. | cameras |
| 515 | color, depth = pick_sources(cameras) | Assignment / annotation | Updates (color, depth) from pick_sources(cameras). | Evaluated in PerceptionRuntime._pick; state changes may affect later calls. | (color, depth) |
| 516 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 517 | self._sources = _Sources(color=color, depth=depth, detail="" if cameras.available else cameras.detail, picked_at=now) | Assignment / annotation | Updates self._sources from _Sources(color=color, depth=depth, detail='' if cameras.available else cameras.detail, picked_at=now). | Evaluated in PerceptionRuntime._pick; state changes may affect later calls. | self._sources |
| 518 | return color, depth | Return | Exits with (color, depth). | Control and any result return to the caller. | Caller |
| 519 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 520 | def _set_worker(self, pid: Optional[int], detail: str) -&gt; None: | Function definition | Binds _set_worker with arguments self, pid: Optional[int], detail: str . | Defines the callable during module or class initialization; body runs on invocation. | _set_worker |
| 521 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 522 | self._worker_pid = pid | Assignment / annotation | Updates self._worker_pid from pid. | Evaluated in PerceptionRuntime._set_worker; state changes may affect later calls. | self._worker_pid |
| 523 | self._worker_detail = detail | Assignment / annotation | Updates self._worker_detail from detail. | Evaluated in PerceptionRuntime._set_worker; state changes may affect later calls. | self._worker_detail |
| 524 | if pid is None: | Conditional | Checks pid is None. | Only the matching branch executes in PerceptionRuntime._set_worker. | Branch body |
| 525 | self._usage = _Usage() | Assignment / annotation | Updates self._usage from _Usage(). | Evaluated in PerceptionRuntime._set_worker; state changes may affect later calls. | self._usage |
| 526 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 527 | def _fail_all(self, reason: str) -&gt; None: | Function definition | Binds _fail_all with arguments self, reason: str . | Defines the callable during module or class initialization; body runs on invocation. | _fail_all |
| 528 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 529 | for key in self._enabled: | Iteration | Binds key for members of self._enabled. | Repeats the enclosed operations in PerceptionRuntime._fail_all. | Loop body |
| 530 | self._functions[key].error = reason | Assignment / annotation | Updates self._functions[key].error from reason. | Evaluated in PerceptionRuntime._fail_all; state changes may affect later calls. | self._functions[key].error |
| 531 | self._functions[key].loaded = False | Assignment / annotation | Updates self._functions[key].loaded from False. | Evaluated in PerceptionRuntime._fail_all; state changes may affect later calls. | self._functions[key].loaded |
| 532 | self._logs.add(Severity.ERROR, "perception", reason, robot_id=self._robot_id, category="perception", code="perception_worker") | Function or method call | Applies self._logs.add to Severity.ERROR, 'perception', reason. | Runs when PerceptionRuntime._fail_all reaches the expression. | self._logs.add |
| 533 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 534 | def _apply_configured(self, version: int, reply: dict[str, Any]) -&gt; None: | Function definition | Binds _apply_configured with arguments self, version: int, reply: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _apply_configured |
| 535 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 536 | if self._version != version: | Conditional | Checks self._version != version. | Only the matching branch executes in PerceptionRuntime._apply_configured. | Branch body |
| 537 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 538 | for key, info in reply.get("functions", {}).items(): | Iteration | Binds (key, info) for members of reply.get('functions', {}).items(). | Repeats the enclosed operations in PerceptionRuntime._apply_configured. | Loop body |
| 539 | if key in self._functions and key in self._enabled: | Conditional | Checks key in self._functions and key in self._enabled. | Only the matching branch executes in PerceptionRuntime._apply_configured. | Branch body |
| 540 | fn = self._functions[key] | Assignment / annotation | Updates fn from self._functions[key]. | Evaluated in PerceptionRuntime._apply_configured; state changes may affect later calls. | fn |
| 541 | fn.loaded, fn.error, fn.model = bool(info.get("loaded")), info.get("error"), info.get("model") | Assignment / annotation | Updates (fn.loaded, fn.error, fn.model) from (bool(info.get('loaded')), info.get('error'), info.get('model')). | Evaluated in PerceptionRuntime._apply_configured; state changes may affect later calls. | (fn.loaded, fn.error, fn.model) |
| 542 | self._gallery_people = reply.get("gallery_people") | Assignment / annotation | Updates self._gallery_people from reply.get('gallery_people'). | Evaluated in PerceptionRuntime._apply_configured; state changes may affect later calls. | self._gallery_people |
| 543 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 544 | def _store(self, rid: str, version: int, reply: dict[str, Any], out: list[bytes], cframe: Any, dframe: Any, | Function definition | Binds _store with arguments self, rid: str, version: int, reply: dict[str, Any], out: list[bytes], cframe: Any, dframe: Any, color: Optional[CameraStream], d… . | Defines the callable during module or class initialization; body runs on invocation. | _store |
| 545 | color: Optional[CameraStream], depth: Optional[CameraStream], total_ms: float) -&gt; None: | Statement / continuation | Contributes color: Optional[CameraStream], depth: Optional[CameraStream], total_ms: float) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._store; effects depend on adjacent lines. | Enclosing construct |
| 546 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | now |
| 547 | errors: dict[str, str] = reply.get("errors", {}) | Assignment / annotation | Updates errors from reply.get('errors', {}). | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | errors |
| 548 | timings: dict[str, float] = reply.get("timings_ms", {}) | Assignment / annotation | Updates timings from reply.get('timings_ms', {}). | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | timings |
| 549 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 550 | if self._version != version or self._robot_id != rid: | Conditional | Checks self._version != version or self._robot_id != rid. | Only the matching branch executes in PerceptionRuntime._store. | Branch body |
| 551 | return  # switched while this frame was processed: drop it | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 552 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | self._seq |
| 553 | seq = self._seq | Assignment / annotation | Updates seq from self._seq. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | seq |
| 554 | prefix = f"/api/robots/{rid}/perception/runtime/frames" | Assignment / annotation | Updates prefix from f'/api/robots/{rid}/perception/runtime/frames'. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | prefix |
| 555 | cjpeg = out[reply["color_blob"]] if "color_blob" in reply else None | Assignment / annotation | Updates cjpeg from out[reply['color_blob']] if 'color_blob' in reply else None. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | cjpeg |
| 556 | djpeg = out[reply["depth_blob"]] if "depth_blob" in reply else None | Assignment / annotation | Updates djpeg from out[reply['depth_blob']] if 'depth_blob' in reply else None. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | djpeg |
| 557 | self._frames.append((seq, cjpeg, djpeg)) | Function or method call | Applies self._frames.append to (seq, cjpeg, djpeg). | Runs when PerceptionRuntime._store reaches the expression. | self._frames.append |
| 558 | for key in self._enabled: | Iteration | Binds key for members of self._enabled. | Repeats the enclosed operations in PerceptionRuntime._store. | Loop body |
| 559 | fn = self._functions[key] | Assignment / annotation | Updates fn from self._functions[key]. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn |
| 560 | if key in errors: | Conditional | Checks key in errors. | Only the matching branch executes in PerceptionRuntime._store. | Branch body |
| 561 | fn.error = errors[key] | Assignment / annotation | Updates fn.error from errors[key]. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn.error |
| 562 | elif key in reply: | Conditional | Checks key in reply. | Only the matching branch executes in PerceptionRuntime._store. | Branch body |
| 563 | fn.error = None | Assignment / annotation | Updates fn.error from None. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn.error |
| 564 | fn.last_run = now | Assignment / annotation | Updates fn.last_run from now. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn.last_run |
| 565 | if key in timings: | Conditional | Checks key in timings. | Only the matching branch executes in PerceptionRuntime._store. | Branch body |
| 566 | fn.last_ms = timings[key] | Assignment / annotation | Updates fn.last_ms from timings[key]. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn.last_ms |
| 567 | fn.avg_ms = timings[key] if fn.avg_ms is None else round(0.8 * fn.avg_ms + 0.2 * timings[key], 1) | Assignment / annotation | Updates fn.avg_ms from timings[key] if fn.avg_ms is None else round(0.8 * fn.avg_ms + 0.2 * timings[key], 1). | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | fn.avg_ms |
| 568 | self._results = PerceptionResults( | Assignment / annotation | Updates self._results from PerceptionResults(seq=seq, processed_at=time.time() * 1000.0, color=ProcessedFrame(stream=color.key, width=cframe.width, height=cframe.height, url=f'{prefix}/c…. | Evaluated in PerceptionRuntime._store; state changes may affect later calls. | self._results |
| 569 | seq=seq, processed_at=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when PerceptionRuntime._store reaches the expression. | time.time |
| 570 | color=ProcessedFrame(stream=color.key, width=cframe.width, height=cframe.height, url=f"{prefix}/color?seq={seq}") | Function or method call | Applies ProcessedFrame to the configured arguments. | Runs when PerceptionRuntime._store reaches the expression. | ProcessedFrame |
| 571 | if cjpeg is not None and color is not None else None, | Statement / continuation | Contributes if cjpeg is not None and color is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._store; effects depend on adjacent lines. | Enclosing construct |
| 572 | depth=ProcessedFrame(stream=depth.key, width=dframe.width, height=dframe.height, url=f"{prefix}/depth?seq={seq}") | Function or method call | Applies ProcessedFrame to the configured arguments. | Runs when PerceptionRuntime._store reaches the expression. | ProcessedFrame |
| 573 | if djpeg is not None and depth is not None else None, | Statement / continuation | Contributes if djpeg is not None and depth is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._store; effects depend on adjacent lines. | Enclosing construct |
| 574 | **{k: reply.get(k) for k in FUNCTION_KEYS if k in self._enabled and k in reply}, | Function or method call | Applies reply.get to k. | Runs when PerceptionRuntime._store reaches the expression. | reply.get |
| 575 | timings_ms=timings, total_ms=round(total_ms, 1), | Function or method call | Applies round to total_ms, 1. | Runs when PerceptionRuntime._store reaches the expression. | round |
| 576 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 577 | self._usage.history.append(now) | Function or method call | Applies self._usage.history.append to now. | Runs when PerceptionRuntime._store reaches the expression. | self._usage.history.append |
| 578 | while self._usage.history and now - self._usage.history[0] &gt; FPS_WINDOW_S: | Conditional loop | Repeats while self._usage.history and now - self._usage.history[0] &gt; FPS_WINDOW_S is true. | Runs until the guard changes or control exits. | Loop body |
| 579 | self._usage.history.popleft() | Function or method call | Applies self._usage.history.popleft to the configured arguments. | Runs when PerceptionRuntime._store reaches the expression. | self._usage.history.popleft |
| 580 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 581 | def _sample_usage(self, pid: Optional[int]) -&gt; None: | Function definition | Binds _sample_usage with arguments self, pid: Optional[int] . | Defines the callable during module or class initialization; body runs on invocation. | _sample_usage |
| 582 | """CPU share and memory of the worker, from /proc (Linux), at most once a second.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 583 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | now |
| 584 | usage = self._usage | Assignment / annotation | Updates usage from self._usage. | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | usage |
| 585 | if pid is None or now - usage.at &lt; 1.0: | Conditional | Checks pid is None or now - usage.at &lt; 1.0. | Only the matching branch executes in PerceptionRuntime._sample_usage. | Branch body |
| 586 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 587 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._sample_usage; effects depend on adjacent lines. | Enclosing construct |
| 588 | with open(f"/proc/{pid}/stat", encoding="ascii") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 589 | fields = f.read().rsplit(")", 1)[1].split() | Assignment / annotation | Updates fields from f.read().rsplit(')', 1)[1].split(). | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | fields |
| 590 | ticks = int(fields[11]) + int(fields[12]) | Assignment / annotation | Updates ticks from int(fields[11]) + int(fields[12]). | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | ticks |
| 591 | rss_mb = int(fields[21]) * os.sysconf("SC_PAGE_SIZE") / 1e6 | Assignment / annotation | Updates rss_mb from int(fields[21]) * os.sysconf('SC_PAGE_SIZE') / 1000000.0. | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | rss_mb |
| 592 | except (OSError, IndexError, ValueError): | Statement / continuation | Contributes except (OSError, IndexError, ValueError): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntime._sample_usage; effects depend on adjacent lines. | Enclosing construct |
| 593 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 594 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 595 | if usage.pid == pid and usage.ticks is not None: | Conditional | Checks usage.pid == pid and usage.ticks is not None. | Only the matching branch executes in PerceptionRuntime._sample_usage. | Branch body |
| 596 | usage.cpu_percent = round(100.0 * (ticks - usage.ticks) / os.sysconf("SC_CLK_TCK") / (now - usage.at), 1) | Assignment / annotation | Updates usage.cpu_percent from round(100.0 * (ticks - usage.ticks) / os.sysconf('SC_CLK_TCK') / (now - usage.at), 1). | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | usage.cpu_percent |
| 597 | usage.pid, usage.ticks, usage.at, usage.rss_mb = pid, ticks, now, round(rss_mb, 1) | Assignment / annotation | Updates (usage.pid, usage.ticks, usage.at, usage.rss_mb) from (pid, ticks, now, round(rss_mb, 1)). | Evaluated in PerceptionRuntime._sample_usage; state changes may affect later calls. | (usage.pid, usage.ticks, usage.at, usage.rss_mb) |

<a id="f-1c413fc1cf3b54"></a>

#### 10.356 Booster_T2/dashboard/backend/app/services/perception_service.py

- Package and format — · python · dashboard Python service. 31 lines.
- Role Robot-neutral perception reads (Stage 25): ``GET /api/robots/{robot_id}/perception``..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/robot_scope.py](#f-d3f2db56d45a43).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3).
- Definitions PerceptionService L17, __init__ L18, snapshot L21.

**Original source with line numbers**

```python
    1  """Robot-neutral perception reads (Stage 25): ``GET /api/robots/{robot_id}/perception``.
    2  
    3  The robot's adapter builds the common ``PerceptionSnapshot`` from its own
    4  perception source (``RobotAdapter.perception_snapshot()``); this service only
    5  resolves the robot and refuses a snapshot that names another robot. A read
    6  never creates, connects or starts anything. The dashboard runs no perception.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  from app.models.common import ErrorCode
   12  from app.models.perception import PerceptionSnapshot
   13  from app.services.errors import ApiProblem
   14  from app.services.robot_scope import RobotScope
   15  
   16  
   17  class PerceptionService:
   18      def __init__(self, scope: RobotScope) -> None:
   19          self._scope = scope
   20  
   21      def snapshot(self, robot_id: str) -> PerceptionSnapshot:
   22          adapter = self._scope.resolve(robot_id, allow_active=True)
   23          snap = adapter.perception_snapshot()
   24          if snap.robot_id != adapter.robot_id:
   25              raise ApiProblem(
   26                  ErrorCode.CAPABILITY_UNAVAILABLE,
   27                  f"The perception source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused",
   28                  robot_id=adapter.robot_id,
   29                  details={"capability": "perception", "served": snap.robot_id},
   30              )
   31          return snap
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral perception reads (Stage 25): ``GET /api/robots/{robot_id}/perception``. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The robot's adapter builds the common ``PerceptionSnapshot`` from its own | Statement / continuation | Contributes The robot's adapter builds the common ``PerceptionSnapshot`` from its own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | perception source (``RobotAdapter.perception_snapshot()``); this service only | Statement / continuation | Contributes perception source (``RobotAdapter.perception_snapshot()``); this service only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | resolves the robot and refuses a snapshot that names another robot. A read | Statement / continuation | Contributes resolves the robot and refuses a snapshot that names another robot. A read to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | never creates, connects or starts anything. The dashboard runs no perception. | Statement / continuation | Contributes never creates, connects or starts anything. The dashboard runs no perception. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.services.robot_scope import RobotScope | Python import | from app.services.robot_scope import RobotScope | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | class PerceptionService: | Class definition | Binds PerceptionService with bases object. | Class body is evaluated when the definition is reached. | PerceptionService |
| 18 | def __init__(self, scope: RobotScope) -&gt; None: | Function definition | Binds __init__ with arguments self, scope: RobotScope . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 19 | self._scope = scope | Assignment / annotation | Updates self._scope from scope. | Evaluated in PerceptionService.__init__; state changes may affect later calls. | self._scope |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def snapshot(self, robot_id: str) -&gt; PerceptionSnapshot: | Function definition | Binds snapshot with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 22 | adapter = self._scope.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self._scope.resolve(robot_id, allow_active=True). | Evaluated in PerceptionService.snapshot; state changes may affect later calls. | adapter |
| 23 | snap = adapter.perception_snapshot() | Assignment / annotation | Updates snap from adapter.perception_snapshot(). | Evaluated in PerceptionService.snapshot; state changes may affect later calls. | snap |
| 24 | if snap.robot_id != adapter.robot_id: | Conditional | Checks snap.robot_id != adapter.robot_id. | Only the matching branch executes in PerceptionService.snapshot. | Branch body |
| 25 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'The perception source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused', ro…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 26 | ErrorCode.CAPABILITY_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 27 | f"The perception source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused", | Statement / continuation | Contributes f"The perception source of {adapter.descriptor.name} reported data of {snap.robot_id}; refused", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 28 | robot_id=adapter.robot_id, | Statement / continuation | Contributes robot_id=adapter.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 29 | details={"capability": "perception", "served": snap.robot_id}, | Statement / continuation | Contributes details={"capability": "perception", "served": snap.robot_id}, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionService.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | return snap | Return | Exits with snap. | Control and any result return to the caller. | Caller |

<a id="f-a83ed31c73b38e"></a>

#### 10.357 Booster_T2/dashboard/backend/app/services/physical_policy.py

- Package and format — · python · hardware-facing or SDK; inspect gates. 243 lines.
- Role Physical execution policy (Stage 22): the one gate for real robot motion..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/navigation_service.py](#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef).
- Definitions HardwareAcceptance L38, PhysicalInputs L51, decide L71, PhysicalFacts L78, PhysicalExecutionPolicy L87, PhysicalExecutionService L141, deny_all L229, __init__ L90, acceptance L98, __init__ L144, evaluate L149, require L211, _Never L232, _Blocked L239, adapter L233, active L236, command_block L240.

**Original source with line numbers**

```python
    1  """Physical execution policy (Stage 22): the one gate for real robot motion.
    2  
    3  Physical execution needs the prerequisites below. The default policy denies
    4  execution; ROS mode with the configured Booster SDK bridge selects the
    5  Booster-only SDK policy. Other robots retain their existing acceptance gates.
    6  The command guard and each action port independently enforce runtime,
    7  target isolation, allowed APIs and backend readiness.
    8  
    9  Prerequisites (names are the ``missing`` reasons):
   10  
   11      physical_requested        the request asks for mode "physical"
   12      supports_physical         the robot has a hardware adapter for its action authority
   13      backend_configured        that adapter is configured (service / interface / DDS)
   14      policy_enabled            the project policy enables physical execution
   15      target_active             the robot is the active robot
   16      not_switching             no robot switch in progress
   17      runtime_ready             the robot's runtime is RUNNING
   18      link_connected            the command path is CONNECTED (not connecting / offline / error / degraded)
   19      telemetry_fresh           robot telemetry is not stale
   20      capability_available      the robot's motions path is available
   21      robot_prerequisites_met   robot-specific prerequisites (e.g. Unitree enabled / initialized / armed)
   22      hardware_accepted         hardware acceptance is ACCEPTED for this robot
   23  """
   24  
   25  from __future__ import annotations
   26  
   27  from dataclasses import dataclass, fields
   28  from enum import Enum
   29  from types import MappingProxyType
   30  from typing import Any, Mapping, Optional
   31  
   32  from app.models.common import ErrorCode
   33  from app.models.motions import PhysicalExecutionStatus, PhysicalPrerequisite
   34  from app.services.command_policy import CommandKind, CommandReason
   35  from app.services.errors import ApiProblem
   36  
   37  
   38  class HardwareAcceptance(str, Enum):
   39      NOT_ACCEPTED = "NOT_ACCEPTED"
   40      ACCEPTED = "ACCEPTED"
   41  
   42  
   43  # Changed only by a hardware-acceptance stage, in code. Never from the environment or the UI.
   44  PRODUCTION_ACCEPTANCE: Mapping[str, HardwareAcceptance] = MappingProxyType({
   45      "booster_t2": HardwareAcceptance.NOT_ACCEPTED,
   46      "unitree_r1": HardwareAcceptance.NOT_ACCEPTED,
   47  })
   48  
   49  
   50  @dataclass(frozen=True)
   51  class PhysicalInputs:
   52      """Every prerequisite as a fact (True = met). Field names are the reason codes."""
   53  
   54      physical_requested: bool
   55      supports_physical: bool
   56      backend_configured: bool
   57      policy_enabled: bool
   58      target_active: bool
   59      not_switching: bool
   60      runtime_ready: bool
   61      link_connected: bool
   62      telemetry_fresh: bool
   63      capability_available: bool
   64      robot_prerequisites_met: bool
   65      hardware_accepted: bool
   66  
   67  
   68  PREREQUISITE_NAMES = tuple(f.name for f in fields(PhysicalInputs))
   69  
   70  
   71  def decide(inputs: PhysicalInputs) -> tuple[bool, list[str]]:
   72      """Allowed only when every prerequisite is met; otherwise the unmet ones, in order."""
   73      missing = [name for name in PREREQUISITE_NAMES if getattr(inputs, name) is not True]
   74      return (not missing), missing
   75  
   76  
   77  @dataclass(frozen=True)
   78  class PhysicalFacts:
   79      """What a robot's motion path knows about its own physical side (never builds a runtime)."""
   80  
   81      supports_physical: bool
   82      backend_configured: bool
   83      backend_detail: str
   84      robot_prerequisites: tuple[PhysicalPrerequisite, ...] = ()
   85  
   86  
   87  class PhysicalExecutionPolicy:
   88      """Per-robot acceptance and project dispatch switch; defaults deny execution."""
   89  
   90      def __init__(self, acceptance: Optional[Mapping[str, Any]] = None, policy_enabled: bool = False) -> None:
   91          source = PRODUCTION_ACCEPTANCE if acceptance is None else acceptance
   92          # Malformed acceptance data is refused outright, never read as accepted.
   93          self._acceptance = {robot: HardwareAcceptance(value) for robot, value in source.items()}
   94          if policy_enabled is not True and policy_enabled is not False:
   95              raise ValueError("policy_enabled must be a bool")
   96          self.policy_enabled = policy_enabled
   97  
   98      def acceptance(self, robot_id: str) -> HardwareAcceptance:
   99          return self._acceptance.get(robot_id, HardwareAcceptance.NOT_ACCEPTED)
  100  
  101  
  102  PRODUCTION_POLICY = PhysicalExecutionPolicy()
  103  # Explicit project authorization for the ROS SDK action path. This switch
  104  # enables dispatch; an SDK ACK does not certify completion or hardware testing.
  105  BOOSTER_SDK_POLICY = PhysicalExecutionPolicy(
  106      {"booster_t2": HardwareAcceptance.ACCEPTED}, policy_enabled=True
  107  )
  108  
  109  # The command guard's checks, in the order it makes them (Stage 21).
  110  _GUARD_ORDER = ("not_switching", "runtime_ready", "link_connected", "telemetry_fresh")
  111  
  112  # Command-policy refusal reasons -> the prerequisite they leave unmet.
  113  _GUARD_PREREQUISITE = {
  114      CommandReason.SWITCHING.value: "not_switching",
  115      CommandReason.RUNTIME_FAILED.value: "runtime_ready",
  116      CommandReason.RUNTIME_UNAVAILABLE.value: "runtime_ready",
  117      CommandReason.CONNECTING.value: "link_connected",
  118      CommandReason.RECONNECTING.value: "link_connected",
  119      CommandReason.ROBOT_OFFLINE.value: "link_connected",
  120      CommandReason.CONNECTION_ERROR.value: "link_connected",
  121      CommandReason.COMMAND_PATH_DEGRADED.value: "link_connected",
  122      CommandReason.TELEMETRY_STALE.value: "telemetry_fresh",
  123  }
  124  
  125  _LABELS = {
  126      "physical_requested": "Physical mode requested",
  127      "supports_physical": "Robot has a hardware adapter",
  128      "backend_configured": "Hardware backend configured",
  129      "policy_enabled": "Physical execution policy enabled",
  130      "target_active": "Robot is the active robot",
  131      "not_switching": "No robot switch in progress",
  132      "runtime_ready": "Runtime running",
  133      "link_connected": "Command path connected",
  134      "telemetry_fresh": "Telemetry fresh",
  135      "capability_available": "Motions capability available",
  136      "robot_prerequisites_met": "Robot-specific prerequisites met",
  137      "hardware_accepted": "Hardware acceptance complete",
  138  }
  139  
  140  
  141  class PhysicalExecutionService:
  142      """Evaluates the policy for one robot from that robot's own state (registry, guard, path facts)."""
  143  
  144      def __init__(self, registry: Any, gate: Any, policy: PhysicalExecutionPolicy = PRODUCTION_POLICY) -> None:
  145          self._registry = registry
  146          self._gate = gate
  147          self.policy = policy
  148  
  149      def evaluate(self, robot_id: str, facts: PhysicalFacts, requested: bool = True) -> PhysicalExecutionStatus:
  150          adapter = self._registry.adapter(robot_id)
  151          guard = {name: True for name in _GUARD_ORDER}
  152          # What the status shows: the guard stops at its first refusal, so the checks after it
  153          # were not evaluated (unknown), never shown as met (Stage 24). The decision is unchanged.
  154          shown: dict[str, Optional[bool]] = dict(guard)
  155          block = self._gate.command_block(robot_id, "physical motion", CommandKind.MOVEMENT)
  156          if block is not None:
  157              unmet = _GUARD_PREREQUISITE.get((block.details or {}).get("reason", ""), "runtime_ready")
  158              guard[unmet] = False
  159              shown[unmet] = False
  160              for later in _GUARD_ORDER[_GUARD_ORDER.index(unmet) + 1:]:
  161                  shown[later] = None
  162              if unmet == "telemetry_fresh":  # one link state: a stale link is not known to be connected
  163                  shown["link_connected"] = None
  164          capability = adapter is not None and adapter.availability("motions").available
  165          accepted = self.policy.acceptance(robot_id)
  166          inputs = PhysicalInputs(
  167              physical_requested=requested,
  168              supports_physical=facts.supports_physical,
  169              backend_configured=facts.backend_configured,
  170              policy_enabled=self.policy.policy_enabled,
  171              target_active=self._registry.active().id == robot_id,
  172              capability_available=capability,
  173              robot_prerequisites_met=bool(facts.robot_prerequisites) and all(p.ok is True for p in facts.robot_prerequisites),
  174              hardware_accepted=accepted == HardwareAcceptance.ACCEPTED,
  175              **guard,
  176          )
  177          allowed, missing = decide(inputs)
  178          details = {
  179              "backend_configured": facts.backend_detail,
  180              "hardware_accepted": f"hardware acceptance {accepted.value}",
  181              "runtime_ready": block.message if block is not None else "",
  182              "link_connected": block.message if block is not None else "",
  183              "telemetry_fresh": block.message if block is not None else "",
  184              "not_switching": block.message if block is not None else "",
  185          }
  186          prerequisites = [
  187              PhysicalPrerequisite(
  188                  key=name,
  189                  name=_LABELS[name],
  190                  ok=shown[name] if name in shown else getattr(inputs, name),
  191                  detail="not evaluated: an earlier check refused" if name in shown and shown[name] is None else details.get(name, ""),
  192              )
  193              for name in PREREQUISITE_NAMES if name != "physical_requested"
  194          ] + list(facts.robot_prerequisites)
  195          return PhysicalExecutionStatus(
  196              robot_id=robot_id,
  197              software_execution_ready=capability,
  198              physical_backend_configured=facts.backend_configured,
  199              hardware_acceptance=accepted.value,
  200              physical_policy_enabled=self.policy.policy_enabled,
  201              physical_execution_allowed=allowed,
  202              prerequisites=prerequisites,
  203              reasons=[m for m in missing if m != "physical_requested"],
  204              detail=(
  205                  "Physical execution allowed by the software policy"
  206                  if allowed
  207                  else "Physical execution disabled: " + ", ".join(_LABELS[m].lower() for m in missing if m != "physical_requested")
  208              ),
  209          )
  210  
  211      def require(self, robot_id: str, facts: PhysicalFacts) -> PhysicalExecutionStatus:
  212          """Raise 409 COMMAND_DISABLED unless the policy allows physical execution for this robot now."""
  213          status = self.evaluate(robot_id, facts, requested=True)
  214          if not status.physical_execution_allowed:
  215              raise ApiProblem(
  216                  ErrorCode.COMMAND_DISABLED,
  217                  status.detail,
  218                  robot_id=robot_id,
  219                  details={
  220                      "reason": CommandReason.PHYSICAL_EXECUTION_DISABLED.value,
  221                      "missing": status.reasons,
  222                      "hardware_acceptance": status.hardware_acceptance,
  223                      "physical_backend_configured": status.physical_backend_configured,
  224                  },
  225              )
  226          return status
  227  
  228  
  229  def deny_all() -> PhysicalExecutionService:
  230      """A gate for paths built without one: refuses everything (secure default)."""
  231  
  232      class _Never:
  233          def adapter(self, robot_id: str) -> None:
  234              return None
  235  
  236          def active(self) -> Any:
  237              return type("Nobody", (), {"id": ""})()
  238  
  239      class _Blocked:
  240          def command_block(self, robot_id: str, command: str, kind: CommandKind) -> ApiProblem:
  241              return ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "no command gate", details={"reason": "runtime_unavailable"})
  242  
  243      return PhysicalExecutionService(_Never(), _Blocked(), PRODUCTION_POLICY)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Physical execution policy (Stage 22): the one gate for real robot motion. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Physical execution needs the prerequisites below. The default policy denies | Statement / continuation | Contributes Physical execution needs the prerequisites below. The default policy denies to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | execution; ROS mode with the configured Booster SDK bridge selects the | Statement / continuation | Contributes execution; ROS mode with the configured Booster SDK bridge selects the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Booster-only SDK policy. Other robots retain their existing acceptance gates. | Statement / continuation | Contributes Booster-only SDK policy. Other robots retain their existing acceptance gates. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | The command guard and each action port independently enforce runtime, | Statement / continuation | Contributes The command guard and each action port independently enforce runtime, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | target isolation, allowed APIs and backend readiness. | Statement / continuation | Contributes target isolation, allowed APIs and backend readiness. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Prerequisites (names are the ``missing`` reasons): | Statement / continuation | Contributes Prerequisites (names are the ``missing`` reasons): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | physical_requested        the request asks for mode "physical" | Statement / continuation | Contributes physical_requested the request asks for mode "physical" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | supports_physical         the robot has a hardware adapter for its action authority | Statement / continuation | Contributes supports_physical the robot has a hardware adapter for its action authority to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | backend_configured        that adapter is configured (service / interface / DDS) | Statement / continuation | Contributes backend_configured that adapter is configured (service / interface / DDS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | policy_enabled            the project policy enables physical execution | Statement / continuation | Contributes policy_enabled the project policy enables physical execution to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | target_active             the robot is the active robot | Statement / continuation | Contributes target_active the robot is the active robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | not_switching             no robot switch in progress | Statement / continuation | Contributes not_switching no robot switch in progress to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | runtime_ready             the robot's runtime is RUNNING | Statement / continuation | Contributes runtime_ready the robot's runtime is RUNNING to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | link_connected            the command path is CONNECTED (not connecting / offline / error / degraded) | Statement / continuation | Contributes link_connected the command path is CONNECTED (not connecting / offline / error / degraded) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | telemetry_fresh           robot telemetry is not stale | Statement / continuation | Contributes telemetry_fresh robot telemetry is not stale to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | capability_available      the robot's motions path is available | Statement / continuation | Contributes capability_available the robot's motions path is available to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | robot_prerequisites_met   robot-specific prerequisites (e.g. Unitree enabled / initialized / armed) | Statement / continuation | Contributes robot_prerequisites_met robot-specific prerequisites (e.g. Unitree enabled / initialized / armed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | hardware_accepted         hardware acceptance is ACCEPTED for this robot | Statement / continuation | Contributes hardware_accepted hardware acceptance is ACCEPTED for this robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | from dataclasses import dataclass, fields | Python import | from dataclasses import dataclass, fields | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from types import MappingProxyType | Python import | from types import MappingProxyType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from typing import Any, Mapping, Optional | Python import | from typing import Any, Mapping, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.motions import PhysicalExecutionStatus, PhysicalPrerequisite | Python import | from app.models.motions import PhysicalExecutionStatus, PhysicalPrerequisite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.command_policy import CommandKind, CommandReason | Python import | from app.services.command_policy import CommandKind, CommandReason | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | class HardwareAcceptance(str, Enum): | Class definition | Binds HardwareAcceptance with bases str, Enum. | Class body is evaluated when the definition is reached. | HardwareAcceptance |
| 39 | NOT_ACCEPTED = "NOT_ACCEPTED" | Assignment / annotation | Updates NOT_ACCEPTED from 'NOT_ACCEPTED'. | Evaluated in HardwareAcceptance; state changes may affect later calls. | NOT_ACCEPTED |
| 40 | ACCEPTED = "ACCEPTED" | Assignment / annotation | Updates ACCEPTED from 'ACCEPTED'. | Evaluated in HardwareAcceptance; state changes may affect later calls. | ACCEPTED |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # Changed only by a hardware-acceptance stage, in code. Never from the environment or the UI. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | PRODUCTION_ACCEPTANCE: Mapping[str, HardwareAcceptance] = MappingProxyType({ | Assignment / annotation | Updates PRODUCTION_ACCEPTANCE from MappingProxyType({'booster_t2': HardwareAcceptance.NOT_ACCEPTED, 'unitree_r1': HardwareAcceptance.NOT_ACCEPTED}). | Evaluated in module / file scope; state changes may affect later calls. | PRODUCTION_ACCEPTANCE |
| 45 | "booster_t2": HardwareAcceptance.NOT_ACCEPTED, | Statement / continuation | Contributes "booster_t2": HardwareAcceptance.NOT_ACCEPTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "unitree_r1": HardwareAcceptance.NOT_ACCEPTED, | Statement / continuation | Contributes "unitree_r1": HardwareAcceptance.NOT_ACCEPTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 51 | class PhysicalInputs: | Class definition | Binds PhysicalInputs with bases object. | Class body is evaluated when the definition is reached. | PhysicalInputs |
| 52 | """Every prerequisite as a fact (True = met). Field names are the reason codes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | physical_requested: bool | Assignment / annotation | Updates physical_requested from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | physical_requested |
| 55 | supports_physical: bool | Assignment / annotation | Updates supports_physical from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | supports_physical |
| 56 | backend_configured: bool | Assignment / annotation | Updates backend_configured from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | backend_configured |
| 57 | policy_enabled: bool | Assignment / annotation | Updates policy_enabled from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | policy_enabled |
| 58 | target_active: bool | Assignment / annotation | Updates target_active from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | target_active |
| 59 | not_switching: bool | Assignment / annotation | Updates not_switching from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | not_switching |
| 60 | runtime_ready: bool | Assignment / annotation | Updates runtime_ready from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | runtime_ready |
| 61 | link_connected: bool | Assignment / annotation | Updates link_connected from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | link_connected |
| 62 | telemetry_fresh: bool | Assignment / annotation | Updates telemetry_fresh from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | telemetry_fresh |
| 63 | capability_available: bool | Assignment / annotation | Updates capability_available from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | capability_available |
| 64 | robot_prerequisites_met: bool | Assignment / annotation | Updates robot_prerequisites_met from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | robot_prerequisites_met |
| 65 | hardware_accepted: bool | Assignment / annotation | Updates hardware_accepted from (annotation only). | Evaluated in PhysicalInputs; state changes may affect later calls. | hardware_accepted |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | PREREQUISITE_NAMES = tuple(f.name for f in fields(PhysicalInputs)) | Assignment / annotation | Updates PREREQUISITE_NAMES from tuple((f.name for f in fields(PhysicalInputs))). | Evaluated in module / file scope; state changes may affect later calls. | PREREQUISITE_NAMES |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def decide(inputs: PhysicalInputs) -&gt; tuple[bool, list[str]]: | Function definition | Binds decide with arguments inputs: PhysicalInputs . | Defines the callable during module or class initialization; body runs on invocation. | decide |
| 72 | """Allowed only when every prerequisite is met; otherwise the unmet ones, in order.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 73 | missing = [name for name in PREREQUISITE_NAMES if getattr(inputs, name) is not True] | Assignment / annotation | Updates missing from [name for name in PREREQUISITE_NAMES if getattr(inputs, name) is not True]. | Evaluated in decide; state changes may affect later calls. | missing |
| 74 | return (not missing), missing | Return | Exits with (not missing, missing). | Control and any result return to the caller. | Caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 78 | class PhysicalFacts: | Class definition | Binds PhysicalFacts with bases object. | Class body is evaluated when the definition is reached. | PhysicalFacts |
| 79 | """What a robot's motion path knows about its own physical side (never builds a runtime).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | supports_physical: bool | Assignment / annotation | Updates supports_physical from (annotation only). | Evaluated in PhysicalFacts; state changes may affect later calls. | supports_physical |
| 82 | backend_configured: bool | Assignment / annotation | Updates backend_configured from (annotation only). | Evaluated in PhysicalFacts; state changes may affect later calls. | backend_configured |
| 83 | backend_detail: str | Assignment / annotation | Updates backend_detail from (annotation only). | Evaluated in PhysicalFacts; state changes may affect later calls. | backend_detail |
| 84 | robot_prerequisites: tuple[PhysicalPrerequisite, ...] = () | Assignment / annotation | Updates robot_prerequisites from (). | Evaluated in PhysicalFacts; state changes may affect later calls. | robot_prerequisites |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | class PhysicalExecutionPolicy: | Class definition | Binds PhysicalExecutionPolicy with bases object. | Class body is evaluated when the definition is reached. | PhysicalExecutionPolicy |
| 88 | """Per-robot acceptance and project dispatch switch; defaults deny execution.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def __init__(self, acceptance: Optional[Mapping[str, Any]] = None, policy_enabled: bool = False) -&gt; None: | Function definition | Binds __init__ with arguments self, acceptance: Optional[Mapping[str, Any]]=None, policy_enabled: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 91 | source = PRODUCTION_ACCEPTANCE if acceptance is None else acceptance | Assignment / annotation | Updates source from PRODUCTION_ACCEPTANCE if acceptance is None else acceptance. | Evaluated in PhysicalExecutionPolicy.__init__; state changes may affect later calls. | source |
| 92 | # Malformed acceptance data is refused outright, never read as accepted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | self._acceptance = {robot: HardwareAcceptance(value) for robot, value in source.items()} | Assignment / annotation | Updates self._acceptance from {robot: HardwareAcceptance(value) for robot, value in source.items()}. | Evaluated in PhysicalExecutionPolicy.__init__; state changes may affect later calls. | self._acceptance |
| 94 | if policy_enabled is not True and policy_enabled is not False: | Conditional | Checks policy_enabled is not True and policy_enabled is not False. | Only the matching branch executes in PhysicalExecutionPolicy.__init__. | Branch body |
| 95 | raise ValueError("policy_enabled must be a bool") | Exception | Raises ValueError('policy_enabled must be a bool'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 96 | self.policy_enabled = policy_enabled | Assignment / annotation | Updates self.policy_enabled from policy_enabled. | Evaluated in PhysicalExecutionPolicy.__init__; state changes may affect later calls. | self.policy_enabled |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def acceptance(self, robot_id: str) -&gt; HardwareAcceptance: | Function definition | Binds acceptance with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | acceptance |
| 99 | return self._acceptance.get(robot_id, HardwareAcceptance.NOT_ACCEPTED) | Return | Exits with self._acceptance.get(robot_id, HardwareAcceptance.NOT_ACCEPTED). | Control and any result return to the caller. | Caller |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | PRODUCTION_POLICY = PhysicalExecutionPolicy() | Assignment / annotation | Updates PRODUCTION_POLICY from PhysicalExecutionPolicy(). | Evaluated in module / file scope; state changes may affect later calls. | PRODUCTION_POLICY |
| 103 | # Explicit project authorization for the ROS SDK action path. This switch | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | # enables dispatch; an SDK ACK does not certify completion or hardware testing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | BOOSTER_SDK_POLICY = PhysicalExecutionPolicy( | Assignment / annotation | Updates BOOSTER_SDK_POLICY from PhysicalExecutionPolicy({'booster_t2': HardwareAcceptance.ACCEPTED}, policy_enabled=True). | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_SDK_POLICY |
| 106 | {"booster_t2": HardwareAcceptance.ACCEPTED}, policy_enabled=True | Statement / continuation | Contributes {"booster_t2": HardwareAcceptance.ACCEPTED}, policy_enabled=True to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | # The command guard's checks, in the order it makes them (Stage 21). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | _GUARD_ORDER = ("not_switching", "runtime_ready", "link_connected", "telemetry_fresh") | Assignment / annotation | Updates _GUARD_ORDER from ('not_switching', 'runtime_ready', 'link_connected', 'telemetry_fresh'). | Evaluated in module / file scope; state changes may affect later calls. | _GUARD_ORDER |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | # Command-policy refusal reasons -&gt; the prerequisite they leave unmet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | _GUARD_PREREQUISITE = { | Assignment / annotation | Updates _GUARD_PREREQUISITE from {CommandReason.SWITCHING.value: 'not_switching', CommandReason.RUNTIME_FAILED.value: 'runtime_ready', CommandReason.RUNTIME_UNAVAILABLE.value: 'runtime_ready',…. | Evaluated in module / file scope; state changes may affect later calls. | _GUARD_PREREQUISITE |
| 114 | CommandReason.SWITCHING.value: "not_switching", | Statement / continuation | Contributes CommandReason.SWITCHING.value: "not_switching", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | CommandReason.RUNTIME_FAILED.value: "runtime_ready", | Statement / continuation | Contributes CommandReason.RUNTIME_FAILED.value: "runtime_ready", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | CommandReason.RUNTIME_UNAVAILABLE.value: "runtime_ready", | Statement / continuation | Contributes CommandReason.RUNTIME_UNAVAILABLE.value: "runtime_ready", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | CommandReason.CONNECTING.value: "link_connected", | Statement / continuation | Contributes CommandReason.CONNECTING.value: "link_connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | CommandReason.RECONNECTING.value: "link_connected", | Statement / continuation | Contributes CommandReason.RECONNECTING.value: "link_connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | CommandReason.ROBOT_OFFLINE.value: "link_connected", | Statement / continuation | Contributes CommandReason.ROBOT_OFFLINE.value: "link_connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | CommandReason.CONNECTION_ERROR.value: "link_connected", | Statement / continuation | Contributes CommandReason.CONNECTION_ERROR.value: "link_connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | CommandReason.COMMAND_PATH_DEGRADED.value: "link_connected", | Statement / continuation | Contributes CommandReason.COMMAND_PATH_DEGRADED.value: "link_connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | CommandReason.TELEMETRY_STALE.value: "telemetry_fresh", | Statement / continuation | Contributes CommandReason.TELEMETRY_STALE.value: "telemetry_fresh", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | _LABELS = { | Assignment / annotation | Updates _LABELS from {'physical_requested': 'Physical mode requested', 'supports_physical': 'Robot has a hardware adapter', 'backend_configured': 'Hardware backend configured', 'po…. | Evaluated in module / file scope; state changes may affect later calls. | _LABELS |
| 126 | "physical_requested": "Physical mode requested", | Statement / continuation | Contributes "physical_requested": "Physical mode requested", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | "supports_physical": "Robot has a hardware adapter", | Statement / continuation | Contributes "supports_physical": "Robot has a hardware adapter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | "backend_configured": "Hardware backend configured", | Statement / continuation | Contributes "backend_configured": "Hardware backend configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | "policy_enabled": "Physical execution policy enabled", | Statement / continuation | Contributes "policy_enabled": "Physical execution policy enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | "target_active": "Robot is the active robot", | Statement / continuation | Contributes "target_active": "Robot is the active robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | "not_switching": "No robot switch in progress", | Statement / continuation | Contributes "not_switching": "No robot switch in progress", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | "runtime_ready": "Runtime running", | Statement / continuation | Contributes "runtime_ready": "Runtime running", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | "link_connected": "Command path connected", | Statement / continuation | Contributes "link_connected": "Command path connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | "telemetry_fresh": "Telemetry fresh", | Statement / continuation | Contributes "telemetry_fresh": "Telemetry fresh", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | "capability_available": "Motions capability available", | Statement / continuation | Contributes "capability_available": "Motions capability available", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | "robot_prerequisites_met": "Robot-specific prerequisites met", | Statement / continuation | Contributes "robot_prerequisites_met": "Robot-specific prerequisites met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | "hardware_accepted": "Hardware acceptance complete", | Statement / continuation | Contributes "hardware_accepted": "Hardware acceptance complete", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | class PhysicalExecutionService: | Class definition | Binds PhysicalExecutionService with bases object. | Class body is evaluated when the definition is reached. | PhysicalExecutionService |
| 142 | """Evaluates the policy for one robot from that robot's own state (registry, guard, path facts).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def __init__(self, registry: Any, gate: Any, policy: PhysicalExecutionPolicy = PRODUCTION_POLICY) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: Any, gate: Any, policy: PhysicalExecutionPolicy=PRODUCTION_POLICY . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 145 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in PhysicalExecutionService.__init__; state changes may affect later calls. | self._registry |
| 146 | self._gate = gate | Assignment / annotation | Updates self._gate from gate. | Evaluated in PhysicalExecutionService.__init__; state changes may affect later calls. | self._gate |
| 147 | self.policy = policy | Assignment / annotation | Updates self.policy from policy. | Evaluated in PhysicalExecutionService.__init__; state changes may affect later calls. | self.policy |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | def evaluate(self, robot_id: str, facts: PhysicalFacts, requested: bool = True) -&gt; PhysicalExecutionStatus: | Function definition | Binds evaluate with arguments self, robot_id: str, facts: PhysicalFacts, requested: bool=True . | Defines the callable during module or class initialization; body runs on invocation. | evaluate |
| 150 | adapter = self._registry.adapter(robot_id) | Assignment / annotation | Updates adapter from self._registry.adapter(robot_id). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | adapter |
| 151 | guard = {name: True for name in _GUARD_ORDER} | Assignment / annotation | Updates guard from {name: True for name in _GUARD_ORDER}. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | guard |
| 152 | # What the status shows: the guard stops at its first refusal, so the checks after it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | # were not evaluated (unknown), never shown as met (Stage 24). The decision is unchanged. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | shown: dict[str, Optional[bool]] = dict(guard) | Assignment / annotation | Updates shown from dict(guard). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | shown |
| 155 | block = self._gate.command_block(robot_id, "physical motion", CommandKind.MOVEMENT) | Assignment / annotation | Updates block from self._gate.command_block(robot_id, 'physical motion', CommandKind.MOVEMENT). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | block |
| 156 | if block is not None: | Conditional | Checks block is not None. | Only the matching branch executes in PhysicalExecutionService.evaluate. | Branch body |
| 157 | unmet = _GUARD_PREREQUISITE.get((block.details or {}).get("reason", ""), "runtime_ready") | Assignment / annotation | Updates unmet from _GUARD_PREREQUISITE.get((block.details or {}).get('reason', ''), 'runtime_ready'). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | unmet |
| 158 | guard[unmet] = False | Assignment / annotation | Updates guard[unmet] from False. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | guard[unmet] |
| 159 | shown[unmet] = False | Assignment / annotation | Updates shown[unmet] from False. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | shown[unmet] |
| 160 | for later in _GUARD_ORDER[_GUARD_ORDER.index(unmet) + 1:]: | Iteration | Binds later for members of _GUARD_ORDER[_GUARD_ORDER.index(unmet) + 1:]. | Repeats the enclosed operations in PhysicalExecutionService.evaluate. | Loop body |
| 161 | shown[later] = None | Assignment / annotation | Updates shown[later] from None. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | shown[later] |
| 162 | if unmet == "telemetry_fresh":  # one link state: a stale link is not known to be connected | Conditional | Checks unmet == 'telemetry_fresh'. | Only the matching branch executes in PhysicalExecutionService.evaluate. | Branch body |
| 163 | shown["link_connected"] = None | Assignment / annotation | Updates shown['link_connected'] from None. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | shown['link_connected'] |
| 164 | capability = adapter is not None and adapter.availability("motions").available | Assignment / annotation | Updates capability from adapter is not None and adapter.availability('motions').available. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | capability |
| 165 | accepted = self.policy.acceptance(robot_id) | Assignment / annotation | Updates accepted from self.policy.acceptance(robot_id). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | accepted |
| 166 | inputs = PhysicalInputs( | Assignment / annotation | Updates inputs from PhysicalInputs(physical_requested=requested, supports_physical=facts.supports_physical, backend_configured=facts.backend_configured, policy_enabled=self.policy…. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | inputs |
| 167 | physical_requested=requested, | Statement / continuation | Contributes physical_requested=requested, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 168 | supports_physical=facts.supports_physical, | Statement / continuation | Contributes supports_physical=facts.supports_physical, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 169 | backend_configured=facts.backend_configured, | Statement / continuation | Contributes backend_configured=facts.backend_configured, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 170 | policy_enabled=self.policy.policy_enabled, | Statement / continuation | Contributes policy_enabled=self.policy.policy_enabled, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 171 | target_active=self._registry.active().id == robot_id, | Function or method call | Applies self._registry.active to the configured arguments. | Runs when PhysicalExecutionService.evaluate reaches the expression. | self._registry.active |
| 172 | capability_available=capability, | Statement / continuation | Contributes capability_available=capability, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 173 | robot_prerequisites_met=bool(facts.robot_prerequisites) and all(p.ok is True for p in facts.robot_prerequisites), | Function or method call | Applies bool to facts.robot_prerequisites. | Runs when PhysicalExecutionService.evaluate reaches the expression. | bool |
| 174 | hardware_accepted=accepted == HardwareAcceptance.ACCEPTED, | Statement / continuation | Contributes hardware_accepted=accepted == HardwareAcceptance.ACCEPTED, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 175 | **guard, | Statement / continuation | Contributes **guard, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 176 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | allowed, missing = decide(inputs) | Assignment / annotation | Updates (allowed, missing) from decide(inputs). | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | (allowed, missing) |
| 178 | details = { | Assignment / annotation | Updates details from {'backend_configured': facts.backend_detail, 'hardware_accepted': f'hardware acceptance {accepted.value}', 'runtime_ready': block.message if block is not None …. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | details |
| 179 | "backend_configured": facts.backend_detail, | Statement / continuation | Contributes "backend_configured": facts.backend_detail, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 180 | "hardware_accepted": f"hardware acceptance {accepted.value}", | Statement / continuation | Contributes "hardware_accepted": f"hardware acceptance {accepted.value}", to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 181 | "runtime_ready": block.message if block is not None else "", | Statement / continuation | Contributes "runtime_ready": block.message if block is not None else "", to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 182 | "link_connected": block.message if block is not None else "", | Statement / continuation | Contributes "link_connected": block.message if block is not None else "", to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 183 | "telemetry_fresh": block.message if block is not None else "", | Statement / continuation | Contributes "telemetry_fresh": block.message if block is not None else "", to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 184 | "not_switching": block.message if block is not None else "", | Statement / continuation | Contributes "not_switching": block.message if block is not None else "", to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 185 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | prerequisites = [ | Assignment / annotation | Updates prerequisites from [PhysicalPrerequisite(key=name, name=_LABELS[name], ok=shown[name] if name in shown else getattr(inputs, name), detail='not evaluated: an earlier check refused…. | Evaluated in PhysicalExecutionService.evaluate; state changes may affect later calls. | prerequisites |
| 187 | PhysicalPrerequisite( | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when PhysicalExecutionService.evaluate reaches the expression. | PhysicalPrerequisite |
| 188 | key=name, | Statement / continuation | Contributes key=name, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 189 | name=_LABELS[name], | Statement / continuation | Contributes name=_LABELS[name], to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 190 | ok=shown[name] if name in shown else getattr(inputs, name), | Function or method call | Applies getattr to inputs, name. | Runs when PhysicalExecutionService.evaluate reaches the expression. | getattr |
| 191 | detail="not evaluated: an earlier check refused" if name in shown and shown[name] is None else details.get(name, ""), | Function or method call | Applies details.get to name, ''. | Runs when PhysicalExecutionService.evaluate reaches the expression. | details.get |
| 192 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | for name in PREREQUISITE_NAMES if name != "physical_requested" | Statement / continuation | Contributes for name in PREREQUISITE_NAMES if name != "physical_requested" to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 194 | ] + list(facts.robot_prerequisites) | Function or method call | Applies list to facts.robot_prerequisites. | Runs when PhysicalExecutionService.evaluate reaches the expression. | list |
| 195 | return PhysicalExecutionStatus( | Return | Exits with PhysicalExecutionStatus(robot_id=robot_id, software_execution_ready=capability, physical_backend_configured=facts.backend_configured, hardware_a…. | Control and any result return to the caller. | Caller |
| 196 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 197 | software_execution_ready=capability, | Statement / continuation | Contributes software_execution_ready=capability, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 198 | physical_backend_configured=facts.backend_configured, | Statement / continuation | Contributes physical_backend_configured=facts.backend_configured, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 199 | hardware_acceptance=accepted.value, | Statement / continuation | Contributes hardware_acceptance=accepted.value, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 200 | physical_policy_enabled=self.policy.policy_enabled, | Statement / continuation | Contributes physical_policy_enabled=self.policy.policy_enabled, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 201 | physical_execution_allowed=allowed, | Statement / continuation | Contributes physical_execution_allowed=allowed, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 202 | prerequisites=prerequisites, | Statement / continuation | Contributes prerequisites=prerequisites, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 203 | reasons=[m for m in missing if m != "physical_requested"], | Statement / continuation | Contributes reasons=[m for m in missing if m != "physical_requested"], to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 204 | detail=( | Statement / continuation | Contributes detail=( to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 205 | "Physical execution allowed by the software policy" | Statement / continuation | Contributes "Physical execution allowed by the software policy" to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 206 | if allowed | Statement / continuation | Contributes if allowed to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.evaluate; effects depend on adjacent lines. | Enclosing construct |
| 207 | else "Physical execution disabled: " + ", ".join(_LABELS[m].lower() for m in missing if m != "physical_requested") | Function or method call | Applies ', '.join to (_LABELS[m].lower() for m in missing if m != 'physical_requested'). | Runs when PhysicalExecutionService.evaluate reaches the expression. | ', '.join |
| 208 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def require(self, robot_id: str, facts: PhysicalFacts) -&gt; PhysicalExecutionStatus: | Function definition | Binds require with arguments self, robot_id: str, facts: PhysicalFacts . | Defines the callable during module or class initialization; body runs on invocation. | require |
| 212 | """Raise 409 COMMAND_DISABLED unless the policy allows physical execution for this robot now.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 213 | status = self.evaluate(robot_id, facts, requested=True) | Assignment / annotation | Updates status from self.evaluate(robot_id, facts, requested=True). | Evaluated in PhysicalExecutionService.require; state changes may affect later calls. | status |
| 214 | if not status.physical_execution_allowed: | Conditional | Checks not status.physical_execution_allowed. | Only the matching branch executes in PhysicalExecutionService.require. | Branch body |
| 215 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.COMMAND_DISABLED, status.detail, robot_id=robot_id, details={'reason': CommandReason.PHYSICAL_EXECUTION_DISABLED.value, 'mi…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 216 | ErrorCode.COMMAND_DISABLED, | Statement / continuation | Contributes ErrorCode.COMMAND_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 217 | status.detail, | Statement / continuation | Contributes status.detail, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 218 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 219 | details={ | Statement / continuation | Contributes details={ to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 220 | "reason": CommandReason.PHYSICAL_EXECUTION_DISABLED.value, | Statement / continuation | Contributes "reason": CommandReason.PHYSICAL_EXECUTION_DISABLED.value, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 221 | "missing": status.reasons, | Statement / continuation | Contributes "missing": status.reasons, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 222 | "hardware_acceptance": status.hardware_acceptance, | Statement / continuation | Contributes "hardware_acceptance": status.hardware_acceptance, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 223 | "physical_backend_configured": status.physical_backend_configured, | Statement / continuation | Contributes "physical_backend_configured": status.physical_backend_configured, to the surrounding expression, declaration or configuration. | Interpreted in PhysicalExecutionService.require; effects depend on adjacent lines. | Enclosing construct |
| 224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | return status | Return | Exits with status. | Control and any result return to the caller. | Caller |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | def deny_all() -&gt; PhysicalExecutionService: | Function definition | Binds deny_all with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | deny_all |
| 230 | """A gate for paths built without one: refuses everything (secure default).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | class _Never: | Class definition | Binds _Never with bases object. | Class body is evaluated when the definition is reached. | _Never |
| 233 | def adapter(self, robot_id: str) -&gt; None: | Function definition | Binds adapter with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 234 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | def active(self) -&gt; Any: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 237 | return type("Nobody", (), {"id": ""})() | Return | Exits with type('Nobody', (), {'id': ''})(). | Control and any result return to the caller. | Caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | class _Blocked: | Class definition | Binds _Blocked with bases object. | Class body is evaluated when the definition is reached. | _Blocked |
| 240 | def command_block(self, robot_id: str, command: str, kind: CommandKind) -&gt; ApiProblem: | Function definition | Binds command_block with arguments self, robot_id: str, command: str, kind: CommandKind . | Defines the callable during module or class initialization; body runs on invocation. | command_block |
| 241 | return ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, "no command gate", details={"reason": "runtime_unavailable"}) | Return | Exits with ApiProblem(ErrorCode.RUNTIME_UNAVAILABLE, 'no command gate', details={'reason': 'runtime_unavailable'}). | Control and any result return to the caller. | Caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | return PhysicalExecutionService(_Never(), _Blocked(), PRODUCTION_POLICY) | Return | Exits with PhysicalExecutionService(_Never(), _Blocked(), PRODUCTION_POLICY). | Control and any result return to the caller. | Caller |

<a id="f-a1968bc3de98d2"></a>

#### 10.358 Booster_T2/dashboard/backend/app/services/redaction.py

- Package and format — · python · dashboard Python service. 47 lines.
- Role Server-side redaction of secrets before anything reaches a log reader (Stage 30)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e).
- Definitions redact_text L29, redact L35.

**Original source with line numbers**

```python
    1  """Server-side redaction of secrets before anything reaches a log reader (Stage 30).
    2  
    3  Applied to every log message and (recursively) to structured details when the
    4  entry is recorded, so no API or WebSocket reader can see the raw value.
    5  Keys whose name looks sensitive have their value replaced; in text, values
    6  following a sensitive name (``password=...``, ``"token": "..."``), bearer /
    7  basic credentials and PEM private-key blocks are replaced. Nothing else is
    8  changed.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import re
   14  from typing import Any
   15  
   16  REDACTED = "[REDACTED]"
   17  _SENSITIVE = r"pass(?:word|wd|phrase)?|token|api[_-]?key|secret|authorization|private[_-]?key|credentials?|session[_-]?key|access[_-]?key|cookie"
   18  SENSITIVE_KEY = re.compile(rf"(?i)({_SENSITIVE})")
   19  _PAIR = re.compile(rf"""(?ix)
   20      (["']?\b[\w-]*(?:{_SENSITIVE})[\w-]*["']?)   # a sensitive name, maybe quoted, maybe prefixed (db_password)
   21      (\s*[:=]\s*)                                  # separator
   22      ("[^"]*"|'[^']*'|[^\s,;&}}\]]+)               # the value
   23  """)
   24  _AUTH = re.compile(r"(?i)\b(bearer|basic|token)\s+[A-Za-z0-9._~+/=-]{6,}")
   25  _PEM = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----|$)", re.S)
   26  MAX_DEPTH = 8
   27  
   28  
   29  def redact_text(text: str) -> str:
   30      text = _PEM.sub(REDACTED, text)
   31      text = _AUTH.sub(lambda m: f"{m.group(1)} {REDACTED}", text)
   32      return _PAIR.sub(lambda m: f"{m.group(1)}{m.group(2)}{REDACTED}", text)
   33  
   34  
   35  def redact(value: Any, depth: int = 0) -> Any:
   36      """A copy of ``value`` with sensitive keys and values replaced (dicts, lists, strings)."""
   37      if depth > MAX_DEPTH:
   38          return "[TRUNCATED]"
   39      if isinstance(value, dict):
   40          return {str(k): (REDACTED if SENSITIVE_KEY.search(str(k)) else redact(v, depth + 1)) for k, v in value.items()}
   41      if isinstance(value, (list, tuple)):
   42          return [redact(v, depth + 1) for v in value]
   43      if isinstance(value, str):
   44          return redact_text(value)
   45      if value is None or isinstance(value, (bool, int, float)):
   46          return value
   47      return redact_text(str(value))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Server-side redaction of secrets before anything reaches a log reader (Stage 30). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Applied to every log message and (recursively) to structured details when the | Statement / continuation | Contributes Applied to every log message and (recursively) to structured details when the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | entry is recorded, so no API or WebSocket reader can see the raw value. | Statement / continuation | Contributes entry is recorded, so no API or WebSocket reader can see the raw value. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Keys whose name looks sensitive have their value replaced; in text, values | Statement / continuation | Contributes Keys whose name looks sensitive have their value replaced; in text, values to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | following a sensitive name (``password=...``, ``"token": "..."``), bearer / | Statement / continuation | Contributes following a sensitive name (``password=...``, ``"token": "..."``), bearer / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | basic credentials and PEM private-key blocks are replaced. Nothing else is | Statement / continuation | Contributes basic credentials and PEM private-key blocks are replaced. Nothing else is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | changed. | Statement / continuation | Contributes changed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | REDACTED = "[REDACTED]" | Assignment / annotation | Updates REDACTED from '[REDACTED]'. | Evaluated in module / file scope; state changes may affect later calls. | REDACTED |
| 17 | _SENSITIVE = r"pass(?:word\|wd\|phrase)?\|token\|api[_-]?key\|secret\|authorization\|private[_-]?key\|credentials?\|session[_-]?key\|access[_-]?key\|cookie" | Assignment / annotation | Updates _SENSITIVE from 'pass(?:word\|wd\|phrase)?\|token\|api[_-]?key\|secret\|authorization\|private[_-]?key\|credentials?\|session[_-]?key\|access[_-]?key\|cookie'. | Evaluated in module / file scope; state changes may affect later calls. | _SENSITIVE |
| 18 | SENSITIVE_KEY = re.compile(rf"(?i)({_SENSITIVE})") | Assignment / annotation | Updates SENSITIVE_KEY from re.compile(f'(?i)({_SENSITIVE})'). | Evaluated in module / file scope; state changes may affect later calls. | SENSITIVE_KEY |
| 19 | _PAIR = re.compile(rf"""(?ix) | Assignment / annotation | Updates _PAIR from re.compile(f"""(?ix)\\n (["']?\\\\b[\\\\w-]*(?:{_SENSITIVE})[\\\\w-]*["']?) # a sensitive name, maybe quoted, maybe prefixed (db_password)\\n (\\\\s*[:=]\\\\s*) # separato…. | Evaluated in module / file scope; state changes may affect later calls. | _PAIR |
| 20 | (["']?\\b[\\w-]*(?:{_SENSITIVE})[\\w-]*["']?)   # a sensitive name, maybe quoted, maybe prefixed (db_password) | Statement / continuation | Contributes (["']?\\b[\\w-]*(?:{_SENSITIVE})[\\w-]*["']?) # a sensitive name, maybe quoted, maybe prefixed (db_password) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | (\\s*[:=]\\s*)                                  # separator | Statement / continuation | Contributes (\\s*[:=]\\s*) # separator to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ("[^"]*"\|'[^']*'\|[^\\s,;&}}\\]]+)               # the value | Statement / continuation | Contributes ("[^"]*"\|'[^']*'\|[^\\s,;&}}\\]]+) # the value to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | """) | Statement / continuation | Contributes """) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | _AUTH = re.compile(r"(?i)\\b(bearer\|basic\|token)\\s+[A-Za-z0-9._~+/=-]{6,}") | Assignment / annotation | Updates _AUTH from re.compile('(?i)\\\\b(bearer\|basic\|token)\\\\s+[A-Za-z0-9._~+/=-]{6,}'). | Evaluated in module / file scope; state changes may affect later calls. | _AUTH |
| 25 | _PEM = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----\|$)", re.S) | Assignment / annotation | Updates _PEM from re.compile('-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----\|$)', re.S). | Evaluated in module / file scope; state changes may affect later calls. | _PEM |
| 26 | MAX_DEPTH = 8 | Assignment / annotation | Updates MAX_DEPTH from 8. | Evaluated in module / file scope; state changes may affect later calls. | MAX_DEPTH |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | def redact_text(text: str) -&gt; str: | Function definition | Binds redact_text with arguments text: str . | Defines the callable during module or class initialization; body runs on invocation. | redact_text |
| 30 | text = _PEM.sub(REDACTED, text) | Assignment / annotation | Updates text from _PEM.sub(REDACTED, text). | Evaluated in redact_text; state changes may affect later calls. | text |
| 31 | text = _AUTH.sub(lambda m: f"{m.group(1)} {REDACTED}", text) | Assignment / annotation | Updates text from _AUTH.sub(lambda m: f'{m.group(1)} {REDACTED}', text). | Evaluated in redact_text; state changes may affect later calls. | text |
| 32 | return _PAIR.sub(lambda m: f"{m.group(1)}{m.group(2)}{REDACTED}", text) | Return | Exits with _PAIR.sub(lambda m: f'{m.group(1)}{m.group(2)}{REDACTED}', text). | Control and any result return to the caller. | Caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def redact(value: Any, depth: int = 0) -&gt; Any: | Function definition | Binds redact with arguments value: Any, depth: int=0 . | Defines the callable during module or class initialization; body runs on invocation. | redact |
| 36 | """A copy of ``value`` with sensitive keys and values replaced (dicts, lists, strings).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 37 | if depth &gt; MAX_DEPTH: | Conditional | Checks depth &gt; MAX_DEPTH. | Only the matching branch executes in redact. | Branch body |
| 38 | return "[TRUNCATED]" | Return | Exits with '[TRUNCATED]'. | Control and any result return to the caller. | Caller |
| 39 | if isinstance(value, dict): | Conditional | Checks isinstance(value, dict). | Only the matching branch executes in redact. | Branch body |
| 40 | return {str(k): (REDACTED if SENSITIVE_KEY.search(str(k)) else redact(v, depth + 1)) for k, v in value.items()} | Return | Exits with {str(k): REDACTED if SENSITIVE_KEY.search(str(k)) else redact(v, depth + 1) for k, v in value.items()}. | Control and any result return to the caller. | Caller |
| 41 | if isinstance(value, (list, tuple)): | Conditional | Checks isinstance(value, (list, tuple)). | Only the matching branch executes in redact. | Branch body |
| 42 | return [redact(v, depth + 1) for v in value] | Return | Exits with [redact(v, depth + 1) for v in value]. | Control and any result return to the caller. | Caller |
| 43 | if isinstance(value, str): | Conditional | Checks isinstance(value, str). | Only the matching branch executes in redact. | Branch body |
| 44 | return redact_text(value) | Return | Exits with redact_text(value). | Control and any result return to the caller. | Caller |
| 45 | if value is None or isinstance(value, (bool, int, float)): | Conditional | Checks value is None or isinstance(value, (bool, int, float)). | Only the matching branch executes in redact. | Branch body |
| 46 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 47 | return redact_text(str(value)) | Return | Exits with redact_text(str(value)). | Control and any result return to the caller. | Caller |

<a id="f-aca5706c684730"></a>

#### 10.359 Booster_T2/dashboard/backend/app/services/replay_service.py

- Package and format — · python · dashboard Python service. 262 lines.
- Role Recorded-session replay (Stage 29): discovery, bounded frame reads, seek state, import..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/replay.py](part_036.md#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/replay/reader.py](part_037.md#f-6068ce11884110), [Booster_T2/dashboard/backend/app/replay/source.py](part_037.md#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c).
- Referenced by [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions _lines L48, ReplayService L57, __init__ L58, _robots L75, _sources L78, _load L85, _discover L111, sessions L134, _session L138, session L145, _playable L148, frames L155, state L170, import_session L196, _as_dashboard_file L256.

**Original source with line numbers**

```python
    1  """Recorded-session replay (Stage 29): discovery, bounded frame reads, seek state, import.
    2  
    3  Observational only. This service reads files from approved roots (each robot
    4  adapter's ``replay_sources()`` and the dashboard's own ``<data_dir>/replay``),
    5  keeps parsed sessions in a small cache, and answers with ``source = REPLAY``.
    6  It holds no robot path, command client, telemetry hub or live store: nothing
    7  it returns reaches the live robot state, and recorded command events are
    8  never re-issued. The active robot selection never changes a session's owner.
    9  
   10  Import writes one validated session file (data only) into the dashboard's own
   11  replay directory, never into a robot project.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  import bisect
   17  import json
   18  import os
   19  import tempfile
   20  import threading
   21  from collections import OrderedDict
   22  from pathlib import Path
   23  from typing import Iterator, Optional
   24  
   25  from app.models.common import ErrorCode
   26  from app.models.replay import (
   27      CURRENT_SCHEMA_VERSION,
   28      ReplayFramePage,
   29      ReplayImportRequest,
   30      ReplayImportResult,
   31      ReplayIssue,
   32      ReplaySessionInfo,
   33      ReplaySessionList,
   34      ReplayState,
   35  )
   36  from app.replay.reader import LoadedSession, load_session, parse_json
   37  from app.replay.source import MAX_FILE_BYTES, MAX_FILES_PER_ROOT, MAX_LINE_BYTES, ReplaySource
   38  from app.models.status import Severity
   39  from app.services.errors import ApiProblem
   40  
   41  MAX_PAGE = 1000
   42  MAX_EVENTS = 50
   43  MAX_IMPORT_BYTES = 8 * 1024 * 1024
   44  CACHE_SESSIONS = 4
   45  DASHBOARD_PATTERN = "*.replay.jsonl"
   46  
   47  
   48  def _lines(path: Path) -> Iterator[bytes]:
   49      with path.open("rb") as f:
   50          while True:
   51              line = f.readline(MAX_LINE_BYTES + 1)
   52              if not line:
   53                  return
   54              yield line
   55  
   56  
   57  class ReplayService:
   58      def __init__(self, registry, data_dir: Optional[str], logs=None) -> None:  # type: ignore[no-untyped-def]
   59          self._registry = registry
   60          self._logs = logs
   61          self._replay_dir = Path(data_dir) / "replay" if data_dir else None
   62          # Imports are written only into the dashboard's own directory, never inside a robot project.
   63          self._write_refused: Optional[str] = None
   64          if self._replay_dir is not None:
   65              resolved = self._replay_dir.resolve()
   66              for d in registry.list():
   67                  root = Path(d.workspace).resolve()
   68                  if resolved == root or root in resolved.parents:
   69                      self._write_refused = f"{self._replay_dir} is inside the {d.name} project"
   70          self._lock = threading.Lock()
   71          self._cache: "OrderedDict[tuple[str, int, int], LoadedSession]" = OrderedDict()
   72  
   73      # ---- sources -------------------------------------------------------------------------------
   74  
   75      def _robots(self) -> dict[str, tuple[str, str]]:
   76          return {d.id: (d.name, d.model) for d in self._registry.list()}
   77  
   78      def _sources(self) -> list[ReplaySource]:
   79          sources = [s for a in self._registry.adapters() for s in a.replay_sources()]
   80          if self._replay_dir is not None:
   81              sources.append(ReplaySource(name="Dashboard replay sessions", root=self._replay_dir, pattern=DASHBOARD_PATTERN,
   82                                          source_type="dashboard", robot_id=None))
   83          return sources
   84  
   85      def _load(self, path: Path, source: ReplaySource) -> LoadedSession:
   86          stat = path.stat()
   87          key = (str(path), stat.st_mtime_ns, stat.st_size)
   88          with self._lock:
   89              if key in self._cache:
   90                  self._cache.move_to_end(key)
   91                  return self._cache[key]
   92          if stat.st_size > MAX_FILE_BYTES:
   93              info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id,
   94                                       schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name,
   95                                       status="invalid", issues=[ReplayIssue(severity="error", code="file_too_large",
   96                                                                             message=f"larger than {MAX_FILE_BYTES} bytes")])
   97              return LoadedSession(info=info)
   98          try:
   99              loaded = load_session(_lines(path), source, file_name=path.name, robots=self._robots(), created_at=stat.st_mtime * 1000.0)
  100          except (OSError, UnicodeDecodeError) as exc:
  101              info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id,
  102                                       schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name,
  103                                       status="invalid", issues=[ReplayIssue(severity="error", code="unreadable", message=type(exc).__name__)])
  104              return LoadedSession(info=info)
  105          with self._lock:
  106              self._cache[key] = loaded
  107              while len(self._cache) > CACHE_SESSIONS:
  108                  self._cache.popitem(last=False)
  109          return loaded
  110  
  111      def _discover(self) -> tuple[list[tuple[Path, ReplaySource, LoadedSession]], list[str], list[ReplayIssue]]:
  112          found, roots, issues = [], [], []
  113          seen: set[str] = set()
  114          for source in self._sources():
  115              roots.append(source.name)
  116              if not source.root.is_dir():
  117                  issues.append(ReplayIssue(severity="info", code="root_missing", message=f"{source.name}: no recordings directory"))
  118                  continue
  119              files = sorted(p for p in source.root.glob(source.pattern) if p.is_file() and not p.is_symlink())
  120              if len(files) > MAX_FILES_PER_ROOT:
  121                  issues.append(ReplayIssue(severity="warning", code="too_many_files", message=f"{source.name}: first {MAX_FILES_PER_ROOT} files only"))
  122              for path in files[:MAX_FILES_PER_ROOT]:
  123                  loaded = self._load(path, source)
  124                  if loaded.info.session_id in seen:
  125                      dup = loaded.info.model_copy(update={"status": "invalid", "frame_count": 0, "issues": [*loaded.info.issues, ReplayIssue(
  126                          severity="error", code="duplicate_session_id", message=f"another file already uses {loaded.info.session_id}")]})
  127                      loaded = LoadedSession(info=dup)
  128                  seen.add(loaded.info.session_id)
  129                  found.append((path, source, loaded))
  130          return found, roots, issues
  131  
  132      # ---- reads -------------------------------------------------------------------------------
  133  
  134      def sessions(self) -> ReplaySessionList:
  135          found, roots, issues = self._discover()
  136          return ReplaySessionList(sessions=[s.info for _, _, s in found], roots=roots, issues=issues)
  137  
  138      def _session(self, session_id: str) -> LoadedSession:
  139          found, _, _ = self._discover()
  140          match = next((s for _, _, s in found if s.info.session_id == session_id), None)
  141          if match is None:
  142              raise ApiProblem(ErrorCode.NOT_FOUND, f"No replay session {session_id}", details={"session_id": session_id})
  143          return match
  144  
  145      def session(self, session_id: str) -> ReplaySessionInfo:
  146          return self._session(session_id).info
  147  
  148      def _playable(self, session_id: str) -> LoadedSession:
  149          loaded = self._session(session_id)
  150          if loaded.info.status != "valid":
  151              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay session {session_id} is {loaded.info.status}; it cannot be played",
  152                               robot_id=loaded.info.robot_id, details={"session_id": session_id, "status": loaded.info.status})
  153          return loaded
  154  
  155      def frames(self, session_id: str, after_sequence: Optional[int] = None, limit: int = 200, stream: Optional[str] = None) -> ReplayFramePage:
  156          if not 1 <= limit <= MAX_PAGE:
  157              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"limit must be 1..{MAX_PAGE}", details={"limit": limit})
  158          loaded = self._playable(session_id)
  159          frames = loaded.frames
  160          start = 0 if after_sequence is None else bisect.bisect_right([f.sequence for f in frames], after_sequence)
  161          page, i = [], start
  162          while i < len(frames) and len(page) < limit:
  163              if stream is None or frames[i].stream == stream:
  164                  page.append(frames[i])
  165              i += 1
  166          more = any(stream is None or f.stream == stream for f in frames[i:]) if i < len(frames) else False
  167          return ReplayFramePage(session_id=session_id, robot_id=loaded.info.robot_id, frames=page, total=len(frames),
  168                                 next_after_sequence=page[-1].sequence if page and more else None)
  169  
  170      def state(self, session_id: str, at_ns: Optional[int] = None, offset_ns: Optional[int] = None) -> ReplayState:
  171          """Seek: the latest frame of each stream at or before the instant; later frames are not shown.
  172  
  173          The instant is ``at_ns`` (absolute) or ``offset_ns`` (from the session start), exactly one.
  174          """
  175          if (at_ns is None) == (offset_ns is None):
  176              raise ApiProblem(ErrorCode.INVALID_REQUEST, "Give exactly one of at_ns and offset_ns")
  177          loaded = self._playable(session_id)
  178          info, frames = loaded.info, loaded.frames
  179          start, end = info.started_at_ns or 0, info.ended_at_ns or 0
  180          at = min(max(at_ns if at_ns is not None else start + (offset_ns or 0), start), end)
  181          n = bisect.bisect_right(loaded.times, at)
  182          latest: dict[str, int] = {}
  183          events: list[int] = []
  184          for i in range(n):
  185              f = frames[i]
  186              if f.kind in ("telemetry", "unknown"):
  187                  latest[f.stream] = i
  188              else:
  189                  events.append(i)
  190          return ReplayState(session_id=session_id, robot_id=info.robot_id, at_ns=at, offset_ns=at - start, started_at_ns=start,
  191                             ended_at_ns=end, duration_ns=end - start, frame_index=n - 1 if n else None, frames_seen=n,
  192                             streams=[frames[i] for i in sorted(latest.values())], events=[frames[i] for i in events[-MAX_EVENTS:]])
  193  
  194      # ---- import (data only, into the dashboard's own directory) -----------------------------------
  195  
  196      def import_session(self, body: ReplayImportRequest) -> ReplayImportResult:
  197          if self._replay_dir is None or self._write_refused:
  198              raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE,
  199                               f"Replay import is unavailable: {self._write_refused or 'no dashboard data directory is configured'}",
  200                               details={"capability": "replay_import"})
  201          raw = body.content.encode("utf-8")
  202          if len(raw) > MAX_IMPORT_BYTES:
  203              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import is limited to {MAX_IMPORT_BYTES} bytes",
  204                               details={"size": len(raw), "limit": MAX_IMPORT_BYTES})
  205          lines = raw.splitlines()
  206          first = next((ln for ln in lines if ln.strip()), b"")
  207          try:
  208              head = parse_json(first.decode("utf-8"))
  209          except (ValueError, UnicodeDecodeError) as exc:
  210              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a replay file: {str(exc)[:120]}") from exc
  211          stem = body.file_name.split(".")[0]
  212          dashboard = ReplaySource(name="import", root=self._replay_dir, pattern=DASHBOARD_PATTERN, source_type="dashboard", robot_id=None)
  213          if isinstance(head, dict) and head.get("type") == "replay_session":
  214              content = raw
  215          else:  # a header-less recording: only for a robot that declares that format
  216              robot = self._registry.adapter(body.robot_id) if body.robot_id else None
  217              header_less = [s for s in (robot.replay_sources() if robot else []) if s.normalize is not None]
  218              if not header_less:
  219                  raise ApiProblem(ErrorCode.INVALID_REQUEST, "A file without a replay_session header needs the robot_id of a robot "
  220                                   "that records that format", details={"robot_id": body.robot_id})
  221              recorded = load_session(lines, header_less[0], file_name=f"{stem}.replay.jsonl", robots=self._robots())
  222              if recorded.info.status != "valid":
  223                  raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {recorded.info.status}",
  224                                   details={"status": recorded.info.status, "issues": [i.model_dump() for i in recorded.info.issues[:5]]})
  225              content = self._as_dashboard_file(recorded, stem)
  226          # What is stored is exactly what discovery will read back.
  227          loaded = load_session(content.splitlines(), dashboard, file_name=f"{stem}.replay.jsonl", robots=self._robots())
  228          if loaded.info.status != "valid":
  229              raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {loaded.info.status}",
  230                               robot_id=loaded.info.robot_id,
  231                               details={"status": loaded.info.status, "issues": [i.model_dump() for i in loaded.info.issues[:5]]})
  232          if any(s.info.session_id == loaded.info.session_id for _, _, s in self._discover()[0]):
  233              raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"A session {loaded.info.session_id} already exists",
  234                               details={"session_id": loaded.info.session_id})
  235          target = (self._replay_dir / f"{stem}.replay.jsonl").resolve()
  236          if target.parent != self._replay_dir.resolve() or target.exists():
  237              raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"{target.name} cannot be written", details={"file_name": body.file_name})
  238          self._replay_dir.mkdir(parents=True, exist_ok=True)
  239          fd, tmp = tempfile.mkstemp(dir=self._replay_dir, prefix=".import-", suffix=".tmp")
  240          try:
  241              with os.fdopen(fd, "wb") as f:
  242                  f.write(content)
  243                  f.flush()
  244                  os.fsync(f.fileno())
  245              os.link(tmp, target)  # fails if the target appeared meanwhile: never overwrites
  246          finally:
  247              os.unlink(tmp)
  248          result = ReplayImportResult(session=self.session(loaded.info.session_id), stored_as=target.name)
  249          if self._logs is not None:
  250              self._logs.add(Severity.INFO, "replay", f"Replay session {loaded.info.session_id} imported as {target.name}",
  251                             robot_id=loaded.info.robot_id, category="replay", code="replay_imported", session_id=loaded.info.session_id,
  252                             details={"frames": loaded.info.frame_count})
  253          return result
  254  
  255      @staticmethod
  256      def _as_dashboard_file(loaded: LoadedSession, stem: str) -> bytes:
  257          info = loaded.info
  258          header = {"type": "replay_session", "schema_version": CURRENT_SCHEMA_VERSION, "session_id": f"import-{stem}",
  259                    "robot_id": info.robot_id, "notes": f"imported {info.source_type} recording"}
  260          rows = [json.dumps(header)] + [json.dumps({"sequence": f.sequence, "timestamp_ns": f.timestamp_ns, "stream": f.stream,
  261                                                     "payload": f.payload}) for f in loaded.frames]
  262          return ("\n".join(rows) + "\n").encode("utf-8")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recorded-session replay (Stage 29): discovery, bounded frame reads, seek state, import. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Observational only. This service reads files from approved roots (each robot | Statement / continuation | Contributes Observational only. This service reads files from approved roots (each robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | adapter's ``replay_sources()`` and the dashboard's own ``&lt;data_dir&gt;/replay``), | Statement / continuation | Contributes adapter's ``replay_sources()`` and the dashboard's own ``&lt;data_dir&gt;/replay``), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | keeps parsed sessions in a small cache, and answers with ``source = REPLAY``. | Statement / continuation | Contributes keeps parsed sessions in a small cache, and answers with ``source = REPLAY``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | It holds no robot path, command client, telemetry hub or live store: nothing | Statement / continuation | Contributes It holds no robot path, command client, telemetry hub or live store: nothing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | it returns reaches the live robot state, and recorded command events are | Statement / continuation | Contributes it returns reaches the live robot state, and recorded command events are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | never re-issued. The active robot selection never changes a session's owner. | Statement / continuation | Contributes never re-issued. The active robot selection never changes a session's owner. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | Import writes one validated session file (data only) into the dashboard's own | Statement / continuation | Contributes Import writes one validated session file (data only) into the dashboard's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | replay directory, never into a robot project. | Statement / continuation | Contributes replay directory, never into a robot project. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import bisect | Python import | import bisect | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import tempfile | Python import | import tempfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from collections import OrderedDict | Python import | from collections import OrderedDict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Iterator, Optional | Python import | from typing import Iterator, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.replay import ( | Python import | from app.models.replay import CURRENT_SCHEMA_VERSION, ReplayFramePage, ReplayImportRequest, ReplayImportResult, ReplayIssue, ReplaySessionInfo, ReplaySessionList, ReplayState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | CURRENT_SCHEMA_VERSION, | Statement / continuation | Contributes CURRENT_SCHEMA_VERSION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ReplayFramePage, | Statement / continuation | Contributes ReplayFramePage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ReplayImportRequest, | Statement / continuation | Contributes ReplayImportRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ReplayImportResult, | Statement / continuation | Contributes ReplayImportResult, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ReplayIssue, | Statement / continuation | Contributes ReplayIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ReplaySessionInfo, | Statement / continuation | Contributes ReplaySessionInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ReplaySessionList, | Statement / continuation | Contributes ReplaySessionList, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ReplayState, | Statement / continuation | Contributes ReplayState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | from app.replay.reader import LoadedSession, load_session, parse_json | Python import | from app.replay.reader import LoadedSession, load_session, parse_json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.replay.source import MAX_FILE_BYTES, MAX_FILES_PER_ROOT, MAX_LINE_BYTES, ReplaySource | Python import | from app.replay.source import MAX_FILE_BYTES, MAX_FILES_PER_ROOT, MAX_LINE_BYTES, ReplaySource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | MAX_PAGE = 1000 | Assignment / annotation | Updates MAX_PAGE from 1000. | Evaluated in module / file scope; state changes may affect later calls. | MAX_PAGE |
| 42 | MAX_EVENTS = 50 | Assignment / annotation | Updates MAX_EVENTS from 50. | Evaluated in module / file scope; state changes may affect later calls. | MAX_EVENTS |
| 43 | MAX_IMPORT_BYTES = 8 * 1024 * 1024 | Assignment / annotation | Updates MAX_IMPORT_BYTES from 8 * 1024 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_IMPORT_BYTES |
| 44 | CACHE_SESSIONS = 4 | Assignment / annotation | Updates CACHE_SESSIONS from 4. | Evaluated in module / file scope; state changes may affect later calls. | CACHE_SESSIONS |
| 45 | DASHBOARD_PATTERN = "*.replay.jsonl" | Assignment / annotation | Updates DASHBOARD_PATTERN from '*.replay.jsonl'. | Evaluated in module / file scope; state changes may affect later calls. | DASHBOARD_PATTERN |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def _lines(path: Path) -&gt; Iterator[bytes]: | Function definition | Binds _lines with arguments path: Path . | Defines the callable during module or class initialization; body runs on invocation. | _lines |
| 49 | with path.open("rb") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 50 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 51 | line = f.readline(MAX_LINE_BYTES + 1) | Assignment / annotation | Updates line from f.readline(MAX_LINE_BYTES + 1). | Evaluated in _lines; state changes may affect later calls. | line |
| 52 | if not line: | Conditional | Checks not line. | Only the matching branch executes in _lines. | Branch body |
| 53 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 54 | yield line | Statement / continuation | Contributes yield line to the surrounding expression, declaration or configuration. | Interpreted in _lines; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | class ReplayService: | Class definition | Binds ReplayService with bases object. | Class body is evaluated when the definition is reached. | ReplayService |
| 58 | def __init__(self, registry, data_dir: Optional[str], logs=None) -&gt; None:  # type: ignore[no-untyped-def] | Function definition | Binds __init__ with arguments self, registry, data_dir: Optional[str], logs=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 59 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._registry |
| 60 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._logs |
| 61 | self._replay_dir = Path(data_dir) / "replay" if data_dir else None | Assignment / annotation | Updates self._replay_dir from Path(data_dir) / 'replay' if data_dir else None. | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._replay_dir |
| 62 | # Imports are written only into the dashboard's own directory, never inside a robot project. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | self._write_refused: Optional[str] = None | Assignment / annotation | Updates self._write_refused from None. | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._write_refused |
| 64 | if self._replay_dir is not None: | Conditional | Checks self._replay_dir is not None. | Only the matching branch executes in ReplayService.__init__. | Branch body |
| 65 | resolved = self._replay_dir.resolve() | Assignment / annotation | Updates resolved from self._replay_dir.resolve(). | Evaluated in ReplayService.__init__; state changes may affect later calls. | resolved |
| 66 | for d in registry.list(): | Iteration | Binds d for members of registry.list(). | Repeats the enclosed operations in ReplayService.__init__. | Loop body |
| 67 | root = Path(d.workspace).resolve() | Assignment / annotation | Updates root from Path(d.workspace).resolve(). | Evaluated in ReplayService.__init__; state changes may affect later calls. | root |
| 68 | if resolved == root or root in resolved.parents: | Conditional | Checks resolved == root or root in resolved.parents. | Only the matching branch executes in ReplayService.__init__. | Branch body |
| 69 | self._write_refused = f"{self._replay_dir} is inside the {d.name} project" | Assignment / annotation | Updates self._write_refused from f'{self._replay_dir} is inside the {d.name} project'. | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._write_refused |
| 70 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._lock |
| 71 | self._cache: "OrderedDict[tuple[str, int, int], LoadedSession]" = OrderedDict() | Assignment / annotation | Updates self._cache from OrderedDict(). | Evaluated in ReplayService.__init__; state changes may affect later calls. | self._cache |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | # ---- sources ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def _robots(self) -&gt; dict[str, tuple[str, str]]: | Function definition | Binds _robots with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _robots |
| 76 | return {d.id: (d.name, d.model) for d in self._registry.list()} | Return | Exits with {d.id: (d.name, d.model) for d in self._registry.list()}. | Control and any result return to the caller. | Caller |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def _sources(self) -&gt; list[ReplaySource]: | Function definition | Binds _sources with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _sources |
| 79 | sources = [s for a in self._registry.adapters() for s in a.replay_sources()] | Assignment / annotation | Updates sources from [s for a in self._registry.adapters() for s in a.replay_sources()]. | Evaluated in ReplayService._sources; state changes may affect later calls. | sources |
| 80 | if self._replay_dir is not None: | Conditional | Checks self._replay_dir is not None. | Only the matching branch executes in ReplayService._sources. | Branch body |
| 81 | sources.append(ReplaySource(name="Dashboard replay sessions", root=self._replay_dir, pattern=DASHBOARD_PATTERN, | Function or method call | Applies sources.append to ReplaySource(name='Dashboard replay sessions', root=self._replay_dir, pattern=DASHBOARD_PATTERN, source_type='dashboard', robot_id=None). | Runs when ReplayService._sources reaches the expression. | sources.append |
| 82 | source_type="dashboard", robot_id=None)) | Statement / continuation | Contributes source_type="dashboard", robot_id=None)) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._sources; effects depend on adjacent lines. | Enclosing construct |
| 83 | return sources | Return | Exits with sources. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def _load(self, path: Path, source: ReplaySource) -&gt; LoadedSession: | Function definition | Binds _load with arguments self, path: Path, source: ReplaySource . | Defines the callable during module or class initialization; body runs on invocation. | _load |
| 86 | stat = path.stat() | Assignment / annotation | Updates stat from path.stat(). | Evaluated in ReplayService._load; state changes may affect later calls. | stat |
| 87 | key = (str(path), stat.st_mtime_ns, stat.st_size) | Assignment / annotation | Updates key from (str(path), stat.st_mtime_ns, stat.st_size). | Evaluated in ReplayService._load; state changes may affect later calls. | key |
| 88 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 89 | if key in self._cache: | Conditional | Checks key in self._cache. | Only the matching branch executes in ReplayService._load. | Branch body |
| 90 | self._cache.move_to_end(key) | Function or method call | Applies self._cache.move_to_end to key. | Runs when ReplayService._load reaches the expression. | self._cache.move_to_end |
| 91 | return self._cache[key] | Return | Exits with self._cache[key]. | Control and any result return to the caller. | Caller |
| 92 | if stat.st_size &gt; MAX_FILE_BYTES: | Conditional | Checks stat.st_size &gt; MAX_FILE_BYTES. | Only the matching branch executes in ReplayService._load. | Branch body |
| 93 | info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id, | Assignment / annotation | Updates info from ReplaySessionInfo(session_id=f'{source.session_prefix}{path.name.split('.')[0]}', robot_id=source.robot_id, schema_version=CURRENT_SCHEMA_VERSION, source_type=…. | Evaluated in ReplayService._load; state changes may affect later calls. | info |
| 94 | schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name, | Statement / continuation | Contributes schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name, to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._load; effects depend on adjacent lines. | Enclosing construct |
| 95 | status="invalid", issues=[ReplayIssue(severity="error", code="file_too_large", | Function or method call | Applies ReplayIssue to the configured arguments. | Runs when ReplayService._load reaches the expression. | ReplayIssue |
| 96 | message=f"larger than {MAX_FILE_BYTES} bytes")]) | Statement / continuation | Contributes message=f"larger than {MAX_FILE_BYTES} bytes")]) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._load; effects depend on adjacent lines. | Enclosing construct |
| 97 | return LoadedSession(info=info) | Return | Exits with LoadedSession(info=info). | Control and any result return to the caller. | Caller |
| 98 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._load; effects depend on adjacent lines. | Enclosing construct |
| 99 | loaded = load_session(_lines(path), source, file_name=path.name, robots=self._robots(), created_at=stat.st_mtime * 1000.0) | Assignment / annotation | Updates loaded from load_session(_lines(path), source, file_name=path.name, robots=self._robots(), created_at=stat.st_mtime * 1000.0). | Evaluated in ReplayService._load; state changes may affect later calls. | loaded |
| 100 | except (OSError, UnicodeDecodeError) as exc: | Statement / continuation | Contributes except (OSError, UnicodeDecodeError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._load; effects depend on adjacent lines. | Enclosing construct |
| 101 | info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id, | Assignment / annotation | Updates info from ReplaySessionInfo(session_id=f'{source.session_prefix}{path.name.split('.')[0]}', robot_id=source.robot_id, schema_version=CURRENT_SCHEMA_VERSION, source_type=…. | Evaluated in ReplayService._load; state changes may affect later calls. | info |
| 102 | schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name, | Statement / continuation | Contributes schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name, to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._load; effects depend on adjacent lines. | Enclosing construct |
| 103 | status="invalid", issues=[ReplayIssue(severity="error", code="unreadable", message=type(exc).__name__)]) | Function or method call | Applies ReplayIssue to the configured arguments. | Runs when ReplayService._load reaches the expression. | ReplayIssue |
| 104 | return LoadedSession(info=info) | Return | Exits with LoadedSession(info=info). | Control and any result return to the caller. | Caller |
| 105 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 106 | self._cache[key] = loaded | Assignment / annotation | Updates self._cache[key] from loaded. | Evaluated in ReplayService._load; state changes may affect later calls. | self._cache[key] |
| 107 | while len(self._cache) &gt; CACHE_SESSIONS: | Conditional loop | Repeats while len(self._cache) &gt; CACHE_SESSIONS is true. | Runs until the guard changes or control exits. | Loop body |
| 108 | self._cache.popitem(last=False) | Function or method call | Applies self._cache.popitem to the configured arguments. | Runs when ReplayService._load reaches the expression. | self._cache.popitem |
| 109 | return loaded | Return | Exits with loaded. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def _discover(self) -&gt; tuple[list[tuple[Path, ReplaySource, LoadedSession]], list[str], list[ReplayIssue]]: | Function definition | Binds _discover with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _discover |
| 112 | found, roots, issues = [], [], [] | Assignment / annotation | Updates (found, roots, issues) from ([], [], []). | Evaluated in ReplayService._discover; state changes may affect later calls. | (found, roots, issues) |
| 113 | seen: set[str] = set() | Assignment / annotation | Updates seen from set(). | Evaluated in ReplayService._discover; state changes may affect later calls. | seen |
| 114 | for source in self._sources(): | Iteration | Binds source for members of self._sources(). | Repeats the enclosed operations in ReplayService._discover. | Loop body |
| 115 | roots.append(source.name) | Function or method call | Applies roots.append to source.name. | Runs when ReplayService._discover reaches the expression. | roots.append |
| 116 | if not source.root.is_dir(): | Conditional | Checks not source.root.is_dir(). | Only the matching branch executes in ReplayService._discover. | Branch body |
| 117 | issues.append(ReplayIssue(severity="info", code="root_missing", message=f"{source.name}: no recordings directory")) | Function or method call | Applies issues.append to ReplayIssue(severity='info', code='root_missing', message=f'{source.name}: no recordings directory'). | Runs when ReplayService._discover reaches the expression. | issues.append |
| 118 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._discover; effects depend on adjacent lines. | Enclosing construct |
| 119 | files = sorted(p for p in source.root.glob(source.pattern) if p.is_file() and not p.is_symlink()) | Assignment / annotation | Updates files from sorted((p for p in source.root.glob(source.pattern) if p.is_file() and (not p.is_symlink()))). | Evaluated in ReplayService._discover; state changes may affect later calls. | files |
| 120 | if len(files) &gt; MAX_FILES_PER_ROOT: | Conditional | Checks len(files) &gt; MAX_FILES_PER_ROOT. | Only the matching branch executes in ReplayService._discover. | Branch body |
| 121 | issues.append(ReplayIssue(severity="warning", code="too_many_files", message=f"{source.name}: first {MAX_FILES_PER_ROOT} files only")) | Function or method call | Applies issues.append to ReplayIssue(severity='warning', code='too_many_files', message=f'{source.name}: first {MAX_FILES_PER_ROOT} files only'). | Runs when ReplayService._discover reaches the expression. | issues.append |
| 122 | for path in files[:MAX_FILES_PER_ROOT]: | Iteration | Binds path for members of files[:MAX_FILES_PER_ROOT]. | Repeats the enclosed operations in ReplayService._discover. | Loop body |
| 123 | loaded = self._load(path, source) | Assignment / annotation | Updates loaded from self._load(path, source). | Evaluated in ReplayService._discover; state changes may affect later calls. | loaded |
| 124 | if loaded.info.session_id in seen: | Conditional | Checks loaded.info.session_id in seen. | Only the matching branch executes in ReplayService._discover. | Branch body |
| 125 | dup = loaded.info.model_copy(update={"status": "invalid", "frame_count": 0, "issues": [*loaded.info.issues, ReplayIssue( | Assignment / annotation | Updates dup from loaded.info.model_copy(update={'status': 'invalid', 'frame_count': 0, 'issues': [*loaded.info.issues, ReplayIssue(severity='error', code='duplicate_session_id'…. | Evaluated in ReplayService._discover; state changes may affect later calls. | dup |
| 126 | severity="error", code="duplicate_session_id", message=f"another file already uses {loaded.info.session_id}")]}) | Statement / continuation | Contributes severity="error", code="duplicate_session_id", message=f"another file already uses {loaded.info.session_id}")]}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._discover; effects depend on adjacent lines. | Enclosing construct |
| 127 | loaded = LoadedSession(info=dup) | Assignment / annotation | Updates loaded from LoadedSession(info=dup). | Evaluated in ReplayService._discover; state changes may affect later calls. | loaded |
| 128 | seen.add(loaded.info.session_id) | Function or method call | Applies seen.add to loaded.info.session_id. | Runs when ReplayService._discover reaches the expression. | seen.add |
| 129 | found.append((path, source, loaded)) | Function or method call | Applies found.append to (path, source, loaded). | Runs when ReplayService._discover reaches the expression. | found.append |
| 130 | return found, roots, issues | Return | Exits with (found, roots, issues). | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | # ---- reads ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def sessions(self) -&gt; ReplaySessionList: | Function definition | Binds sessions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sessions |
| 135 | found, roots, issues = self._discover() | Assignment / annotation | Updates (found, roots, issues) from self._discover(). | Evaluated in ReplayService.sessions; state changes may affect later calls. | (found, roots, issues) |
| 136 | return ReplaySessionList(sessions=[s.info for _, _, s in found], roots=roots, issues=issues) | Return | Exits with ReplaySessionList(sessions=[s.info for _, _, s in found], roots=roots, issues=issues). | Control and any result return to the caller. | Caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def _session(self, session_id: str) -&gt; LoadedSession: | Function definition | Binds _session with arguments self, session_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _session |
| 139 | found, _, _ = self._discover() | Assignment / annotation | Updates (found, _, _) from self._discover(). | Evaluated in ReplayService._session; state changes may affect later calls. | (found, _, _) |
| 140 | match = next((s for _, _, s in found if s.info.session_id == session_id), None) | Assignment / annotation | Updates match from next((s for _, _, s in found if s.info.session_id == session_id), None). | Evaluated in ReplayService._session; state changes may affect later calls. | match |
| 141 | if match is None: | Conditional | Checks match is None. | Only the matching branch executes in ReplayService._session. | Branch body |
| 142 | raise ApiProblem(ErrorCode.NOT_FOUND, f"No replay session {session_id}", details={"session_id": session_id}) | Exception | Raises ApiProblem(ErrorCode.NOT_FOUND, f'No replay session {session_id}', details={'session_id': session_id}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 143 | return match | Return | Exits with match. | Control and any result return to the caller. | Caller |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def session(self, session_id: str) -&gt; ReplaySessionInfo: | Function definition | Binds session with arguments self, session_id: str . | Defines the callable during module or class initialization; body runs on invocation. | session |
| 146 | return self._session(session_id).info | Return | Exits with self._session(session_id).info. | Control and any result return to the caller. | Caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | def _playable(self, session_id: str) -&gt; LoadedSession: | Function definition | Binds _playable with arguments self, session_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _playable |
| 149 | loaded = self._session(session_id) | Assignment / annotation | Updates loaded from self._session(session_id). | Evaluated in ReplayService._playable; state changes may affect later calls. | loaded |
| 150 | if loaded.info.status != "valid": | Conditional | Checks loaded.info.status != 'valid'. | Only the matching branch executes in ReplayService._playable. | Branch body |
| 151 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay session {session_id} is {loaded.info.status}; it cannot be played", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Replay session {session_id} is {loaded.info.status}; it cannot be played', robot_id=loaded.info.robot_id…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 152 | robot_id=loaded.info.robot_id, details={"session_id": session_id, "status": loaded.info.status}) | Statement / continuation | Contributes robot_id=loaded.info.robot_id, details={"session_id": session_id, "status": loaded.info.status}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._playable; effects depend on adjacent lines. | Enclosing construct |
| 153 | return loaded | Return | Exits with loaded. | Control and any result return to the caller. | Caller |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | def frames(self, session_id: str, after_sequence: Optional[int] = None, limit: int = 200, stream: Optional[str] = None) -&gt; ReplayFramePage: | Function definition | Binds frames with arguments self, session_id: str, after_sequence: Optional[int]=None, limit: int=200, stream: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | frames |
| 156 | if not 1 &lt;= limit &lt;= MAX_PAGE: | Conditional | Checks not 1 &lt;= limit &lt;= MAX_PAGE. | Only the matching branch executes in ReplayService.frames. | Branch body |
| 157 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"limit must be 1..{MAX_PAGE}", details={"limit": limit}) | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'limit must be 1..{MAX_PAGE}', details={'limit': limit}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 158 | loaded = self._playable(session_id) | Assignment / annotation | Updates loaded from self._playable(session_id). | Evaluated in ReplayService.frames; state changes may affect later calls. | loaded |
| 159 | frames = loaded.frames | Assignment / annotation | Updates frames from loaded.frames. | Evaluated in ReplayService.frames; state changes may affect later calls. | frames |
| 160 | start = 0 if after_sequence is None else bisect.bisect_right([f.sequence for f in frames], after_sequence) | Assignment / annotation | Updates start from 0 if after_sequence is None else bisect.bisect_right([f.sequence for f in frames], after_sequence). | Evaluated in ReplayService.frames; state changes may affect later calls. | start |
| 161 | page, i = [], start | Assignment / annotation | Updates (page, i) from ([], start). | Evaluated in ReplayService.frames; state changes may affect later calls. | (page, i) |
| 162 | while i &lt; len(frames) and len(page) &lt; limit: | Conditional loop | Repeats while i &lt; len(frames) and len(page) &lt; limit is true. | Runs until the guard changes or control exits. | Loop body |
| 163 | if stream is None or frames[i].stream == stream: | Conditional | Checks stream is None or frames[i].stream == stream. | Only the matching branch executes in ReplayService.frames. | Branch body |
| 164 | page.append(frames[i]) | Function or method call | Applies page.append to frames[i]. | Runs when ReplayService.frames reaches the expression. | page.append |
| 165 | i += 1 | Assignment / annotation | Updates i from 1. | Evaluated in ReplayService.frames; state changes may affect later calls. | i |
| 166 | more = any(stream is None or f.stream == stream for f in frames[i:]) if i &lt; len(frames) else False | Assignment / annotation | Updates more from any((stream is None or f.stream == stream for f in frames[i:])) if i &lt; len(frames) else False. | Evaluated in ReplayService.frames; state changes may affect later calls. | more |
| 167 | return ReplayFramePage(session_id=session_id, robot_id=loaded.info.robot_id, frames=page, total=len(frames), | Return | Exits with ReplayFramePage(session_id=session_id, robot_id=loaded.info.robot_id, frames=page, total=len(frames), next_after_sequence=page[-1].sequence if p…. | Control and any result return to the caller. | Caller |
| 168 | next_after_sequence=page[-1].sequence if page and more else None) | Statement / continuation | Contributes next_after_sequence=page[-1].sequence if page and more else None) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.frames; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | def state(self, session_id: str, at_ns: Optional[int] = None, offset_ns: Optional[int] = None) -&gt; ReplayState: | Function definition | Binds state with arguments self, session_id: str, at_ns: Optional[int]=None, offset_ns: Optional[int]=None . | Defines the callable during module or class initialization; body runs on invocation. | state |
| 171 | """Seek: the latest frame of each stream at or before the instant; later frames are not shown. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | The instant is ``at_ns`` (absolute) or ``offset_ns`` (from the session start), exactly one. | Statement / continuation | Contributes The instant is ``at_ns`` (absolute) or ``offset_ns`` (from the session start), exactly one. to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.state; effects depend on adjacent lines. | Enclosing construct |
| 174 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.state; effects depend on adjacent lines. | Enclosing construct |
| 175 | if (at_ns is None) == (offset_ns is None): | Conditional | Checks (at_ns is None) == (offset_ns is None). | Only the matching branch executes in ReplayService.state. | Branch body |
| 176 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "Give exactly one of at_ns and offset_ns") | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, 'Give exactly one of at_ns and offset_ns'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 177 | loaded = self._playable(session_id) | Assignment / annotation | Updates loaded from self._playable(session_id). | Evaluated in ReplayService.state; state changes may affect later calls. | loaded |
| 178 | info, frames = loaded.info, loaded.frames | Assignment / annotation | Updates (info, frames) from (loaded.info, loaded.frames). | Evaluated in ReplayService.state; state changes may affect later calls. | (info, frames) |
| 179 | start, end = info.started_at_ns or 0, info.ended_at_ns or 0 | Assignment / annotation | Updates (start, end) from (info.started_at_ns or 0, info.ended_at_ns or 0). | Evaluated in ReplayService.state; state changes may affect later calls. | (start, end) |
| 180 | at = min(max(at_ns if at_ns is not None else start + (offset_ns or 0), start), end) | Assignment / annotation | Updates at from min(max(at_ns if at_ns is not None else start + (offset_ns or 0), start), end). | Evaluated in ReplayService.state; state changes may affect later calls. | at |
| 181 | n = bisect.bisect_right(loaded.times, at) | Assignment / annotation | Updates n from bisect.bisect_right(loaded.times, at). | Evaluated in ReplayService.state; state changes may affect later calls. | n |
| 182 | latest: dict[str, int] = {} | Assignment / annotation | Updates latest from {}. | Evaluated in ReplayService.state; state changes may affect later calls. | latest |
| 183 | events: list[int] = [] | Assignment / annotation | Updates events from []. | Evaluated in ReplayService.state; state changes may affect later calls. | events |
| 184 | for i in range(n): | Iteration | Binds i for members of range(n). | Repeats the enclosed operations in ReplayService.state. | Loop body |
| 185 | f = frames[i] | Assignment / annotation | Updates f from frames[i]. | Evaluated in ReplayService.state; state changes may affect later calls. | f |
| 186 | if f.kind in ("telemetry", "unknown"): | Conditional | Checks f.kind in ('telemetry', 'unknown'). | Only the matching branch executes in ReplayService.state. | Branch body |
| 187 | latest[f.stream] = i | Assignment / annotation | Updates latest[f.stream] from i. | Evaluated in ReplayService.state; state changes may affect later calls. | latest[f.stream] |
| 188 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.state; effects depend on adjacent lines. | Enclosing construct |
| 189 | events.append(i) | Function or method call | Applies events.append to i. | Runs when ReplayService.state reaches the expression. | events.append |
| 190 | return ReplayState(session_id=session_id, robot_id=info.robot_id, at_ns=at, offset_ns=at - start, started_at_ns=start, | Return | Exits with ReplayState(session_id=session_id, robot_id=info.robot_id, at_ns=at, offset_ns=at - start, started_at_ns=start, ended_at_ns=end, duration_ns=end…. | Control and any result return to the caller. | Caller |
| 191 | ended_at_ns=end, duration_ns=end - start, frame_index=n - 1 if n else None, frames_seen=n, | Statement / continuation | Contributes ended_at_ns=end, duration_ns=end - start, frame_index=n - 1 if n else None, frames_seen=n, to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.state; effects depend on adjacent lines. | Enclosing construct |
| 192 | streams=[frames[i] for i in sorted(latest.values())], events=[frames[i] for i in events[-MAX_EVENTS:]]) | Function or method call | Applies sorted to latest.values(). | Runs when ReplayService.state reaches the expression. | sorted |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | # ---- import (data only, into the dashboard's own directory) ----------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | def import_session(self, body: ReplayImportRequest) -&gt; ReplayImportResult: | Function definition | Binds import_session with arguments self, body: ReplayImportRequest . | Defines the callable during module or class initialization; body runs on invocation. | import_session |
| 197 | if self._replay_dir is None or self._write_refused: | Conditional | Checks self._replay_dir is None or self._write_refused. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 198 | raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, | Exception | Raises ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f'Replay import is unavailable: {self._write_refused or 'no dashboard data directory is configured'…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 199 | f"Replay import is unavailable: {self._write_refused or 'no dashboard data directory is configured'}", | Statement / continuation | Contributes f"Replay import is unavailable: {self._write_refused or 'no dashboard data directory is configured'}", to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 200 | details={"capability": "replay_import"}) | Statement / continuation | Contributes details={"capability": "replay_import"}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 201 | raw = body.content.encode("utf-8") | Assignment / annotation | Updates raw from body.content.encode('utf-8'). | Evaluated in ReplayService.import_session; state changes may affect later calls. | raw |
| 202 | if len(raw) &gt; MAX_IMPORT_BYTES: | Conditional | Checks len(raw) &gt; MAX_IMPORT_BYTES. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 203 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import is limited to {MAX_IMPORT_BYTES} bytes", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Replay import is limited to {MAX_IMPORT_BYTES} bytes', details={'size': len(raw), 'limit': MAX_IMPORT_BY…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 204 | details={"size": len(raw), "limit": MAX_IMPORT_BYTES}) | Function or method call | Applies len to raw. | Runs when ReplayService.import_session reaches the expression. | len |
| 205 | lines = raw.splitlines() | Assignment / annotation | Updates lines from raw.splitlines(). | Evaluated in ReplayService.import_session; state changes may affect later calls. | lines |
| 206 | first = next((ln for ln in lines if ln.strip()), b"") | Assignment / annotation | Updates first from next((ln for ln in lines if ln.strip()), b''). | Evaluated in ReplayService.import_session; state changes may affect later calls. | first |
| 207 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 208 | head = parse_json(first.decode("utf-8")) | Assignment / annotation | Updates head from parse_json(first.decode('utf-8')). | Evaluated in ReplayService.import_session; state changes may affect later calls. | head |
| 209 | except (ValueError, UnicodeDecodeError) as exc: | Statement / continuation | Contributes except (ValueError, UnicodeDecodeError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 210 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a replay file: {str(exc)[:120]}") from exc | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Not a replay file: {str(exc)[:120]}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 211 | stem = body.file_name.split(".")[0] | Assignment / annotation | Updates stem from body.file_name.split('.')[0]. | Evaluated in ReplayService.import_session; state changes may affect later calls. | stem |
| 212 | dashboard = ReplaySource(name="import", root=self._replay_dir, pattern=DASHBOARD_PATTERN, source_type="dashboard", robot_id=None) | Assignment / annotation | Updates dashboard from ReplaySource(name='import', root=self._replay_dir, pattern=DASHBOARD_PATTERN, source_type='dashboard', robot_id=None). | Evaluated in ReplayService.import_session; state changes may affect later calls. | dashboard |
| 213 | if isinstance(head, dict) and head.get("type") == "replay_session": | Conditional | Checks isinstance(head, dict) and head.get('type') == 'replay_session'. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 214 | content = raw | Assignment / annotation | Updates content from raw. | Evaluated in ReplayService.import_session; state changes may affect later calls. | content |
| 215 | else:  # a header-less recording: only for a robot that declares that format | Statement / continuation | Contributes else: # a header-less recording: only for a robot that declares that format to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 216 | robot = self._registry.adapter(body.robot_id) if body.robot_id else None | Assignment / annotation | Updates robot from self._registry.adapter(body.robot_id) if body.robot_id else None. | Evaluated in ReplayService.import_session; state changes may affect later calls. | robot |
| 217 | header_less = [s for s in (robot.replay_sources() if robot else []) if s.normalize is not None] | Assignment / annotation | Updates header_less from [s for s in (robot.replay_sources() if robot else []) if s.normalize is not None]. | Evaluated in ReplayService.import_session; state changes may affect later calls. | header_less |
| 218 | if not header_less: | Conditional | Checks not header_less. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 219 | raise ApiProblem(ErrorCode.INVALID_REQUEST, "A file without a replay_session header needs the robot_id of a robot " | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, 'A file without a replay_session header needs the robot_id of a robot that records that format', details={…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 220 | "that records that format", details={"robot_id": body.robot_id}) | Statement / continuation | Contributes "that records that format", details={"robot_id": body.robot_id}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 221 | recorded = load_session(lines, header_less[0], file_name=f"{stem}.replay.jsonl", robots=self._robots()) | Assignment / annotation | Updates recorded from load_session(lines, header_less[0], file_name=f'{stem}.replay.jsonl', robots=self._robots()). | Evaluated in ReplayService.import_session; state changes may affect later calls. | recorded |
| 222 | if recorded.info.status != "valid": | Conditional | Checks recorded.info.status != 'valid'. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 223 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {recorded.info.status}", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Replay import refused: session is {recorded.info.status}', details={'status': recorded.info.status, 'iss…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 224 | details={"status": recorded.info.status, "issues": [i.model_dump() for i in recorded.info.issues[:5]]}) | Function or method call | Applies i.model_dump to the configured arguments. | Runs when ReplayService.import_session reaches the expression. | i.model_dump |
| 225 | content = self._as_dashboard_file(recorded, stem) | Assignment / annotation | Updates content from self._as_dashboard_file(recorded, stem). | Evaluated in ReplayService.import_session; state changes may affect later calls. | content |
| 226 | # What is stored is exactly what discovery will read back. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | loaded = load_session(content.splitlines(), dashboard, file_name=f"{stem}.replay.jsonl", robots=self._robots()) | Assignment / annotation | Updates loaded from load_session(content.splitlines(), dashboard, file_name=f'{stem}.replay.jsonl', robots=self._robots()). | Evaluated in ReplayService.import_session; state changes may affect later calls. | loaded |
| 228 | if loaded.info.status != "valid": | Conditional | Checks loaded.info.status != 'valid'. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 229 | raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {loaded.info.status}", | Exception | Raises ApiProblem(ErrorCode.INVALID_REQUEST, f'Replay import refused: session is {loaded.info.status}', robot_id=loaded.info.robot_id, details={'status…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 230 | robot_id=loaded.info.robot_id, | Statement / continuation | Contributes robot_id=loaded.info.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 231 | details={"status": loaded.info.status, "issues": [i.model_dump() for i in loaded.info.issues[:5]]}) | Function or method call | Applies i.model_dump to the configured arguments. | Runs when ReplayService.import_session reaches the expression. | i.model_dump |
| 232 | if any(s.info.session_id == loaded.info.session_id for _, _, s in self._discover()[0]): | Conditional | Checks any((s.info.session_id == loaded.info.session_id for _, _, s in self._discover()[0])). | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 233 | raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"A session {loaded.info.session_id} already exists", | Exception | Raises ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f'A session {loaded.info.session_id} already exists', details={'session_id': loaded.info.session_id}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 234 | details={"session_id": loaded.info.session_id}) | Statement / continuation | Contributes details={"session_id": loaded.info.session_id}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 235 | target = (self._replay_dir / f"{stem}.replay.jsonl").resolve() | Assignment / annotation | Updates target from (self._replay_dir / f'{stem}.replay.jsonl').resolve(). | Evaluated in ReplayService.import_session; state changes may affect later calls. | target |
| 236 | if target.parent != self._replay_dir.resolve() or target.exists(): | Conditional | Checks target.parent != self._replay_dir.resolve() or target.exists(). | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 237 | raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"{target.name} cannot be written", details={"file_name": body.file_name}) | Exception | Raises ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f'{target.name} cannot be written', details={'file_name': body.file_name}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 238 | self._replay_dir.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self._replay_dir.mkdir to the configured arguments. | Runs when ReplayService.import_session reaches the expression. | self._replay_dir.mkdir |
| 239 | fd, tmp = tempfile.mkstemp(dir=self._replay_dir, prefix=".import-", suffix=".tmp") | Assignment / annotation | Updates (fd, tmp) from tempfile.mkstemp(dir=self._replay_dir, prefix='.import-', suffix='.tmp'). | Evaluated in ReplayService.import_session; state changes may affect later calls. | (fd, tmp) |
| 240 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 241 | with os.fdopen(fd, "wb") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 242 | f.write(content) | Function or method call | Applies f.write to content. | Runs when ReplayService.import_session reaches the expression. | f.write |
| 243 | f.flush() | Function or method call | Applies f.flush to the configured arguments. | Runs when ReplayService.import_session reaches the expression. | f.flush |
| 244 | os.fsync(f.fileno()) | Function or method call | Applies os.fsync to f.fileno(). | Runs when ReplayService.import_session reaches the expression. | os.fsync |
| 245 | os.link(tmp, target)  # fails if the target appeared meanwhile: never overwrites | Function or method call | Applies os.link to tmp, target. | Runs when ReplayService.import_session reaches the expression. | os.link |
| 246 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 247 | os.unlink(tmp) | Function or method call | Applies os.unlink to tmp. | Runs when ReplayService.import_session reaches the expression. | os.unlink |
| 248 | result = ReplayImportResult(session=self.session(loaded.info.session_id), stored_as=target.name) | Assignment / annotation | Updates result from ReplayImportResult(session=self.session(loaded.info.session_id), stored_as=target.name). | Evaluated in ReplayService.import_session; state changes may affect later calls. | result |
| 249 | if self._logs is not None: | Conditional | Checks self._logs is not None. | Only the matching branch executes in ReplayService.import_session. | Branch body |
| 250 | self._logs.add(Severity.INFO, "replay", f"Replay session {loaded.info.session_id} imported as {target.name}", | Function or method call | Applies self._logs.add to Severity.INFO, 'replay', f'Replay session {loaded.info.session_id} imported as {target.name}'. | Runs when ReplayService.import_session reaches the expression. | self._logs.add |
| 251 | robot_id=loaded.info.robot_id, category="replay", code="replay_imported", session_id=loaded.info.session_id, | Statement / continuation | Contributes robot_id=loaded.info.robot_id, category="replay", code="replay_imported", session_id=loaded.info.session_id, to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 252 | details={"frames": loaded.info.frame_count}) | Statement / continuation | Contributes details={"frames": loaded.info.frame_count}) to the surrounding expression, declaration or configuration. | Interpreted in ReplayService.import_session; effects depend on adjacent lines. | Enclosing construct |
| 253 | return result | Return | Exits with result. | Control and any result return to the caller. | Caller |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in ReplayService; effects depend on adjacent lines. | Enclosing construct |
| 256 | def _as_dashboard_file(loaded: LoadedSession, stem: str) -&gt; bytes: | Function definition | Binds _as_dashboard_file with arguments loaded: LoadedSession, stem: str . | Defines the callable during module or class initialization; body runs on invocation. | _as_dashboard_file |
| 257 | info = loaded.info | Assignment / annotation | Updates info from loaded.info. | Evaluated in ReplayService._as_dashboard_file; state changes may affect later calls. | info |
| 258 | header = {"type": "replay_session", "schema_version": CURRENT_SCHEMA_VERSION, "session_id": f"import-{stem}", | Assignment / annotation | Updates header from {'type': 'replay_session', 'schema_version': CURRENT_SCHEMA_VERSION, 'session_id': f'import-{stem}', 'robot_id': info.robot_id, 'notes': f'imported {info.sourc…. | Evaluated in ReplayService._as_dashboard_file; state changes may affect later calls. | header |
| 259 | "robot_id": info.robot_id, "notes": f"imported {info.source_type} recording"} | Statement / continuation | Contributes "robot_id": info.robot_id, "notes": f"imported {info.source_type} recording"} to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._as_dashboard_file; effects depend on adjacent lines. | Enclosing construct |
| 260 | rows = [json.dumps(header)] + [json.dumps({"sequence": f.sequence, "timestamp_ns": f.timestamp_ns, "stream": f.stream, | Assignment / annotation | Updates rows from [json.dumps(header)] + [json.dumps({'sequence': f.sequence, 'timestamp_ns': f.timestamp_ns, 'stream': f.stream, 'payload': f.payload}) for f in loaded.frames]. | Evaluated in ReplayService._as_dashboard_file; state changes may affect later calls. | rows |
| 261 | "payload": f.payload}) for f in loaded.frames] | Statement / continuation | Contributes "payload": f.payload}) for f in loaded.frames] to the surrounding expression, declaration or configuration. | Interpreted in ReplayService._as_dashboard_file; effects depend on adjacent lines. | Enclosing construct |
| 262 | return ("\\n".join(rows) + "\\n").encode("utf-8") | Return | Exits with ('\\n'.join(rows) + '\\n').encode('utf-8'). | Control and any result return to the caller. | Caller |

<a id="f-d3f2db56d45a43"></a>

#### 10.360 Booster_T2/dashboard/backend/app/services/robot_scope.py

- Package and format — · python · dashboard Python service. 138 lines.
- Role Robot lookup and path routing for robot-scoped routes (Stages 06–07)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/motion_requests.py](#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/perception_service.py](#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions RobotScope L40, __init__ L41, resolve L46, descriptor L63, integration_problem L67, _available L77, telemetry L88, teleop L93, motions L98, navigation L103, status L111, capabilities L129.

**Original source with line numbers**

```python
    1  """Robot lookup and path routing for robot-scoped routes (Stages 06–07).
    2  
    3  The one place where a robot id from a request becomes a robot path:
    4  
    5      robot_id ─▶ RobotRegistry.adapter()        404 ROBOT_NOT_FOUND
    6               ─▶ adapter.availability(key)       501 CAPABILITY_UNSUPPORTED
    7                                                  409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE
    8                                                  503 CAPABILITY_UNAVAILABLE (no path of its own)
    9               ─▶ adapter.paths.<key>             the robot's own path
   10  
   11  Since Stage 07 the adapter decides capability support and path ownership
   12  (gap G28); this class holds no service and knows no robot. A request for a
   13  robot is only ever served by that robot's adapter. Lookups never create a
   14  robot runtime.
   15  
   16  ``"active"`` may stand for the selected robot in reads. Commands must name
   17  their robot (docs/stage06_common_backend_api.md section 5).
   18  """
   19  
   20  from __future__ import annotations
   21  
   22  import time
   23  from typing import Optional
   24  
   25  from app.models.common import ErrorCode
   26  from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse
   27  from app.models.robots import RobotDescriptor
   28  from app.robots.base import RobotAdapter
   29  from app.robots.capabilities import integration_block
   30  from app.robots.paths import PATH_KEYS, MotionPath, NavigationPath, PathKey, TelemetryPath, TeleopPath
   31  from app.robots.registry import RobotRegistry
   32  from app.services.errors import ApiProblem
   33  
   34  ACTIVE_ALIAS = "active"
   35  
   36  # Codes whose error details also name the robot's integration state.
   37  _INTEGRATION_CODES = {ErrorCode.ROBOT_INTEGRATION_PENDING, ErrorCode.ROBOT_UNAVAILABLE}
   38  
   39  
   40  class RobotScope:
   41      def __init__(self, registry: RobotRegistry) -> None:
   42          self._registry = registry
   43  
   44      # ---- lookup ---------------------------------------------------------
   45  
   46      def resolve(self, robot_id: str, *, allow_active: bool = False) -> RobotAdapter:
   47          """The adapter for ``robot_id``; ``"active"`` only when allowed (reads)."""
   48          if robot_id == ACTIVE_ALIAS:
   49              if not allow_active:
   50                  raise ApiProblem(
   51                      ErrorCode.EXPLICIT_ROBOT_REQUIRED,
   52                      "Commands must name their target robot; 'active' is accepted for reads only",
   53                      details={"robot_id": robot_id},
   54                  )
   55              selected = self._registry.active().id
   56              adapter = self._registry.adapter(selected)
   57          else:
   58              adapter = self._registry.adapter(robot_id)
   59          if adapter is None:
   60              raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id})
   61          return adapter
   62  
   63      def descriptor(self, robot_id: str, *, allow_active: bool = False) -> RobotDescriptor:
   64          return self.resolve(robot_id, allow_active=allow_active).descriptor
   65  
   66      @staticmethod
   67      def integration_problem(descriptor: RobotDescriptor) -> Optional[ApiProblem]:
   68          """Why the dashboard cannot use (or select) this robot at all, or None."""
   69          block = integration_block(descriptor)
   70          if block is None:
   71              return None
   72          code, message = block
   73          return ApiProblem(code, message, robot_id=descriptor.id, details={"integration_state": descriptor.integration_state})
   74  
   75      # ---- robot paths ----------------------------------------------------
   76  
   77      def _available(self, robot_id: str, key: PathKey, allow_active: bool) -> RobotAdapter:
   78          adapter = self.resolve(robot_id, allow_active=allow_active)
   79          status = adapter.availability(key)
   80          if not status.available:
   81              code = status.error_code or ErrorCode.CAPABILITY_UNAVAILABLE
   82              details: dict[str, str] = {"capability": key}
   83              if code in _INTEGRATION_CODES:
   84                  details["integration_state"] = adapter.descriptor.integration_state
   85              raise ApiProblem(code, status.detail, robot_id=adapter.robot_id, details=details)
   86          return adapter
   87  
   88      def telemetry(self, robot_id: str) -> TelemetryPath:
   89          path = self._available(robot_id, "telemetry", allow_active=True).paths.telemetry
   90          assert path is not None  # availability() checked it
   91          return path
   92  
   93      def teleop(self, robot_id: str, *, allow_active: bool = False) -> TeleopPath:
   94          path = self._available(robot_id, "teleop", allow_active).paths.teleop
   95          assert path is not None
   96          return path
   97  
   98      def motions(self, robot_id: str, *, allow_active: bool = False) -> MotionPath:
   99          path = self._available(robot_id, "motions", allow_active).paths.motions
  100          assert path is not None
  101          return path
  102  
  103      def navigation(self, robot_id: str) -> NavigationPath:
  104          """The robot's navigation path, for commands: an explicit robot only (Stage 26)."""
  105          path = self._available(robot_id, "navigation", allow_active=False).paths.navigation
  106          assert path is not None
  107          return path
  108  
  109      # ---- reads ----------------------------------------------------------
  110  
  111      def status(self, robot_id: str) -> RobotStatusResponse:
  112          adapter = self.resolve(robot_id, allow_active=True)
  113          descriptor = adapter.descriptor
  114          paths = [adapter.availability(key) for key in PATH_KEYS]  # type: ignore[arg-type]
  115          has_command_path = any(p.available for p in paths if p.key != "telemetry")
  116          return RobotStatusResponse(
  117              robot_id=descriptor.id,
  118              server_time=time.time() * 1000.0,
  119              name=descriptor.name,
  120              integration_state=descriptor.integration_state,
  121              selectable=descriptor.selectable,
  122              selected=self._registry.active().id == descriptor.id,
  123              source=adapter.data_source if paths[0].available else None,
  124              execution_mode=adapter.execution_mode if has_command_path else None,
  125              paths=paths,
  126              runtime=adapter.runtime_status(),
  127          )
  128  
  129      def capabilities(self, robot_id: str) -> RobotCapabilitiesResponse:
  130          adapter = self.resolve(robot_id, allow_active=True)
  131          telemetry = adapter.paths.telemetry if adapter.availability("telemetry").available else None
  132          return RobotCapabilitiesResponse(
  133              robot_id=adapter.robot_id,
  134              server_time=time.time() * 1000.0,
  135              integration_state=adapter.descriptor.integration_state,
  136              capabilities=adapter.capabilities(),
  137              runtime=telemetry.snapshot().capabilities if telemetry is not None else None,
  138          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot lookup and path routing for robot-scoped routes (Stages 06–07). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The one place where a robot id from a request becomes a robot path: | Statement / continuation | Contributes The one place where a robot id from a request becomes a robot path: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | robot_id ─▶ RobotRegistry.adapter()        404 ROBOT_NOT_FOUND | Statement / continuation | Contributes robot_id ─▶ RobotRegistry.adapter() 404 ROBOT_NOT_FOUND to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ─▶ adapter.availability(key)       501 CAPABILITY_UNSUPPORTED | Statement / continuation | Contributes ─▶ adapter.availability(key) 501 CAPABILITY_UNSUPPORTED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | 409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE | Statement / continuation | Contributes 409 ROBOT_INTEGRATION_PENDING / 503 ROBOT_UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | 503 CAPABILITY_UNAVAILABLE (no path of its own) | Statement / continuation | Contributes 503 CAPABILITY_UNAVAILABLE (no path of its own) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ─▶ adapter.paths.&lt;key&gt;             the robot's own path | Statement / continuation | Contributes ─▶ adapter.paths.&lt;key&gt; the robot's own path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | Since Stage 07 the adapter decides capability support and path ownership | Statement / continuation | Contributes Since Stage 07 the adapter decides capability support and path ownership to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | (gap G28); this class holds no service and knows no robot. A request for a | Statement / continuation | Contributes (gap G28); this class holds no service and knows no robot. A request for a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | robot is only ever served by that robot's adapter. Lookups never create a | Statement / continuation | Contributes robot is only ever served by that robot's adapter. Lookups never create a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | robot runtime. | Statement / continuation | Contributes robot runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | ``"active"`` may stand for the selected robot in reads. Commands must name | Statement / continuation | Contributes ``"active"`` may stand for the selected robot in reads. Commands must name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | their robot (docs/stage06_common_backend_api.md section 5). | Statement / continuation | Contributes their robot (docs/stage06_common_backend_api.md section 5). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.common import ErrorCode | Python import | from app.models.common import ErrorCode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse | Python import | from app.models.robot_api import RobotCapabilitiesResponse, RobotStatusResponse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.robots import RobotDescriptor | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.capabilities import integration_block | Python import | from app.robots.capabilities import integration_block | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.robots.paths import PATH_KEYS, MotionPath, NavigationPath, PathKey, TelemetryPath, TeleopPath | Python import | from app.robots.paths import PATH_KEYS, MotionPath, NavigationPath, PathKey, TelemetryPath, TeleopPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.robots.registry import RobotRegistry | Python import | from app.robots.registry import RobotRegistry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | ACTIVE_ALIAS = "active" | Assignment / annotation | Updates ACTIVE_ALIAS from 'active'. | Evaluated in module / file scope; state changes may affect later calls. | ACTIVE_ALIAS |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # Codes whose error details also name the robot's integration state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | _INTEGRATION_CODES = {ErrorCode.ROBOT_INTEGRATION_PENDING, ErrorCode.ROBOT_UNAVAILABLE} | Assignment / annotation | Updates _INTEGRATION_CODES from {ErrorCode.ROBOT_INTEGRATION_PENDING, ErrorCode.ROBOT_UNAVAILABLE}. | Evaluated in module / file scope; state changes may affect later calls. | _INTEGRATION_CODES |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class RobotScope: | Class definition | Binds RobotScope with bases object. | Class body is evaluated when the definition is reached. | RobotScope |
| 41 | def __init__(self, registry: RobotRegistry) -&gt; None: | Function definition | Binds __init__ with arguments self, registry: RobotRegistry . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 42 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in RobotScope.__init__; state changes may affect later calls. | self._registry |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | # ---- lookup --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def resolve(self, robot_id: str, *, allow_active: bool = False) -&gt; RobotAdapter: | Function definition | Binds resolve with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | resolve |
| 47 | """The adapter for ``robot_id``; ``"active"`` only when allowed (reads).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 48 | if robot_id == ACTIVE_ALIAS: | Conditional | Checks robot_id == ACTIVE_ALIAS. | Only the matching branch executes in RobotScope.resolve. | Branch body |
| 49 | if not allow_active: | Conditional | Checks not allow_active. | Only the matching branch executes in RobotScope.resolve. | Branch body |
| 50 | raise ApiProblem( | Exception | Raises ApiProblem(ErrorCode.EXPLICIT_ROBOT_REQUIRED, "Commands must name their target robot; 'active' is accepted for reads only", details={'robot_id':…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 51 | ErrorCode.EXPLICIT_ROBOT_REQUIRED, | Statement / continuation | Contributes ErrorCode.EXPLICIT_ROBOT_REQUIRED, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.resolve; effects depend on adjacent lines. | Enclosing construct |
| 52 | "Commands must name their target robot; 'active' is accepted for reads only", | Statement / continuation | Contributes "Commands must name their target robot; 'active' is accepted for reads only", to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.resolve; effects depend on adjacent lines. | Enclosing construct |
| 53 | details={"robot_id": robot_id}, | Statement / continuation | Contributes details={"robot_id": robot_id}, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.resolve; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | selected = self._registry.active().id | Assignment / annotation | Updates selected from self._registry.active().id. | Evaluated in RobotScope.resolve; state changes may affect later calls. | selected |
| 56 | adapter = self._registry.adapter(selected) | Assignment / annotation | Updates adapter from self._registry.adapter(selected). | Evaluated in RobotScope.resolve; state changes may affect later calls. | adapter |
| 57 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.resolve; effects depend on adjacent lines. | Enclosing construct |
| 58 | adapter = self._registry.adapter(robot_id) | Assignment / annotation | Updates adapter from self._registry.adapter(robot_id). | Evaluated in RobotScope.resolve; state changes may affect later calls. | adapter |
| 59 | if adapter is None: | Conditional | Checks adapter is None. | Only the matching branch executes in RobotScope.resolve. | Branch body |
| 60 | raise ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f"Unknown robot: {robot_id}", details={"robot_id": robot_id}) | Exception | Raises ApiProblem(ErrorCode.ROBOT_NOT_FOUND, f'Unknown robot: {robot_id}', details={'robot_id': robot_id}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | return adapter | Return | Exits with adapter. | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def descriptor(self, robot_id: str, *, allow_active: bool = False) -&gt; RobotDescriptor: | Function definition | Binds descriptor with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | descriptor |
| 64 | return self.resolve(robot_id, allow_active=allow_active).descriptor | Return | Exits with self.resolve(robot_id, allow_active=allow_active).descriptor. | Control and any result return to the caller. | Caller |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in RobotScope; effects depend on adjacent lines. | Enclosing construct |
| 67 | def integration_problem(descriptor: RobotDescriptor) -&gt; Optional[ApiProblem]: | Function definition | Binds integration_problem with arguments descriptor: RobotDescriptor . | Defines the callable during module or class initialization; body runs on invocation. | integration_problem |
| 68 | """Why the dashboard cannot use (or select) this robot at all, or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 69 | block = integration_block(descriptor) | Assignment / annotation | Updates block from integration_block(descriptor). | Evaluated in RobotScope.integration_problem; state changes may affect later calls. | block |
| 70 | if block is None: | Conditional | Checks block is None. | Only the matching branch executes in RobotScope.integration_problem. | Branch body |
| 71 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 72 | code, message = block | Assignment / annotation | Updates (code, message) from block. | Evaluated in RobotScope.integration_problem; state changes may affect later calls. | (code, message) |
| 73 | return ApiProblem(code, message, robot_id=descriptor.id, details={"integration_state": descriptor.integration_state}) | Return | Exits with ApiProblem(code, message, robot_id=descriptor.id, details={'integration_state': descriptor.integration_state}). | Control and any result return to the caller. | Caller |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | # ---- robot paths ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def _available(self, robot_id: str, key: PathKey, allow_active: bool) -&gt; RobotAdapter: | Function definition | Binds _available with arguments self, robot_id: str, key: PathKey, allow_active: bool . | Defines the callable during module or class initialization; body runs on invocation. | _available |
| 78 | adapter = self.resolve(robot_id, allow_active=allow_active) | Assignment / annotation | Updates adapter from self.resolve(robot_id, allow_active=allow_active). | Evaluated in RobotScope._available; state changes may affect later calls. | adapter |
| 79 | status = adapter.availability(key) | Assignment / annotation | Updates status from adapter.availability(key). | Evaluated in RobotScope._available; state changes may affect later calls. | status |
| 80 | if not status.available: | Conditional | Checks not status.available. | Only the matching branch executes in RobotScope._available. | Branch body |
| 81 | code = status.error_code or ErrorCode.CAPABILITY_UNAVAILABLE | Assignment / annotation | Updates code from status.error_code or ErrorCode.CAPABILITY_UNAVAILABLE. | Evaluated in RobotScope._available; state changes may affect later calls. | code |
| 82 | details: dict[str, str] = {"capability": key} | Assignment / annotation | Updates details from {'capability': key}. | Evaluated in RobotScope._available; state changes may affect later calls. | details |
| 83 | if code in _INTEGRATION_CODES: | Conditional | Checks code in _INTEGRATION_CODES. | Only the matching branch executes in RobotScope._available. | Branch body |
| 84 | details["integration_state"] = adapter.descriptor.integration_state | Assignment / annotation | Updates details['integration_state'] from adapter.descriptor.integration_state. | Evaluated in RobotScope._available; state changes may affect later calls. | details['integration_state'] |
| 85 | raise ApiProblem(code, status.detail, robot_id=adapter.robot_id, details=details) | Exception | Raises ApiProblem(code, status.detail, robot_id=adapter.robot_id, details=details). | Unwinds until a compatible handler catches it. | Exception handlers |
| 86 | return adapter | Return | Exits with adapter. | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def telemetry(self, robot_id: str) -&gt; TelemetryPath: | Function definition | Binds telemetry with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | telemetry |
| 89 | path = self._available(robot_id, "telemetry", allow_active=True).paths.telemetry | Assignment / annotation | Updates path from self._available(robot_id, 'telemetry', allow_active=True).paths.telemetry. | Evaluated in RobotScope.telemetry; state changes may affect later calls. | path |
| 90 | assert path is not None  # availability() checked it | Assertion | Checks path is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 91 | return path | Return | Exits with path. | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def teleop(self, robot_id: str, *, allow_active: bool = False) -&gt; TeleopPath: | Function definition | Binds teleop with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | teleop |
| 94 | path = self._available(robot_id, "teleop", allow_active).paths.teleop | Assignment / annotation | Updates path from self._available(robot_id, 'teleop', allow_active).paths.teleop. | Evaluated in RobotScope.teleop; state changes may affect later calls. | path |
| 95 | assert path is not None | Assertion | Checks path is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 96 | return path | Return | Exits with path. | Control and any result return to the caller. | Caller |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def motions(self, robot_id: str, *, allow_active: bool = False) -&gt; MotionPath: | Function definition | Binds motions with arguments self, robot_id: str, *, allow_active: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | motions |
| 99 | path = self._available(robot_id, "motions", allow_active).paths.motions | Assignment / annotation | Updates path from self._available(robot_id, 'motions', allow_active).paths.motions. | Evaluated in RobotScope.motions; state changes may affect later calls. | path |
| 100 | assert path is not None | Assertion | Checks path is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 101 | return path | Return | Exits with path. | Control and any result return to the caller. | Caller |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def navigation(self, robot_id: str) -&gt; NavigationPath: | Function definition | Binds navigation with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | navigation |
| 104 | """The robot's navigation path, for commands: an explicit robot only (Stage 26).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 105 | path = self._available(robot_id, "navigation", allow_active=False).paths.navigation | Assignment / annotation | Updates path from self._available(robot_id, 'navigation', allow_active=False).paths.navigation. | Evaluated in RobotScope.navigation; state changes may affect later calls. | path |
| 106 | assert path is not None | Assertion | Checks path is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 107 | return path | Return | Exits with path. | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | # ---- reads ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def status(self, robot_id: str) -&gt; RobotStatusResponse: | Function definition | Binds status with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | status |
| 112 | adapter = self.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self.resolve(robot_id, allow_active=True). | Evaluated in RobotScope.status; state changes may affect later calls. | adapter |
| 113 | descriptor = adapter.descriptor | Assignment / annotation | Updates descriptor from adapter.descriptor. | Evaluated in RobotScope.status; state changes may affect later calls. | descriptor |
| 114 | paths = [adapter.availability(key) for key in PATH_KEYS]  # type: ignore[arg-type] | Assignment / annotation | Updates paths from [adapter.availability(key) for key in PATH_KEYS]. | Evaluated in RobotScope.status; state changes may affect later calls. | paths |
| 115 | has_command_path = any(p.available for p in paths if p.key != "telemetry") | Assignment / annotation | Updates has_command_path from any((p.available for p in paths if p.key != 'telemetry')). | Evaluated in RobotScope.status; state changes may affect later calls. | has_command_path |
| 116 | return RobotStatusResponse( | Return | Exits with RobotStatusResponse(robot_id=descriptor.id, server_time=time.time() * 1000.0, name=descriptor.name, integration_state=descriptor.integration_sta…. | Control and any result return to the caller. | Caller |
| 117 | robot_id=descriptor.id, | Statement / continuation | Contributes robot_id=descriptor.id, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 118 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when RobotScope.status reaches the expression. | time.time |
| 119 | name=descriptor.name, | Statement / continuation | Contributes name=descriptor.name, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 120 | integration_state=descriptor.integration_state, | Statement / continuation | Contributes integration_state=descriptor.integration_state, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 121 | selectable=descriptor.selectable, | Statement / continuation | Contributes selectable=descriptor.selectable, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 122 | selected=self._registry.active().id == descriptor.id, | Function or method call | Applies self._registry.active to the configured arguments. | Runs when RobotScope.status reaches the expression. | self._registry.active |
| 123 | source=adapter.data_source if paths[0].available else None, | Statement / continuation | Contributes source=adapter.data_source if paths[0].available else None, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 124 | execution_mode=adapter.execution_mode if has_command_path else None, | Statement / continuation | Contributes execution_mode=adapter.execution_mode if has_command_path else None, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 125 | paths=paths, | Statement / continuation | Contributes paths=paths, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.status; effects depend on adjacent lines. | Enclosing construct |
| 126 | runtime=adapter.runtime_status(), | Function or method call | Applies adapter.runtime_status to the configured arguments. | Runs when RobotScope.status reaches the expression. | adapter.runtime_status |
| 127 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def capabilities(self, robot_id: str) -&gt; RobotCapabilitiesResponse: | Function definition | Binds capabilities with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | capabilities |
| 130 | adapter = self.resolve(robot_id, allow_active=True) | Assignment / annotation | Updates adapter from self.resolve(robot_id, allow_active=True). | Evaluated in RobotScope.capabilities; state changes may affect later calls. | adapter |
| 131 | telemetry = adapter.paths.telemetry if adapter.availability("telemetry").available else None | Assignment / annotation | Updates telemetry from adapter.paths.telemetry if adapter.availability('telemetry').available else None. | Evaluated in RobotScope.capabilities; state changes may affect later calls. | telemetry |
| 132 | return RobotCapabilitiesResponse( | Return | Exits with RobotCapabilitiesResponse(robot_id=adapter.robot_id, server_time=time.time() * 1000.0, integration_state=adapter.descriptor.integration_state, c…. | Control and any result return to the caller. | Caller |
| 133 | robot_id=adapter.robot_id, | Statement / continuation | Contributes robot_id=adapter.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.capabilities; effects depend on adjacent lines. | Enclosing construct |
| 134 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when RobotScope.capabilities reaches the expression. | time.time |
| 135 | integration_state=adapter.descriptor.integration_state, | Statement / continuation | Contributes integration_state=adapter.descriptor.integration_state, to the surrounding expression, declaration or configuration. | Interpreted in RobotScope.capabilities; effects depend on adjacent lines. | Enclosing construct |
| 136 | capabilities=adapter.capabilities(), | Function or method call | Applies adapter.capabilities to the configured arguments. | Runs when RobotScope.capabilities reaches the expression. | adapter.capabilities |
| 137 | runtime=telemetry.snapshot().capabilities if telemetry is not None else None, | Function or method call | Applies telemetry.snapshot to the configured arguments. | Runs when RobotScope.capabilities reaches the expression. | telemetry.snapshot |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

