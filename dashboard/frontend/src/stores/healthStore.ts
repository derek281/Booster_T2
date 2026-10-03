/**
 * Global health/status (Stage 11): the one frontend source of truth for
 * backend health and each robot's runtime, connection and health state.
 *
 * One poller (`startHealthPolling`, mounted once by App) reads GET
 * /api/health; the top bar, the robot selector and pages select from this
 * store. Nothing here derives health: the backend decides, this mirrors.
 *
 * It also reconciles the active robot (G21): when the backend reports another
 * active robot than the robot store shows (e.g. changed in another tab), the
 * robot store reloads from the registry.
 */
import { create } from "zustand";
import { api, ApiError } from "@/services/apiClient";
import type { HealthResponse } from "@/types/api";
import type { RobotHealthSnapshot } from "@/types/health";
import { useRobotStore } from "./robotStore";

export const HEALTH_POLL_MS = 1000;
/** Health older than this is shown as stale, never as current. */
export const HEALTH_STALE_MS = 3000;

interface HealthState {
  health: HealthResponse | null;
  /** performance.now() of the last successful read. */
  receivedAt: number | null;
  /** Why the last read failed; the last good health is kept (shown as stale). */
  error: string | null;
  refresh: () => Promise<void>;
}

let inFlight: Promise<void> | null = null;

export const useHealthStore = create<HealthState>()((set) => ({
  health: null,
  receivedAt: null,
  error: null,

  refresh: () => {
    // Never overlap requests: a slow backend must not pile them up.
    if (inFlight) return inFlight;
    inFlight = (async () => {
      try {
        const health = await api.health();
        set({ health, receivedAt: performance.now(), error: null });
        reconcileActiveRobot(health);
      } catch (err) {
        set({ error: err instanceof ApiError || err instanceof Error ? err.message : "Health unavailable" });
      } finally {
        inFlight = null;
      }
    })();
    return inFlight;
  },
}));

function reconcileActiveRobot(health: HealthResponse): void {
  const robots = useRobotStore.getState();
  if (robots.status !== "ready" || robots.pending !== null) return;
  if (robots.active && robots.active.id !== health.active_robot_id) void robots.load();
}

/** Start the single health poller; returns its stop function. */
export function startHealthPolling(intervalMs = HEALTH_POLL_MS): () => void {
  const refresh = () => void useHealthStore.getState().refresh();
  refresh();
  const id = setInterval(refresh, intervalMs);
  return () => clearInterval(id);
}

/** Health of one robot from the shared response, or null. */
export function robotHealth(health: HealthResponse | null, robotId: string | null | undefined): RobotHealthSnapshot | null {
  if (!health || !robotId) return null;
  return health.robots.find((r) => r.robot_id === robotId) ?? null;
}

/** Why the shown health is not current, or null (same idea as `frozenReason` for telemetry). */
export function healthStaleReason(receivedAt: number | null, now: number, error: string | null): string | null {
  if (receivedAt === null) return error ? `Status unavailable: ${error}` : "No status received yet";
  if (now - receivedAt > HEALTH_STALE_MS) return error ? `Status delayed: ${error}` : "Status delayed";
  return null;
}
