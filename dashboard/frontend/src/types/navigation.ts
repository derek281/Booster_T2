/**
 * Robot-neutral navigation (Stage 26): `GET /api/robots/{robot_id}/navigation`,
 * `POST .../navigation/goal` and `.../navigation/cancel` (explicit robot only).
 * Mirror of dashboard/backend/app/models/navigation.py. The dashboard plans,
 * localizes and drives nothing; the robot's own navigation does.
 */
import type { MotionMode } from "./motions";
import type { CapabilitySupport, RobotId } from "./robots";
import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors";

export type NavigationKey = "map" | "localization" | "pose" | "path";

/** A planar pose in a named frame (no ROS names required). */
export interface Pose {
  frame: string;
  x: number;
  y: number;
  z?: number | null;
  /** Radians. */
  yaw?: number | null;
}

export interface MapInfo {
  frame: string;
  width_m: number | null;
  height_m: number | null;
  resolution_m: number | null;
}

export interface LocalizationInfo {
  frame: string;
  quality: string | null;
}

export interface PathInfo {
  frame: string;
  waypoints: number;
  length_m: number | null;
}

export type NavigationSection<V> = Omit<SensorGroup<V>, "key" | "devices"> & { key: NavigationKey; devices: string[] };

export type NavigationState = "UNSUPPORTED" | "UNAVAILABLE" | "IDLE" | "ACTIVE" | "SUCCEEDED" | "CANCELED" | "FAILED" | "UNKNOWN";
export type NavigationGoalState = "VALIDATED" | "ACCEPTED" | "ACTIVE" | "SUCCEEDED" | "CANCELED" | "FAILED" | "REJECTED";

export interface NavigationGoalRecord {
  /** Robot whose navigation handled the goal; a goal is never moved to another robot. */
  robot_id: RobotId;
  goal_id: string;
  request_id: string | null;
  mode: MotionMode;
  pose: Pose;
  state: NavigationGoalState;
  requested_at: number;
  updated_at: number;
  detail: string;
  backend: string;
}

export interface NavigationCommand {
  supported: boolean;
  modes: MotionMode[];
  detail: string;
}

export interface NavigationSnapshot {
  robot_id: RobotId;
  server_time: number;
  capability: CapabilitySupport;
  supported: boolean;
  available: boolean;
  state: NavigationState;
  origin: SensorOrigin;
  reason: string;
  map: NavigationSection<MapInfo>;
  localization: NavigationSection<LocalizationInfo>;
  pose: NavigationSection<Pose>;
  path: NavigationSection<PathInfo>;
  goal: NavigationGoalRecord | null;
  /** Navigation stop = `cancel` of the robot's navigation; never the teleop STOP. */
  commands: { goal: NavigationCommand; cancel: NavigationCommand };
  sources: SensorSource[];
  extensions: Record<string, unknown>;
}
