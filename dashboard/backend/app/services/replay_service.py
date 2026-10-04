"""Recorded-session replay (Stage 29): discovery, bounded frame reads, seek state, import.

Observational only. This service reads files from approved roots (each robot
adapter's ``replay_sources()`` and the dashboard's own ``<data_dir>/replay``),
keeps parsed sessions in a small cache, and answers with ``source = REPLAY``.
It holds no robot path, command client, telemetry hub or live store: nothing
it returns reaches the live robot state, and recorded command events are
never re-issued. The active robot selection never changes a session's owner.

Import writes one validated session file (data only) into the dashboard's own
replay directory, never into a robot project.
"""

from __future__ import annotations

import bisect
import json
import os
import tempfile
import threading
from collections import OrderedDict
from pathlib import Path
from typing import Iterator, Optional

from app.models.common import ErrorCode
from app.models.replay import (
    CURRENT_SCHEMA_VERSION,
    ReplayFramePage,
    ReplayImportRequest,
    ReplayImportResult,
    ReplayIssue,
    ReplaySessionInfo,
    ReplaySessionList,
    ReplayState,
)
from app.replay.reader import LoadedSession, load_session, parse_json
from app.replay.source import MAX_FILE_BYTES, MAX_FILES_PER_ROOT, MAX_LINE_BYTES, ReplaySource
from app.models.status import Severity
from app.services.errors import ApiProblem

MAX_PAGE = 1000
MAX_EVENTS = 50
MAX_IMPORT_BYTES = 8 * 1024 * 1024
CACHE_SESSIONS = 4
DASHBOARD_PATTERN = "*.replay.jsonl"


def _lines(path: Path) -> Iterator[bytes]:
    with path.open("rb") as f:
        while True:
            line = f.readline(MAX_LINE_BYTES + 1)
            if not line:
                return
            yield line


class ReplayService:
    def __init__(self, registry, data_dir: Optional[str], logs=None) -> None:  # type: ignore[no-untyped-def]
        self._registry = registry
        self._logs = logs
        self._replay_dir = Path(data_dir) / "replay" if data_dir else None
        # Imports are written only into the dashboard's own directory, never inside a robot project.
        self._write_refused: Optional[str] = None
        if self._replay_dir is not None:
            resolved = self._replay_dir.resolve()
            for d in registry.list():
                root = Path(d.workspace).resolve()
                if resolved == root or root in resolved.parents:
                    self._write_refused = f"{self._replay_dir} is inside the {d.name} project"
        self._lock = threading.Lock()
        self._cache: "OrderedDict[tuple[str, int, int], LoadedSession]" = OrderedDict()

    # ---- sources -------------------------------------------------------------------------------

    def _robots(self) -> dict[str, tuple[str, str]]:
        return {d.id: (d.name, d.model) for d in self._registry.list()}

    def _sources(self) -> list[ReplaySource]:
        sources = [s for a in self._registry.adapters() for s in a.replay_sources()]
        if self._replay_dir is not None:
            sources.append(ReplaySource(name="Dashboard replay sessions", root=self._replay_dir, pattern=DASHBOARD_PATTERN,
                                        source_type="dashboard", robot_id=None))
        return sources

    def _load(self, path: Path, source: ReplaySource) -> LoadedSession:
        stat = path.stat()
        key = (str(path), stat.st_mtime_ns, stat.st_size)
        with self._lock:
            if key in self._cache:
                self._cache.move_to_end(key)
                return self._cache[key]
        if stat.st_size > MAX_FILE_BYTES:
            info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id,
                                     schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name,
                                     status="invalid", issues=[ReplayIssue(severity="error", code="file_too_large",
                                                                           message=f"larger than {MAX_FILE_BYTES} bytes")])
            return LoadedSession(info=info)
        try:
            loaded = load_session(_lines(path), source, file_name=path.name, robots=self._robots(), created_at=stat.st_mtime * 1000.0)
        except (OSError, UnicodeDecodeError) as exc:
            info = ReplaySessionInfo(session_id=f"{source.session_prefix}{path.name.split('.')[0]}", robot_id=source.robot_id,
                                     schema_version=CURRENT_SCHEMA_VERSION, source_type=source.source_type, file_name=path.name,
                                     status="invalid", issues=[ReplayIssue(severity="error", code="unreadable", message=type(exc).__name__)])
            return LoadedSession(info=info)
        with self._lock:
            self._cache[key] = loaded
            while len(self._cache) > CACHE_SESSIONS:
                self._cache.popitem(last=False)
        return loaded

    def _discover(self) -> tuple[list[tuple[Path, ReplaySource, LoadedSession]], list[str], list[ReplayIssue]]:
        found, roots, issues = [], [], []
        seen: set[str] = set()
        for source in self._sources():
            roots.append(source.name)
            if not source.root.is_dir():
                issues.append(ReplayIssue(severity="info", code="root_missing", message=f"{source.name}: no recordings directory"))
                continue
            files = sorted(p for p in source.root.glob(source.pattern) if p.is_file() and not p.is_symlink())
            if len(files) > MAX_FILES_PER_ROOT:
                issues.append(ReplayIssue(severity="warning", code="too_many_files", message=f"{source.name}: first {MAX_FILES_PER_ROOT} files only"))
            for path in files[:MAX_FILES_PER_ROOT]:
                loaded = self._load(path, source)
                if loaded.info.session_id in seen:
                    dup = loaded.info.model_copy(update={"status": "invalid", "frame_count": 0, "issues": [*loaded.info.issues, ReplayIssue(
                        severity="error", code="duplicate_session_id", message=f"another file already uses {loaded.info.session_id}")]})
                    loaded = LoadedSession(info=dup)
                seen.add(loaded.info.session_id)
                found.append((path, source, loaded))
        return found, roots, issues

    # ---- reads -------------------------------------------------------------------------------

    def sessions(self) -> ReplaySessionList:
        found, roots, issues = self._discover()
        return ReplaySessionList(sessions=[s.info for _, _, s in found], roots=roots, issues=issues)

    def _session(self, session_id: str) -> LoadedSession:
        found, _, _ = self._discover()
        match = next((s for _, _, s in found if s.info.session_id == session_id), None)
        if match is None:
            raise ApiProblem(ErrorCode.NOT_FOUND, f"No replay session {session_id}", details={"session_id": session_id})
        return match

    def session(self, session_id: str) -> ReplaySessionInfo:
        return self._session(session_id).info

    def _playable(self, session_id: str) -> LoadedSession:
        loaded = self._session(session_id)
        if loaded.info.status != "valid":
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay session {session_id} is {loaded.info.status}; it cannot be played",
                             robot_id=loaded.info.robot_id, details={"session_id": session_id, "status": loaded.info.status})
        return loaded

    def frames(self, session_id: str, after_sequence: Optional[int] = None, limit: int = 200, stream: Optional[str] = None) -> ReplayFramePage:
        if not 1 <= limit <= MAX_PAGE:
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"limit must be 1..{MAX_PAGE}", details={"limit": limit})
        loaded = self._playable(session_id)
        frames = loaded.frames
        start = 0 if after_sequence is None else bisect.bisect_right([f.sequence for f in frames], after_sequence)
        page, i = [], start
        while i < len(frames) and len(page) < limit:
            if stream is None or frames[i].stream == stream:
                page.append(frames[i])
            i += 1
        more = any(stream is None or f.stream == stream for f in frames[i:]) if i < len(frames) else False
        return ReplayFramePage(session_id=session_id, robot_id=loaded.info.robot_id, frames=page, total=len(frames),
                               next_after_sequence=page[-1].sequence if page and more else None)

    def state(self, session_id: str, at_ns: Optional[int] = None, offset_ns: Optional[int] = None) -> ReplayState:
        """Seek: the latest frame of each stream at or before the instant; later frames are not shown.

        The instant is ``at_ns`` (absolute) or ``offset_ns`` (from the session start), exactly one.
        """
        if (at_ns is None) == (offset_ns is None):
            raise ApiProblem(ErrorCode.INVALID_REQUEST, "Give exactly one of at_ns and offset_ns")
        loaded = self._playable(session_id)
        info, frames = loaded.info, loaded.frames
        start, end = info.started_at_ns or 0, info.ended_at_ns or 0
        at = min(max(at_ns if at_ns is not None else start + (offset_ns or 0), start), end)
        n = bisect.bisect_right(loaded.times, at)
        latest: dict[str, int] = {}
        events: list[int] = []
        for i in range(n):
            f = frames[i]
            if f.kind in ("telemetry", "unknown"):
                latest[f.stream] = i
            else:
                events.append(i)
        return ReplayState(session_id=session_id, robot_id=info.robot_id, at_ns=at, offset_ns=at - start, started_at_ns=start,
                           ended_at_ns=end, duration_ns=end - start, frame_index=n - 1 if n else None, frames_seen=n,
                           streams=[frames[i] for i in sorted(latest.values())], events=[frames[i] for i in events[-MAX_EVENTS:]])

    # ---- import (data only, into the dashboard's own directory) -----------------------------------

    def import_session(self, body: ReplayImportRequest) -> ReplayImportResult:
        if self._replay_dir is None or self._write_refused:
            raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE,
                             f"Replay import is unavailable: {self._write_refused or 'no dashboard data directory is configured'}",
                             details={"capability": "replay_import"})
        raw = body.content.encode("utf-8")
        if len(raw) > MAX_IMPORT_BYTES:
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import is limited to {MAX_IMPORT_BYTES} bytes",
                             details={"size": len(raw), "limit": MAX_IMPORT_BYTES})
        lines = raw.splitlines()
        first = next((ln for ln in lines if ln.strip()), b"")
        try:
            head = parse_json(first.decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as exc:
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a replay file: {str(exc)[:120]}") from exc
        stem = body.file_name.split(".")[0]
        dashboard = ReplaySource(name="import", root=self._replay_dir, pattern=DASHBOARD_PATTERN, source_type="dashboard", robot_id=None)
        if isinstance(head, dict) and head.get("type") == "replay_session":
            content = raw
        else:  # a header-less recording: only for a robot that declares that format
            robot = self._registry.adapter(body.robot_id) if body.robot_id else None
            header_less = [s for s in (robot.replay_sources() if robot else []) if s.normalize is not None]
            if not header_less:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, "A file without a replay_session header needs the robot_id of a robot "
                                 "that records that format", details={"robot_id": body.robot_id})
            recorded = load_session(lines, header_less[0], file_name=f"{stem}.replay.jsonl", robots=self._robots())
            if recorded.info.status != "valid":
                raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {recorded.info.status}",
                                 details={"status": recorded.info.status, "issues": [i.model_dump() for i in recorded.info.issues[:5]]})
            content = self._as_dashboard_file(recorded, stem)
        # What is stored is exactly what discovery will read back.
        loaded = load_session(content.splitlines(), dashboard, file_name=f"{stem}.replay.jsonl", robots=self._robots())
        if loaded.info.status != "valid":
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Replay import refused: session is {loaded.info.status}",
                             robot_id=loaded.info.robot_id,
                             details={"status": loaded.info.status, "issues": [i.model_dump() for i in loaded.info.issues[:5]]})
        if any(s.info.session_id == loaded.info.session_id for _, _, s in self._discover()[0]):
            raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"A session {loaded.info.session_id} already exists",
                             details={"session_id": loaded.info.session_id})
        target = (self._replay_dir / f"{stem}.replay.jsonl").resolve()
        if target.parent != self._replay_dir.resolve() or target.exists():
            raise ApiProblem(ErrorCode.REQUEST_ID_CONFLICT, f"{target.name} cannot be written", details={"file_name": body.file_name})
        self._replay_dir.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=self._replay_dir, prefix=".import-", suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(content)
                f.flush()
                os.fsync(f.fileno())
            os.link(tmp, target)  # fails if the target appeared meanwhile: never overwrites
        finally:
            os.unlink(tmp)
        result = ReplayImportResult(session=self.session(loaded.info.session_id), stored_as=target.name)
        if self._logs is not None:
            self._logs.add(Severity.INFO, "replay", f"Replay session {loaded.info.session_id} imported as {target.name}",
                           robot_id=loaded.info.robot_id, category="replay", code="replay_imported", session_id=loaded.info.session_id,
                           details={"frames": loaded.info.frame_count})
        return result

    @staticmethod
    def _as_dashboard_file(loaded: LoadedSession, stem: str) -> bytes:
        info = loaded.info
        header = {"type": "replay_session", "schema_version": CURRENT_SCHEMA_VERSION, "session_id": f"import-{stem}",
                  "robot_id": info.robot_id, "notes": f"imported {info.source_type} recording"}
        rows = [json.dumps(header)] + [json.dumps({"sequence": f.sequence, "timestamp_ns": f.timestamp_ns, "stream": f.stream,
                                                   "payload": f.payload}) for f in loaded.frames]
        return ("\n".join(rows) + "\n").encode("utf-8")
