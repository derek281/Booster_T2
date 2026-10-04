/**
 * AI task commands for one robot (Stage 28), free of React so the robot-switch
 * rules are testable.
 *
 * A task is proposed for one explicitly named robot and stays that robot's; a
 * run or cancel names it again. A late result for a robot that is no longer
 * shown is dropped, and a result naming another robot is refused. Only the
 * software modes can be proposed from the page; a robot switch sends nothing.
 */
import { ApiError, type AiClient } from "@/services/apiClient";
import type { Task } from "@/types/aiTasks";

export type TaskMode = "dry_run" | "simulate";

export interface TaskTarget {
  client: AiClient;
  isCurrent: () => boolean;
}

export interface TaskResultView {
  result: (task: Task) => void;
  error: (message: string | null) => void;
  pending: (pending: boolean) => void;
}

async function send(target: TaskTarget, view: TaskResultView, call: () => Promise<Task>): Promise<void> {
  view.pending(true);
  try {
    const task = await call();
    if (!target.isCurrent()) return;
    if (task.robot_id !== target.client.robotId) {
      view.error(`Task of ${task.robot_id} received for ${target.client.robotId}: not shown`);
      return;
    }
    view.result(task);
    view.error(null);
  } catch (err) {
    if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "AI task request failed");
  } finally {
    if (target.isCurrent()) view.pending(false);
  }
}

export const proposeTask = (target: TaskTarget, view: TaskResultView, intent: string, mode: TaskMode) =>
  send(target, view, () => target.client.propose(intent, mode));

export const runTask = (target: TaskTarget, view: TaskResultView, taskId: string) => send(target, view, () => target.client.run(taskId));

export const cancelTask = (target: TaskTarget, view: TaskResultView, taskId: string) => send(target, view, () => target.client.cancel(taskId));
