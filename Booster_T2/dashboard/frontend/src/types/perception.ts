/**
 * Robot-neutral perception snapshot (Stage 25): `GET /api/robots/{robot_id}/perception`.
 * Mirror of dashboard/backend/app/models/perception.py. The dashboard runs no
 * perception: it shows what a robot's own perception system publishes, and no
 * image bytes reach it (image transport is Stage 40).
 */
import type { CapabilitySupport, RobotId } from "./robots";
import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors";

export type PerceptionKey = "camera" | "depth" | "detections" | "segmentation" | "point_cloud" | "tracked_objects";

export const PERCEPTION_KEYS: readonly PerceptionKey[] = ["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"];

export interface BoundingBox {
  x: number;
  y: number;
  width: number;
  height: number;
  unit: "px" | "normalized";
}

export interface Detection {
  label: string;
  confidence: number | null;
  bbox: BoundingBox | null;
  track_id: string | null;
  timestamp: number | null;
  source_camera: string | null;
  /** Detector-specific detail; never required. */
  extensions: Record<string, unknown>;
}

export interface CameraFrame {
  camera: string;
  sequence: number | null;
  width: number | null;
  height: number | null;
  encoding: string | null;
  image_available: boolean;
}

export interface DepthInfo {
  camera: string | null;
  width: number | null;
  height: number | null;
  min_range_m: number | null;
  max_range_m: number | null;
}

export interface DetectionValues {
  detections: Detection[];
  frame_sequence: number | null;
}

export interface SegmentationInfo {
  classes: string[];
  width: number | null;
  height: number | null;
}

export interface PointCloudInfo {
  points: number | null;
  frame: string | null;
}

export interface TrackedObject {
  track_id: string;
  label: string;
  confidence: number | null;
  last_seen: number | null;
}

export interface TrackedValues {
  objects: TrackedObject[];
}

export type PerceptionSection<V> = Omit<SensorGroup<V>, "key"> & { key: PerceptionKey };

export interface PerceptionSnapshot {
  robot_id: RobotId;
  server_time: number;
  capability: CapabilitySupport;
  origin: SensorOrigin;
  detail: string;
  camera: PerceptionSection<CameraFrame>;
  depth: PerceptionSection<DepthInfo>;
  detections: PerceptionSection<DetectionValues>;
  segmentation: PerceptionSection<SegmentationInfo>;
  point_cloud: PerceptionSection<PointCloudInfo>;
  tracked_objects: PerceptionSection<TrackedValues>;
  sources: SensorSource[];
  extensions: Record<string, unknown>;
}
