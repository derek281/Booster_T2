"""The Unitree R1 project's own command audit, read-only (Stage 30).

``R1CommandAudit`` (Unitree R1 project, ``command_audit.py``) appends JSON
lines to ``<workspace>/logs/command_sessions/r1_command_session_<time>.jsonl``:
``timestamp_unix``, ``event``, ``command``, ``arguments``, ``result``,
``reason``, ``armed``, ``initialized``, ``enable_commands``, ``posture_state``.
This module reads those files (newest first, bounded) and maps each line to a
common log entry. It never writes, moves or copies them, and never loads the
R1 runtime or DDS. The severity is the record's own outcome; nothing is
promoted to ERROR because a robot was offline.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

from app.models.api import LogEntry
from app.models.logs import NativeAudit
from app.models.status import Severity
from app.services.redaction import redact, redact_text

UNITREE_R1_ID = "unitree_r1"
AUDIT_DIR = Path("logs") / "command_sessions"
PATTERN = "r1_command_session_*.jsonl"
MAX_FILES = 20
MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_LINE_BYTES = 64 * 1024


def _severity(record: dict[str, Any]) -> Severity:
    text = f"{record.get('event', '')} {record.get('result', '')}".lower()
    if any(w in text for w in ("error", "exception", "fail")):
        return Severity.ERROR
    if any(w in text for w in ("refus", "reject", "block", "denied", "disabled")):
        return Severity.WARN
    return Severity.INFO


def _entry(seq: int, record: dict[str, Any], session: str) -> Optional[LogEntry]:
    ts = record.get("timestamp_unix")
    if isinstance(ts, bool) or not isinstance(ts, (int, float)):
        return None
    event, command = str(record.get("event", "")), record.get("command")
    outcome = record.get("reason") or record.get("result")
    message = redact_text(f"{event}{f' {command}' if command else ''}{f': {outcome}' if outcome not in (None, '') else ''}")[:500]
    details = redact({k: record.get(k) for k in ("arguments", "result", "armed", "initialized", "enable_commands", "posture_state")})
    return LogEntry(seq=seq, timestamp=float(ts) * 1000.0, severity=_severity(record), subsystem="unitree_audit", message=message,
                    robot_id=UNITREE_R1_ID, category="audit", code=event[:64] or None, session_id=session[:96],
                    source="unitree_r1_audit", details=json.loads(json.dumps(details, default=str)))


def read_unitree_audit(workspace: Path, limit: int) -> NativeAudit:
    directory = workspace / AUDIT_DIR
    if not directory.is_dir():
        return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR),
                           detail="No R1 command audit recorded yet (the R1 project writes it when its runtime runs)")
    files = sorted((p for p in directory.glob(PATTERN) if p.is_file() and not p.is_symlink()), key=lambda p: p.name, reverse=True)
    records: list[tuple[dict[str, Any], str]] = []
    truncated = len(files) > MAX_FILES
    for path in files[:MAX_FILES]:
        if path.stat().st_size > MAX_FILE_BYTES:
            truncated = True
            continue
        session = path.stem.removeprefix("r1_command_session_")
        lines = path.read_bytes().splitlines()
        for raw in reversed(lines):
            if len(records) >= limit:
                truncated = True
                break
            if len(raw) > MAX_LINE_BYTES:
                continue
            try:
                obj = json.loads(raw)
            except ValueError:
                continue
            if isinstance(obj, dict):
                records.append((obj, session))
        if len(records) >= limit:
            break
    entries = [e for e in (_entry(i, r, s) for i, (r, s) in enumerate(reversed(records), start=1)) if e is not None]
    entries.sort(key=lambda e: (e.timestamp, e.seq))
    return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), entries=entries, truncated=truncated,
                       detail=f"{len(entries)} R1 command audit record(s), read-only")
