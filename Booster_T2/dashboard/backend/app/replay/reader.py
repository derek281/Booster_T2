"""Reading and validating one replay session (Stage 29). Data only.

Lines are parsed as strict JSON (no NaN / Infinity, nothing evaluated); each
must be an object. Validation follows the Booster replay validator (Section
31 ``ReplayValidator``): a non-empty session, positive timestamps, a source /
stream name, an object payload, timestamps that never go back and sequences
that strictly increase. A malformed line, a timestamp regression or a
duplicate / decreasing sequence makes the whole session invalid (as the C++
loader rejects the file): nothing is reordered or skipped silently. Sequence
gaps (missing frames) and unknown optional streams are warnings.

Dashboard format: a header line ``{"type": "replay_session", "schema_version",
"session_id", "robot_id", ...}`` followed by frame lines ``{"sequence",
"timestamp_ns", "stream", "payload"}``. A newer schema version than this
backend reads is refused, never treated as current.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional

from app.models.replay import (
    SESSION_ID_PATTERN,
    STREAM_PATTERN,
    SUPPORTED_SCHEMA_VERSIONS,
    ReplayFrame,
    ReplayIssue,
    ReplaySessionInfo,
    StreamInfo,
    stream_kind,
)
from app.replay.source import MAX_FRAMES, MAX_LINE_BYTES, FrameError, ReplaySource, unsigned

_STREAM = re.compile(STREAM_PATTERN)
_SESSION_ID = re.compile(SESSION_ID_PATTERN)
HEADER_KEYS = {"type", "schema_version", "session_id", "robot_id", "robot_model", "notes", "created_at"}
FRAME_KEYS = {"sequence", "timestamp_ns", "stream", "payload"}


def _no_constants(name: str) -> Any:
    raise FrameError(f"{name} is not valid JSON data")


def parse_json(text: str) -> Any:
    return json.loads(text, parse_constant=_no_constants)


def dashboard_frame(obj: dict[str, Any]) -> tuple[int, int, str, dict[str, Any]]:
    extra = set(obj) - FRAME_KEYS
    if extra:
        raise FrameError(f"unknown frame fields {sorted(extra)}")
    stream = obj.get("stream")
    if not isinstance(stream, str):
        raise FrameError("stream must be a string")
    payload = obj.get("payload")
    if not isinstance(payload, dict):
        raise FrameError("payload must be an object")
    return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), stream, payload


@dataclass
class LoadedSession:
    info: ReplaySessionInfo
    frames: list[ReplayFrame] = field(default_factory=list)
    # Timestamps of ``frames`` (sorted, for seek).
    times: list[int] = field(default_factory=list)


def load_session(
    lines: Iterable[bytes],
    source: ReplaySource,
    *,
    file_name: str,
    robots: dict[str, tuple[str, str]],
    created_at: Optional[float] = None,
) -> LoadedSession:
    """``robots``: registered robot id → (display name, model). Never raises for bad data: issues say why."""
    issues: list[ReplayIssue] = []
    frames: list[ReplayFrame] = []
    robot_id = source.robot_id
    session_id = f"{source.session_prefix}{file_name.split('.')[0]}"
    schema_version, notes, status = 1, None, "valid"
    header_seen = source.normalize is not None
    normalize = source.normalize or dashboard_frame

    def fail(code: str, message: str, line: Optional[int] = None) -> None:
        nonlocal status
        status = "invalid"
        issues.append(ReplayIssue(severity="error", code=code, message=message, line=line))

    previous: Optional[ReplayFrame] = None
    gaps = 0
    unknown: set[str] = set()
    for number, raw in enumerate(lines, start=1):
        if len(raw) > MAX_LINE_BYTES:
            fail("line_too_long", f"line longer than {MAX_LINE_BYTES} bytes", number)
            break
        text = raw.decode("utf-8", errors="strict").strip() if isinstance(raw, bytes) else raw.strip()
        if not text:
            continue
        try:
            obj = parse_json(text)
        except (ValueError, FrameError) as exc:
            fail("malformed_frame", f"not valid JSON: {str(exc)[:120]}", number)
            break
        if not isinstance(obj, dict):
            fail("malformed_frame", "a line must be a JSON object", number)
            break
        if not header_seen:
            header_seen = True
            if obj.get("type") != "replay_session":
                fail("missing_header", "a dashboard replay file starts with a replay_session header", number)
                break
            extra = set(obj) - HEADER_KEYS
            version = obj.get("schema_version")
            if isinstance(version, bool) or not isinstance(version, int):
                fail("malformed_header", "schema_version must be an integer", number)
                break
            schema_version = version
            if version not in SUPPORTED_SCHEMA_VERSIONS:
                status = "unsupported_schema"
                issues.append(ReplayIssue(severity="error", code="unsupported_schema",
                                          message=f"schema_version {version} is not supported (supported: {list(SUPPORTED_SCHEMA_VERSIONS)})", line=number))
                break
            if extra:
                fail("malformed_header", f"unknown header fields {sorted(extra)}", number)
                break
            sid, rid = obj.get("session_id"), obj.get("robot_id")
            if not isinstance(sid, str) or not _SESSION_ID.match(sid):
                fail("malformed_header", "session_id must be a short id (letters, digits, _ . : -)", number)
                break
            if rid not in robots:
                fail("unknown_robot", f"robot_id {rid!r} is not a registered robot", number)
                break
            session_id, robot_id = sid, rid
            notes = obj.get("notes") if isinstance(obj.get("notes"), str) else None
            continue
        try:
            sequence, timestamp_ns, stream, payload = normalize(obj)
            if not _STREAM.match(stream):
                raise FrameError(f"stream name {stream[:40]!r} is not a plain lower-case name")
        except FrameError as exc:
            fail("malformed_frame", str(exc), number)
            break
        if previous is not None:
            if timestamp_ns < previous.timestamp_ns:
                fail("timestamp_regression", f"timestamp {timestamp_ns} is before {previous.timestamp_ns}", number)
                break
            if sequence == previous.sequence:
                fail("duplicate_sequence", f"sequence {sequence} repeats", number)
                break
            if sequence < previous.sequence:
                fail("sequence_order", f"sequence {sequence} after {previous.sequence}", number)
                break
            if sequence > previous.sequence + 1:
                gaps += 1
        kind = stream_kind(stream)
        if kind == "unknown":
            unknown.add(stream)
        if len(frames) >= MAX_FRAMES:
            fail("too_many_frames", f"more than {MAX_FRAMES} frames", number)
            break
        assert robot_id is not None  # set by the source (header-less) or the header, before any frame
        frame = ReplayFrame(sequence=sequence, timestamp_ns=timestamp_ns, robot_id=robot_id, stream=stream, kind=kind, payload=payload)
        frames.append(frame)
        previous = frame

    if robot_id is None and status == "valid":  # an empty dashboard file: no header, no owner
        fail("missing_header", "no replay_session header")
    if status == "valid" and gaps:
        issues.append(ReplayIssue(severity="warning", code="sequence_gap", message=f"{gaps} sequence gap(s): frames missing from the recording"))
    for name in sorted(unknown):
        issues.append(ReplayIssue(severity="warning", code="unknown_stream", message=f"stream {name!r} is not a known stream; shown as recorded"))
    if status == "valid" and not frames:
        status = "empty"
        issues.append(ReplayIssue(severity="info", code="empty_session", message="the session contains no frames"))
    if status != "valid":
        frames = []
    if frames:
        start = frames[0].timestamp_ns
        frames = [f.model_copy(update={"offset_ns": f.timestamp_ns - start}) for f in frames]
    counts: dict[str, int] = {}
    for f in frames:
        counts[f.stream] = counts.get(f.stream, 0) + 1
    name, model = robots.get(robot_id, (None, None)) if robot_id else (None, None)
    info = ReplaySessionInfo(
        session_id=session_id, robot_id=robot_id, robot_display_name=name, robot_model=model, schema_version=schema_version,
        source_type=source.source_type, file_name=file_name, status=status,
        started_at_ns=frames[0].timestamp_ns if frames else None, ended_at_ns=frames[-1].timestamp_ns if frames else None,
        duration_ns=frames[-1].timestamp_ns - frames[0].timestamp_ns if frames else None, frame_count=len(frames),
        available_streams=[StreamInfo(name=s, kind=stream_kind(s), frames=n) for s, n in sorted(counts.items())],
        created_at=created_at, notes=notes, issues=issues,
    )
    return LoadedSession(info=info, frames=frames, times=[f.timestamp_ns for f in frames])
