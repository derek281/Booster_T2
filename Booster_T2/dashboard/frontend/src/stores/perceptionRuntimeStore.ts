/**
 * The active robot's perception runtime status (functions, latest results),
 * from `GET /api/robots/{robot_id}/perception/runtime`. Reset on every robot
 * switch, so no result of the previous robot is shown for the new one.
 */
import type { PerceptionRuntimeStatus } from "@/types/perceptionRuntime";
import { createRobotScopedStore } from "./robotScopedStore";

export const usePerceptionRuntimeStore = createRobotScopedStore<PerceptionRuntimeStatus>();
