/**
 * The active robot's mapping status (`GET /api/robots/{robot_id}/navigation/mapping`).
 * Reset on every robot switch, so one robot's map and pose are never shown for another.
 */
import type { MappingStatus } from "@/types/mapping";
import { createRobotScopedStore } from "./robotScopedStore";

export const useMappingStore = createRobotScopedStore<MappingStatus>();
