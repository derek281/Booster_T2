/**
 * The active robot's latest sensor snapshot (Stage 23), from
 * `GET /api/robots/{robot_id}/sensors`.
 *
 * Robot-scoped: a successful robot switch drops the previous robot's
 * snapshot and error, so its values can never be shown for the new robot.
 * Pages still gate the snapshot on its robot_id (`useRobotSensors`).
 */
import { create } from "zustand";
import type { SensorSnapshot } from "@/types/sensors";
import { useRobotStore } from "./robotStore";

interface SensorStoreState {
  snapshot: SensorSnapshot | null;
  /** performance.now() when the snapshot arrived. */
  receivedAt: number | null;
  /** Why the last read failed; the last snapshot (if any) stays, marked not current. */
  error: string | null;
  setSnapshot: (snapshot: SensorSnapshot, receivedAt: number) => void;
  setError: (error: string | null) => void;
  reset: () => void;
}

export const useSensorStore = create<SensorStoreState>()((set) => ({
  snapshot: null,
  receivedAt: null,
  error: null,
  setSnapshot: (snapshot, receivedAt) => set({ snapshot, receivedAt, error: null }),
  setError: (error) => set({ error }),
  reset: () => set({ snapshot: null, receivedAt: null, error: null }),
}));

useRobotStore.subscribe((state, prev) => {
  if (prev.active?.id !== state.active?.id) useSensorStore.getState().reset();
});
