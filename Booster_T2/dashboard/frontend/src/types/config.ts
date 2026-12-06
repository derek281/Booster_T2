/** Robot-neutral configuration (Stage 31). Mirror of dashboard/backend/app/models/config.py. */
import type { RobotId } from "./robots";

export type ConfigDomain = "dashboard" | "common" | "booster_t2" | "unitree_r1" | "protected";
export type FieldType = "int" | "float" | "bool" | "str" | "enum" | "path";
export type ValueSource = "default" | "environment" | "persisted" | "runtime" | "code";
export type ConfigValue = string | number | boolean | null;

export interface ConfigField {
  key: string;
  domain: ConfigDomain;
  robot_id: RobotId | null;
  label: string;
  description: string;
  type: FieldType;
  effective_value: ConfigValue;
  configured_value: ConfigValue;
  default_value: ConfigValue;
  source: ValueSource;
  units: string | null;
  editable: boolean;
  restart_required: boolean;
  pending_restart: boolean;
  persistable: boolean;
  sensitive: boolean;
  env: string | null;
  enum_values: string[] | null;
  minimum: number | null;
  maximum: number | null;
  pattern: string | null;
  read_only_reason: string;
}

export interface ConfigSection {
  domain: ConfigDomain;
  robot_id: RobotId | null;
  label: string;
  fields: ConfigField[];
}

export interface ConfigIssue {
  severity: "info" | "warning" | "error";
  code: string;
  message: string;
}

export interface PersistenceInfo {
  enabled: boolean;
  location: string;
  loaded: boolean;
  detail: string;
}

export interface ConfigView {
  schema_version: number;
  revision: number;
  sections: ConfigSection[];
  issues: ConfigIssue[];
  persistence: PersistenceInfo;
  browser_local: string[];
}

export interface RejectedValue {
  key: string;
  reason: "unknown" | "protected" | "read_only" | "invalid" | "environment_owned";
  detail: string;
}

export interface ConfigChangeResult {
  revision: number;
  applied: string[];
  pending_restart: string[];
  environment_overridden: string[];
  view: ConfigView;
}

/** Stage 32: persisted settings that are safe to move (no secret, runtime fact or safety state). */
export interface ConfigExport {
  schema_version: number;
  revision: number;
  exported_at: string;
  values: Record<string, Record<string, ConfigValue>>;
}

export interface ImportChange {
  key: string;
  current: ConfigValue;
  new: ConfigValue;
  restart_required: boolean;
  environment_overridden: boolean;
}

/** What an import would do; a preview changes nothing. */
export interface ConfigImportPreview {
  schema_version: number;
  migrated_from: number | null;
  changes: ImportChange[];
  unchanged: string[];
  rejected: RejectedValue[];
  can_apply: boolean;
}
