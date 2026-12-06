"""Durable configuration (Stage 32): a versioned, human-readable JSON file written atomically.

File ``<data_dir>/config/dashboard_config.json`` (the dashboard's own data
directory; never inside a robot project), previous version kept as
``dashboard_config.prev.json``::

    {"schema_version": 1, "revision": 7, "saved_at": "2026-10-03T21:00:00Z",
     "values": {"dashboard": {"telemetry_hz": 10.0}, "booster_t2": {"stale.robot_state_ms": 1500}}}

Only configurable values are stored (never runtime facts, hardware acceptance,
physical permission, armed / initialized state or secrets: the config service
passes persistable values only). Schema 0 (a flat ``{"values": {"<domain>.<key>":
value}}``, no revision) is migrated on load; any newer schema is refused and the
file is not overwritten. A write is serialize → temp file in the same directory
→ flush + fsync → previous file copied to the backup → atomic rename → directory
fsync; a failure leaves the previous file intact.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
import threading
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Optional

from app.models.common import ErrorCode
from app.models.config import ConfigIssue, PersistenceInfo
from app.services.errors import ApiProblem

CONFIG_FILE = "dashboard_config.json"
BACKUP_FILE = "dashboard_config.prev.json"
FILE_SCHEMA_VERSION = 1
SUPPORTED_FILE_VERSIONS = (0, 1)
MAX_FILE_BYTES = 256 * 1024
STORABLE_DOMAINS = ("dashboard", "common", "booster_t2", "unitree_r1")
KEY = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z0-9_]+)*$")
DOC_KEYS = {"schema_version", "revision", "saved_at", "exported_at", "values", "note"}


class ConfigDocumentError(ValueError):
    """The document is not a configuration document this backend reads."""


@dataclass
class ParsedDocument:
    schema_version: int
    revision: int
    # Flat "<domain>.<key>" -> value (structure checked; field validation is the config service's).
    values: dict[str, Any] = field(default_factory=dict)
    # (key, reason, detail) of entries refused for their structure (protected / unknown domains, bad keys).
    rejected: list[tuple[str, str, str]] = field(default_factory=list)
    migrated_from: Optional[int] = None


def _no_constants(name: str) -> Any:
    raise ConfigDocumentError(f"{name} is not valid JSON data")


def parse_document(text: str, *, max_bytes: int = MAX_FILE_BYTES) -> ParsedDocument:
    """A configuration document as data (strict JSON, size-limited); nothing in it is executed."""
    if len(text.encode("utf-8")) > max_bytes:
        raise ConfigDocumentError(f"larger than {max_bytes} bytes")
    try:
        doc = json.loads(text, parse_constant=_no_constants)
    except ValueError as exc:
        raise ConfigDocumentError(f"not valid JSON: {str(exc)[:120]}") from exc
    if not isinstance(doc, dict):
        raise ConfigDocumentError("the document must be a JSON object")
    version = doc.get("schema_version", 0)
    if isinstance(version, bool) or not isinstance(version, int):
        raise ConfigDocumentError("schema_version must be an integer")
    if version not in SUPPORTED_FILE_VERSIONS:
        raise ConfigDocumentError(f"schema_version {version} is not supported (supported: {list(SUPPORTED_FILE_VERSIONS)})")
    extra = set(doc) - DOC_KEYS
    if extra:
        raise ConfigDocumentError(f"unknown top-level fields {sorted(extra)[:5]}")
    revision = doc.get("revision", 0)
    if isinstance(revision, bool) or not isinstance(revision, int) or revision < 0:
        raise ConfigDocumentError("revision must be a non-negative integer")
    raw = doc.get("values", {})
    if not isinstance(raw, dict):
        raise ConfigDocumentError("values must be an object")
    parsed = ParsedDocument(schema_version=FILE_SCHEMA_VERSION, revision=revision, migrated_from=version if version != FILE_SCHEMA_VERSION else None)
    if version == 0:  # flat "<domain>.<key>": value
        items = [(str(k), v) for k, v in raw.items()]
    else:
        items = []
        for domain, group in raw.items():
            if not isinstance(group, dict):
                parsed.rejected.append((str(domain)[:64], "invalid", "a domain must map keys to values"))
                continue
            items += [(f"{domain}.{k}", v) for k, v in group.items()]
    for key, value in items:
        domain = key.split(".", 1)[0]
        if domain == "protected":
            parsed.rejected.append((key[:96], "protected", "Runtime and safety facts cannot be configured"))
        elif domain not in STORABLE_DOMAINS or not KEY.match(key) or "." not in key:
            parsed.rejected.append((key[:96], "unknown", "Not a configuration key"))
        elif isinstance(value, (dict, list)):
            parsed.rejected.append((key, "invalid", "a value must be a number, text or true / false"))
        else:
            parsed.values[key] = value
    return parsed


def document(values: dict[str, Any], revision: int, *, stamp: str = "saved_at") -> dict[str, Any]:
    grouped: dict[str, dict[str, Any]] = {}
    for key in sorted(values):
        domain, rest = key.split(".", 1)
        grouped.setdefault(domain, {})[rest] = values[key]
    return {"schema_version": FILE_SCHEMA_VERSION, "revision": revision,
            stamp: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "values": grouped}


def atomic_write(path: Path, data: bytes, *, replace: Callable[[str, str], None] = os.replace,
                 fsync: Callable[[int], None] = os.fsync) -> None:
    """Write ``data`` to ``path`` so that a reader sees the old or the new file, never a partial one."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            fsync(f.fileno())
        replace(tmp, str(path))
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    dir_fd = os.open(path.parent, os.O_RDONLY)
    try:
        fsync(dir_fd)
    finally:
        os.close(dir_fd)


@dataclass
class LoadResult:
    values: dict[str, Any]
    revision: int
    issues: list[ConfigIssue]
    rejected: list[tuple[str, str, str]]
    loaded: bool


class FileConfigStore:
    """The persisted configuration file (Stage 32). Replaces the Stage 31 memory store."""

    def __init__(self, directory: Path, forbidden_roots: tuple[Path, ...] = ()) -> None:
        self._dir = directory
        self._path = directory / CONFIG_FILE
        self._backup = directory / BACKUP_FILE
        self._lock = threading.Lock()
        self._revision = 0
        self._values: dict[str, Any] = {}
        self._loaded = False
        self._detail = ""
        # A newer-schema or unreadable file is never overwritten; a robot project is never written.
        self._writable = True
        resolved = directory.resolve()
        for root in forbidden_roots:
            root = root.resolve()
            if resolved == root or root in resolved.parents:
                self._writable = False
                self._detail = f"Persistence refused: {directory} is inside a robot project ({root})"
        # Test hooks (failure injection): the write primitives.
        self.replace: Callable[[str, str], None] = os.replace
        self.fsync: Callable[[int], None] = os.fsync

    @property
    def path(self) -> Path:
        return self._path

    @property
    def revision(self) -> int:
        return self._revision

    def values(self) -> dict[str, Any]:
        return dict(self._values)

    def info(self) -> PersistenceInfo:
        return PersistenceInfo(enabled=self._writable, location=str(self._path.relative_to(self._dir.parent)) if self._writable else "",
                               loaded=self._loaded, detail=self._detail or f"Persisted to {CONFIG_FILE} in the dashboard data directory")

    def load(self) -> LoadResult:
        """Read the file. Any structural problem: nothing applied, an issue reported, the file kept as it is."""
        if not self._writable:
            return LoadResult({}, 0, [ConfigIssue(severity="error", code="persistence_refused", message=self._detail)], [], False)
        if not self._path.exists():
            self._detail = "No configuration file yet: defaults and environment apply"
            return LoadResult({}, 0, [], [], False)
        try:
            if self._path.stat().st_size > MAX_FILE_BYTES:
                raise ConfigDocumentError(f"larger than {MAX_FILE_BYTES} bytes")
            parsed = parse_document(self._path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, ConfigDocumentError) as exc:
            future = isinstance(exc, ConfigDocumentError) and "is not supported" in str(exc)
            self._writable = not future  # never overwrite a file a newer dashboard wrote
            self._detail = f"{CONFIG_FILE} not applied: {exc}" + ("; the file is kept and not overwritten" if future else "")
            return LoadResult({}, 0, [ConfigIssue(severity="error", code="persisted_config_invalid", message=self._detail)], [], False)
        self._revision = parsed.revision
        issues = []
        if parsed.migrated_from is not None:
            issues.append(ConfigIssue(severity="info", code="persisted_config_migrated",
                                      message=f"{CONFIG_FILE} schema {parsed.migrated_from} read as schema {FILE_SCHEMA_VERSION}"))
        return LoadResult(dict(parsed.values), parsed.revision, issues, parsed.rejected, True)

    def accept(self, values: dict[str, Any], loaded: bool, detail: str = "") -> None:
        """What the config service accepted from the loaded file (all of it, or nothing)."""
        self._values = dict(values)
        self._loaded = loaded
        if detail:
            self._detail = detail

    def save(self, values: dict[str, Any], expected_revision: int) -> int:
        with self._lock:
            if not self._writable:
                raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration is not persisted: {self._detail}",
                                 details={"capability": "config_persistence"})
            if expected_revision != self._revision:
                raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})",
                                 details={"expected": expected_revision, "current": self._revision})
            revision = self._revision + 1
            data = (json.dumps(document(values, revision), indent=2, sort_keys=True) + "\n").encode("utf-8")
            parse_document(data.decode("utf-8"))  # what is written is readable back
            self._dir.mkdir(parents=True, exist_ok=True)
            if self._path.exists():
                atomic_write(self._backup, self._path.read_bytes(), replace=self.replace, fsync=self.fsync)
            atomic_write(self._path, data, replace=self.replace, fsync=self.fsync)
            self._revision, self._values, self._loaded = revision, dict(values), True
            self._detail = f"Persisted to {CONFIG_FILE} (revision {revision})"
            return revision

    def backup(self) -> Optional[ParsedDocument]:
        """The previous valid file, for rollback; None when there is none."""
        if not self._backup.exists():
            return None
        return parse_document(self._backup.read_text(encoding="utf-8"))
