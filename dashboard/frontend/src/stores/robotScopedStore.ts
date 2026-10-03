/**
 * A store for one robot-scoped snapshot read over REST (Stages 23–26:
 * sensors, safety, perception, navigation).
 *
 * A successful robot switch drops the previous robot's snapshot and error, so
 * its data can never be shown for the new robot. Pages still gate the
 * snapshot on its robot_id (`useRobotScopedSnapshot`).
 */
import { create, type StoreApi, type UseBoundStore } from "zustand";
import { useRobotStore } from "./robotStore";

export interface RobotScopedState<T> {
  snapshot: T | null;
  /** performance.now() when the snapshot arrived. */
  receivedAt: number | null;
  /** Why the last read failed; the last snapshot (if any) stays, marked not current. */
  error: string | null;
  setSnapshot: (snapshot: T, receivedAt: number) => void;
  setError: (error: string | null) => void;
  reset: () => void;
}

export type RobotScopedStore<T> = UseBoundStore<StoreApi<RobotScopedState<T>>>;

export function createRobotScopedStore<T>(): RobotScopedStore<T> {
  const store = create<RobotScopedState<T>>()((set) => ({
    snapshot: null,
    receivedAt: null,
    error: null,
    setSnapshot: (snapshot, receivedAt) => set({ snapshot, receivedAt, error: null }),
    setError: (error) => set({ error }),
    reset: () => set({ snapshot: null, receivedAt: null, error: null }),
  }));
  useRobotStore.subscribe((state, prev) => {
    if (prev.active?.id !== state.active?.id) store.getState().reset();
  });
  return store;
}
