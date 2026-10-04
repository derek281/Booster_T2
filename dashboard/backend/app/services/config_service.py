"""Robot-neutral configuration (Stage 31): schema, effective values, validated changes.

Fields come from the common specs (dashboard / common policy) and from each
robot adapter's own ``config_fields()``; protected runtime and safety facts
are read from the runtime manager, health and the physical execution policy
and can never be changed here. A change names the revision it was made from
(stale writer → 409), is validated as a whole (any refusal → nothing is
applied), applies live fields through their hook, keeps restart-required
values pending, and is logged (category configuration). Values marked
sensitive are never returned or logged raw.

Precedence of an effective value: runtime fact > environment variable (set
when the backend started) > persisted / configured value > code default.
"""

from __future__ import annotations

import threading
from typing import Any, Callable, Mapping, Optional, Protocol

from app.config.schema import FieldSpec, validate
from app.config.settings import Settings
from app.models.common import ErrorCode
from app.models.config import (
    ConfigChangeResult,
    ConfigField,
    ConfigIssue,
    ConfigPatch,
    ConfigSection,
    ConfigView,
    PersistenceInfo,
    RejectedValue,
)
from app.models.status import Severity
from app.services.errors import ApiProblem
from app.services.redaction import REDACTED

DOMAIN_LABELS = {"dashboard": "Dashboard", "common": "Common policy", "protected": "Protected runtime status"}


class ConfigStore(Protocol):
    """Where configured values live (Stage 31: memory; Stage 32: a versioned file)."""

    @property
    def revision(self) -> int: ...

    def values(self) -> dict[str, Any]: ...

    def save(self, values: dict[str, Any], expected_revision: int) -> int: ...

    def info(self) -> PersistenceInfo: ...


class MemoryConfigStore:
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
        return PersistenceInfo(enabled=False, detail="Configured values are kept in memory only (lost on restart)")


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
    ) -> None:
        self._settings = settings
        self._registry = registry
        self._health = health
        self._motions = motions
        self._store = store
        self._environ = dict(environ)
        self._logs = logs
        self._lock = threading.RLock()
        # Keys whose effective value at startup came from the persisted configuration (Stage 32).
        self._startup_persisted = set(startup_persisted or ())
        self._issues = list(issues or [])
        self._hooks: dict[str, Callable[[Any], None]] = {}
        from app.config.schema import dashboard_specs

        specs = dashboard_specs() + [s for a in registry.adapters() for s in a.config_fields()] + list(extra_specs or [])
        self._specs: dict[str, FieldSpec] = {}
        for spec in specs:
            if spec.key in self._specs:
                raise ValueError(f"duplicate configuration key {spec.key}")
            if spec.domain in ("booster_t2", "unitree_r1") and spec.robot_id != spec.domain:
                raise ValueError(f"{spec.key}: a robot field belongs to its own robot")
            self._specs[spec.key] = spec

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
            return self._resolve(spec, self._store.values())[0]

    def _field(self, spec: FieldSpec, configured: dict[str, Any]) -> ConfigField:
        effective, shown, source, pending = self._resolve(spec, configured)
        hide = (lambda v: REDACTED if v not in (None, "") else v) if spec.sensitive else (lambda v: v)
        reason = spec.read_only_reason
        if spec.editable and self._env_set(spec):
            reason = f"Overridden by {spec.env} (environment); a configured value takes effect only without it"
        return ConfigField(
            key=spec.key, domain=spec.domain, robot_id=spec.robot_id, label=spec.label, description=spec.description, type=spec.type,
            effective_value=hide(effective), configured_value=hide(shown), default_value=hide(spec.default), source=source,
            units=spec.units, editable=spec.editable, restart_required=spec.restart_required and spec.editable, pending_restart=pending,
            persistable=spec.persistable, sensitive=spec.sensitive, env=spec.env, enum_values=list(spec.enum_values) or None,
            minimum=spec.minimum, maximum=spec.maximum, pattern=spec.pattern,
            read_only_reason=reason if (not spec.editable or self._env_set(spec)) else "",
        )

    def view(self) -> ConfigView:
        with self._lock:
            configured = self._store.values()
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

    def check(self, values: dict[str, Any], configured: dict[str, Any]) -> tuple[dict[str, Any], list[RejectedValue]]:
        """Valid values and refusals (nothing applied). Protected / unknown / read-only keys are refused."""
        ok: dict[str, Any] = {}
        rejected: list[RejectedValue] = []
        for key, value in values.items():
            spec = self._specs.get(key)
            if key.startswith("protected.") or (spec is not None and spec.domain == "protected"):
                rejected.append(RejectedValue(key=key, reason="protected", detail="Runtime and safety facts cannot be configured"))
            elif spec is None:
                rejected.append(RejectedValue(key=key[:96], reason="unknown", detail="No such configuration field"))
            elif not spec.editable:
                rejected.append(RejectedValue(key=key, reason="read_only", detail=spec.read_only_reason or "Not editable"))
            else:
                clean, error = validate(spec, value)
                if error is None and spec.check is not None:
                    error = spec.check(clean, lambda k: ok.get(k, self._resolve(self._specs[k], configured)[0]))
                if error is not None:
                    rejected.append(RejectedValue(key=key, reason="invalid", detail=error))
                else:
                    ok[key] = clean
        return ok, rejected

    def patch(self, body: ConfigPatch) -> ConfigChangeResult:
        with self._lock:
            configured = self._store.values()
            if body.expected_revision != self._store.revision:
                raise ApiProblem(ErrorCode.REVISION_CONFLICT, f"Configuration is at revision {self._store.revision}, not "
                                 f"{body.expected_revision}: reload and apply again", details={"current": self._store.revision})
            ok, rejected = self.check(body.values, configured)
            if rejected:
                raise ApiProblem(ErrorCode.INVALID_REQUEST, "Configuration change refused: nothing was applied",
                                 details={"rejected": [r.model_dump() for r in rejected]})
            return self._commit(ok, configured, body.expected_revision, "configuration changed")

    def _commit(self, ok: dict[str, Any], configured: dict[str, Any], expected: int, what: str) -> ConfigChangeResult:
        merged = {**configured, **ok}
        revision = self._store.save(merged, expected)
        applied, pending, overridden = [], [], []
        for key, value in ok.items():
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
            shown = {k: (REDACTED if self._specs[k].sensitive else v) for k, v in ok.items()}
            self._logs.add(Severity.INFO, "configuration", f"{what} (revision {revision}): {', '.join(sorted(ok)) or 'no values'}",
                           category="configuration", code="config_changed",
                           details={"values": shown, "pending_restart": pending, "environment_overridden": overridden})
        return ConfigChangeResult(revision=revision, applied=applied, pending_restart=pending, environment_overridden=overridden,
                                  view=self.view())
