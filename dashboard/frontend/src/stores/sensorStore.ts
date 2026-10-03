/**
 * The active robot's latest sensor snapshot (Stage 23), from
 * `GET /api/robots/{robot_id}/sensors`. Reset on every robot switch.
 */
import type { SensorSnapshot } from "@/types/sensors";
import { createRobotScopedStore } from "./robotScopedStore";

export const useSensorStore = createRobotScopedStore<SensorSnapshot>();
