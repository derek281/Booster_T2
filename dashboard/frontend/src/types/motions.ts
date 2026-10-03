/** Mirror of dashboard/backend/app/models/motions.py. */
import type { RobotId } from "./robots";
import type { CapabilityState, DataSource } from "./api";
import type { CommandOutcome } from "./common";

export type T2Support =
  | "SUPPORTED"
  | "NOT_T2_SUPPORTED"
  | "CONFIGURATION_DEPENDENT"
  | "REQUIRES_ARTIFACT"
  | "EXCLUDED_BY_POLICY";

export type MotionCategoryKey =
  | "posture"
  | "builtin"
  | "head"
  | "arms"
  | "gripper"
  | "dexterous_hand"
  | "trajectory";

export interface MotionAction {
  id: string;
  label: string;
  category: MotionCategoryKey;
  group: string;
  description: string;
  sdk_call: string;
  support: T2Support;
  availability: CapabilityState;
  availability_detail: string;
  section: string;
  requirement: string | null;
  hazard: string | null;
  /** Request parameter the action needs ("closure"), null when none. */
  param?: string | null;
}

export interface MotionCategory {
  key: MotionCategoryKey;
  label: string;
  total: number;
  available: number;
}

export interface MotionCatalog {
  /** Robot the catalog belongs to. */
  robot_id: RobotId;
  categories: MotionCategory[];
  actions: MotionAction[];
  execution_path: boolean;
  execution_path_detail: string;
}

export type MotionMode = "dry_run" | "execute";
export type MotionResult = "DRY_RUN_OK" | "REJECTED";

export interface MotionCheck {
  name: string;
  /** true pass, false fail, null information only. */
  ok: boolean | null;
  detail: string;
  blocking: boolean;
}

/** One motion request (`command` "motion_request"); `accepted` = dry run passed. */
export interface MotionRequestRecord extends CommandOutcome {
  seq: number;
  /** Unix epoch milliseconds. */
  timestamp: number;
  action_id: string;
  label: string;
  category: MotionCategoryKey;
  mode: MotionMode;
  result: MotionResult;
  checks: MotionCheck[];
  source: DataSource;
  closure?: number | null;
}
