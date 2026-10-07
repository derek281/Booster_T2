/**
 * Robot-neutral sensor snapshot (Stage 23): `GET /api/robots/{robot_id}/sensors`.
 * Mirror of dashboard/backend/app/models/sensors.py.
 *
 * Every group is always present and says what it is (state, supported,
 * available, reason). Values exist only for LIVE / STALE groups; a missing
 * quantity is null, never zero. Nothing here is specific to one robot:
 * robot detail lives in `extensions`.
 */
import type { Freshness } from "./api";
import type { CapabilitySupport, RobotId } from "./robots";

export type SensorState =
  | "LIVE"
  | "STALE"
  | "NO_DATA"
  | "ERROR"
  | "UNAVAILABLE"
  | "NOT_REPORTED"
  | "INTEGRATION_PENDING"
  | "UNSUPPORTED";

/** DASHBOARD: measured on the computer the dashboard runs on (not the robot). */
export type SensorOrigin = "ROBOT" | "MOCK" | "DASHBOARD" | "NONE";

export type SensorGroupKey =
  | "joints"
  | "imu"
  | "battery"
  | "temperatures"
  | "compute"
  | "network"
  | "odometry"
  | "contact"
  | "cameras"
  | "depth"
  | "lidar"
  | "audio";

export const SENSOR_GROUP_KEYS: readonly SensorGroupKey[] = [
  "joints",
  "imu",
  "battery",
  "temperatures",
  "compute",
  "network",
  "odometry",
  "contact",
  "cameras",
  "depth",
  "lidar",
  "audio",
];

export interface SensorSource {
  key: string;
  name: string;
  state: SensorState;
  rate_hz: number | null;
  freshness: Freshness | null;
  error: string | null;
}

export interface Vector3 {
  x: number | null;
  y: number | null;
  z: number | null;
  unit: string;
}

export interface Orientation {
  roll: number | null;
  pitch: number | null;
  yaw: number | null;
  unit: "rad";
}

export interface Quaternion {
  w: number | null;
  x: number | null;
  y: number | null;
  z: number | null;
}

export interface JointReading {
  name: string;
  index: number | null;
  /** Body part from the robot's own layout; null when unknown. */
  group: string | null;
  /** False: the robot's layout names the joint, but no data was reported for it. */
  reported: boolean;
  position: number | null;
  velocity: number | null;
  effort: number | null;
  temperature_c: number | null;
  extensions: Record<string, unknown>;
}

export interface JointValues {
  joints: JointReading[];
  layout: string | null;
  expected_count: number | null;
  units: Record<string, string>;
}

export interface ImuValues {
  orientation: Orientation | null;
  quaternion: Quaternion | null;
  angular_velocity: Vector3 | null;
  linear_acceleration: Vector3 | null;
  frame: string | null;
}

export interface BatteryValues {
  percent: number | null;
  voltage_v: number | null;
  current_a: number | null;
  temperature_c: number | null;
  charging: boolean | null;
}

export interface TemperatureReading {
  name: string;
  celsius: number;
  kind: string;
  group: string | null;
}

export interface TemperatureValues {
  readings: TemperatureReading[];
  max_c: number | null;
  mean_c: number | null;
  hottest: string | null;
}

export interface ComputeValues {
  /** Whose load: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name. */
  host: string | null;
  cpu_percent: number | null;
  cpu_cores: number | null;
  load_1m: number | null;
  memory_percent: number | null;
  memory_used_gb: number | null;
  memory_total_gb: number | null;
  cpu_temperature_c: number | null;
  gpu_name: string | null;
  gpu_percent: number | null;
  gpu_memory_percent: number | null;
  gpu_temperature_c: number | null;
  /** The dashboard's perception worker, share of one core (100 = one core); null when it is not running. */
  perception_cpu_percent: number | null;
}

export interface NetworkValues {
  transport: string;
  link: string;
  detail: string;
}

export interface OdometryValues {
  x: number | null;
  y: number | null;
  yaw: number | null;
  frame: string | null;
  units: Record<string, string>;
}

export interface ContactValues {
  contacts: Record<string, boolean | null>;
}

export interface DeviceValues {
  devices: Record<string, unknown>[];
}

export interface SensorGroup<V = unknown> {
  key: SensorGroupKey;
  label: string;
  supported: boolean;
  available: boolean;
  state: SensorState;
  freshness: Freshness | null;
  /** Wall-clock epoch ms of the newest data; null = unknown. */
  timestamp: number | null;
  source: string | null;
  origin: SensorOrigin;
  reason: string;
  devices: string[];
  extensions: Record<string, unknown>;
  values: V | null;
}

export interface RobotSensor {
  key: string;
  label: string;
  state: SensorState;
  value: string | null;
  detail: string;
  freshness: Freshness | null;
  source: string | null;
  origin: SensorOrigin;
}

export interface SensorSnapshot {
  /** Robot whose sensors these are (source identity, never the active selection). */
  robot_id: RobotId;
  server_time: number;
  capability: CapabilitySupport;
  origin: SensorOrigin;
  detail: string;
  joints: SensorGroup<JointValues>;
  imu: SensorGroup<ImuValues>;
  battery: SensorGroup<BatteryValues>;
  temperatures: SensorGroup<TemperatureValues>;
  compute: SensorGroup<ComputeValues>;
  network: SensorGroup<NetworkValues>;
  odometry: SensorGroup<OdometryValues>;
  contact: SensorGroup<ContactValues>;
  cameras: SensorGroup<DeviceValues>;
  depth: SensorGroup<DeviceValues>;
  lidar: SensorGroup<DeviceValues>;
  audio: SensorGroup<DeviceValues>;
  robot_specific: RobotSensor[];
  sources: SensorSource[];
  /** Robot-specific detail keyed by robot id; never required by the page. */
  extensions: Record<string, unknown>;
}
