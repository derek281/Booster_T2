import { api } from "@/services/apiClient";
import { useSafetyStore } from "@/stores/safetyStore";
import type { SafetySnapshot } from "@/types/safety";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Read interval of the safety status (REST). */
export const SAFETY_POLL_MS = 1000;

/** The active robot's safety status (Stage 24), with the shared robot-scoped read rules. Read-only. */
export function useRobotSafety(): ScopedSnapshotView<SafetySnapshot> {
  return useRobotScopedSnapshot(useSafetyStore, api.safety, { intervalMs: SAFETY_POLL_MS, what: "Safety status" });
}
