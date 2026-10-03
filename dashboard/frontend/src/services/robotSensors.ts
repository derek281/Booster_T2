/**
 * One sensor read for one robot (Stage 23), free of React so the
 * robot-switch rules are testable. `useRobotSensors` supplies the target and
 * the store.
 *
 * A response is dropped when its robot is no longer the one the page shows
 * (`isCurrent`), and refused when it names another robot than the one asked:
 * one robot's sensor data never lands on another.
 */
import { ApiError } from "@/services/apiClient";
import type { RobotId } from "@/types/robots";
import type { SensorSnapshot } from "@/types/sensors";

export interface SensorsTarget {
  robotId: RobotId;
  read: () => Promise<SensorSnapshot>;
  isCurrent: () => boolean;
}

export interface SensorsSink {
  setSnapshot: (snapshot: SensorSnapshot, receivedAt: number) => void;
  setError: (error: string | null) => void;
}

export async function loadSensors(target: SensorsTarget, sink: SensorsSink, now: () => number = () => performance.now()): Promise<void> {
  try {
    const snapshot = await target.read();
    if (!target.isCurrent()) return;
    if (snapshot.robot_id !== target.robotId) {
      sink.setError(`Sensor data of ${snapshot.robot_id} received for ${target.robotId}: not shown`);
      return;
    }
    sink.setSnapshot(snapshot, now());
  } catch (err) {
    if (target.isCurrent()) sink.setError(err instanceof ApiError ? err.message : "Sensor read failed");
  }
}
