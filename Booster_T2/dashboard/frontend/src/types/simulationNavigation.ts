import type { GridInfo, MapPose } from "@/types/mapping";

export interface TargetPose {
  x: number;
  y: number;
  yaw: number;
}

export interface SimulationNavigation {
  session: string;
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
