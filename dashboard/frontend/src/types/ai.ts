/** Mirror of dashboard/backend/app/models/ai.py. */
import type { DataSource } from "./api";

export interface SubtitleEntry {
  seq: number;
  text: string;
  from_robot: boolean;
  language: string;
  round_id: number;
  definite: boolean;
  first_wall_ms: number;
  last_wall_ms: number;
}

export interface AiState {
  source: DataSource;
  subtitle_topic: string;
  messages: number;
  last_message_age_s: number | null;
  entries: SubtitleEntry[];
  control_available: boolean;
  control_detail: string;
}
