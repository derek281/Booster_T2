/**
 * The active robot's latest perception snapshot (Stage 25), from
 * `GET /api/robots/{robot_id}/perception`. Reset on every robot switch, so no
 * frame of the previous robot is ever shown for the new one.
 */
import type { PerceptionSnapshot } from "@/types/perception";
import { createRobotScopedStore } from "./robotScopedStore";

export const usePerceptionStore = createRobotScopedStore<PerceptionSnapshot>();
