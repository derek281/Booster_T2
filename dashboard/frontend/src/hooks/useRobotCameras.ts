import { api } from "@/services/apiClient";
import { useCameraStore } from "@/stores/cameraStore";
import type { CameraList } from "@/types/cameras";
import { useRobotScopedSnapshot, type ScopedSnapshotView } from "./useRobotScopedSnapshot";

/** Stream states change slowly; the images themselves come over MJPEG, not this poll. */
export const CAMERA_POLL_MS = 1000;

/**
 * The active robot's camera streams (topic, state, rate) with the shared
 * robot-scoped read rules: a robot switch drops the previous robot's list.
 */
export function useRobotCameras(): ScopedSnapshotView<CameraList> {
  return useRobotScopedSnapshot(useCameraStore, api.cameras, { intervalMs: CAMERA_POLL_MS, noUpdateMs: 4000, what: "Camera status" });
}
