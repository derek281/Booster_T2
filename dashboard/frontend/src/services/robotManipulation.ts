/**
 * Manipulation requests for one robot (Stage 27), free of React so the
 * robot-switch rules are testable.
 *
 * A request is built for one explicitly named robot, one action id of that
 * robot's manipulation catalog and an explicit mode; it is never retargeted.
 * Its result is dropped when that robot is no longer the one the page shows
 * (a late reply never updates the newly selected robot), and refused when it
 * names another robot. A robot switch sends nothing.
 */
import { ApiError, type ManipulationClient } from "@/services/apiClient";
import type { MotionMode, MotionRequestRecord } from "@/types/motions";

/** The modes this page may request: software only. Physical stays with the backend's Stage 22 policy. */
export type ManipulationMode = "dry_run" | "simulate";
export const isManipulationMode = (m: MotionMode): m is ManipulationMode => m === "dry_run" || m === "simulate";

export interface ManipulationTarget {
  client: ManipulationClient;
  isCurrent: () => boolean;
}

export interface ManipulationResultView {
  result: (record: MotionRequestRecord) => void;
  error: (message: string | null) => void;
  pending: (actionId: string | null) => void;
}

export async function sendManipulation(
  target: ManipulationTarget,
  view: ManipulationResultView,
  actionId: string,
  mode: ManipulationMode,
  closure?: number,
  requestId?: string,
): Promise<void> {
  view.pending(actionId);
  try {
    const record = await target.client.request(actionId, mode, closure, requestId);
    if (!target.isCurrent()) return;
    if (record.robot_id !== target.client.robotId) {
      view.error(`Manipulation result of ${record.robot_id} received for ${target.client.robotId}: not shown`);
      return;
    }
    view.result(record);
    view.error(null);
  } catch (err) {
    if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "Manipulation request failed");
  } finally {
    if (target.isCurrent()) view.pending(null);
  }
}
