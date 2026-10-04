/**
 * Robot-neutral manipulation (Stage 27): `GET /api/robots/{robot_id}/manipulation`
 * and `POST .../manipulation/request` (explicit robot only). Mirror of
 * dashboard/backend/app/models/manipulation.py. The dashboard has no arm
 * controller, IK or grasp planner: it requests the robot's own high-level actions.
 */
import type { CapabilityState } from "./api";
import type { MotionExecution, MotionMode, MotionRequestRecord } from "./motions";
import type { Pose } from "./navigation";
import type { BoundingBox } from "./perception";
import type { RobotId } from "./robots";
import type { JointReading, SensorGroup, SensorState } from "./sensors";

export type ManipulationCapability = "available" | "test_later" | "integration_pending" | "unavailable" | "unsupported";
export type Side = "left" | "right" | "single";
export type Effector = "arm" | "gripper" | "dexterous_hand" | "hand";
export type ActionKind =
  | "open"
  | "close"
  | "grasp"
  | "release"
  | "reach_preset"
  | "carry_posture"
  | "arm_preset"
  | "cartesian"
  | "custom"
  | "stop"
  | "other";

export interface ArmValues {
  side: Side | null;
  /** Joints as the robot names them; any count. */
  joints: JointReading[];
  end_effector: Pose | null;
}

export interface HandValues {
  side: Side | null;
  kind: Effector;
  /** 0 = open, 1 = closed. */
  closure: number | null;
  holding: boolean | null;
  action: string | null;
}

export interface ActivityValues {
  action: string | null;
  holding: boolean | null;
  detail: string;
}

export interface ObjectTarget {
  id: string;
  label: string;
  source: string;
  confidence: number | null;
  pose: Pose | null;
  bbox: BoundingBox | null;
  timestamp: number | null;
}

export type ManipulationSection<V> = Omit<SensorGroup<V>, "key"> & { key: string; side: Side | null };

export interface ManipulationAction {
  id: string;
  label: string;
  kind: ActionKind;
  effector: Effector;
  side: Side | null;
  group: string;
  description: string;
  availability: CapabilityState;
  availability_detail: string;
  /** Modes it may be requested in now; empty = shown, not requestable. */
  modes: MotionMode[];
  mode_detail: string | null;
  param: string | null;
  requirement: string | null;
  hazard: string | null;
  protected: boolean;
  extensions: Record<string, unknown>;
}

export interface ManipulationCommand {
  supported: boolean;
  modes: MotionMode[];
  detail: string;
}

export interface PerceptionDependency {
  state: SensorState;
  available: boolean;
  source: string | null;
  reason: string;
}

export interface ManipulationIssue {
  code: string;
  severity: "info" | "warning" | "error";
  message: string;
}

export interface ManipulationSnapshot {
  robot_id: RobotId;
  server_time: number;
  capability: ManipulationCapability;
  supported: boolean;
  available: boolean;
  origin: "ROBOT" | "MOCK" | "NONE";
  reason: string;
  execution: MotionExecution | null;
  arms: ManipulationSection<ArmValues>[];
  arms_reason: string;
  hands: ManipulationSection<HandValues>[];
  hands_reason: string;
  activity: ManipulationSection<ActivityValues>;
  targets: ManipulationSection<{ targets: ObjectTarget[] }>;
  perception: PerceptionDependency;
  actions: ManipulationAction[];
  actions_reason: string;
  commands: ManipulationCommand;
  last_request: MotionRequestRecord | null;
  issues: ManipulationIssue[];
  extensions: Record<string, unknown>;
}
