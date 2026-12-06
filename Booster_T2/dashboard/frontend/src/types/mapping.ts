/**
 * RTAB-Map mapping run by the dashboard (backend app/models/mapping.py), Navigation page:
 *
 *   GET    /api/robots/{robot_id}/navigation/mapping                   status
 *   PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map} start / stop (active robot only)
 *   GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N        occupancy grid cells (binary)
 *   PUT    /api/robots/{robot_id}/navigation/maps/{name}               save the stopped map
 *   DELETE /api/robots/{robot_id}/navigation/maps/{name}               delete a saved map
 *   GET    /api/robots/{robot_id}/navigation/maps/{name}/grid          a saved map's cells
 *
 * Grid cells: one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 255 unknown.
 */
import type { RobotId } from "./robots";

export type MappingState = "UNAVAILABLE" | "IDLE" | "STARTING" | "MAPPING" | "STOPPING" | "ERROR";
export type MappingInputState = "OK" | "WAITING" | "WARNING" | "MISSING";
export type MappingInputKey = "color" | "depth" | "camera_info" | "imu" | "tf" | "clock";
export type MappingMode = "new" | "continue";

export interface MappingInput {
  key: MappingInputKey;
  label: string;
  state: MappingInputState;
  source: string | null;
  value: string | null;
  detail: string;
}

export interface GridInfo {
  seq: number;
  width: number;
  height: number;
  resolution_m: number;
  origin_x: number;
  origin_y: number;
  url: string;
  age_s: number | null;
  free_m2: number;
  occupied_m2: number;
}

export interface MapPose {
  frame: string;
  x: number;
  y: number;
  z: number | null;
  /** radians */
  yaw: number | null;
}

export interface OdometryStatus {
  tracking: "OK" | "LOST" | "WAITING";
  inliers: number | null;
  features: number | null;
  time_ms: number | null;
  rate_hz: number | null;
  lost_events: number;
}

export interface SlamStatus {
  nodes: number | null;
  working_memory: number | null;
  loop_closures: number;
  last_loop_id: number | null;
  time_ms: number | null;
  rate_hz: number | null;
  path_length_m: number | null;
}

/** From the robot's joints and IMU: trunk height above the floor, tilt and head angles (radians). */
export interface BodyStatus {
  height_m: number | null;
  roll: number | null;
  pitch: number | null;
  head_yaw: number | null;
  head_pitch: number | null;
}

export interface DatabaseStatus {
  path: string;
  exists: boolean;
  size_mb: number | null;
  unsaved: boolean;
  loaded_from: string | null;
}

export interface SavedMap {
  name: string;
  created_ms: number;
  size_mb: number;
  width: number | null;
  height: number | null;
  resolution_m: number | null;
  nodes: number | null;
  grid_url: string | null;
}

export interface MappingStatus {
  robot_id: RobotId;
  server_time: number;
  available: boolean;
  active: boolean;
  state: MappingState;
  detail: string;
  mode: MappingMode | null;
  elapsed_s: number | null;
  pid: number | null;
  cpu_percent: number | null;
  inputs: MappingInput[];
  odometry: OdometryStatus | null;
  slam: SlamStatus | null;
  body: BodyStatus | null;
  pose: MapPose | null;
  path: [number, number][];
  grid: GridInfo | null;
  database: DatabaseStatus | null;
  maps: SavedMap[];
  log: string[];
  can_start: boolean;
  can_stop: boolean;
  can_save: boolean;
}

/** A grid as drawn: its cells and where they lie (metres). */
export interface OccupancyGrid {
  width: number;
  height: number;
  resolution: number;
  originX: number;
  originY: number;
  cells: Uint8Array;
}
