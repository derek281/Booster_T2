import { useCallback } from "react";
import { api } from "@/services/apiClient";
import { useAudioStore } from "@/stores/audioStore";
import type { AudioStatus } from "@/types/audio";
import type { RobotId } from "@/types/robots";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** While listening, the level is read this often (each read also keeps the robot's capture session open). */
export const AUDIO_LISTEN_POLL_MS = 400;
/** Not listening: only the stream state, read slowly and without opening a session. */
export const AUDIO_IDLE_POLL_MS = 2000;

/**
 * The active robot's microphone with the shared robot-scoped read rules.
 * `listening` = monitored reads (the robot streams audio only while someone listens).
 */
export function useRobotAudio(listening: boolean): ScopedSnapshotView<AudioStatus> {
  const read = useCallback((robotId: RobotId) => api.audio(robotId, listening), [listening]);
  return useRobotScopedSnapshot(useAudioStore, read, {
    intervalMs: listening ? AUDIO_LISTEN_POLL_MS : AUDIO_IDLE_POLL_MS,
    noUpdateMs: listening ? 3000 : 6000,
    what: "Microphone status",
  });
}
