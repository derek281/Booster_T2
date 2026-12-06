/**
 * Active-robot selection state (Stage 04): the one frontend source of truth
 * for the registered robots and which one is active. The backend registry
 * (/api/robots) decides; this store only mirrors it.
 *
 * Selection is metadata only. Page data and commands are not robot-aware
 * yet (Stage 05+), and nothing here starts a robot runtime.
 */
import { create } from "zustand";
import { api, ApiError } from "@/services/apiClient";
import type { RobotDescriptor, RobotId, RobotIntegrationState } from "@/types/robots";

export type RegistryStatus = "idle" | "loading" | "ready" | "error";

interface RobotState {
  robots: RobotDescriptor[];
  active: RobotDescriptor | null;
  status: RegistryStatus;
  /** Why the registry could not be loaded (status "error"). */
  error: string | null;
  /** Robot whose selection request is in flight. */
  pending: RobotId | null;
  /** Why the last selection failed; the previous active robot is kept. */
  selectError: string | null;
  load: () => Promise<void>;
  select: (id: RobotId) => Promise<void>;
}

const message = (err: unknown, fallback: string) =>
  err instanceof ApiError || err instanceof Error ? err.message : fallback;

/** Why a robot cannot become active, or null when it can. Shown in the UI. */
export function selectionBlockReason(robot: RobotDescriptor): string | null {
  if (robot.selectable) return null;
  const reasons: Record<RobotIntegrationState, string> = {
    active: "",
    available: "",
    integration_pending: `${robot.name}: integration pending. Registered, but the dashboard cannot use this robot yet.`,
    unavailable: `${robot.name}: unavailable. The adapter reports this robot cannot be used now.`,
  };
  return reasons[robot.integration_state] || `${robot.name} cannot be selected (${robot.integration_state}).`;
}

export const integrationLabel = (state: RobotIntegrationState) => state.replace(/_/g, " ");

export const useRobotStore = create<RobotState>()((set, get) => ({
  robots: [],
  active: null,
  status: "idle",
  error: null,
  pending: null,
  selectError: null,

  load: async () => {
    set({ status: "loading", error: null });
    try {
      const [robots, current] = await Promise.all([api.robots.list(), api.robots.active()]);
      if (robots.length === 0) {
        set({ robots, active: null, status: "error", error: "No robots are registered in the backend" });
        return;
      }
      const active = robots.find((r) => r.id === current.robot.id) ?? null;
      if (!active) {
        set({
          robots,
          active: null,
          status: "error",
          error: `Backend reports active robot "${current.robot.id}", which is not in the registered list`,
        });
        return;
      }
      set({ robots, active, status: "ready", error: null });
    } catch (err) {
      set({ status: "error", error: message(err, "Robot registry unavailable") });
    }
  },

  select: async (id) => {
    const { robots, active, pending } = get();
    if (pending || id === active?.id) return;
    const robot = robots.find((r) => r.id === id);
    if (!robot) {
      set({ selectError: `Unknown robot: ${id}` });
      return;
    }
    const blocked = selectionBlockReason(robot);
    if (blocked) {
      set({ selectError: blocked });
      return;
    }
    set({ pending: id, selectError: null });
    try {
      const response = await api.robots.select(id);
      const selected = robots.find((r) => r.id === response.robot.id) ?? response.robot;
      set({ active: selected, pending: null });
    } catch (err) {
      // Keep the previous active robot: the backend did not change it.
      set({ pending: null, selectError: `Could not select ${robot.name}: ${message(err, "request failed")}` });
    }
  },
}));
