import { useCallback, useEffect, useRef } from "react";
import { loadRobotScoped } from "@/services/robotScopedRead";
import type { RobotScopedStore } from "@/stores/robotScopedStore";
import type { RobotId } from "@/types/robots";
import { formatAge } from "@/utils/format";
import { useActiveRobotId, useRobotIdentity } from "./useRobotIdentity";
import { useNow } from "./useNow";

export interface ScopedSnapshotOptions {
  /** Read while true (default); false holds the last snapshot (paused). */
  autoRefresh?: boolean;
  intervalMs: number;
  /** No successful read for this long: values on screen are not current. */
  noUpdateMs?: number;
  /** What is read, for messages ("Sensor data"). */
  what: string;
}

export interface ScopedSnapshotView<T> {
  /** The active robot's snapshot (identity-gated), held while paused. */
  snapshot: T | null;
  paused: boolean;
  /** Browser time when reading was paused (paused only). */
  heldAt: number | null;
  /** Milliseconds since the snapshot arrived. */
  sinceMs: number | null;
  /** Why the values on screen are not current (read failing / no update), null when they are. */
  frozen: string | null;
  /** Why no snapshot is shown (identity mismatch, read error), null otherwise. */
  missing: string | null;
}

/**
 * The active robot's snapshot from one robot-scoped REST route (Stages 23–26).
 * Every read names the robot (never `active`); a robot switch drops the previous
 * robot's snapshot (store), a late reply for the previous robot is dropped, a
 * reply naming another robot is not shown, and the snapshot is shown only when
 * its robot_id is the active robot.
 */
export function useRobotScopedSnapshot<T extends { robot_id: string }>(
  store: RobotScopedStore<T>,
  read: (robotId: RobotId) => Promise<T>,
  { autoRefresh = true, intervalMs, noUpdateMs = 3000, what }: ScopedSnapshotOptions,
): ScopedSnapshotView<T> {
  const activeId = useActiveRobotId();
  const now = useNow(250);
  const raw = store((s) => s.snapshot);
  const receivedAt = store((s) => s.receivedAt);
  const error = store((s) => s.error);
  const identity = useRobotIdentity(raw ? raw.robot_id : undefined);
  const snapshot = raw && identity.state === "MATCH" ? raw : null;

  const current = useRef(activeId);
  current.current = activeId;
  const readRef = useRef(read);
  readRef.current = read;
  const held = useRef<number | null>(null);
  if (autoRefresh) held.current = null;
  else held.current ??= Date.now();

  const poll = useCallback(async () => {
    const id = current.current;
    if (!id) return;
    await loadRobotScoped({ robotId: id, read: () => readRef.current(id), isCurrent: () => current.current === id }, store.getState(), what);
  }, [store, what]);

  useEffect(() => {
    if (!activeId || !autoRefresh) return;
    void poll();
    const timer = setInterval(() => void poll(), intervalMs);
    return () => clearInterval(timer);
  }, [activeId, autoRefresh, intervalMs, poll]);

  const paused = !autoRefresh;
  const sinceMs = receivedAt === null ? null : Math.max(0, now - receivedAt);
  let frozen: string | null = null;
  if (snapshot && !paused) {
    if (error) frozen = `${what} read failed (${error}): showing values from ${formatAge(sinceMs)} ago`;
    else if (sinceMs !== null && sinceMs > noUpdateMs) frozen = `No ${what.toLowerCase()} update for ${formatAge(sinceMs)}: values are not live`;
  }
  const missing = snapshot ? null : raw ? identity.reason : error;
  return { snapshot, paused, heldAt: paused ? held.current : null, sinceMs, frozen, missing };
}
