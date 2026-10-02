/**
 * What exists for perception today, stated once for every panel.
 *
 * - No camera image stream reaches the dashboard (no ROS 2 image topic is
 *   bridged; the SDK CameraClient only lists the camera catalog).
 * - The SDK VisionClient (object / face detection) is K1 / T1 only, so T2
 *   object, face and pose detection need a project pipeline, not built yet.
 *
 * Panels show these reasons and empty values, never sample detections.
 */
export const NO_STREAM = "Camera stream not integrated yet";
export const NO_PIPELINE = "Perception pipeline not integrated yet";
export const SDK_VISION_NOTE = "Booster SDK vision service (object / face detection) supports K1 and T1 only, not T2.";
export const PAGE_NOTE =
  "No camera stream or perception pipeline is integrated yet. Nothing on this page is simulated: values appear when the pipeline exists.";
