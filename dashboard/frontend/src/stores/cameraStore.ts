/**
 * The active robot's camera stream list (Teleop camera panels), from
 * `GET /api/robots/{robot_id}/cameras`. Reset on every robot switch.
 */
import type { CameraList } from "@/types/cameras";
import { createRobotScopedStore } from "./robotScopedStore";

export const useCameraStore = createRobotScopedStore<CameraList>();
