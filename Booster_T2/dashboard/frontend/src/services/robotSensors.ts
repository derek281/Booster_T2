/** Sensor reads for one robot (Stage 23): the shared robot-scoped read rules. */
import type { SensorSnapshot } from "@/types/sensors";
import { loadRobotScoped, type ScopedSink, type ScopedTarget } from "./robotScopedRead";

export type SensorsTarget = ScopedTarget<SensorSnapshot>;
export type SensorsSink = ScopedSink<SensorSnapshot>;

export const loadSensors = (target: SensorsTarget, sink: SensorsSink, now?: () => number) =>
  loadRobotScoped(target, sink, "Sensor data", now);
