import { api } from "@/services/apiClient";
import { usePerceptionStore } from "@/stores/perceptionStore";
import type { Freshness } from "@/types/api";
import type { PerceptionSection, PerceptionSnapshot } from "@/types/perception";
import type { SensorSource } from "@/types/sensors";
import { sensorAge, sensorHealth, type SensorAge, type SensorHealth } from "@/utils/sensorView";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Read interval (REST metadata only; no frames, no high-frequency rerender). */
export const PERCEPTION_POLL_MS = 1000;

export interface RobotPerceptionView extends ScopedSnapshotView<PerceptionSnapshot> {
  ageOf: (freshness: Freshness | null) => SensorAge | null;
  health: (item: PerceptionSection<unknown> | SensorSource) => SensorHealth;
}

/** The active robot's perception outputs (Stage 25), with the shared robot-scoped read rules. */
export function useRobotPerception(): RobotPerceptionView {
  const view = useRobotScopedSnapshot(usePerceptionStore, api.perception, { intervalMs: PERCEPTION_POLL_MS, what: "Perception data" });
  const { snapshot, sinceMs, frozen } = view;
  const ageOf = (f: Freshness | null) => sensorAge(f, sinceMs, frozen !== null);
  const health = (item: PerceptionSection<unknown> | SensorSource) =>
    sensorHealth(
      {
        label: "label" in item ? item.label : item.name,
        state: item.state,
        origin: "origin" in item ? item.origin : (snapshot?.origin ?? "NONE"),
        source: "source" in item ? item.source : item.name,
        freshness: item.freshness,
        reason: "reason" in item ? item.reason : (item.error ?? undefined),
      },
      ageOf(item.freshness),
      { paused: false, capability: snapshot?.capability ?? null },
    );
  return { ...view, ageOf, health };
}
