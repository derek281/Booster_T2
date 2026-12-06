/**
 * Card thumbnails for the motion catalog. The images are rendered from the
 * official T2 URDF by dashboard/scripts/render_t2_poses.py with hand-picked
 * joint angles that resemble each action. They are illustrations only and
 * say nothing about how the Booster controller performs the motion.
 */
import type { MotionAction, MotionCategoryKey } from "@/types/motions";

const FILES = import.meta.glob<string>("../assets/poses/*.png", { eager: true, import: "default" });
const POSES: Record<string, string> = Object.fromEntries(
  Object.entries(FILES).map(([path, url]) => [path.replace(/^.*\/(.+)\.png$/, "$1"), url]),
);

/** Action id -> pose name; `~` mirrors the image (the opposite side). */
const BY_ACTION: Record<string, string> = {
  mode_prepare: "stand",
  mode_walking: "walk",
  mode_damping: "damping",
  get_up: "crouch",
  get_up_walking: "rise",
  lie_down: "lie",
  get_up_soccer: "crouch",
  wave_hand: "wave",
  handshake: "handshake",
  hand_on_chest: "chest",
  dance_bow_and_arrow: "bow",
  dance_charleston: "dance",
  dance: "dance",
  lion_dance: "lion",
  shoot: "kick",
  visual_kick: "kick",
  wbc_gait_enter: "walk",
  wbc_gait_exit: "stand",
  head_center: "stand",
  head_yaw_pos: "head_yaw",
  head_yaw_neg: "~head_yaw",
  head_pitch_pos: "head_pitch",
  head_pitch_neg: "head_pitch",
  hand_ee_move: "reach_right",
  dual_hand_ee_move: "reach_both",
  hand_ee_stop: "stand",
  upper_body_custom: "upper_body",
};

const BY_CATEGORY: Record<MotionCategoryKey, string> = {
  posture: "stand",
  builtin: "wave",
  head: "stand",
  arms: "reach_both",
  gripper: "reach_right",
  dexterous_hand: "reach_right",
  trajectory: "upper_body",
};

export interface PoseImage {
  src: string;
  mirrored: boolean;
}

/** The robot the renders show: other robots' catalogs get no thumbnail (Stage 15). */
const POSE_ROBOT_ID = "booster_t2";

export function poseFor(action: Pick<MotionAction, "id" | "category">, robotId: string): PoseImage | null {
  if (robotId !== POSE_ROBOT_ID) return null;
  let name = BY_ACTION[action.id];
  if (!name && (action.category === "gripper" || action.category === "dexterous_hand")) {
    name = action.id.endsWith("_left") ? "reach_left" : "reach_right";
  }
  name ??= BY_CATEGORY[action.category];
  if (!name) return null;
  const mirrored = name.startsWith("~");
  const src = POSES[name.replace(/^~/, "")];
  return src ? { src, mirrored } : null;
}

/** Render for a locomotion tile (walking or standing), for the robot the renders show; null for any other robot. */
export function locomotionPose(robotId: string, moving: boolean): string | null {
  if (robotId !== POSE_ROBOT_ID) return null;
  return POSES[moving ? "walk" : "stand"] ?? null;
}

/** Head render for the head-angle box, for the robot the renders show; null otherwise. */
export function headPose(robotId: string): string | null {
  return robotId === POSE_ROBOT_ID ? (POSES.head_pitch ?? null) : null;
}
