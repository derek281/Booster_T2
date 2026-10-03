/**
 * Mirror of backend app/models/runtime.py (Stage 10) and app/models/health.py
 * (Stage 11). Runtime state, connection state and health level are separate
 * vocabularies; see docs/stage10_runtime_connection_manager.md and
 * docs/stage11_global_health_status.md.
 */
import type { DataSource, Freshness, Severity } from "./api";
import type { ErrorCode, ExecutionMode } from "./common";
import type { CapabilityKey, CapabilitySupport, RobotId, RobotIntegrationState } from "./robots";
import type { ConnectionState } from "./uiStates";

/** Lifecycle of a robot's runtime in the backend process (Stage 10). */
export type RuntimeState =
  | "UNLOADED"
  | "LOADING"
  | "LOADED"
  | "STARTING"
  | "RUNNING"
  | "STOPPING"
  | "UNAVAILABLE"
  | "FAILED";

export type HealthLevel = "HEALTHY" | "DEGRADED" | "UNHEALTHY" | "UNKNOWN";

/** The one word the shell shows for a robot (Stage 11). */
export type RobotSummaryState = ConnectionState | "INTEGRATION_PENDING" | "UNAVAILABLE";

export interface ConnectionHop {
  key: string;
  label: string;
  state: ConnectionState;
  detail: string;
  /** Commands travel this hop (Stage 21); only command-path hops decide movement permission. */
  command_path?: boolean;
}

export interface RobotIssue {
  code: string;
  severity: Severity;
  message: string;
  subsystem: string;
  retryable: boolean;
  /** Unix epoch milliseconds when observed. */
  timestamp: number;
}

/** GET /api/robots/{robot_id}/runtime. */
/** "movement" (teleop motion, physical motions), "stop" (teleop STOP), "software" (dry run, simulation). */
export type CommandKind = "movement" | "stop" | "software";

export interface CommandPermission {
  kind: CommandKind;
  allowed: boolean;
  code: ErrorCode | null;
  /** Structured reason: robot_offline, telemetry_stale, connecting, runtime_failed, switching, ... */
  reason: string | null;
  message: string | null;
}

/** The backend's permission for one command kind (Stage 21); falls back to `commands_enabled` for movement. */
export function commandPermission(runtime: RobotRuntimeSnapshot, kind: CommandKind): { allowed: boolean; reason: string | null; message: string | null } {
  const p = runtime.command_permissions?.find((x) => x.kind === kind);
  if (p) return { allowed: p.allowed, reason: p.reason, message: p.message };
  return { allowed: runtime.commands_enabled, reason: null, message: runtime.command_block_reason };
}

export interface RobotRuntimeSnapshot {
  robot_id: RobotId;
  server_time: number;
  selected: boolean;
  runtime_owner: boolean;
  adapter_attached: boolean;
  runtime_state: RuntimeState;
  runtime_loaded: boolean;
  /** null: not applicable (mock feed) or unknown. */
  transport_initialized: boolean | null;
  state_reception_started: boolean | null;
  connection_state: ConnectionState;
  hops: ConnectionHop[];
  telemetry: Freshness | null;
  commands_enabled: boolean;
  command_block_code: ErrorCode | null;
  command_block_reason: string | null;
  /** Stage 21: whether each kind of command is accepted now, from the one backend command policy. */
  command_permissions?: CommandPermission[];
  physical_commands_enabled: boolean;
  data_source: DataSource | null;
  execution_mode: ExecutionMode | null;
  releasable: boolean;
  release_detail: string | null;
  detail: string;
  last_transition: number | null;
  error: string | null;
}

export interface CapabilityHealth {
  key: CapabilityKey;
  support: CapabilitySupport;
  /** Whether the backend path serves it now; null for areas without a path. */
  available: boolean | null;
  detail: string;
}

/** GET /api/robots/{robot_id}/health. */
export interface RobotHealthSnapshot {
  robot_id: RobotId;
  server_time: number;
  name: string;
  integration_state: RobotIntegrationState;
  selectable: boolean;
  selected: boolean;
  status: RobotSummaryState;
  level: HealthLevel;
  detail: string;
  runtime: RobotRuntimeSnapshot;
  capabilities: CapabilityHealth[];
  /** Most severe first. */
  issues: RobotIssue[];
  extensions: Record<string, unknown>;
}

export interface BackendHealth {
  level: HealthLevel;
  version: string;
  uptime_s: number;
  detail: string;
}
