import type { Velocity } from "@/types/api";
import type { GridInfo, MapPose } from "@/types/mapping";

export interface TargetPose {
  x: number;
  y: number;
  yaw: number;
}

export interface NavigationTelemetry {
  move_command?: Velocity | null;
  origin?: { x: number; y: number } | null;
  velocity?: { linear_mps: number; angular_radps: number } | null;
}

export interface SimulationNavigation extends NavigationTelemetry {
  session: string;
  vehicle?: "cart";
  grid: GridInfo | null;
  pose: MapPose | null;
  path: [number, number][];
  goal: TargetPose | null;
  state: string;
  request_id: string | null;
  error: string | null;
  detail: string | null;
  ready: boolean;
}

export type NavigationAction = "start" | "pause" | "cancel";
