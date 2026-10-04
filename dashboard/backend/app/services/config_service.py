"""Robot-neutral configuration (Stages 31-32): schema, effective values, validated changes, persistence.

Fields come from the common specs (dashboard / common policy) and from each
robot adapter's own ``config_fields()``; protected runtime and safety facts
are read from the runtime manager, health and the physical execution policy
and can never be changed, persisted, imported or exported.

A change names the revision it was made from (stale writer → 409), is
validated as a whole (any refusal → nothing is applied), is persisted
atomically (Stage 32, ``app.config.persistence``), applies live fields through
their hook and keeps restart-required values pending. Sensitive values are
never returned, logged, written to disk or exported: they live in this session
only.

Precedence of an effective value (Stage 32):
runtime fact > environment variable (set when the backend started) >
persisted / configured value > code default. A restart-required value takes
effect at the next start (``apply_startup``); until then it is shown pending.
"""

from __future__ import annotations

import dataclasses
import threading
from typing import Any, Callable, Mapping, Optional, Protocol

from app.config.persistence import ConfigDocumentError, document, parse_document
from app.config.schema import FieldSpec, dashboard_specs, validate
from app.config.settings import Settings
from app.models.common import ErrorCode
from app.models.config import (
    MAX_IMPORT_BYTES,
    ConfigChangeResult,
    ConfigExport,
    ConfigField,
    ConfigImportApply,
    ConfigImportPreview,
    ConfigImportRequest,
    ConfigIssue,
    ConfigPatch,
    ConfigRollback,
    ConfigSection,
    ConfigView,
    ImportChange,
    PersistenceInfo,
    RejectedValue,
)
from app.models.status import Severity
from app.services.errors import ApiProblem
from app.services.redaction import REDACTED

DOMAIN_LABELS = {"dashboard": "Dashboard", "common": "Common policy", "protected": "Protected runtime status"}


class ConfigStore(Protocol):
    """Where configured values are kept: memory (no data directory) or the versioned file (Stage 32)."""

    @property
    def revision(self) -> int: ...

    def values(self) -> dict[str, Any]: ...

    def save(self, values: dict[str, Any], expected_revision: int) -> int: ...

    def info(self) -> PersistenceInfo: ...


class MemoryConfigStore:
    """No data directory: configured values last for this process only."""

    def __init__(self) -> None:
        self._revision = 0
        self._values: dict[str, Any] = {}

    @property
    def revision(self) -> int:
        return self._revision

    def values(self) -> dict[str, Any]:
        return dict(self._values)

    def save(self, values: dict[str, Any], expected_revision: int) -> int:
        if expected_revision != self._revision:
            raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration changed meanwhile (revision {self._revision})",
                             details={"expected": expected_revision, "current": self._revision})
        self._values = dict(values)
        self._revision += 1
        return self._revision

    def info(self) -> PersistenceInfo:
        return PersistenceInfo(enabled=False, detail="No data directory: configured values are kept in memory only (lost on restart)")


# ---- startup (before any service reads the settings) -------------------------------------------------


def collect_specs(registry: Any, extra: Optional[list[FieldSpec]] = None) -> dict[str, FieldSpec]:
    specs: dict[str, FieldSpec] = {}
    for spec in dashboard_specs() + [s for a in registry.adapters() for s in a.config_fields()] + list(extra or []):
        if spec.key in specs:
            raise ValueError(f"duplicate configuration key {spec.key}")
        if spec.domain in ("booster_t2", "unitree_r1") and spec.robot_id != spec.domain:
            raise ValueError(f"{spec.key}: a robot field belongs to its own robot")
        specs[spec.key] = spec
    return specs


def persistable(spec: FieldSpec) -> bool:
    """Stored on disk / exported: editable, not sensitive (secrets stay in the session or the environment)."""
    return spec.editable and not spec.sensitive


def check_values(specs: dict[str, FieldSpec], values: dict[str, Any], effective: Callable[[str], Any],
                 *, for_storage: bool = False) -> tuple[dict[str, Any], list[RejectedValue]]:
    """Valid values and refusals (nothing applied). Protected / unknown / read-only keys are refused."""
    ok: dict[str, Any] = {}
    rejected: list[RejectedValue] = []
    for key, value in values.items():
        spec = specs.get(key)
        if key.startswith("protected.") or (spec is not None and spec.domain == "protected"):
            rejected.append(RejectedValue(key=key[:96], reason="protected", detail="Runtime and safety facts cannot be configured"))
        elif spec is None:
            rejected.append(RejectedValue(key=key[:96], reason="unknown", detail="No such configuration field"))
        elif not spec.editable or (for_storage and not persistable(spec)):
            rejected.append(RejectedValue(key=key, reason="read_only", detail=spec.read_only_reason or "Not editable"))
        else:
            clean, error = validate(spec, value)
            if error is None and spec.check is not None:
                error = spec.check(clean, lambda k: ok.get(k, effective(k)))
            if error is not None:
                rejected.append(RejectedValue(key=key, reason="invalid", detail=error))
            else:
                ok[key] = clean
    return ok, rejected


def _replace_path(obj: Any, path: str, value: Any) -> Any:
    head, _, rest = path.partition(".")
    if not rest:
        return dataclasses.replace(obj, **{head: value})
    return dataclasses.replace(obj, **{head: _replace_path(getattr(obj, head), rest, value)})


def apply_startup(settings: Settings, specs: dict[str, FieldSpec], values: dict[str, Any],
                  environ: Mapping[str, str]) -> tuple[Settings, set[str]]:
    """Settings with the persisted values applied, except where an environment variable is set."""
    applied: set[str] = set()
    for key, value in values.items():
        spec = specs.get(key)
        if spec is None or spec.settings_path is None or (spec.env is not None and spec.env in environ):
            continue
        settings = _replace_path(settings, spec.settings_path, value)
        applied.add(key)
    return settings, applied


def load_persisted(store: Any, specs: dict[str, FieldSpec], settings: Settings) -> tuple[dict[str, Any], list[ConfigIssue]]:
    """The persisted values when every one of them is valid; otherwise none (never partly applied)."""
    load = getattr(store, "load", None)
    if load is None:
        return {}, []
    result = load()
    issues = list(result.issues)
    if not result.loaded:
        return {}, issues
    defaults = {k: s.read(settings) for k, s in specs.items()}
    ok, rejected = check_values(specs, result.values, lambda k: result.values.get(k, defaults.get(k)), for_storage=True)
    rejected += [RejectedValue(key=k, reason=r, detail=d) for k, r, d in result.rejected]  # type: ignore[arg-type]
    if rejected:
        detail = "; ".join(f"{r.key}: {r.reason}" for r in rejected[:5])
        issues.append(ConfigIssue(severity="error", code="persisted_config_invalid",
                                  message=f"The persisted configuration was not applied ({detail}); defaults and environment apply"))
        store.accept({}, False, f"Persisted configuration not applied: {detail}")
        return {}, issues
    store.accept(ok, True)
    return ok, issues


class ConfigService:
    def __init__(
        self,
        settings: Settings,
        registry: Any,
        health: Any,
        motions: Any,
        store: ConfigStore,
        environ: Mapping[str, str],
        logs: Any = None,
        extra_specs: Optional[list[FieldSpec]] = None,
        startup_persisted: Optional[set[str]] = None,
        issues: Optional[list[ConfigIssue]] = None,
        initial_values: Optional[dict[str, Any]] = None,
        specs: Optional[dict[str, FieldSpec]] = None,
    ) -> None:
        self._settings = settings
        self._registry = registry
        self._health = health
        self._motions = motions
        self._store = store
        self._environ = dict(environ)
        self._logs = logs
        self._lock = threading.RLock()
        self._specs = specs if specs is not None else collect_specs(registry, extra_specs)
        # Keys whose effective value at startup came from the persisted configuration.
        self._startup_persisted = set(startup_persisted or ())
        self._issues = list(issues or [])
        self._hooks: dict[str, Callable[[Any], None]] = {}
        # Configured values: persisted (valid) values, plus session-only sensitive ones.
        self._configured: dict[str, Any] = dict(initial_values if initial_values is not None else store.values())

    # ---- wiring ---------------------------------------------------------------------------------

    def on_change(self, key: str, hook: Callable[[Any], None]) -> None:
        """Apply a live field (``restart_required`` False) in the running process."""
        spec = self._specs[key]
        if spec.restart_required or not spec.editable:
            raise ValueError(f"{key} is not a live field")
        self._hooks[key] = hook

    def specs(self) -> dict[str, FieldSpec]:
        return dict(self._specs)

    # ---- values ---------------------------------------------------------------------------------

    def _env_set(self, spec: FieldSpec) -> bool:
        return spec.env is not None and spec.env in self._environ

    def _resolve(self, spec: FieldSpec, configured: dict[str, Any]) -> tuple[Any, Any, str, bool]:
        """(effective, configured shown, source, pending_restart)."""
        started = spec.read(self._settings)
        has = spec.key in configured
        if self._env_set(spec):
            return started, configured.get(spec.key) if has and configured[spec.key] != started else None, "environment", False
        if has and not spec.restart_required:
            return configured[spec.key], None, "persisted", False
        source = "persisted" if spec.key in self._startup_persisted else ("default" if spec.editable or spec.env else "code")
        if has and configured[spec.key] != started:
            return started, configured[spec.key], source, True
        return started, None, source, False

    def effective(self, key: str) -> Any:
        spec = self._specs[key]
        with self._lock:
            return self._resolve(spec, self._configured)[0]

    def _field(self, spec: FieldSpec, configured: dict[str, Any]) -> ConfigField:
        effective, shown, source, pending = self._resolve(spec, configured)
        hide = (lambda v: REDACTED if v not in (None, "") else v) if spec.sensitive else (lambda v: v)
        reason = spec.read_only_reason
        if spec.editable and self._env_set(spec):
            reason = f"Overridden by {spec.env} (environment); a configured value takes effect only without it"
        elif spec.editable and spec.sensitive:
            reason = "Sensitive: kept for this session only (never written to disk or exported)"
        return ConfigField(
            key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type,
            effective_value=hide(effective), configured_value=hide(shown), default_value=hide(spec.default), source=source,
            units=spec.units, editable=spec.editable, restart_required=spec.restart_required and spec.editable, pending_restart=pending,
            persistable=persistable(spec), sensitive=spec.sensitive, env=spec.env, enum_values=list(spec.enum_values) or None,
            minimum=spec.minimum, maximum=spec.maximum, pattern=spec.pattern,
            read_only_reason=reason if (not spec.editable or self._env_set(spec) or spec.sensitive) else "",
        )

    def view(self) -> ConfigView:
        with self._lock:
            configured = dict(self._configured)
            revision = self._store.revision
        sections: list[ConfigSection] = []
        for domain in ("dashboard", "common", "booster_t2", "unitree_r1"):
            fields = [self._field(s, configured) for s in self._specs.values() if s.domain == domain]
            if fields:
                robot = self._registry.get(domain) if domain in ("booster_t2", "unitree_r1") else None
                sections.append(ConfigSection(domain=domain, robot_id=robot.id if robot else None,
                                              label=robot.name if robot else DOMAIN_LABELS[domain], fields=fields))
        sections.append(self._protected())
        return ConfigView(revision=revision, sections=sections, issues=list(self._issues), persistence=self._store.info())

    # ---- protected runtime / safety facts (read-only, never persisted) -----------------------------

    def _protected(self) -> ConfigSection:
        def fact(key: str, label: str, value: Any, type_: str = "str", robot_id: Optional[str] = None, detail: str = "") -> ConfigField:
            return ConfigField(key=f"protected.{key}", domain="protected", robot_id=robot_id, label=label, description=detail,
                               type=type_, effective_value=value, source="runtime", read_only_reason="A runtime / safety fact, never a setting")

        active = self._registry.active()
        fields = [fact("active_robot", "Active robot", active.id, detail="Operator selection (Robot selector), not a setting"),
                  fact("physical_execution_policy", "Physical execution policy", "denied (production policy until Stage 43)")]
        for descriptor in self._registry.list():
            rid = descriptor.id
            health = self._health.robot(rid)
            fields += [
                fact(f"{rid}.runtime_owner", f"{descriptor.name}: runtime owned here", health.runtime.runtime_owner, "bool", rid),
                fact(f"{rid}.runtime_state", f"{descriptor.name}: runtime state", health.runtime.runtime_state.value, robot_id=rid),
                fact(f"{rid}.connection_state", f"{descriptor.name}: connection", health.runtime.connection_state.value, robot_id=rid),
            ]
            try:
                physical = self._motions.status(rid).physical
            except ApiProblem:
                physical = None
            if physical is not None:
                fields += [
                    fact(f"{rid}.physical_execution_allowed", f"{descriptor.name}: physical execution allowed",
                         physical.physical_execution_allowed, "bool", rid),
                    fact(f"{rid}.hardware_acceptance", f"{descriptor.name}: hardware acceptance", physical.hardware_acceptance, robot_id=rid),
                ] + [fact(f"{rid}.prerequisite.{p.key}", f"{descriptor.name}: {p.name}", p.ok, "bool", rid, p.detail)
                     for p in physical.prerequisites]
        return ConfigSection(domain="protected", label=DOMAIN_LABELS["protected"], fields=fields)

    # ---- changes ------------------------------------------------------------------------------------

    def check(self, values: dict[str, Any], configured: dict[str, Any], *, for_storage: bool = False) -> tuple[dict[str, Any], list[RejectedValue]]:
        return check_values(self._specs, values, lambda k: self._resolve(self._specs[k], configured)[0], for_storage=for_storage)

    def _require_revision(self, expected: int) -> None:
        if expected != self._store.revision:
            raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration is at revision {self._store.revision}, not {expected}: "
                             "reload and apply again", details={"current": self._store.revision, "expected": expected})

    def patch(self, body: ConfigPatch) -> ConfigChangeResult:
        with self._lock:
            self._require_revision(body.expected_revision)
            ok, rejected = self.check(body.values, self._configured)
            if rejected:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, "Configuration change refused: nothing was applied",
                                 details={"rejected": [r.model_dump() for r in rejected]})
            return self._commit({**self._configured, **ok}, ok, body.expected_revision, "configuration changed")

    def _commit(self, merged: dict[str, Any], changed: dict[str, Any], expected: int, what: str) -> ConfigChangeResult:
        """Persist (only storable values), then apply. A failed write changes nothing."""
        stored = {k: v for k, v in merged.items() if persistable(self._specs[k])}
        try:
            revision = self._store.save(stored, expected)
        except OSError as exc:  # the write failed: the previous file is intact and nothing is applied
            raise ApiProblem(ErrorCode.CAPABILITY_UNAVAILABLE, f"Configuration could not be saved ({type(exc).__name__}); nothing changed",
                             details={"capability": "config_persistence"}) from exc
        self._configured = dict(merged)
        applied, pending, overridden = [], [], []
        for key, value in changed.items():
            spec = self._specs[key]
            if self._env_set(spec):
                overridden.append(key)
            elif spec.restart_required:
                (pending if value != spec.read(self._settings) else applied).append(key)
            else:
                hook = self._hooks.get(key)
                if hook is not None:
                    hook(value)
                applied.append(key)
        if self._logs is not None:
            shown = {k: (REDACTED if self._specs[k].sensitive else v) for k, v in changed.items()}
            self._logs.add(Severity.INFO, "configuration", f"{what} (revision {revision}): {', '.join(sorted(changed)) or 'no values'}",
                           category="configuration", code="config_changed",
                           details={"values": shown, "pending_restart": pending, "environment_overridden": overridden})
        return ConfigChangeResult(revision=revision, applied=applied, pending_restart=pending, environment_overridden=overridden,
                                  view=self.view())

    # ---- export / import / rollback (Stage 32) ------------------------------------------------------

    def export(self) -> ConfigExport:
        """The persisted (configured) values that are safe to move: never secrets, runtime facts or safety state."""
        with self._lock:
            values = {k: v for k, v in self._configured.items() if persistable(self._specs[k])}
            doc = document(values, self._store.revision, stamp="exported_at")
        return ConfigExport(**doc)

    def _parse_import(self, content: str) -> tuple[Any, dict[str, Any], list[RejectedValue]]:
        try:
            parsed = parse_document(content, max_bytes=MAX_IMPORT_BYTES)
        except ConfigDocumentError as exc:
            raise ApiProblem(ErrorCode.INVALID_REQUEST, f"Not a configuration export: {exc}") from exc
        ok, rejected = self.check(parsed.values, self._configured, for_storage=True)
        rejected = [RejectedValue(key=k, reason=r, detail=d) for k, r, d in parsed.rejected] + rejected  # type: ignore[arg-type]
        return parsed, ok, rejected

    def import_preview(self, body: ConfigImportRequest) -> ConfigImportPreview:
        with self._lock:
            parsed, ok, rejected = self._parse_import(body.content)
            changes, unchanged = [], []
            for key, value in ok.items():
                spec = self._specs[key]
                current = self._configured.get(key, self._resolve(spec, self._configured)[0])
                if current == value:
                    unchanged.append(key)
                else:
                    changes.append(ImportChange(key=key, current=current, new=value, restart_required=spec.restart_required,
                                                environment_overridden=self._env_set(spec)))
        return ConfigImportPreview(schema_version=parsed.schema_version, migrated_from=parsed.migrated_from, changes=changes,
                                   unchanged=unchanged, rejected=rejected, can_apply=not rejected)

    def import_apply(self, body: ConfigImportApply) -> ConfigChangeResult:
        with self._lock:
            self._require_revision(body.expected_revision)
            _, ok, rejected = self._parse_import(body.content)
            if rejected:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, "Import refused: it contains values that cannot be imported; nothing was applied",
                                 details={"rejected": [r.model_dump() for r in rejected]})
            changed = {k: v for k, v in ok.items() if self._configured.get(k) != v}
            return self._commit({**self._configured, **ok}, changed, body.expected_revision, "configuration imported")

    def rollback(self, body: ConfigRollback) -> ConfigChangeResult:
        """Restore the previous persisted file's values (validated like an import)."""
        backup = getattr(self._store, "backup", None)
        with self._lock:
            self._require_revision(body.expected_revision)
            try:
                previous = backup() if backup is not None else None
            except ConfigDocumentError as exc:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, f"The previous configuration is not readable: {exc}") from exc
            if previous is None:
                raise ApiProblem(ErrorCode.NOT_FOUND, "There is no previous configuration to roll back to")
            ok, rejected = self.check(previous.values, {}, for_storage=True)
            if rejected or previous.rejected:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, "The previous configuration is not valid; nothing was applied",
                                 details={"rejected": [r.model_dump() for r in rejected]})
            session = {k: v for k, v in self._configured.items() if not persistable(self._specs[k])}
            changed = {k: v for k, v in ok.items() if self._configured.get(k) != v}
            changed.update({k: self._resolve(self._specs[k], {})[0] for k in self._configured if k not in ok and persistable(self._specs[k])})
            return self._commit({**session, **ok}, changed, body.expected_revision, f"configuration rolled back to revision {previous.revision}")
