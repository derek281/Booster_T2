import { api } from "@/services/apiClient";
import { useManipulationStore } from "@/stores/manipulationStore";
import type { Freshness } from "@/types/api";
import type { ManipulationSection, ManipulationSnapshot } from "@/types/manipulation";
import { sensorAge, sensorHealth, type SensorAge, type SensorHealth } from "@/utils/sensorView";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Read interval of the manipulation state (REST). */
export const MANIPULATION_POLL_MS = 1000;

export interface RobotManipulationView extends ScopedSnapshotView<ManipulationSnapshot> {
  ageOf: (freshness: Freshness | null) => SensorAge | null;
  health: (section: ManipulationSection<unknown>) => SensorHealth;
}

const readState = (robotId: Parameters<typeof api.manipulation>[0]) => api.manipulation(robotId).state();

/** The active robot's manipulation state (Stage 27) with the shared robot-scoped read rules. */
export function useRobotManipulation(): RobotManipulationView {
  const view = useRobotScopedSnapshot(useManipulationStore, readState, { intervalMs: MANIPULATION_POLL_MS, what: "Manipulation data" });
  const { snapshot, sinceMs, frozen } = view;
  const ageOf = (f: Freshness | null) => sensorAge(f, sinceMs, frozen !== null);
  const health = (s: ManipulationSection<unknown>) =>
    sensorHealth(
      { label: s.label, state: s.state, origin: s.origin, source: s.source, freshness: s.freshness, reason: s.reason },
      ageOf(s.freshness),
      { paused: false, capability: snapshot?.capability === "test_later" ? "test_later" : null },
    );
  return { ...view, ageOf, health };
}
