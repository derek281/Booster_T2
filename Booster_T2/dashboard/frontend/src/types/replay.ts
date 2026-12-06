/**
 * Recorded-session replay (Stage 29). Mirror of dashboard/backend/app/models/replay.py.
 * Every replay value carries `source: "REPLAY"` and the robot that recorded it.
 * Absolute `timestamp_ns` values exceed exact JavaScript numbers: the UI uses `offset_ns`.
 */
import type { RobotId } from "./robots";

export type ReplaySource = "REPLAY";
export type StreamKind = "telemetry" | "command_event" | "log" | "unknown";
export type SessionStatus = "valid" | "invalid" | "empty" | "unsupported_schema";

export interface ReplayIssue {
  severity: "info" | "warning" | "error";
  code: string;
  message: string;
  line: number | null;
}

export interface StreamInfo {
  name: string;
  kind: StreamKind;
  frames: number;
}

export interface ReplaySessionInfo {
  session_id: string;
  robot_id: RobotId | null;
  robot_display_name: string | null;
  robot_model: string | null;
  schema_version: number;
  source_type: "booster_section30" | "dashboard";
  source: ReplaySource;
  file_name: string;
  status: SessionStatus;
  started_at_ns: number | null;
  ended_at_ns: number | null;
  duration_ns: number | null;
  frame_count: number;
  available_streams: StreamInfo[];
  created_at: number | null;
  notes: string | null;
  issues: ReplayIssue[];
}

export interface ReplaySessionList {
  source: ReplaySource;
  sessions: ReplaySessionInfo[];
  roots: string[];
  issues: ReplayIssue[];
}

export interface ReplayFrame {
  sequence: number;
  timestamp_ns: number;
  offset_ns: number;
  robot_id: RobotId;
  stream: string;
  kind: StreamKind;
  /** Recorded data, shown as text; never evaluated or dispatched. */
  payload: Record<string, unknown>;
  source: ReplaySource;
}

export interface ReplayState {
  session_id: string;
  robot_id: RobotId;
  source: ReplaySource;
  at_ns: number;
  offset_ns: number;
  started_at_ns: number;
  ended_at_ns: number;
  duration_ns: number;
  frame_index: number | null;
  frames_seen: number;
  streams: ReplayFrame[];
  events: ReplayFrame[];
}

export interface ReplayImportResult {
  source: ReplaySource;
  session: ReplaySessionInfo;
  stored_as: string;
}
