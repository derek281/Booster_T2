"""RTAB-Map mapping of the active robot (Navigation page): head RGB-D camera + IMU.

The dashboard runs RTAB-Map itself, only while the Navigation page maps:

    Start  -> ``ros2 launch mapping/t2_rtabmap.launch.py`` (own process group), inputs picked
              from the ROS 2 graph: the head colour + depth (registered) images, camera info,
              the IMU (/imu/data or /low_state)
    Stop   -> SIGINT to the group: RTAB-Map writes its database, then exits
    Save   -> the stopped map is copied under a name (database + map.pgm / map.yaml for
              map_server + the grid the page draws)

RTAB-Map's outputs reach this process through the robot feed (``MappingStore``:
the T2 node's status JSON and the occupancy grid). Mapping reads the robot's
sensors only; it publishes nothing the robot subscribes to. Data lives in
``$DASHBOARD_DATA_DIR/mapping`` (never inside a robot project).
"""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import signal
import subprocess
import threading
import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

from app.models.common import ErrorCode
from app.models.mapping import (
    MAP_NAME_PATTERN,
    BodyStatus,
    DatabaseStatus,
    GridInfo,
    InputState,
    MapPose,
    MappingInput,
    MappingRequest,
    MappingState,
    MappingStatus,
    OdometryStatus,
    SavedMap,
    SlamStatus,
)
from app.models.status import Severity
from app.robots.registry import RobotRegistry
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.mapping_store import CAMERA_INFO, COMPRESSED, IMAGE, IMU, Classifier, Grid, GraphTopic, MappingStore, generic_camera, make_grid
from app.services.robot_scope import RobotScope

BACKEND_DIR = Path(__file__).resolve().parents[2]
LAUNCH_FILE = BACKEND_DIR / "mapping" / "t2_rtabmap.launch.py"
# A status older than this: the mapping node is not running (or not reachable).
STATUS_FRESH_S = 3.0
# RTAB-Map writes its database when it stops; a large map takes a while.
STOP_TIMEOUT_S = 60.0
KILL_TIMEOUT_S = 5.0
LOG_LINES = 300
SHOWN_LOG_LINES = 40
OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated")
ANSI = re.compile(r"\x1b\[[0-9;]*m")
# Lines worth showing: warnings, errors and RTAB-Map's own messages (the nodes log at warn level).
SHOWN = re.compile(r"WARN|ERROR|FATAL|rtabmap:|TF plan|Traceback|Error|error:|process has died|exited", re.IGNORECASE)


# ---- inputs ------------------------------------------------------------------------------------


@dataclass
class Picked:
    """The topics mapping uses, chosen from the ROS 2 graph (publishers > 0)."""

    rgb: Optional[str] = None
    rgb_transport: str = "raw"
    depth: Optional[str] = None
    depth_transport: str = "raw"
    info: Optional[str] = None
    imu: Optional[str] = None  # "robot" (/imu/data) | "low_state"
    rows: list[MappingInput] = field(default_factory=list)

    @property
    def ready(self) -> bool:
        return all((self.rgb, self.depth, self.info, self.imu))

    @property
    def missing(self) -> list[str]:
        return [row.detail for row in self.rows if row.state == InputState.MISSING]


def _published(graph: list[GraphTopic], type_name: str) -> list[str]:
    return sorted(t.name for t in graph if type_name in t.types and t.publishers > 0)


def _common_prefix(a: str, b: str) -> int:
    n = 0
    for x, y in zip(a.split("/"), b.split("/")):
        if x != y:
            break
        n += 1
    return n


def _base(topic: str, transport: str) -> str:
    """The image_transport base topic: /x/image_raw/compressed -> /x/image_raw."""
    suffix = f"/{transport}"
    return topic[: -len(suffix)] if transport != "raw" and topic.endswith(suffix) else topic


def pick_inputs(graph: list[GraphTopic], overrides: Optional[dict[str, str]] = None, low_state: str = "/low_state",
                robot_imu: str = "/imu/data", classify: Classifier = generic_camera) -> Picked:
    """Head colour and depth images, camera info and the IMU. Raw images are preferred; compressed ones
    are read through image_transport (``compressed`` / ``compressedDepth``). ``classify`` tells which
    camera an image topic belongs to (the robot feed's rules)."""
    overrides = overrides or {}
    classify_topic = classify
    picked = Picked()
    types = {t.name: t.types for t in graph}
    usable = lambda name: not any(h in name.lower() for h in OVERLAY_HINTS)  # noqa: E731

    streams = []  # (topic, transport, spec)
    for topic in _published(graph, IMAGE):
        spec = classify_topic(topic, IMAGE)
        if spec is not None and usable(topic):
            streams.append((topic, "raw", spec))
    for topic in _published(graph, COMPRESSED):
        transport = "compressedDepth" if topic.endswith("/compressedDepth") else "compressed" if topic.endswith("/compressed") else None
        spec = classify_topic(topic, COMPRESSED)
        if transport and spec is not None and usable(topic):
            streams.append((topic, transport, spec))

    def named(name: str) -> tuple[str, str]:
        """An override topic, read through image_transport when the graph says it is compressed."""
        transport = "raw"
        if COMPRESSED in types.get(name, ()):
            transport = "compressedDepth" if name.endswith("/compressedDepth") else "compressed"
        return _base(name, transport), transport

    # Colour: the head camera, a "color" / "rgb" topic, raw before compressed.
    if overrides.get("rgb"):
        picked.rgb, picked.rgb_transport = named(overrides["rgb"])
        spec = classify_topic(overrides["rgb"], IMAGE)
        camera = spec.camera if spec is not None else ""
    else:
        colors = [s for s in streams if s[2].kind == "color" and s[1] != "compressedDepth"]
        colors.sort(key=lambda s: (s[2].position != "head", not any(w in s[0] for w in ("color", "rgb")), s[1] != "raw", s[0]))
        camera = colors[0][2].camera if colors else ""
        if colors:
            picked.rgb, picked.rgb_transport = _base(colors[0][0], colors[0][1]), colors[0][1]
    # Depth: registered to the colour image (same camera, "aligned" / "registered"), raw before compressed.
    if overrides.get("depth"):
        picked.depth, picked.depth_transport = named(overrides["depth"])
    elif picked.rgb:
        depths = [s for s in streams if s[2].kind == "depth" and s[1] in ("raw", "compressedDepth")]
        depths.sort(key=lambda s: (s[2].camera != camera, not any(w in s[0] for w in ("aligned", "registered")),
                                   s[1] != "raw", -_common_prefix(s[0], picked.rgb or ""), s[0]))
        if depths:
            picked.depth, picked.depth_transport = _base(depths[0][0], depths[0][1]), depths[0][1]
    # Camera info of the colour image: next to it first.
    infos = [t for t in _published(graph, CAMERA_INFO) if usable(t)]
    if overrides.get("info"):
        picked.info = overrides["info"]
    elif picked.rgb:
        folder = picked.rgb.rsplit("/", 1)[0]
        infos.sort(key=lambda t: (t != f"{folder}/camera_info", t.rsplit("/", 1)[0] != folder,
                                  not any(w in t for w in ("color", "rgb")), -_common_prefix(t, picked.rgb or ""), t))
        picked.info = infos[0] if infos else None
    # IMU: the robot's /imu/data when it has one, else /low_state's IMU (the T2 node converts it).
    if any(t.name == robot_imu and IMU in t.types and t.publishers > 0 for t in graph):
        picked.imu = "robot"
    elif any(t.name == low_state and t.publishers > 0 for t in graph):
        picked.imu = "low_state"

    def row(key: str, label: str, topic: Optional[str], transport: str, missing: str, ok_detail: str = "") -> MappingInput:
        if topic is None:
            return MappingInput(key=key, label=label, state=InputState.MISSING, detail=missing)  # type: ignore[arg-type]
        return MappingInput(key=key, label=label, state=InputState.OK, source=topic,  # type: ignore[arg-type]
                            value=None if transport == "raw" else transport, detail=ok_detail)

    picked.rows.append(row("color", "Head colour", picked.rgb, picked.rgb_transport,
                           "No head colour image (sensor_msgs/Image) with a publisher on the ROS 2 graph"))
    depth = row("depth", "Head depth", picked.depth, picked.depth_transport,
                "No depth image with a publisher on the ROS 2 graph: RTAB-Map needs depth registered to the colour image")
    if picked.depth and not any(w in picked.depth for w in ("aligned", "registered")):
        depth.state = InputState.WARNING
        depth.detail = "Used as registered to the colour image (its name does not say aligned / registered): check the camera driver"
    picked.rows.append(depth)
    picked.rows.append(row("camera_info", "Camera info", picked.info, "raw", "No camera info for the colour image on the ROS 2 graph"))
    imu_topic = robot_imu if picked.imu == "robot" else low_state if picked.imu == "low_state" else None
    picked.rows.append(row("imu", "IMU", imu_topic, "raw", f"No IMU: neither {robot_imu} nor {low_state} has a publisher",
                           "The robot's IMU" if picked.imu == "robot" else "/low_state's IMU, converted by the T2 mapping node"))
    picked.rows.append(MappingInput(key="tf", label="Camera TF", state=InputState.WAITING,
                                    detail="Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere"))
    picked.rows.append(MappingInput(key="clock", label="Robot clock", state=InputState.WAITING,
                                    detail="Measured at start from the camera's stamps"))
    return picked


def launch_arguments(*, rgb: str, depth: str, info: str, database: str, new_map: bool, decimation: int,
                     rgb_transport: str = "raw", depth_transport: str = "raw", low_state: str = "/low_state") -> list[str]:
    return [f"rgb_topic:={rgb}", f"depth_topic:={depth}", f"camera_info_topic:={info}", f"database_path:={database}",
            f"new_map:={'true' if new_map else 'false'}", f"decimation:={decimation}", f"image_transport:={rgb_transport}",
            f"depth_transport:={depth_transport}", f"low_state_topic:={low_state}"]


# ---- files -------------------------------------------------------------------------------------


@dataclass
class MappingConfig:
    root: Path  # $DASHBOARD_DATA_DIR/mapping
    ros_domain_id: Optional[int] = None
    command: tuple[str, ...] = ("ros2", "launch", str(LAUNCH_FILE))
    overrides: dict[str, str] = field(default_factory=dict)
    low_state_topic: str = "/low_state"
    stop_timeout_s: float = STOP_TIMEOUT_S
    # None: the ROS 2 tools must be on PATH and RTAB-Map installed (checked at start).
    check_install: bool = True

    @classmethod
    def from_settings(cls, settings: Any) -> "MappingConfig":
        base = Path(settings.data_dir or Path.home() / ".local" / "share" / "robot_dashboard")
        overrides = {key: os.environ[f"DASHBOARD_MAPPING_{env}_TOPIC"] for key, env in (("rgb", "RGB"), ("depth", "DEPTH"), ("info", "CAMERA_INFO"))
                     if os.environ.get(f"DASHBOARD_MAPPING_{env}_TOPIC")}
        return cls(root=base / "mapping", ros_domain_id=settings.ros_domain_id, overrides=overrides,
                   low_state_topic=settings.robot_topics.low_state)

    @property
    def database(self) -> Path:
        return self.root / "rtabmap.db"

    @property
    def maps(self) -> Path:
        return self.root / "maps"


def pgm(grid: Grid) -> bytes:
    """map_server image: free 254, occupied 0, unknown 205, top row = the grid's last row."""
    lut = bytes(254 if v <= 25 else 0 if 65 <= v <= 100 else 205 for v in range(256))
    rows = [grid.data[r * grid.width:(r + 1) * grid.width].translate(lut) for r in range(grid.height - 1, -1, -1)]
    return f"P5\n# RTAB-Map (dashboard)\n{grid.width} {grid.height}\n255\n".encode() + b"".join(rows)


def map_yaml(grid: Grid, image: str = "map.pgm") -> str:
    return (f"image: {image}\nresolution: {grid.resolution:.6f}\norigin: [{grid.origin_x:.6f}, {grid.origin_y:.6f}, 0.0]\n"
            "negate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.25\n")


def _write_grid(folder: Path, grid: Grid, extra: Optional[dict[str, Any]] = None) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "grid.bin").write_bytes(grid.data)
    _write_json(folder / "grid.json", {**grid.meta, **(extra or {})})


def _read_grid(folder: Path, seq: int = 0) -> Optional[Grid]:
    try:
        meta = json.loads((folder / "grid.json").read_text())
        return make_grid(seq, int(meta["width"]), int(meta["height"]), float(meta["resolution"]), float(meta["origin_x"]),
                         float(meta["origin_y"]), (folder / "grid.bin").read_bytes())
    except (OSError, ValueError, KeyError):
        return None


def _write_json(path: Path, data: dict[str, Any]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=1))
    os.replace(tmp, path)


def _read_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text())
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _size_mb(path: Path) -> Optional[float]:
    try:
        return round(path.stat().st_size / 1e6, 1)
    except OSError:
        return None


def _group_cpu_ticks(pgid: int) -> Optional[int]:
    """utime + stime of every process in the group (Linux /proc)."""
    total, found = 0, False
    try:
        entries = os.listdir("/proc")
    except OSError:
        return None
    for entry in entries:
        if not entry.isdigit():
            continue
        try:
            with open(f"/proc/{entry}/stat", encoding="ascii", errors="replace") as f:
                fields = f.read().rsplit(")", 1)[1].split()
        except (OSError, IndexError):
            continue
        if len(fields) > 12 and fields[2] == str(pgid):
            total += int(fields[11]) + int(fields[12])
            found = True
    return total if found else None


# ---- the runtime -------------------------------------------------------------------------------


@dataclass
class _Run:
    proc: subprocess.Popen[bytes]
    robot_id: str
    mode: str
    started: float  # monotonic
    stop_requested: Optional[float] = None  # monotonic
    ended: bool = False
    reader: Optional[threading.Thread] = None
    cpu_ticks: Optional[int] = None
    cpu_at: float = 0.0
    cpu_percent: Optional[float] = None


class MappingRuntime:
    def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: MappingConfig) -> None:
        self._registry = registry
        self._scope = scope
        self._logs = logs
        self.config = config
        self._lock = threading.RLock()
        self._run: Optional[_Run] = None
        self._log: deque[str] = deque(maxlen=LOG_LINES)
        self._error: Optional[str] = None
        # The last run's last status (its trajectory stays on the page after it stops).
        self._last: Optional[dict[str, Any]] = None
        # The working map's grid as last saved to disk (shown when RTAB-Map has published none).
        self._disk: Optional[Grid] = None
        self._disk_read = False
        # Grids read from disk get their own (negative) numbers, so the page refetches when one replaces another.
        self._disk_seq = 0

    # ---- API -----------------------------------------------------------------------------------

    def status(self, robot_id: str) -> MappingStatus:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        active = rid == self._registry.active().id
        source: Optional[MappingStore] = adapter.mapping_source()
        now = time.monotonic()
        base = dict(robot_id=rid, server_time=time.time() * 1000.0, active=active)
        files = dict(database=self._database(), maps=self._maps(rid))
        if source is None:
            return MappingStatus(**base, **files, available=False, state=MappingState.UNAVAILABLE, detail=adapter.mapping_detail(),
                                 grid=self._grid_info(rid, self._working_grid(None, None), now))
        with self._lock:
            run = self._run if self._run is not None and self._run.robot_id == rid else None
            log = [line for line in self._log if SHOWN.search(line)][-SHOWN_LOG_LINES:]
            error = self._error
            last = self._last
        status, age = source.status()
        fresh = run is not None and status is not None and age is not None and age < STATUS_FRESH_S
        if run is not None and fresh:
            with self._lock:
                self._last = status
        shown = status if fresh else (last if run is None else None)
        graph, _ = source.graph()
        picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify)
        inputs = self._inputs(picked, status if fresh else None, adapter)
        state, detail = self._state(run, status if fresh else None, error, source, picked, active, adapter.descriptor.name)
        grid = self._working_grid(source, run)
        running = run is not None and not run.ended
        return MappingStatus(
            **base, **files, available=True, state=state, detail=detail,
            mode=run.mode if run else None, elapsed_s=round(now - run.started, 1) if run else None,  # type: ignore[arg-type]
            pid=run.proc.pid if running and run else None, cpu_percent=run.cpu_percent if running and run else None,
            inputs=inputs,
            odometry=_odometry(status) if fresh else None,
            slam=_slam(shown, live=fresh) if shown else None,
            body=BodyStatus(**(status or {}).get("body", {})) if fresh else None,
            pose=_pose(status) if fresh else None,
            path=[(float(x), float(y)) for x, y in (shown or {}).get("path", [])],
            grid=self._grid_info(rid, grid, now),
            log=log,
            can_start=active and run is None and picked.ready,
            can_stop=running and run is not None and run.stop_requested is None,
            can_save=run is None and self.config.database.is_file() and grid is not None,
        )

    def configure(self, robot_id: str, request: MappingRequest) -> MappingStatus:
        """Start or stop mapping for this robot (it must be the active robot)."""
        adapter = self._scope.resolve(robot_id)
        rid = adapter.robot_id
        if request.run:
            self._start(adapter, request)
        else:
            self._stop(rid, "Mapping stopped")
        return self.status(rid)

    def grid(self, robot_id: str, seq: Optional[int]) -> Optional[Grid]:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        with self._lock:
            run = self._run if self._run is not None and self._run.robot_id == adapter.robot_id else None
        grid = self._working_grid(adapter.mapping_source(), run)
        return grid if grid is not None and (seq is None or grid.seq == seq) else None

    def save(self, robot_id: str, name: str) -> MappingStatus:
        adapter = self._scope.resolve(robot_id)
        rid = adapter.robot_id
        folder = self._map_folder(name)
        source = adapter.mapping_source()
        with self._lock:
            if self._run is not None:
                raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Stop mapping first: RTAB-Map writes its database when it stops", robot_id=rid)
            grid = self._working_grid(source, None)
            if not self.config.database.is_file() or grid is None:
                raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to save yet", robot_id=rid)
            if folder.exists():
                raise ApiProblem(ErrorCode.COMMAND_REJECTED, f"A map named '{name}' already exists", robot_id=rid, details={"name": name})
            tmp = folder.with_name(f".{folder.name}.saving")
            shutil.rmtree(tmp, ignore_errors=True)
            tmp.mkdir(parents=True)
            shutil.copy2(self.config.database, tmp / "rtabmap.db")
            (tmp / "map.pgm").write_bytes(pgm(grid))
            (tmp / "map.yaml").write_text(map_yaml(grid))
            nodes = (self._last or {}).get("slam", {}).get("node_id")
            _write_grid(tmp, grid, {"created_ms": time.time() * 1000.0, "nodes": nodes, "robot_id": rid})
            os.replace(tmp, folder)
            self._set_meta(unsaved=False, loaded_from=name)
        self._logs.add(Severity.INFO, "navigation", f"Map saved as '{name}'", robot_id=rid, category="navigation", code="mapping_saved",
                       details={"folder": str(folder)})
        return self.status(rid)

    def delete(self, robot_id: str, name: str) -> MappingStatus:
        rid = self._scope.resolve(robot_id).robot_id
        folder = self._map_folder(name)
        if not folder.is_dir():
            raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{name}'", robot_id=rid, details={"name": name})
        shutil.rmtree(folder)
        meta = _read_json(self.config.root / "state.json")
        if meta.get("loaded_from") == name:
            self._set_meta(loaded_from=None)
        self._logs.add(Severity.INFO, "navigation", f"Saved map '{name}' deleted", robot_id=rid, category="navigation", code="mapping_deleted")
        return self.status(rid)

    def saved_grid(self, robot_id: str, name: str) -> Optional[Grid]:
        self._scope.resolve(robot_id, allow_active=True)
        return _read_grid(self._map_folder(name))

    def shutdown(self) -> None:
        with self._lock:
            run = self._run
        if run is None:
            return
        self._stop(run.robot_id, "Dashboard shutting down: mapping stopped")
        deadline = time.monotonic() + self.config.stop_timeout_s + KILL_TIMEOUT_S + 1.0
        while time.monotonic() < deadline:
            with self._lock:
                if self._run is None:
                    return
            time.sleep(0.2)

    # ---- start / stop ----------------------------------------------------------------------------

    def _start(self, adapter: Any, request: MappingRequest) -> None:
        rid = adapter.robot_id
        active = self._registry.active().id
        if rid != active:
            raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
                             f"Mapping runs on the active robot's sensors only; {adapter.descriptor.name} is not the active robot",
                             robot_id=rid, details={"active_robot_id": active})
        source: Optional[MappingStore] = adapter.mapping_source()
        if source is None:
            raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, adapter.mapping_detail(), robot_id=rid)
        with self._lock:
            if self._run is not None:
                if self._run.stop_requested is not None:
                    raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping is still stopping (RTAB-Map is writing its database)", robot_id=rid)
                return  # already mapping
        problem = self._install_problem()
        if problem:
            raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, problem, robot_id=rid)
        graph, _ = source.graph()
        picked = pick_inputs(graph, self.config.overrides, self.config.low_state_topic, classify=source.classify)
        if not picked.ready:
            raise ApiProblem(ErrorCode.COMMAND_REJECTED, "Mapping cannot start: " + "; ".join(picked.missing), robot_id=rid,
                             details={"missing": [r.key for r in picked.rows if r.state == InputState.MISSING]})
        root, db = self.config.root, self.config.database
        root.mkdir(parents=True, exist_ok=True)
        new_map = request.mode == "new"
        loaded_from = _read_json(root / "state.json").get("loaded_from")
        if request.map:
            saved = self._map_folder(request.map)
            if not (saved / "rtabmap.db").is_file():
                raise ApiProblem(ErrorCode.NOT_FOUND, f"No saved map named '{request.map}'", robot_id=rid)
            shutil.copy2(saved / "rtabmap.db", db)
            self._set_disk_grid(_read_grid(saved, seq=self._next_disk_seq()))  # shown until RTAB-Map publishes the loaded map
            source.clear_run(keep_grid=False)
            new_map, loaded_from = False, request.map
        elif not new_map and not db.is_file():
            raise ApiProblem(ErrorCode.COMMAND_REJECTED, "There is no map to continue: start a new map", robot_id=rid)
        else:
            source.clear_run(keep_grid=not new_map)
        if new_map:
            loaded_from = None
            self._set_disk_grid(None)  # RTAB-Map deletes the database: the old grid is gone too
        args = launch_arguments(rgb=picked.rgb or "", depth=picked.depth or "", info=picked.info or "", database=str(db),
                                new_map=new_map, decimation=self._decimation(adapter, picked), rgb_transport=picked.rgb_transport,
                                depth_transport=picked.depth_transport, low_state=self.config.low_state_topic)
        env = dict(os.environ)
        if self.config.ros_domain_id is not None:
            env["ROS_DOMAIN_ID"] = str(self.config.ros_domain_id)  # the domain the dashboard itself joined
        try:
            proc = subprocess.Popen([*self.config.command, *args], cwd=str(BACKEND_DIR), env=env, stdin=subprocess.DEVNULL,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
        except OSError as exc:
            raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"RTAB-Map could not start: {exc}", robot_id=rid) from exc
        mode = "new" if new_map else "continue"
        run = _Run(proc=proc, robot_id=rid, mode=mode, started=time.monotonic())
        with self._lock:
            self._run, self._error, self._last = run, None, None
            self._log.clear()
            self._set_meta(unsaved=True, loaded_from=loaded_from)
        (root / "launch.pid").write_text(str(proc.pid))
        run.reader = threading.Thread(target=self._read_output, args=(run,), name="mapping-log", daemon=True)
        run.reader.start()
        threading.Thread(target=self._watch, args=(run,), name="mapping-watch", daemon=True).start()
        what = f"continuing '{loaded_from}'" if loaded_from and mode == "continue" else "continuing the working map" if mode == "continue" else "new map"
        self._logs.add(Severity.INFO, "navigation", f"Mapping started ({what})", robot_id=rid, category="navigation", code="mapping_started",
                       details={"rgb": picked.rgb, "depth": picked.depth, "camera_info": picked.info, "imu": picked.imu, "pid": proc.pid})

    def _stop(self, robot_id: str, reason: str) -> None:
        with self._lock:
            run = self._run
            if run is None or run.robot_id != robot_id or run.stop_requested is not None:
                return
            run.stop_requested = time.monotonic()
        self._signal(run, signal.SIGINT)
        self._logs.add(Severity.INFO, "navigation", reason, robot_id=robot_id, category="navigation", code="mapping_stopped")

    @staticmethod
    def _signal(run: _Run, sig: int) -> None:
        try:
            os.killpg(run.proc.pid, sig)
        except (ProcessLookupError, PermissionError):
            pass

    def _install_problem(self) -> Optional[str]:
        if not self.config.check_install:
            return None
        if shutil.which(self.config.command[0]) is None:
            return f"'{self.config.command[0]}' is not on PATH: start the dashboard with --ros (ROS 2 sourced)"
        prefixes = os.environ.get("AMENT_PREFIX_PATH", "").split(os.pathsep)
        for package in ("rtabmap_slam", "rtabmap_odom", "rtabmap_sync"):
            if not any((Path(p) / "share" / "ament_index" / "resource_index" / "packages" / package).exists() for p in prefixes if p):
                return f"RTAB-Map is not installed ({package} not found): install ros-humble-rtabmap-ros"
        return None

    @staticmethod
    def _decimation(adapter: Any, picked: Picked) -> int:
        """Half resolution for HD colour images (odometry and the grid do not need more)."""
        try:
            streams = adapter.camera_streams().cameras
        except Exception:  # noqa: BLE001 - only a hint
            return 1
        for stream in streams:
            if stream.topic.startswith(picked.rgb or "\0") and stream.width:
                return 2 if stream.width >= 1280 else 1
        return 1

    def _read_output(self, run: _Run) -> None:
        log_path = self.config.root / "rtabmap.log"
        try:
            with open(log_path, "ab") as log_file:
                assert run.proc.stdout is not None
                for raw in iter(run.proc.stdout.readline, b""):
                    log_file.write(raw)
                    line = ANSI.sub("", raw.decode("utf-8", "replace")).rstrip()
                    if line:
                        with self._lock:
                            self._log.append(line)
        except OSError:
            pass

    def _watch(self, run: _Run) -> None:
        """Ends the run when the process exits; stops it when the active robot changes; kills a stuck stop."""
        while run.proc.poll() is None:
            time.sleep(0.5)
            self._sample_cpu(run)
            if run.stop_requested is None and self._registry.active().id != run.robot_id:
                self._stop(run.robot_id, "Active robot changed: mapping stopped")
            if run.stop_requested is not None:
                waited = time.monotonic() - run.stop_requested
                if waited > self.config.stop_timeout_s + KILL_TIMEOUT_S:
                    self._signal(run, signal.SIGKILL)
                elif waited > self.config.stop_timeout_s:
                    self._signal(run, signal.SIGTERM)
        code = run.proc.wait()
        self._signal(run, signal.SIGTERM)  # nothing of the group may outlive the launch
        if run.reader is not None:
            run.reader.join(timeout=2.0)  # the last lines (RTAB-Map's save message, the error) are read
        error = None
        if run.stop_requested is None:
            with self._lock:
                last = [line for line in self._log if SHOWN.search(line)][-3:]
            error = f"RTAB-Map exited by itself (code {code})" + (f": {last[-1]}" if last else "")
        with self._lock:
            run.ended = True
            if self._run is run:
                self._run, self._error = None, error
        source = self._source(run.robot_id)
        grid = source.grid() if source is not None else None
        if grid is not None:
            self._set_disk_grid(grid)
        try:
            (self.config.root / "launch.pid").unlink()
        except OSError:
            pass
        if error:
            self._logs.add(Severity.ERROR, "navigation", error, robot_id=run.robot_id, category="navigation", code="mapping_failed")

    def _sample_cpu(self, run: _Run) -> None:
        now = time.monotonic()
        if now - run.cpu_at < 2.0:
            return
        ticks = _group_cpu_ticks(run.proc.pid)
        if ticks is not None and run.cpu_ticks is not None:
            run.cpu_percent = round(100.0 * (ticks - run.cpu_ticks) / os.sysconf("SC_CLK_TCK") / (now - run.cpu_at), 1)
        run.cpu_ticks, run.cpu_at = ticks, now

    # ---- status helpers ------------------------------------------------------------------------

    def _source(self, robot_id: str) -> Optional[MappingStore]:
        adapter = self._registry.adapter(robot_id)
        return adapter.mapping_source() if adapter is not None else None

    def _working_grid(self, source: Optional[MappingStore], run: Optional[_Run]) -> Optional[Grid]:
        """RTAB-Map's latest grid, else the working map's grid on disk (not during a new map's run)."""
        grid = source.grid() if source is not None else None
        if grid is not None or (run is not None and run.mode == "new"):
            return grid
        with self._lock:
            if not self._disk_read:
                self._disk, self._disk_read = _read_grid(self.config.root, seq=self._next_disk_seq()), True
            return self._disk

    def _next_disk_seq(self) -> int:
        with self._lock:
            self._disk_seq -= 1
            return self._disk_seq

    def _set_disk_grid(self, grid: Optional[Grid]) -> None:
        with self._lock:
            self._disk, self._disk_read = grid, True
            try:
                if grid is None:
                    for name in ("grid.bin", "grid.json"):
                        (self.config.root / name).unlink(missing_ok=True)
                else:
                    _write_grid(self.config.root, grid)
            except OSError:
                pass

    def _database(self) -> DatabaseStatus:
        meta = _read_json(self.config.root / "state.json")
        db = self.config.database
        return DatabaseStatus(path=str(db), exists=db.is_file(), size_mb=_size_mb(db), unsaved=bool(meta.get("unsaved")),
                              loaded_from=meta.get("loaded_from"))

    def _set_meta(self, **changes: Any) -> None:
        path = self.config.root / "state.json"
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            _write_json(path, {**_read_json(path), **changes})
        except OSError:
            pass

    def _map_folder(self, name: str) -> Path:
        if not re.match(MAP_NAME_PATTERN, name) or name.strip() != name:
            raise ApiProblem(ErrorCode.INVALID_REQUEST, "Map names use letters, digits, spaces, '-', '_' and '.' (at most 40)",
                             details={"name": name})
        return self.config.maps / name

    def _maps(self, rid: str) -> list[SavedMap]:
        out: list[SavedMap] = []
        try:
            folders = [f for f in self.config.maps.iterdir() if f.is_dir() and not f.name.startswith(".")]
        except OSError:
            return out
        for folder in folders:
            meta = _read_json(folder / "grid.json")
            if not meta:
                continue
            out.append(SavedMap(name=folder.name, created_ms=float(meta.get("created_ms") or 0.0), size_mb=_size_mb(folder / "rtabmap.db") or 0.0,
                                width=meta.get("width"), height=meta.get("height"), resolution_m=meta.get("resolution"), nodes=meta.get("nodes"),
                                grid_url=f"/api/robots/{rid}/navigation/maps/{quote(folder.name)}/grid"))
        return sorted(out, key=lambda m: -m.created_ms)

    @staticmethod
    def _grid_info(rid: str, grid: Optional[Grid], now: float) -> Optional[GridInfo]:
        if grid is None:
            return None
        cell = grid.resolution * grid.resolution
        return GridInfo(seq=grid.seq, width=grid.width, height=grid.height, resolution_m=grid.resolution, origin_x=grid.origin_x,
                        origin_y=grid.origin_y, url=f"/api/robots/{rid}/navigation/mapping/grid?seq={grid.seq}",
                        age_s=round(now - grid.received, 1), free_m2=round(grid.free * cell, 2), occupied_m2=round(grid.occupied * cell, 2))

    def _state(self, run: Optional[_Run], status: Optional[dict[str, Any]], error: Optional[str], source: MappingStore,
               picked: Picked, active: bool, name: str) -> tuple[MappingState, str]:
        if run is not None and run.stop_requested is not None:
            return MappingState.STOPPING, "Stopping: RTAB-Map is writing its database"
        if run is not None:
            if status is None:
                return MappingState.STARTING, "Starting RTAB-Map…"
            if status.get("tf") is None:
                return MappingState.STARTING, "Measuring the robot's clock and /tf before publishing the camera TF and IMU…"
            odometry = status.get("odometry", {})
            if not odometry.get("rate_hz"):
                return MappingState.STARTING, "Waiting for visual odometry (head colour + depth, IMU)…"
            if odometry.get("lost"):
                return MappingState.MAPPING, "Odometry lost: move the head camera back towards a textured, mapped place"
            return MappingState.MAPPING, "Mapping: walk the robot slowly; revisit places to close loops"
        if error:
            return MappingState.ERROR, error
        if source.error:
            return MappingState.ERROR, source.error
        if not active:
            return MappingState.IDLE, f"{name} is not the active robot: mapping runs on the active robot's sensors only"
        if not picked.ready:
            return MappingState.IDLE, "Mapping cannot start: " + "; ".join(picked.missing)
        return MappingState.IDLE, "Ready: start a new map, or continue the working map or a saved one"

    def _inputs(self, picked: Picked, status: Optional[dict[str, Any]], adapter: Any) -> list[MappingInput]:
        rows = [row.model_copy() for row in picked.rows]
        if status is None:
            return rows
        by_key = {row.key: row for row in rows}
        fps = {}
        try:
            fps = {s.topic: s for s in adapter.camera_streams().cameras}
        except Exception:  # noqa: BLE001 - the camera list is only a hint here
            pass
        info = status.get("camera_info", {})
        for key in ("color", "depth"):
            row = by_key[key]
            stream = next((s for t, s in fps.items() if row.source and t.startswith(row.source)), None)
            if stream is not None and stream.width:
                row.value = f"{stream.width}×{stream.height}" + (f" · {stream.fps:.0f} FPS" if stream.fps else "")
        row = by_key["camera_info"]
        if info.get("rate_hz"):
            row.value = f"{info.get('width')}×{info.get('height')} · {info['rate_hz']:.0f} Hz"
            row.detail = f"Frame {info.get('frame')}"
        else:
            row.state, row.detail = InputState.WAITING, "No camera info received yet"
        imu = status.get("imu", {})
        row = by_key["imu"]
        if imu.get("rate_hz"):
            row.value = f"{imu['rate_hz']:.0f} Hz"
            row.detail = (f"The robot's {imu.get('robot_topic')}" if imu.get("source") == "robot" else
                          f"/low_state's IMU, converted ({status.get('low_state', {}).get('rate_hz') or 0:.0f} Hz in)") + f", frame {imu.get('frame')}"
            if imu.get("warning"):
                row.state, row.detail = InputState.WARNING, imu["warning"]
        elif status.get("tf") is not None:
            row.state, row.detail = InputState.WAITING, "No IMU messages yet"
        tf = status.get("tf")
        row = by_key["tf"]
        if tf is not None:
            row.source = tf.get("camera_frame")
            row.state = InputState.WARNING if tf.get("warnings") else InputState.OK
            row.detail = "; ".join([tf.get("detail", "")] + list(tf.get("warnings", [])))
        clock = status.get("clock", {})
        row = by_key["clock"]
        if clock.get("mode") == "synced":
            row.state, row.value, row.detail = InputState.OK, "synced", "The robot's clock agrees with this computer's"
        elif clock.get("mode") == "offset":
            row.state, row.value = InputState.WARNING, f"{clock.get('offset_s', 0):+.2f} s"
            row.detail = "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)"
        for err in status.get("errors", []):
            rows.append(MappingInput(key="clock", label="Mapping node", state=InputState.MISSING, detail=str(err)))
        return rows


def _odometry(status: dict[str, Any]) -> OdometryStatus:
    o = status.get("odometry", {})
    tracking = "WAITING" if not o.get("rate_hz") else "LOST" if o.get("lost") else "OK"
    return OdometryStatus(tracking=tracking, inliers=o.get("inliers"), features=o.get("features"), time_ms=o.get("time_ms"),  # type: ignore[arg-type]
                          rate_hz=o.get("rate_hz"), lost_events=int(o.get("lost_events") or 0))


def _slam(status: dict[str, Any], live: bool = True) -> SlamStatus:
    """The SLAM graph; after a run only what describes the map (no update time or rate)."""
    s = status.get("slam", {})
    path = status.get("path", [])
    length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])) if len(path) > 1 else None
    return SlamStatus(nodes=s.get("node_id"), working_memory=s.get("working_memory"), loop_closures=int(s.get("loop_closures") or 0),
                      last_loop_id=s.get("last_loop_id"), time_ms=s.get("time_ms") if live else None, rate_hz=s.get("rate_hz") if live else None,
                      path_length_m=round(length, 2) if length is not None else None)


def _pose(status: dict[str, Any]) -> Optional[MapPose]:
    p = status.get("pose")
    if not p or p.get("x") is None or p.get("y") is None:
        return None
    return MapPose(frame=p.get("frame") or "map", x=p["x"], y=p["y"], z=p.get("z"), yaw=p.get("yaw"))
