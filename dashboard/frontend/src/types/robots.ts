import type { CapabilityStatus, DataSource } from "./api";
import type { ErrorCode, ExecutionMode } from "./common";

export type RobotId =
  | "booster_t2"
  | "unitree_r1";

export type RobotIntegrationState =
  | "active"
  | "available"
  | "integration_pending"
  | "unavailable";

export interface RobotCapabilitySummary {
  telemetry: boolean;
  teleop: boolean;
  motions: boolean;
  sensors: boolean;
  perception: boolean;
  navigation: boolean;
  manipulation: boolean;
  audio: boolean;
  ai: boolean;
}

export interface RobotDescriptor {
  id: RobotId;
  name: string;
  manufacturer: string;
  model: string;
  workspace: string;
  adapter: string;
  integration_state: RobotIntegrationState;
  /** Whether the backend registry accepts this robot as active (computed there). */
  selectable: boolean;
  capabilities: RobotCapabilitySummary;
}

export interface ActiveRobotResponse {
  robot: RobotDescriptor;
}

/* ---- canonical robot-scoped routes /api/robots/{robot_id}/... (Stage 06) ---- */

export type CapabilityKey = keyof RobotCapabilitySummary;

export type CapabilitySupport = "supported" | "unsupported" | "integration_pending" | "test_later";

export interface RobotPathStatus {
  key: CapabilityKey;
  available: boolean;
  detail: string;
  /** Error a request on this path would get; null when available. */
  error_code: ErrorCode | null;
}

/** GET /api/robots/{robot_id}/status (metadata only). */
export interface RobotStatusResponse {
  robot_id: RobotId;
  /** Unix epoch milliseconds. */
  server_time: number;
  name: string;
  integration_state: RobotIntegrationState;
  selectable: boolean;
  /** Whether the operator selected this robot (selection only, not command authority). */
  selected: boolean;
  source: DataSource | null;
  execution_mode: ExecutionMode | null;
  paths: RobotPathStatus[];
}

/** GET /api/robots/{robot_id}/capabilities. */
export interface RobotCapabilitiesResponse {
  robot_id: RobotId;
  /** Unix epoch milliseconds. */
  server_time: number;
  integration_state: RobotIntegrationState;
  capabilities: { key: CapabilityKey; support: CapabilitySupport }[];
  /** Runtime capability states from this robot's data source; null without one. */
  runtime: CapabilityStatus[] | null;
}
