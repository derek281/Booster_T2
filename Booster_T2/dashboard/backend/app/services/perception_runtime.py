"""The dashboard's perception runtime: runs only the functions switched on.

The Perception page switches four functions on and off (detections, faces,
poses, obstacles). This service owns one worker process
(``python -m perception_worker``) and a driver thread:

    nothing switched on   -> no worker process at all (no CPU, no memory)
    a function switched on  -> the worker starts and loads only that function's model
    a function switched off -> its model is dropped; it no longer runs on any frame

The driver takes the active robot's latest camera frames (``camera_frame``),
sends each new one to the worker, and keeps the latest results and a few
processed JPEGs. The API process itself imports no image stack. Only the
active robot's cameras are processed; switching robots switches everything off.
"""

from __future__ import annotations

import os
import json
import socket
import select
import subprocess
import sys
import threading
import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from app.models.cameras import CameraList, CameraStream, CameraStreamState
from app.models.common import ErrorCode
from app.models.perception_runtime import (
    FUNCTION_KEYS,
    FUNCTION_LABELS,
    DepthZones,
    FunctionState,
    PerceptionFunctionStatus,
    PerceptionResults,
    PerceptionRuntimeStatus,
    ProcessedFrame,
    StreamUse,
    WorkerStatus,
)
from app.models.status import Severity
from app.robots.registry import RobotRegistry
from app.services.errors import ApiProblem
from app.services.log_service import LogService
from app.services.robot_scope import RobotScope
from perception_worker.protocol import ProtocolError, read_message, write_message

BACKEND_DIR = Path(__file__).resolve().parents[2]
WORKER_COMMAND = (sys.executable, "-m", "perception_worker")

# Obstacle zones and the depth range analysed (metres); sent to the worker.
ZONES = DepthZones(warning_m=1.0, caution_m=2.0, min_m=0.2, max_m=5.0)
COLOR_FUNCTIONS = frozenset({"detections", "faces", "poses"})

# Worker start (interpreter + torch import) and model loading can take a while.
START_TIMEOUT_S = 90.0
CONFIGURE_TIMEOUT_S = 180.0
PROCESS_TIMEOUT_S = 30.0
# A function that has not run on a frame for this long is WAITING again.
RUNNING_WINDOW_S = 3.0
# Processed JPEGs kept for the page (it asks for the frame of the results it shows).
KEPT_FRAMES = 4
FPS_WINDOW_S = 5.0
# Topics of other perception pipelines' overlay images are never used as a source.
OVERLAY_HINTS = ("perception", "debug", "overlay", "annotated")


# The offline bundle (models are never fetched from the network at run time).
OFFLINE_MODELS = Path.home() / "robot_project" / "offline_packages" / "models" / "perception"
PROJECT_MODELS = BACKEND_DIR.parents[1] / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS"


@dataclass
class RuntimeConfig:
    model_dirs: list[str]
    faces_dir: str
    faces_db: str
    threads: int = 4
    max_hz: float = 10.0
    confidence: float = 0.4
    image_size: int = 640
    # Face recognition: cosine similarity at or above which a face is a known person.
    face_match: float = 0.55
    log_path: Optional[str] = None
    cart_socket: Optional[str] = None
    command: tuple[str, ...] = WORKER_COMMAND

    @classmethod
    def from_environment(cls, data_dir: Optional[str]) -> "RuntimeConfig":
        base = Path(data_dir or Path.home() / ".local" / "share" / "robot_dashboard") / "perception"
        env = os.environ.get("DASHBOARD_PERCEPTION_MODELS", "")
        dirs = [d for d in env.split(os.pathsep) if d] + [
            str(OFFLINE_MODELS), str(base / "models"),
            str(Path.home() / ".local/share/booster_t2/models"), str(PROJECT_MODELS),
        ]
        interpreters = (
            Path.home() / "booster_t2_yolo_venv/bin/python",
            Path.home() / "booster_t2_ocr_venv/bin/python",
        )
        default_python = next((str(path) for path in interpreters if os.access(path, os.X_OK)), sys.executable)
        return cls(
            model_dirs=dirs,
            command=(os.environ.get("DASHBOARD_PERCEPTION_PYTHON") or default_python, "-m", "perception_worker"),
            faces_dir=os.environ.get("DASHBOARD_PERCEPTION_FACES") or str(base / "faces"),
            faces_db=os.environ.get("DASHBOARD_PERCEPTION_FACES_DB") or str(base / "faces.db"),
            threads=max(1, int(os.environ.get("DASHBOARD_PERCEPTION_THREADS", "4"))),
            max_hz=max(0.5, float(os.environ.get("DASHBOARD_PERCEPTION_MAX_HZ", "10"))),
            face_match=float(os.environ.get("DASHBOARD_FACE_MATCH", "0.55")),
            log_path=str(base / "worker.log"),
        )


class WorkerError(RuntimeError):
    pass


class Worker:
    """One worker process and its pipes. Used from the driver thread only."""

    def __init__(self, config: RuntimeConfig) -> None:
        self.config = config
        self.proc: Optional[subprocess.Popen[bytes]] = None
        self._log: Any = None

    @property
    def pid(self) -> Optional[int]:
        return self.proc.pid if self.proc else None

    def alive(self) -> bool:
        return self.proc is not None and self.proc.poll() is None

    def start(self) -> None:
        threads = str(self.config.threads)
        env = {**os.environ, "OMP_NUM_THREADS": threads, "MKL_NUM_THREADS": threads, "OPENBLAS_NUM_THREADS": threads,
               "DASHBOARD_PERCEPTION_THREADS": threads,
               "PYTHONPATH": os.pathsep.join(p for p in (str(BACKEND_DIR), os.environ.get("PYTHONPATH", "")) if p)}
        if self.config.log_path:
            Path(self.config.log_path).parent.mkdir(parents=True, exist_ok=True)
            self._log = open(self.config.log_path, "ab")
        self.proc = subprocess.Popen(list(self.config.command), cwd=str(BACKEND_DIR), env=env, bufsize=0,
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=self._log if self._log else subprocess.DEVNULL)
        header, _ = self._read(START_TIMEOUT_S)
        if header.get("op") != "ready":
            raise WorkerError(f"unexpected first message from the worker: {header.get('op')}")

    def call(self, header: dict[str, Any], blobs: list[bytes], timeout: float) -> tuple[dict[str, Any], list[bytes]]:
        if not self.alive() or self.proc is None or self.proc.stdin is None:
            raise WorkerError(self.exit_reason())
        try:
            write_message(self.proc.stdin, header, blobs)  # type: ignore[arg-type]
        except (BrokenPipeError, OSError) as exc:
            raise WorkerError(f"{self.exit_reason()} ({exc})") from exc
        return self._read(timeout)

    def _read(self, timeout: float) -> tuple[dict[str, Any], list[bytes]]:
        assert self.proc is not None and self.proc.stdout is not None
        fd = self.proc.stdout.fileno()
        deadline = time.monotonic() + timeout

        def read(n: int) -> bytes:
            buf = bytearray()
            while len(buf) < n:
                left = deadline - time.monotonic()
                if left <= 0 or not select.select([fd], [], [], left)[0]:
                    raise WorkerError(f"the worker did not answer within {timeout:.0f} s")
                chunk = os.read(fd, n - len(buf))
                if not chunk:
                    try:
                        self.proc.wait(timeout=0.5)
                    except subprocess.TimeoutExpired:
                        pass
                    raise WorkerError(self.exit_reason())
                buf += chunk
            return bytes(buf)

        try:
            return read_message(read)
        except ProtocolError as exc:
            raise WorkerError(str(exc)) from exc

    def exit_reason(self) -> str:
        code = self.proc.poll() if self.proc else None
        where = f"; see {self.config.log_path}" if self.config.log_path else ""
        return f"the perception worker exited (code {code}){where}" if code is not None else "the perception worker is not running"

    def stop(self) -> None:
        proc, self.proc = self.proc, None
        if proc is not None:
            try:
                if proc.poll() is None and proc.stdin is not None:
                    write_message(proc.stdin, {"op": "quit"})  # type: ignore[arg-type]
                    proc.wait(timeout=3)
            except (OSError, subprocess.TimeoutExpired):
                pass
            if proc.poll() is None:
                proc.kill()
                proc.wait(timeout=3)
            for pipe in (proc.stdin, proc.stdout):
                if pipe is not None:
                    pipe.close()
        if self._log is not None:
            self._log.close()
            self._log = None


@dataclass
class _Function:
    loaded: bool = False
    error: Optional[str] = None
    model: Optional[str] = None
    last_ms: Optional[float] = None
    avg_ms: Optional[float] = None
    last_run: Optional[float] = None  # monotonic


@dataclass
class _Sources:
    color: Optional[CameraStream] = None
    depth: Optional[CameraStream] = None
    detail: str = ""
    picked_at: float = 0.0


@dataclass
class _Usage:
    pid: Optional[int] = None
    ticks: Optional[int] = None
    at: float = 0.0
    cpu_percent: Optional[float] = None
    rss_mb: Optional[float] = None
    history: deque[float] = field(default_factory=deque)


def _use(stream: Optional[CameraStream]) -> Optional[StreamUse]:
    return None if stream is None else StreamUse(key=stream.key, label=stream.label, topic=stream.topic, kind=stream.kind)


def pick_sources(cameras: CameraList) -> tuple[Optional[CameraStream], Optional[CameraStream]]:
    """Colour: the head camera first; depth: the waist camera first; live streams before others."""
    usable = [c for c in cameras.cameras if not any(h in c.topic.lower() for h in OVERLAY_HINTS)]
    live = lambda c: c.state != CameraStreamState.LIVE  # noqa: E731 - False (live) sorts first
    color = sorted((c for c in usable if c.kind == "color"), key=lambda c: (c.position != "head", live(c)))
    depth = sorted((c for c in usable if c.kind == "depth"), key=lambda c: (c.position != "waist", c.position != "head", live(c)))
    return (color[0] if color else None), (depth[0] if depth else None)


def _frame_meta(frame: Any, blob: int) -> dict[str, Any]:
    return {"media": frame.media.value, "encoding": frame.encoding, "width": frame.width, "height": frame.height,
            "step": frame.step, "big_endian": frame.big_endian, "blob": blob}


class PerceptionRuntime:
    def __init__(self, registry: RobotRegistry, scope: RobotScope, logs: LogService, config: RuntimeConfig,
                 people: Optional[Callable[[], int]] = None) -> None:
        self._registry = registry
        # Known people in the face database (read while Face Names is on).
        self._people = people
        self._scope = scope
        self._logs = logs
        self.config = config
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None
        # Robot whose functions are switched on, and which ones.
        self._robot_id: Optional[str] = None
        self._enabled: set[str] = set()
        self._face_source = "camera"
        self._version = 0
        self._functions = {k: _Function() for k in FUNCTION_KEYS}
        self._worker_detail = ""
        self._worker_pid: Optional[int] = None
        self._gallery_people: Optional[int] = None
        self._sources = _Sources()
        self._results: Optional[PerceptionResults] = None
        self._frames: deque[tuple[int, Optional[bytes], Optional[bytes]]] = deque(maxlen=KEPT_FRAMES)
        self._seq = 0
        self._usage = _Usage()

    # ---- API ---------------------------------------------------------------------------------

    def configure(self, robot_id: str, changes: dict[str, bool], *, face_source=None) -> PerceptionRuntimeStatus:
        """Switches functions on / off for this robot (it must be the active robot)."""
        adapter = self._scope.resolve(robot_id)
        rid = adapter.robot_id
        active = self._registry.active().id
        if rid != active:
            raise ApiProblem(ErrorCode.ROBOT_COMMAND_TARGET_MISMATCH,
                             f"Perception runs on the active robot's cameras only; {adapter.descriptor.name} is not the active robot",
                             robot_id=rid, details={"active_robot_id": active})
        with self._lock:
            before = set(self._enabled) if self._robot_id == rid else set()
            after = (before | {k for k, on in changes.items() if on}) - {k for k, on in changes.items() if not on}
            if self._robot_id != rid:
                self._reset_locked()
            if face_source is not None and face_source != self._face_source:
                self._face_source = face_source
                self._results = None
                self._frames.clear()
                self._functions["faces"] = _Function()
            self._robot_id = rid if after else None
            self._enabled = after
            for key in FUNCTION_KEYS:
                if key not in after:
                    self._functions[key] = _Function()
                elif key not in before:
                    self._functions[key] = _Function()
            if not after:
                self._results = None
                self._frames.clear()
            self._version += 1
        if after != before:
            names = ", ".join(FUNCTION_LABELS[k] for k in FUNCTION_KEYS if k in after) or "none"
            self._logs.add(Severity.INFO, "perception", f"Perception functions on: {names}", robot_id=rid, category="perception",
                           code="perception_functions", details={"on": sorted(after), "off": sorted(set(FUNCTION_KEYS) - after)})
        self._ensure_thread()
        self._wake.set()
        return self.status(rid)

    def status(self, robot_id: str) -> PerceptionRuntimeStatus:
        adapter = self._scope.resolve(robot_id, allow_active=True)
        rid = adapter.robot_id
        active = rid == self._registry.active().id
        now = time.monotonic()
        with self._lock:
            mine = self._robot_id == rid
            enabled = set(self._enabled) if mine else set()
            sources = self._sources if mine else _Sources()
            functions = [self._function_status(k, k in enabled, sources, now) for k in FUNCTION_KEYS]
            results = self._results if mine else None
            face_source = self._face_source if mine else "camera"
            usage = self._usage
            running = mine and self._worker_pid is not None
            fps = None
            if mine and usage.history:
                recent = [t for t in usage.history if now - t <= FPS_WINDOW_S]
                fps = round(len(recent) / FPS_WINDOW_S, 1) if recent else 0.0
            worker = WorkerStatus(
                running=running, pid=self._worker_pid if running else None,
                cpu_percent=usage.cpu_percent if running else None, rss_mb=usage.rss_mb if running else None,
                threads=self.config.threads,
                detail=self._worker_detail if mine else "No perception function is on: the worker is not running",
            )
            gallery = self._gallery_people if mine else None
            faces_on = "faces" in enabled
        if faces_on and self._people is not None:
            try:
                gallery = self._people()
            except Exception:  # the database is the worker's to create; a read failure is not fatal here
                pass
        if not active:
            detail = f"{adapter.descriptor.name} is not the active robot: perception runs on the active robot's cameras only"
        elif not enabled:
            detail = "Every perception function is off: nothing runs"
        else:
            detail = f"{len(enabled)} of {len(FUNCTION_KEYS)} perception functions on"
        return PerceptionRuntimeStatus(
            robot_id=rid, server_time=time.time() * 1000.0, active=active, detail=detail, functions=functions, worker=worker,
            face_source=face_source, color_source=_use(sources.color), depth_source=_use(sources.depth), results=results, fps=fps,
            faces_dir=self.config.faces_dir, gallery_people=gallery, zones=ZONES,
        )

    def worker_cpu_percent(self) -> Optional[float]:
        """The perception worker's CPU share (100 = one core), None when it is not running."""
        with self._lock:
            return self._usage.cpu_percent if self._worker_pid is not None else None

    def frame(self, robot_id: str, which: str, seq: Optional[int]) -> Optional[tuple[int, bytes]]:
        rid = self._scope.resolve(robot_id, allow_active=True).robot_id
        with self._lock:
            if self._robot_id != rid:
                return None
            for n, color, depth in reversed(self._frames):
                if seq is None or n == seq:
                    data = color if which == "color" else depth
                    return (n, data) if data is not None else None
        return None

    def shutdown(self) -> None:
        self._stop.set()
        self._wake.set()
        if self._thread is not None:
            self._thread.join(timeout=10)
            self._thread = None

    # ---- state -------------------------------------------------------------------------------

    def _reset_locked(self) -> None:
        self._face_source = "camera"
        self._functions = {k: _Function() for k in FUNCTION_KEYS}
        self._results = None
        self._frames.clear()
        self._sources = _Sources()
        self._gallery_people = None

    def _function_status(self, key: str, enabled: bool, sources: _Sources, now: float) -> PerceptionFunctionStatus:
        fn = self._functions[key]
        base = dict(key=key, label=FUNCTION_LABELS[key], enabled=enabled, model=fn.model if enabled else None,
                    last_ms=fn.last_ms if enabled else None, avg_ms=fn.avg_ms if enabled else None)
        source = sources.depth if key == "obstacles" else sources.color
        if not enabled:
            return PerceptionFunctionStatus(**base, state=FunctionState.OFF, detail="Off: not loaded and not run")
        if fn.error:
            return PerceptionFunctionStatus(**base, state=FunctionState.ERROR, detail=fn.error)
        if not fn.loaded:
            return PerceptionFunctionStatus(**base, state=FunctionState.STARTING, detail=self._worker_detail or "Loading the model…")
        if key == "faces" and self._face_source == "demo":
            running = fn.last_run is not None and now - fn.last_run <= RUNNING_WINDOW_S
            return PerceptionFunctionStatus(**base, state=FunctionState.RUNNING if running else FunctionState.WAITING,
                                            detail="Demo video" if running else "Waiting for demo video frames")
        if source is None:
            what = "depth camera stream: obstacles need a depth image" if key == "obstacles" else "colour camera stream"
            return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=sources.detail or f"No {what}")
        if fn.last_run is not None and now - fn.last_run <= RUNNING_WINDOW_S:
            return PerceptionFunctionStatus(**base, state=FunctionState.RUNNING, detail=f"Running on {source.topic}")
        return PerceptionFunctionStatus(**base, state=FunctionState.WAITING, detail=f"Waiting for frames on {source.topic}")

    # ---- driver thread -----------------------------------------------------------------------

    def _ensure_thread(self) -> None:
        with self._lock:
            if self._thread is None or not self._thread.is_alive():
                self._stop.clear()
                self._thread = threading.Thread(target=self._drive, name="perception-runtime", daemon=True)
                self._thread.start()

    def _drive(self) -> None:
        worker: Optional[Worker] = None
        applied = -1
        last_seqs: tuple[Optional[int], Optional[int]] = (None, None)
        last_process = 0.0
        try:
            while not self._stop.is_set():
                with self._lock:
                    rid, enabled, version = self._robot_id, set(self._enabled), self._version
                    demo = self._face_source == "demo" and "faces" in enabled
                if rid is not None and rid != self._registry.active().id:
                    with self._lock:
                        if self._robot_id == rid:
                            self._robot_id, self._enabled = None, set()
                            self._reset_locked()
                            self._version += 1
                    self._logs.add(Severity.INFO, "perception", "Active robot changed: every perception function switched off",
                                   robot_id=rid, category="perception", code="perception_functions")
                    continue
                if not enabled or rid is None:
                    if worker is not None:
                        worker.stop()
                        worker, applied = None, -1
                        self._set_worker(None, "")
                    self._wake.wait(1.0)
                    self._wake.clear()
                    continue
                if worker is None or not worker.alive():
                    if worker is not None:
                        self._fail_all(worker.exit_reason())
                        worker.stop()
                    worker, applied = Worker(self.config), -1
                    self._set_worker(None, "Starting the perception worker…")
                    try:
                        worker.start()
                    except (WorkerError, OSError) as exc:
                        self._fail_all(f"The perception worker could not start: {exc}")
                        worker.stop()
                        worker = None
                        self._wait_for_change(version, 10.0)
                        continue
                    self._set_worker(worker.pid, "")
                if version != applied:
                    self._set_worker(worker.pid, "Loading models…")
                    try:
                        reply, _ = worker.call(self._configure_header(enabled), [], CONFIGURE_TIMEOUT_S)
                    except WorkerError as exc:
                        self._fail_all(str(exc))
                        worker.stop()
                        worker = None
                        self._wait_for_change(version, 10.0)
                        continue
                    self._apply_configured(version, reply)
                    applied = version
                    last_seqs = (None, None)
                    self._set_worker(worker.pid, "")
                self._sample_usage(worker.pid)
                adapter = self._registry.adapter(rid)
                if adapter is None:
                    self._wake.wait(1.0)
                    continue
                color, depth = self._pick(adapter, enabled)
                needs_color = bool(enabled & COLOR_FUNCTIONS)
                cframe = adapter.camera_frame(color.key) if color is not None and needs_color else None
                dframe = adapter.camera_frame(depth.key) if depth is not None and "obstacles" in enabled else None
                seqs = (cframe.seq if cframe else None, dframe.seq if dframe else None)
                wait = 1.0 / self.config.max_hz - (time.monotonic() - last_process)
                if (not demo and (seqs == (None, None) or seqs == last_seqs)) or wait > 0:
                    self._wake.wait(max(0.02, wait))
                    self._wake.clear()
                    continue
                header: dict[str, Any] = {"op": "process", "seq": self._seq + 1, "color": None, "depth": None}
                blobs: list[bytes] = []
                for name, frame in (("color", cframe), ("depth", dframe)):
                    if frame is not None:
                        header[name] = _frame_meta(frame, len(blobs))
                        blobs.append(frame.data)
                if demo:
                    header["face_video"] = str(Path.home() / ".local/share/booster_t2/face_video_demo/face-playback-5s.mp4")
                started = time.monotonic()
                try:
                    reply, out = worker.call(header, blobs, PROCESS_TIMEOUT_S)
                except WorkerError as exc:
                    self._fail_all(str(exc))
                    worker.stop()
                    worker = None
                    continue
                last_seqs, last_process = seqs, time.monotonic()
                self._store(rid, version, reply, out, cframe, dframe, color, depth, (last_process - started) * 1000.0)
        finally:
            if worker is not None:
                worker.stop()
            self._set_worker(None, "")

    def _wait_for_change(self, version: int, timeout: float) -> None:
        deadline = time.monotonic() + timeout
        while not self._stop.is_set() and time.monotonic() < deadline:
            with self._lock:
                if self._version != version:
                    return
            self._wake.wait(0.5)
            self._wake.clear()

    def _configure_header(self, enabled: set[str]) -> dict[str, Any]:
        return {"op": "configure", "functions": [k for k in FUNCTION_KEYS if k in enabled], "model_dirs": self.config.model_dirs,
                "faces_dir": self.config.faces_dir, "faces_db": self.config.faces_db, "face_match": self.config.face_match, "confidence": self.config.confidence, "image_size": self.config.image_size,
                "zones": ZONES.model_dump()}

    def _pick(self, adapter: Any, enabled: set[str]) -> tuple[Optional[CameraStream], Optional[CameraStream]]:
        now = time.monotonic()
        with self._lock:
            sources = self._sources
        if now - sources.picked_at < 1.0:
            return sources.color, sources.depth
        cameras = adapter.camera_streams()
        color, depth = pick_sources(cameras)
        with self._lock:
            self._sources = _Sources(color=color, depth=depth, detail="" if cameras.available else cameras.detail, picked_at=now)
        return color, depth

    def _set_worker(self, pid: Optional[int], detail: str) -> None:
        with self._lock:
            self._worker_pid = pid
            self._worker_detail = detail
            if pid is None:
                self._usage = _Usage()

    def _fail_all(self, reason: str) -> None:
        with self._lock:
            for key in self._enabled:
                self._functions[key].error = reason
                self._functions[key].loaded = False
        self._logs.add(Severity.ERROR, "perception", reason, robot_id=self._robot_id, category="perception", code="perception_worker")

    def _apply_configured(self, version: int, reply: dict[str, Any]) -> None:
        with self._lock:
            if self._version != version:
                return
            for key, info in reply.get("functions", {}).items():
                if key in self._functions and key in self._enabled:
                    fn = self._functions[key]
                    fn.loaded, fn.error, fn.model = bool(info.get("loaded")), info.get("error"), info.get("model")
            self._gallery_people = reply.get("gallery_people")

    def _store(self, rid: str, version: int, reply: dict[str, Any], out: list[bytes], cframe: Any, dframe: Any,
               color: Optional[CameraStream], depth: Optional[CameraStream], total_ms: float) -> None:
        now = time.monotonic()
        errors: dict[str, str] = reply.get("errors", {})
        timings: dict[str, float] = reply.get("timings_ms", {})
        with self._lock:
            if self._version != version or self._robot_id != rid:
                return  # switched while this frame was processed: drop it
            self._seq += 1
            seq = self._seq
            prefix = f"/api/robots/{rid}/perception/runtime/frames"
            cjpeg = out[reply["color_blob"]] if "color_blob" in reply else None
            djpeg = out[reply["depth_blob"]] if "depth_blob" in reply else None
            self._frames.append((seq, cjpeg, djpeg))
            for key in self._enabled:
                fn = self._functions[key]
                if key in errors:
                    fn.error = errors[key]
                elif key in reply:
                    fn.error = None
                    fn.last_run = now
                if key in timings:
                    fn.last_ms = timings[key]
                    fn.avg_ms = timings[key] if fn.avg_ms is None else round(0.8 * fn.avg_ms + 0.2 * timings[key], 1)
            demo_size = reply.get("face_video_size")
            self._results = PerceptionResults(
                seq=seq, processed_at=time.time() * 1000.0,
                color=ProcessedFrame(stream="face_demo", width=demo_size[0], height=demo_size[1],
                                     url=f"{prefix}/color?seq={seq}") if demo_size and cjpeg is not None else
                ProcessedFrame(stream=color.key, width=cframe.width, height=cframe.height, url=f"{prefix}/color?seq={seq}")
                if cjpeg is not None and color is not None and cframe is not None else None,
                depth=ProcessedFrame(stream=depth.key, width=dframe.width, height=dframe.height, url=f"{prefix}/depth?seq={seq}")
                if djpeg is not None and depth is not None else None,
                **{k: reply.get(k) for k in FUNCTION_KEYS if k in self._enabled and k in reply},
                timings_ms=timings, total_ms=round(total_ms, 1),
            )
            if (rid == "booster_t2" and color is not None and color.topic == os.environ.get("BOOSTER_DASHBOARD_PROJECTION_RGB", "/boostercamera/head/rgb")
                    and self._face_source != "demo" and not demo_size):
                self._send_cart_boxes(cframe, reply)
            self._usage.history.append(now)
            while self._usage.history and now - self._usage.history[0] > FPS_WINDOW_S:
                self._usage.history.popleft()

    def _send_cart_boxes(self, frame: Any, reply: dict[str, Any]) -> None:
        stamp = getattr(frame, "stamp_ns", None)
        if not self.config.cart_socket or stamp is None:
            return
        boxes = [
            {"label": item["label"], "kind": "object", "box": item["box"]}
            for item in (reply.get("detections") or [])[:64]
        ] + [
            {"label": item["name"], "kind": "face", "box": item["box"]}
            for item in (reply.get("faces") or [])[:32] if item.get("name")
        ]
        if boxes:
            try:
                with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sender:
                    sender.setblocking(False)
                    sender.sendto(json.dumps({"stamp_ns": stamp, "boxes": boxes}).encode(), self.config.cart_socket)
            except OSError:
                pass  # No projection consumer, or its queue is full.

    def _sample_usage(self, pid: Optional[int]) -> None:
        """CPU share and memory of the worker, from /proc (Linux), at most once a second."""
        now = time.monotonic()
        usage = self._usage
        if pid is None or now - usage.at < 1.0:
            return
        try:
            with open(f"/proc/{pid}/stat", encoding="ascii") as f:
                fields = f.read().rsplit(")", 1)[1].split()
            ticks = int(fields[11]) + int(fields[12])
            rss_mb = int(fields[21]) * os.sysconf("SC_PAGE_SIZE") / 1e6
        except (OSError, IndexError, ValueError):
            return
        with self._lock:
            if usage.pid == pid and usage.ticks is not None:
                usage.cpu_percent = round(100.0 * (ticks - usage.ticks) / os.sysconf("SC_CLK_TCK") / (now - usage.at), 1)
            usage.pid, usage.ticks, usage.at, usage.rss_mb = pid, ticks, now, round(rss_mb, 1)
