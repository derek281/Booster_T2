/**
 * The dashboard's own perception functions (backend app/models/perception_runtime.py):
 * `GET / PUT /api/robots/{robot_id}/perception/runtime`. Only the functions
 * switched on run; with none on, the backend runs no perception worker.
 */
import type { RobotId } from "./robots";

export type PerceptionFunctionKey = "detections" | "faces" | "poses" | "obstacles";
export const PERCEPTION_FUNCTIONS: readonly PerceptionFunctionKey[] = ["detections", "faces", "poses", "obstacles"];

export type FunctionState = "OFF" | "STARTING" | "WAITING" | "RUNNING" | "ERROR";

export interface PerceptionFunctionStatus {
  key: PerceptionFunctionKey;
  label: string;
  enabled: boolean;
  state: FunctionState;
  detail: string;
  model: string | null;
  last_ms: number | null;
  avg_ms: number | null;
}

/** Pixels of the processed frame. */
export interface Box {
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface DetectedObject {
  label: string;
  confidence: number;
  box: Box;
}

export interface RecognizedFace {
  expression?: { label: string; score: number } | null;
  /** null = no known face matched ("Unknown"). */
  name: string | null;
  similarity: number | null;
  confidence: number;
  box: Box;
  /** data: URL of a small crop, made by the backend. */
  thumbnail: string | null;
}

export interface Keypoint {
  x: number;
  y: number;
  confidence: number;
}

export interface TrackedPose {
  track_id: number;
  confidence: number;
  box: Box;
  /** COCO-17 order. */
  keypoints: Keypoint[];
}

export type ObstacleZone = "warning" | "caution" | "safe";

export interface Obstacle {
  id: number;
  type: string;
  distance_m: number;
  zone: ObstacleZone;
  box: Box;
}

export interface ObstacleSummary {
  obstacles: Obstacle[];
  warning: number;
  caution: number;
  safe: number;
  closest_m: number | null;
}

export interface StreamUse {
  key: string;
  label: string;
  topic: string;
  kind: string;
}

export interface ProcessedFrame {
  stream: string;
  width: number;
  height: number;
  url: string;
}

export interface PerceptionResults {
  seq: number;
  processed_at: number;
  color: ProcessedFrame | null;
  depth: ProcessedFrame | null;
  /** null = that function did not run on this frame. */
  detections: DetectedObject[] | null;
  faces: RecognizedFace[] | null;
  poses: TrackedPose[] | null;
  obstacles: ObstacleSummary | null;
  timings_ms: Record<string, number>;
  total_ms: number;
}

export interface WorkerStatus {
  running: boolean;
  pid: number | null;
  /** Share of one CPU core (100 = one full core). */
  cpu_percent: number | null;
  rss_mb: number | null;
  threads: number;
  detail: string;
}

export interface DepthZones {
  warning_m: number;
  caution_m: number;
  min_m: number;
  max_m: number;
}

export type FaceSource = "camera" | "demo";

export interface PerceptionRuntimeStatus {
  face_source?: FaceSource;
  robot_id: RobotId;
  server_time: number;
  active: boolean;
  detail: string;
  functions: PerceptionFunctionStatus[];
  worker: WorkerStatus;
  color_source: StreamUse | null;
  depth_source: StreamUse | null;
  results: PerceptionResults | null;
  fps: number | null;
  faces_dir: string;
  gallery_people: number | null;
  zones: DepthZones;
}
