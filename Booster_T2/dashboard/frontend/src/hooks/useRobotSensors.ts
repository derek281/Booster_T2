import { api } from "@/services/apiClient";
import { useSensorStore } from "@/stores/sensorStore";
import type { Freshness } from "@/types/api";
import type { RobotSensor, SensorGroup, SensorSnapshot, SensorSource } from "@/types/sensors";
import { sensorAge, sensorHealth, type SensorAge, type SensorHealth } from "@/utils/sensorView";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Read interval while Auto Refresh is on (REST; Stage 40 owns streaming). */
export const SENSOR_POLL_MS = 500;

export interface RobotSensorsView extends ScopedSnapshotView<SensorSnapshot> {
  ageOf: (freshness: Freshness | null) => SensorAge | null;
  health: (item: SensorGroup | RobotSensor | SensorSource) => SensorHealth;
}

/**
 * The active robot's sensors in the common model (Stage 23): polled from
 * `/api/robots/{robot_id}/sensors` with the shared robot-scoped read rules
 * (every `intervalMs`; the Teleop robot status reads less often).
 */
export function useRobotSensors(autoRefresh: boolean, intervalMs = SENSOR_POLL_MS): RobotSensorsView {
  const view = useRobotScopedSnapshot(useSensorStore, api.sensors, {
    autoRefresh,
    intervalMs,
    noUpdateMs: Math.max(3000, 3 * intervalMs),
    what: "Sensor data",
  });
  const { snapshot, sinceMs, frozen, paused } = view;
  const ageOf = (f: Freshness | null) => sensorAge(f, sinceMs, frozen !== null);
  const health = (item: SensorGroup | RobotSensor | SensorSource) =>
    sensorHealth(
      {
        label: "label" in item ? item.label : item.name,
        state: item.state,
        origin: "origin" in item ? item.origin : (snapshot?.origin ?? "NONE"),
        source: "source" in item ? item.source : item.name,
        freshness: item.freshness,
        reason: "reason" in item ? item.reason : "error" in item ? (item.error ?? undefined) : undefined,
        detail: "detail" in item ? item.detail : undefined,
      },
      ageOf(item.freshness),
      { paused, capability: snapshot?.capability ?? null },
    );
  return { ...view, ageOf, health };
}
