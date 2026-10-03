/**
 * The active robot's latest safety status (Stage 24), from
 * `GET /api/robots/{robot_id}/safety`. Reset on every robot switch.
 */
import type { SafetySnapshot } from "@/types/safety";
import { createRobotScopedStore } from "./robotScopedStore";

export const useSafetyStore = createRobotScopedStore<SafetySnapshot>();
