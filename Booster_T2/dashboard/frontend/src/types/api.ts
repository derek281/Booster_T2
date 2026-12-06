/**
 * Frontend mirror of the backend's stable API models
 * (dashboard/backend/app/models). Keep in sync with SCHEMA_VERSION there.
 */

// 2: robot-specific payloads carry the source robot_id (Stage 05).
import type { CommandOutcome } from "./common";
import type { BackendHealth, HealthLevel, RobotHealthSnapshot } from "./health";
import type { RobotId } from "./robots";

export const SCHEMA_VERSION = 2;

export type DataSource = "MOCK" | "ROS";

export type LinkState = "CONNECTED" | "DEGRADED" | "DISCONNECTED" | "UNKNOWN" | "MOCK" | "ERROR";

export type SubsystemState =
  | "OK"
  | "DEGRADED"
  | "STALE"
  | "ERROR"
  | "OFFLINE"
  | "UNKNOWN"
  | "NOT_CONFIGURED"
  | "MOCK";

export type CapabilityState =
  | "AVAILABLE"
  | "UNAVAILABLE"
  | "NOT_CONFIGURED"
  | "DRY_RUN"
  | "ACTIVE"
  | "STALE"
  | "ERROR"
  | "TEST_LATER";

export type ApplicationState =
  | "STARTUP"
  | "IDLE"
  | "READY"
  | "ACTIVE"
  | "PAUSED"
  | "ERROR"
  | "SHUTDOWN"
  | "UNKNOWN";

export type ExecutionState =
  | "DRY_RUN"
  | "EXEC_REQUESTED"
  | "EXECUTING"
  | "UNAVAILABLE"
  | "STALE"
  | "ERROR";

export type TeleopState =
  | "IDLE"
  | "DRY_RUN"
  | "ACTIVE"
  | "STOP_REQUIRED"
  | "STALE"
  | "UNAVAILABLE"
  | "ERROR";

export type Severity = "DEBUG" | "INFO" | "WARN" | "ERROR" | "CRITICAL";

export interface Freshness {
  received: boolean;
  /** Epoch milliseconds (server wall clock). */
  last_update: number | null;
  /** Age at the time the snapshot was built. */
  age_ms: number | null;
  stale: boolean;
  stale_after_ms: number;
}

export interface Link {
  state: LinkState;
  detail: string;
}

export interface Connections {
  backend_ros: Link;
  ros_robot: Link;
}

export interface BackendInfo {
  version: string;
  uptime_s: number;
  mode: DataSource;
}

export interface Velocity {
  vx: number;
  vy: number;
  vyaw: number;
}

export interface BridgeStatus {
  initialized: boolean | null;
  execution_enabled: boolean | null;
  application_state: ApplicationState;
  backend_name: string | null;
  operation_count: number | null;
  error: string | null;
  freshness: Freshness;
}

export interface TeleopStatus {
  state: TeleopState;
  valid: boolean | null;
  deadman: boolean | null;
  execute_requested: boolean | null;
  watchdog_ok: boolean | null;
  limits_ok: boolean | null;
  finite: boolean | null;
  stop_required: boolean | null;
  dry_run_only: boolean | null;
  command: Velocity | null;
  reason: string | null;
  error: string | null;
  freshness: Freshness;
}

export interface CapabilityStatus {
  key: string;
  label: string;
  state: CapabilityState;
  detail: string;
}

export interface SystemHealth {
  key: string;
  label: string;
  state: SubsystemState;
  detail: string;
}

export interface RobotStatus {
  link: Link;
  sdk: SubsystemState;
  sdk_detail: string;
  application_state: ApplicationState;
  /** null = not published by the bridge yet. */
  robot_mode: string | null;
  execution: ExecutionState;
  uptime_s: number | null;
}

export interface ImuSummary {
  /** Radians, as published by the robot. */
  roll: number | null;
  pitch: number | null;
  yaw: number | null;
  gyro: (number | null)[];
  acc: (number | null)[];
}

export interface OdometrySummary {
  x: number | null;
  y: number | null;
  theta: number | null;
}

export interface MotorSummary {
  count: number;
  max_temp_c: number | null;
  mean_temp_c: number | null;
  hottest_index: number | null;
  lost_total: number | null;
}

/** One motor from /low_state (rad, rad/s, Nm, degrees C as published). */
export interface JointState {
  index: number;
  /** From the SDK T2 joint table; null when the layout is not recognised. */
  name: string | null;
  q: number | null;
  dq: number | null;
  tau: number | null;
  temp_c: number | null;
  lost: number | null;
}

export type RobotTopicKey = "low_state" | "robot_states" | "odometer" | "fall_down";

export interface RobotTopicStatus {
  key: RobotTopicKey;
  topic: string;
  rate_hz: number | null;
  error: string | null;
  /** stale_after_ms === 0 marks an event topic (never stale). */
  freshness: Freshness;
}

/** Robot state read directly from the robot's own ROS 2 topics. */
export interface RobotLiveState {
  link: Link;
  mode: string | null;
  mode_code: number | null;
  body_control: string | null;
  body_control_code: number | null;
  actions: string[];
  fall_state: string | null;
  recovery_available: boolean | null;
  imu: ImuSummary | null;
  odometry: OdometrySummary | null;
  motors: MotorSummary | null;
  /** Absent in snapshots from older backends. */
  joints?: JointState[];
  joint_layout?: string | null;
  topics: RobotTopicStatus[];
}

export interface Alert {
  severity: Severity;
  subsystem: string;
  message: string;
}

export interface LocomotionLimits {
  vx_max: number;
  vy_max: number;
  vyaw_max: number;
}

export interface DashboardSnapshot {
  /** Robot that produced this snapshot (source identity, never the active selection). */
  robot_id: RobotId;
  schema_version: number;
  source: DataSource;
  server_time: number;
  backend: BackendInfo;
  connections: Connections;
  robot: RobotStatus;
  bridge: BridgeStatus;
  teleop: TeleopStatus;
  robot_state: RobotLiveState;
  capabilities: CapabilityStatus[];
  health: SystemHealth[];
  alerts: Alert[];
  limits: LocomotionLimits;
}

export type LogCategory =
  | "backend"
  | "runtime"
  | "connection"
  | "health"
  | "teleop"
  | "motion"
  | "manipulation"
  | "sensor"
  | "safety"
  | "perception"
  | "navigation"
  | "ai"
  | "replay"
  | "configuration"
  | "audit";

/** One dashboard log / audit entry (Stage 30). The first five fields are the original model. */
export interface LogEntry {
  seq: number;
  timestamp: number;
  severity: Severity;
  subsystem: string;
  /** Plain text (redacted server-side); always rendered as text, never markup. */
  message: string;
  /** The robot the entry is about; null = a global / backend entry (never the active robot by default). */
  robot_id?: RobotId | null;
  category?: LogCategory | null;
  code?: string | null;
  request_id?: string | null;
  task_id?: string | null;
  session_id?: string | null;
  execution_mode?: string | null;
  source?: string;
  details?: Record<string, unknown>;
}

/** A robot project's own audit records, normalized read-only (Stage 30). */
export interface NativeAudit {
  robot_id: RobotId;
  available: boolean;
  detail: string;
  location: string;
  entries: LogEntry[];
  truncated: boolean;
}

/** GET /api/health: backend plus every robot's health (Stage 11). Global: no `robot_id`. */
export interface HealthResponse {
  status: string;
  version: string;
  /** Legacy: data source and ROS link of the runtime owner's feed. */
  mode: DataSource;
  uptime_s: number;
  ros_link: LinkState;
  /** Unix epoch milliseconds. */
  server_time: number;
  backend: BackendHealth;
  active_robot_id: RobotId;
  runtime_owner_robot_id: RobotId | null;
  /** The active robot's health level (the top-bar level). */
  level: HealthLevel;
  robots: RobotHealthSnapshot[];
}

/** Teleop command outcome: forwarded to the teleop core (which decides). */
export interface CommandResult extends CommandOutcome {
  forwarded: boolean;
  source: DataSource;
}

export interface SystemIdentity {
  robot_model: string;
  robot_variant: string;
  sdk: string;
  ros_distro: string;
  workstation: string;
}

export interface DashboardConfig {
  /**
   * Robot served by the configured feed. Scopes only the robot-specific fields
   * (identity, topics, robot_topics, limits, teleop_defaults, watchdog/lease,
   * stale thresholds, execution); the rest is global (Stage 05.03).
   */
  feed_robot_id: RobotId;
  version: string;
  identity: SystemIdentity;
  mode: DataSource;
  mock_scenario: string | null;
  telemetry_hz: number;
  ros_domain_id: number;
  ros_namespace: string;
  topics: Record<
    | "bridge_status"
    | "bridge_capabilities"
    | "teleop_status"
    | "teleop_cmd_vel"
    | "teleop_deadman"
    | "teleop_execute_enable",
    string
  >;
  limits: LocomotionLimits;
  teleop_defaults: Velocity;
  teleop_watchdog_ms: number;
  deadman_lease_ms: number;
  stale_thresholds_ms: Record<string, number>;
  log_buffer_size: number;
  robot_topics: Record<"low_state" | "robot_states" | "odometer" | "fall_down" | "ai_subtitle", string>;
  robot_summary_hz: number;
  network: { host: string; port: number; local_only: boolean; rmw_implementation: string | null };
  execution: { physical_execution_enabled: boolean; motion_execution_path: boolean; detail: string };
}

/** Future sensor pages; the backend does not publish sensors yet. */
export interface SensorStatus {
  key: string;
  label: string;
  state: SubsystemState;
  rate_hz: number | null;
  freshness: Freshness;
  detail: string;
}

/** Frontend <-> backend WebSocket link, measured in the browser. */
export type SocketState = "CONNECTING" | "CONNECTED" | "RECONNECTING" | "DISCONNECTED";

export interface ConnectionStatus {
  socket: SocketState;
  /** Consecutive failed attempts since the last successful connection. */
  attempt: number;
  /** performance.now() timestamp of the next retry, if scheduled. */
  nextRetryAt: number | null;
  lastError: string | null;
}

export type TelemetryMessage =
  | { type: "hello"; data: { schema_version: number; source: DataSource; robot_id?: RobotId } }
  | { type: "snapshot"; data: DashboardSnapshot }
  | { type: "logs"; data: LogEntry[] };
