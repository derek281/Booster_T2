import { useCallback, useEffect, useRef } from "react";
import { api } from "@/services/apiClient";
import { loadSensors } from "@/services/robotSensors";
import { useSensorStore } from "@/stores/sensorStore";
import type { Freshness } from "@/types/api";
import type { RobotSensor, SensorGroup, SensorSnapshot, SensorSource } from "@/types/sensors";
import { formatAge } from "@/utils/format";
import { sensorAge, sensorHealth, type SensorAge, type SensorHealth } from "@/utils/sensorView";
import { useActiveRobotId, useRobotIdentity } from "./useRobotIdentity";
import { useNow } from "./useNow";

/** Read interval while Auto Refresh is on (REST; Stage 40 owns streaming). */
export const SENSOR_POLL_MS = 500;
/** No successful read for this long: the values on screen are not current. */
export const SENSOR_NO_UPDATE_MS = 3000;

export interface RobotSensorsView {
  /** The active robot's snapshot (identity-gated), held while paused. */
  snapshot: SensorSnapshot | null;
  paused: boolean;
  /** Browser time when Auto Refresh was turned off (paused only). */
  heldAt: number | null;
  /** Why the values on screen are not current (read failing / no update), null when they are. */
  frozen: string | null;
  /** Why no snapshot is shown (identity mismatch, read error), null otherwise. */
  missing: string | null;
  ageOf: (freshness: Freshness | null) => SensorAge | null;
  health: (item: SensorGroup | RobotSensor | SensorSource) => SensorHealth;
}

/**
 * The active robot's sensors in the common model (Stage 23): polled from
 * `/api/robots/{robot_id}/sensors`, never through `active`. A robot switch
 * drops the previous robot's snapshot (sensor store); a late response for the
 * previous robot is dropped; a snapshot naming another robot is not shown.
 */
export function useRobotSensors(autoRefresh: boolean): RobotSensorsView {
  const activeId = useActiveRobotId();
  const now = useNow(250);
  const raw = useSensorStore((s) => s.snapshot);
  const receivedAt = useSensorStore((s) => s.receivedAt);
  const error = useSensorStore((s) => s.error);
  const identity = useRobotIdentity(raw ? raw.robot_id : undefined);
  const snapshot = raw && identity.state === "MATCH" ? raw : null;

  const current = useRef(activeId);
  current.current = activeId;
  const held = useRef<number | null>(null);
  if (autoRefresh) held.current = null;
  else held.current ??= Date.now();

  const poll = useCallback(async () => {
    const id = current.current;
    if (!id) return;
    const store = useSensorStore.getState();
    await loadSensors({ robotId: id, read: () => api.sensors(id), isCurrent: () => current.current === id }, store);
  }, []);

  useEffect(() => {
    if (!activeId || !autoRefresh) return;
    void poll();
    const timer = setInterval(() => void poll(), SENSOR_POLL_MS);
    return () => clearInterval(timer);
  }, [activeId, autoRefresh, poll]);

  const paused = !autoRefresh;
  const sinceMs = receivedAt === null ? null : Math.max(0, now - receivedAt);
  let frozen: string | null = null;
  if (snapshot && !paused) {
    if (error) frozen = `Sensor read failed (${error}): showing values from ${formatAge(sinceMs)} ago`;
    else if (sinceMs !== null && sinceMs > SENSOR_NO_UPDATE_MS) frozen = `No sensor update for ${formatAge(sinceMs)}: values are not live`;
  }
  const missing = snapshot ? null : raw ? identity.reason : error;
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

  return { snapshot, paused, heldAt: paused ? held.current : null, frozen, missing, ageOf, health };
}
