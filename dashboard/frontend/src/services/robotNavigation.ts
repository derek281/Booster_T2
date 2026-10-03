/**
 * Navigation commands for one robot (Stage 26), free of React so the
 * robot-switch rules are testable.
 *
 * A command is built for one explicitly named robot and is never retargeted.
 * Its result is dropped when that robot is no longer the one the page shows
 * (a late reply never updates the newly selected robot), and refused when it
 * names another robot. Navigation stop is the robot's navigation cancel: there
 * is no fallback to the teleop STOP or to any other robot.
 */
import { ApiError, type NavigationClient } from "@/services/apiClient";
import type { MotionMode } from "@/types/motions";
import type { NavigationGoalRecord, Pose } from "@/types/navigation";

export interface NavigationTarget {
  client: NavigationClient;
  isCurrent: () => boolean;
}

export interface NavigationResultView {
  result: (record: NavigationGoalRecord) => void;
  error: (message: string | null) => void;
  pending: (pending: boolean) => void;
}

async function run(target: NavigationTarget, view: NavigationResultView, send: () => Promise<NavigationGoalRecord>): Promise<void> {
  view.pending(true);
  try {
    const record = await send();
    if (!target.isCurrent()) return;
    if (record.robot_id !== target.client.robotId) {
      view.error(`Navigation result of ${record.robot_id} received for ${target.client.robotId}: not shown`);
      return;
    }
    view.result(record);
    view.error(null);
  } catch (err) {
    if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "Navigation request failed");
  } finally {
    if (target.isCurrent()) view.pending(false);
  }
}

export const sendGoal = (target: NavigationTarget, view: NavigationResultView, pose: Pose, mode: MotionMode, requestId?: string) =>
  run(target, view, () => target.client.goal(pose, mode, requestId));

export const sendNavigationStop = (target: NavigationTarget, view: NavigationResultView, goalId?: string) =>
  run(target, view, () => target.client.cancel(goalId));
