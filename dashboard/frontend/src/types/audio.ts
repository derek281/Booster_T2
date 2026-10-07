/**
 * A robot's microphone (backend app/models/audio.py): `GET /api/robots/{robot_id}/audio`.
 * `monitor=true` holds a capture session on the robot's audio service (it closes a
 * few seconds after the last monitored read); without it nothing is opened.
 */
import type { RobotId } from "./robots";

export type AudioStreamState = "IDLE" | "CONNECTING" | "LIVE" | "STALE" | "UNAVAILABLE" | "ERROR";

export interface AudioStatus {
  robot_id: RobotId;
  available: boolean;
  state: AudioStreamState;
  detail: string;
  service: string;
  topic: string | null;
  session_id: number | null;
  sample_rate: number | null;
  channels: number | null;
  frames: number;
  fps: number | null;
  age_ms: number | null;
  /** Level of the last ~200 ms in dBFS (-120 = digital silence); null without frames. */
  level_dbfs: number | null;
  peak_dbfs: number | null;
  /** Endless 16-bit WAV of the live stream (opening it holds the session); null when unavailable. */
  stream_url: string | null;
}
