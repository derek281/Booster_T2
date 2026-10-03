import { useEffect } from "react";
import { api } from "@/services/apiClient";
import { useNavigationStore, useNavigationTrailStore } from "@/stores/navigationStore";
import type { Freshness } from "@/types/api";
import type { NavigationSection, NavigationSnapshot } from "@/types/navigation";
import type { SensorSource } from "@/types/sensors";
import { sensorAge, sensorHealth, type SensorAge, type SensorHealth } from "@/utils/sensorView";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Read interval of the navigation state (REST). */
export const NAVIGATION_POLL_MS = 500;

export interface RobotNavigationView extends ScopedSnapshotView<NavigationSnapshot> {
  ageOf: (freshness: Freshness | null) => SensorAge | null;
  health: (item: NavigationSection<unknown> | SensorSource) => SensorHealth;
}

const readState = (robotId: Parameters<typeof api.navigation>[0]) => api.navigation(robotId).state();

/**
 * The active robot's navigation state (Stage 26) with the shared robot-scoped
 * read rules; each live pose extends that robot's map trail.
 */
export function useRobotNavigation(): RobotNavigationView {
  const view = useRobotScopedSnapshot(useNavigationStore, readState, { intervalMs: NAVIGATION_POLL_MS, what: "Navigation data" });
  const { snapshot, sinceMs, frozen } = view;
  const receivedAt = useNavigationStore((s) => s.receivedAt);
  useEffect(() => {
    if (snapshot && receivedAt !== null) useNavigationTrailStore.getState().add(snapshot, receivedAt);
  }, [snapshot, receivedAt]);
  const ageOf = (f: Freshness | null) => sensorAge(f, sinceMs, frozen !== null);
  const health = (item: NavigationSection<unknown> | SensorSource) =>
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
