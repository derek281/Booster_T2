/**
 * The active robot's microphone status (`GET /api/robots/{robot_id}/audio`).
 * Reset on every robot switch, so one robot's level is never shown for another.
 */
import type { AudioStatus } from "@/types/audio";
import { createRobotScopedStore } from "./robotScopedStore";

export const useAudioStore = createRobotScopedStore<AudioStatus>();
