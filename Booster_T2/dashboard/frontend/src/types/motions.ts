/** Mirror of dashboard/backend/app/models/motions.py (robot-neutral since Stage 16). */
import type { RobotId } from "./robots";
import type { CapabilityState, DataSource } from "./api";
import type { CommandOutcome } from "./common";

/**
 * Category key from the robot's own catalog. The Booster T2 keys are listed
 * for its pose thumbnails; another robot may report others.
 */
export type MotionCategoryKey =
  | "posture"
  | "builtin"
  | "head"
  | "arms"
  | "gripper"
  | "dexterous_hand"
  | "trajectory"
  | (string & {});

export interface MotionAction {
  id: string;
  label: string;
  category: MotionCategoryKey;
  group: string;
  description: string;
  availability: CapabilityState;
  availability_detail: string;
  requirement?: string | null;
  hazard?: string | null;
  /** Request parameter the action needs ("closure"), null when none. */
  param?: string | null;
  /** Modes this action may be requested in now (Stage 18); "physical" never while it is disabled. */
  modes?: MotionMode[];
  /** Why a mode is not offered (protected, not approved, ...), null = no restriction. */
  mode_detail?: string | null;
  /** Robot-specific facts (e.g. Booster: t2_support, sdk_call, section); optional, display only. */
  extensions?: Record<string, unknown>;
}

export interface MotionCategory {
  key: MotionCategoryKey;
  label: string;
  total: number;
  available: number;
}

/** What a robot's motion path can do, as separate facts. */
export interface MotionExecution {
  /** Requests can be validated (dry run): nothing is sent to the robot. */
  dry_run: boolean;
  /** A software path hands actions to the robot's own action authority. */
  software_execution: boolean;
  /** That authority runs actions in simulation (mode "simulate"): nothing reaches the robot. */
  simulation?: boolean;
  /** A hardware adapter to the robot's own command service is installed. */
  real_adapter?: boolean;
  /** Physical execution is enabled by policy. */
  physical_execution: boolean;
  /** An active action can be cancelled through that authority. */
  cancel: boolean;
  detail: string;
}

export interface MotionCatalog {
  /** Robot the catalog belongs to. */
  robot_id: RobotId;
  categories: MotionCategory[];
  actions: MotionAction[];
  execution: MotionExecution;
}

/** dry_run: validate only; simulate: run in simulation, nothing reaches the robot; physical: refused while disabled. */
export type MotionMode = "dry_run" | "simulate" | "physical";
/** Lifecycle of one request, as the robot path reports it (Stage 18). */
export type MotionState =
  | "VALIDATED"
  | "REJECTED"
  | "ACCEPTED"
  | "RUNNING"
  | "COMPLETED"
  | "ACKNOWLEDGED"
  | "FAILED"
  | "TIMED_OUT"
  | "UNCONFIRMED";

/** Non-terminal states: the request is still in progress. */
export const ACTIVE_STATES: readonly MotionState[] = ["ACCEPTED", "RUNNING"];

export interface MotionEvent {
  state: MotionState;
  /** Unix epoch milliseconds. */
  at: number;
  reason: string;
}

export interface MotionCheck {
  name: string;
  /** true pass, false fail, null information only. */
  ok: boolean | null;
  detail: string;
  blocking: boolean;
}

/** One motion request (`command` "motion_request"); `accepted` = validation passed. */
export interface MotionRequestRecord extends CommandOutcome {
  seq: number;
  /** Unix epoch milliseconds. */
  requested_at: number;
  /** When the robot's action authority took the request; null if it never did. */
  started_at?: number | null;
  updated_at?: number | null;
  /** When the request reached a terminal state; null while it has not. */
  finished_at: number | null;
  action_id: string;
  label: string;
  category: MotionCategoryKey;
  mode: MotionMode;
  state: MotionState;
  checks: MotionCheck[];
  source: DataSource;
  closure?: number | null;
  /** "validation" (dry run or refused by validation), "simulation" or "hardware". */
  backend?: string;
  /** Whether the request reached physical hardware (never while physical execution is disabled). */
  physical?: boolean;
  events?: MotionEvent[];
}

/** What the robot itself reports doing (read-only telemetry, not a dashboard request). */
export interface ReportedActions {
  actions: string[];
  received: boolean;
  stale: boolean;
  detail: string;
}

/** One condition the robot's action authority requires before it executes (e.g. an armed session). */
export interface MotionPrerequisite {
  name: string;
  /** true met, false not met, null information only. */
  ok: boolean | null;
  detail: string;
}

/** One prerequisite of physical execution (Stage 22): met, not met, or unknown (null). */
export interface PhysicalPrerequisite {
  key: string;
  name: string;
  ok: boolean | null;
  detail: string;
}

/** The physical execution policy for one robot now (Stage 22); read-only, never toggled from the UI. */
export interface PhysicalExecutionStatus {
  robot_id: RobotId;
  software_execution_ready: boolean;
  physical_backend_configured: boolean;
  /** "NOT_ACCEPTED" until a hardware-acceptance stage. */
  hardware_acceptance: string;
  physical_policy_enabled: boolean;
  physical_execution_allowed: boolean;
  prerequisites: PhysicalPrerequisite[];
  /** Unmet prerequisite keys, in policy order. */
  reasons: string[];
  detail: string;
}

/** GET /api/robots/{robot_id}/motions/status. */
export interface MotionStatus {
  robot_id: RobotId;
  server_time: number;
  execution: MotionExecution;
  /** The latest dashboard request not yet terminal; null = no active motion. */
  active: MotionRequestRecord | null;
  last: MotionRequestRecord | null;
  robot_reported: ReportedActions | null;
  /** What the robot's action authority requires before it executes; empty when it reports none. */
  prerequisites?: MotionPrerequisite[];
  /** The physical execution policy (Stage 22). */
  physical?: PhysicalExecutionStatus | null;
}
