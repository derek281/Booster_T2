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
