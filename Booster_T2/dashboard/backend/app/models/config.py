"""Robot-neutral configuration model (Stage 31).

``GET /api/config/schema`` describes every configuration field the dashboard
knows, grouped by domain:

* ``dashboard``      generic dashboard / backend settings
* ``common``         policy values genuinely shared by every robot
* ``booster_t2`` /   one robot's own settings, declared by its adapter
  ``unitree_r1``     (never shown as common configuration)
* ``protected``      runtime facts and safety state: read-only, never mutable,
                     never persisted (active robot, runtime / connection state,
                     physical execution permission, hardware acceptance,
                     Unitree initialized / armed, DDS ownership)

Each field says where its value comes from (code default, environment,
persisted configuration, runtime) and whether it may be edited, whether a
change needs a restart, and whether it is sensitive (never returned raw).
"""

from __future__ import annotations

from typing import Any, Literal, Optional

from pydantic import BaseModel, Field

from app.models.robots import RobotId

ConfigDomain = Literal["dashboard", "common", "booster_t2", "unitree_r1", "protected"]
FieldType = Literal["int", "float", "bool", "str", "enum", "path"]
# Where the effective value comes from (Stage 32 precedence: runtime > environment > persisted > default).
ValueSource = Literal["default", "environment", "persisted", "runtime", "code"]
CONFIG_SCHEMA_VERSION = 1


class ConfigField(BaseModel):
    key: str
    domain: ConfigDomain
    robot_id: Optional[RobotId] = None
    label: str
    description: str = ""
    type: FieldType
    # What the process uses now.
    effective_value: Any = None
    # What is configured (persisted or set in this session) when it differs from the effective
    # value: a restart-required change pending, or an environment override hiding it.
    configured_value: Any = None
    default_value: Any = None
    source: ValueSource
    units: Optional[str] = None
    editable: bool = False
    restart_required: bool = False
    pending_restart: bool = False
    persistable: bool = False
    sensitive: bool = False
    # Environment variable that sets / overrides this field (shown for operators), None = none.
    env: Optional[str] = None
    enum_values: Optional[list[str]] = None
    minimum: Optional[float] = None
    maximum: Optional[float] = None
    pattern: Optional[str] = None
    # Why the field cannot be edited (protected, safety review, environment-owned), empty when editable.
    read_only_reason: str = ""


class ConfigSection(BaseModel):
    domain: ConfigDomain
    robot_id: Optional[RobotId] = None
    label: str
    fields: list[ConfigField]


class ConfigIssue(BaseModel):
    severity: Literal["info", "warning", "error"]
    code: str
    message: str


class PersistenceInfo(BaseModel):
    """Where configuration is persisted (Stage 32); file name only."""

    enabled: bool
    location: str = ""
    loaded: bool = False
    detail: str = ""


class ConfigView(BaseModel):
    schema_version: int = CONFIG_SCHEMA_VERSION
    # Increments on every successful change; a writer must name the revision it changed from.
    revision: int
    sections: list[ConfigSection]
    issues: list[ConfigIssue] = Field(default_factory=list)
    persistence: PersistenceInfo
    # Settings kept in this browser only (not backend configuration).
    browser_local: list[str] = Field(default_factory=lambda: ["ui.theme", "ui.sidebar_collapsed"])


class ConfigPatch(BaseModel):
    model_config = {"extra": "forbid"}

    expected_revision: int = Field(ge=0)
    values: dict[str, Any] = Field(min_length=1, max_length=64)


class RejectedValue(BaseModel):
    key: str
    reason: Literal["unknown", "protected", "read_only", "invalid", "environment_owned"]
    detail: str


class ConfigChangeResult(BaseModel):
    revision: int
    # Keys effective now / configured but waiting for a restart.
    applied: list[str] = Field(default_factory=list)
    pending_restart: list[str] = Field(default_factory=list)
    # Configured, but an environment variable keeps the effective value.
    environment_overridden: list[str] = Field(default_factory=list)
    view: ConfigView


# ---- Stage 32: persistence, import / export ----------------------------------------------------------

MAX_IMPORT_BYTES = 64 * 1024


class ConfigExport(BaseModel):
    """Safe persisted settings only: no secret, runtime fact, hardware acceptance or physical policy."""

    schema_version: int
    revision: int
    exported_at: str
    values: dict[str, dict[str, Any]]


class ConfigImportRequest(BaseModel):
    model_config = {"extra": "forbid"}

    # The exported document as text (data only).
    content: str = Field(min_length=2, max_length=MAX_IMPORT_BYTES)


class ConfigImportApply(ConfigImportRequest):
    expected_revision: int = Field(ge=0)


class ImportChange(BaseModel):
    key: str
    current: Any = None
    new: Any = None
    restart_required: bool = False
    # An environment variable keeps the effective value even after the import.
    environment_overridden: bool = False


class ConfigImportPreview(BaseModel):
    """What applying would do. Nothing is changed by a preview."""

    schema_version: int
    migrated_from: Optional[int] = None
    changes: list[ImportChange] = Field(default_factory=list)
    unchanged: list[str] = Field(default_factory=list)
    rejected: list[RejectedValue] = Field(default_factory=list)
    # All or nothing: an import with any refused entry cannot be applied.
    can_apply: bool


class ConfigRollback(BaseModel):
    model_config = {"extra": "forbid"}

    expected_revision: int = Field(ge=0)
