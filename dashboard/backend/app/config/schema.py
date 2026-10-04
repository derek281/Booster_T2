"""Configuration field specifications (Stage 31): what each setting is, where it lives, who may change it.

Common code declares only dashboard and common-policy fields here. A robot's
own fields are declared by its adapter (``RobotAdapter.config_fields()``), so
no robot's topics, limits or identity appear as common configuration.
Protected runtime / safety facts are not specs: the config service reads them
from the runtime manager, health and the physical execution policy, and they
can never be edited or persisted.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from app import __version__
from app.config.settings import Settings

# (value, effective lookup) -> error text or None; for checks across fields (e.g. a default below a limit).
CrossCheck = Callable[[Any, Callable[[str], Any]], Optional[str]]
MAX_TEXT = 256


@dataclass(frozen=True)
class FieldSpec:
    key: str
    domain: str
    label: str
    type: str
    # The value this process started with (code default, environment, or a persisted value applied at startup).
    read: Callable[[Settings], Any]
    default: Any
    description: str = ""
    robot_id: Optional[str] = None
    env: Optional[str] = None
    # Dotted ``Settings`` attribute a persisted value is applied to at startup (restart-required fields).
    settings_path: Optional[str] = None
    units: Optional[str] = None
    editable: bool = False
    # False = applied live through a hook; True = takes effect at the next start.
    restart_required: bool = True
    sensitive: bool = False
    enum_values: tuple[str, ...] = ()
    minimum: Optional[float] = None
    maximum: Optional[float] = None
    pattern: Optional[str] = None
    read_only_reason: str = ""
    check: Optional[CrossCheck] = None
    tags: tuple[str, ...] = field(default=())

    @property
    def persistable(self) -> bool:
        return self.editable


def validate(spec: FieldSpec, value: Any) -> tuple[Any, Optional[str]]:
    """``(value, None)`` when valid (ints accepted for floats), else ``(None, reason)``. Never coerces strings."""
    t = spec.type
    if t == "bool":
        if not isinstance(value, bool):
            return None, "must be true or false"
    elif t == "int":
        if isinstance(value, bool) or not isinstance(value, int):
            return None, "must be an integer"
    elif t == "float":
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            return None, "must be a finite number"
        value = float(value)
    elif t in ("str", "enum", "path"):
        if not isinstance(value, str) or len(value) > MAX_TEXT:
            return None, f"must be text of at most {MAX_TEXT} characters"
        if t == "enum" and value not in spec.enum_values:
            return None, f"must be one of {list(spec.enum_values)}"
    else:
        return None, f"unsupported type {t}"
    if t in ("int", "float"):
        if spec.minimum is not None and value < spec.minimum:
            return None, f"must be at least {spec.minimum}"
        if spec.maximum is not None and value > spec.maximum:
            return None, f"must be at most {spec.maximum}"
    if spec.pattern is not None and isinstance(value, str) and not re.fullmatch(spec.pattern, value):
        return None, f"must match {spec.pattern}"
    return value, None


def _ro(reason: str) -> dict[str, Any]:
    return {"read_only_reason": reason}


LOCAL_ONLY = "The dashboard binds loopback only, by design"
ENV_OWNED = "Set by its environment variable when the backend starts"


def dashboard_specs() -> list[FieldSpec]:
    """Generic dashboard settings and the common policy values shared by every robot."""
    return [
        FieldSpec("dashboard.version", "dashboard", "Dashboard version", "str", lambda s: __version__, __version__,
                  **_ro("A fact of the installed code")),
        FieldSpec("dashboard.host", "dashboard", "Listen address", "str", lambda s: s.host, "127.0.0.1", **_ro(LOCAL_ONLY)),
        FieldSpec("dashboard.port", "dashboard", "Listen port", "int", lambda s: s.port, 8000, env="DASHBOARD_PORT",
                  **_ro("Chosen by the start script (DASHBOARD_PORT)")),
        FieldSpec("dashboard.mock_mode", "dashboard", "Mock mode", "bool", lambda s: s.mock_mode, True, env="DASHBOARD_MOCK_MODE",
                  settings_path="mock_mode", editable=True,
                  description="Simulated robot data instead of ROS 2 (labelled MOCK everywhere)"),
        FieldSpec("dashboard.mock_scenario", "dashboard", "Mock scenario", "enum", lambda s: s.mock_scenario, "demo",
                  env="DASHBOARD_MOCK_SCENARIO", settings_path="mock_scenario", editable=True, enum_values=("demo", "idle")),
        FieldSpec("dashboard.telemetry_hz", "dashboard", "Telemetry rate", "float", lambda s: s.telemetry_hz, 5.0,
                  env="DASHBOARD_TELEMETRY_HZ", settings_path="telemetry_hz", units="Hz", editable=True, restart_required=False,
                  minimum=0.5, maximum=20.0, description="WebSocket snapshot rate (applied live)"),
        FieldSpec("dashboard.log_buffer_size", "dashboard", "Log buffer", "int", lambda s: s.log_buffer_size, 2000,
                  env="DASHBOARD_LOG_BUFFER", settings_path="log_buffer_size", units="entries", editable=True,
                  minimum=100, maximum=100_000, description="In-memory log entries kept (lost on restart)"),
        FieldSpec("dashboard.data_dir", "dashboard", "Data directory", "path", lambda s: s.data_dir or "", "",
                  env="DASHBOARD_DATA_DIR", description="Dashboard-owned replay and configuration files",
                  **_ro("Where configuration is persisted: environment only")),
        FieldSpec("common.local_only", "common", "Local only", "bool", lambda s: True, True, **_ro(LOCAL_ONLY)),
        FieldSpec("common.log_query_limit", "common", "Log query limit", "int", lambda s: 2000, 2000, units="entries",
                  **_ro("A bound of the log API")),
        FieldSpec("common.replay_import_limit", "common", "Replay import limit", "int", lambda s: 8 * 1024 * 1024,
                  8 * 1024 * 1024, units="bytes", **_ro("A bound of the replay import")),
        FieldSpec("common.ai_planner", "common", "AI planner", "str", lambda s: "mock", "mock",
                  **_ro("No language-model planner is integrated (deterministic mock only)")),
        FieldSpec("common.command_target", "common", "Command target", "str", lambda s: "explicit robot id", "explicit robot id",
                  **_ro("Commands always name their robot; 'active' is for reads only")),
    ]
