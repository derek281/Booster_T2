/**
 * The active robot's manipulation state (Stage 27). Robot-scoped: a robot
 * switch drops it, so one robot's arms, actions, targets or requests are never
 * shown for another.
 */
import type { ManipulationSnapshot } from "@/types/manipulation";
import { createRobotScopedStore } from "./robotScopedStore";

export const useManipulationStore = createRobotScopedStore<ManipulationSnapshot>();
