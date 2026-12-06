"""In-memory dashboard event and audit log (Stages 03, 30).

A bounded ring buffer (``capacity``, default 2000) of dashboard events: link
changes, runtime transitions, forwarded and refused commands, AI tasks,
replay imports, backend warnings. It is a view for operators, not the
project's telemetry log: the C++ TelemetryLogger remains the record of truth,
and nothing here is written to disk: **entries are lost on restart** and the
oldest are dropped when the buffer is full. The frontend's "clear view" only
hides entries locally.

Stage 30: entries carry optional structure (robot, category, code,
request / task / session ids, execution mode, source, details). The robot is
set by the code that knows it, never from the active selection. Messages and
details are redacted (``app.services.redaction``) before they are stored.
Queries are bounded and ordered by ``seq`` ascending (``seq`` is unique and
increasing, so equal timestamps never reorder).
"""

from __future__ import annotations

import json
import logging
import threading
import time
from collections import deque
from typing import Any, Optional

from app.models.api import LogEntry
from app.models.status import Severity
from app.services.redaction import redact, redact_text

SEVERITY_ORDER = {
    Severity.DEBUG: 0,
    Severity.INFO: 1,
    Severity.WARN: 2,
    Severity.ERROR: 3,
    Severity.CRITICAL: 4,
}
MAX_QUERY = 2000
MAX_MESSAGE = 2000
MAX_DETAILS_BYTES = 4096
# robot_id filter value for entries that belong to no robot.
GLOBAL = "global"


def _bounded_details(details: Optional[dict[str, Any]]) -> dict[str, Any]:
    if not details:
        return {}
    clean = redact(details)
    text = json.dumps(clean, default=str)
    if len(text) > MAX_DETAILS_BYTES:
        return {"truncated": True, "size": len(text)}
    return json.loads(text)


class LogService:
    def __init__(self, capacity: int) -> None:
        self._lock = threading.Lock()
        self._entries: deque[LogEntry] = deque(maxlen=capacity)
        self._seq = 0

    def add(
        self,
        severity: Severity,
        subsystem: str,
        message: str,
        *,
        robot_id: Optional[str] = None,
        category: Optional[str] = None,
        code: Optional[str] = None,
        request_id: Optional[str] = None,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
        execution_mode: Optional[str] = None,
        source: str = "dashboard",
        details: Optional[dict[str, Any]] = None,
    ) -> LogEntry:
        text = redact_text(message)
        if len(text) > MAX_MESSAGE:
            text = text[:MAX_MESSAGE] + " [truncated]"
        with self._lock:
            self._seq += 1
            entry = LogEntry(
                seq=self._seq,
                timestamp=time.time() * 1000.0,
                severity=severity,
                subsystem=subsystem,
                message=text,
                robot_id=robot_id,
                category=category,
                code=code,
                request_id=request_id,
                task_id=task_id,
                session_id=session_id,
                execution_mode=execution_mode,
                source=source,
                details=_bounded_details(details),
            )
            self._entries.append(entry)
            return entry

    @property
    def last_seq(self) -> int:
        with self._lock:
            return self._seq

    def query(
        self,
        limit: int = 200,
        min_severity: Severity = Severity.DEBUG,
        subsystem: Optional[str] = None,
        after_seq: int = 0,
        search: Optional[str] = None,
        *,
        robot_id: Optional[str] = None,
        category: Optional[str] = None,
        code: Optional[str] = None,
        request_id: Optional[str] = None,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
        before_seq: Optional[int] = None,
    ) -> list[LogEntry]:
        """Matching entries, ``seq`` ascending; the newest ``limit`` of them (at most 2000).

        ``robot_id``: a robot id, or ``"global"`` for entries that belong to no robot.
        ``after_seq`` / ``before_seq`` page forward / backward.
        """
        limit = max(1, min(limit, MAX_QUERY))
        floor = SEVERITY_ORDER[min_severity]
        needle = search.lower() if search else None
        with self._lock:
            entries = list(self._entries)

        def keep(e: LogEntry) -> bool:
            return (
                e.seq > after_seq
                and (before_seq is None or e.seq < before_seq)
                and SEVERITY_ORDER[e.severity] >= floor
                and (subsystem is None or e.subsystem == subsystem)
                and (robot_id is None or (e.robot_id is None if robot_id == GLOBAL else e.robot_id == robot_id))
                and (category is None or e.category == category)
                and (code is None or e.code == code)
                and (request_id is None or e.request_id == request_id)
                and (task_id is None or e.task_id == task_id)
                and (session_id is None or e.session_id == session_id)
                and (needle is None or needle in e.message.lower())
            )

        return [e for e in entries if keep(e)][-limit:]


class LogServiceHandler(logging.Handler):
    """Mirrors backend Python warnings/errors into the dashboard log."""

    _LEVELS = {
        logging.WARNING: Severity.WARN,
        logging.ERROR: Severity.ERROR,
        logging.CRITICAL: Severity.CRITICAL,
    }

    def __init__(self, service: LogService) -> None:
        super().__init__(level=logging.WARNING)
        self._service = service

    def emit(self, record: logging.LogRecord) -> None:
        severity = self._LEVELS.get(record.levelno, Severity.WARN)
        try:
            # The message only: never the traceback (exc_info stays in the process log).
            self._service.add(severity, "backend", record.getMessage(), category="backend", code="backend_log")
        except Exception:  # noqa: BLE001 - logging must never raise
            self.handleError(record)
