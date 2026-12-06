/**
 * One read of a robot-scoped snapshot (sensors, safety, perception,
 * navigation: Stages 23–26), free of React so the robot-switch rules are
 * testable. The hooks supply the target and the store.
 *
 * A response is dropped when its robot is no longer the one the page shows
 * (`isCurrent`), and refused when it names another robot than the one asked:
 * one robot's data never lands on another.
 */
import { ApiError } from "@/services/apiClient";
import type { RobotId } from "@/types/robots";

export interface ScopedTarget<T> {
  robotId: RobotId;
  read: () => Promise<T>;
  isCurrent: () => boolean;
}

export interface ScopedSink<T> {
  setSnapshot: (snapshot: T, receivedAt: number) => void;
  setError: (error: string | null) => void;
}

export async function loadRobotScoped<T extends { robot_id: string }>(
  target: ScopedTarget<T>,
  sink: ScopedSink<T>,
  what = "Data",
  now: () => number = () => performance.now(),
): Promise<void> {
  try {
    const snapshot = await target.read();
    if (!target.isCurrent()) return;
    if (snapshot.robot_id !== target.robotId) {
      sink.setError(`${what} of ${snapshot.robot_id} received for ${target.robotId}: not shown`);
      return;
    }
    sink.setSnapshot(snapshot, now());
  } catch (err) {
    if (target.isCurrent()) sink.setError(err instanceof ApiError ? err.message : `${what} read failed`);
  }
}
