"""In-memory dashboard event log.

A bounded ring buffer of dashboard events (link changes, stale topics,
rejected commands, backend warnings). It is a view for operators, not the
project's telemetry log: the C++ TelemetryLogger remains the record of truth,
and nothing here deletes files. The frontend's "clear view" only hides
entries locally.
"""

from __future__ import annotations

import logging
import threading
import time
from collections import deque
from typing import Optional

from app.models.api import LogEntry
from app.models.status import Severity

SEVERITY_ORDER = {
    Severity.DEBUG: 0,
    Severity.INFO: 1,
    Severity.WARN: 2,
    Severity.ERROR: 3,
    Severity.CRITICAL: 4,
}


class LogService:
    def __init__(self, capacity: int) -> None:
        self._lock = threading.Lock()
        self._entries: deque[LogEntry] = deque(maxlen=capacity)
        self._seq = 0

    def add(self, severity: Severity, subsystem: str, message: str) -> LogEntry:
        with self._lock:
            self._seq += 1
            entry = LogEntry(
                seq=self._seq,
                timestamp=time.time() * 1000.0,
                severity=severity,
                subsystem=subsystem,
                message=message,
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
    ) -> list[LogEntry]:
        floor = SEVERITY_ORDER[min_severity]
        needle = search.lower() if search else None
        with self._lock:
            entries = list(self._entries)
        matched = [
            e
            for e in entries
            if e.seq > after_seq
            and SEVERITY_ORDER[e.severity] >= floor
            and (subsystem is None or e.subsystem == subsystem)
            and (needle is None or needle in e.message.lower())
        ]
        return matched[-limit:]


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
            self._service.add(severity, "backend", record.getMessage())
        except Exception:  # noqa: BLE001 - logging must never raise
            self.handleError(record)
