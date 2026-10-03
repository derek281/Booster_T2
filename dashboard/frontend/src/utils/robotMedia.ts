/**
 * Optional pictures per robot id (presentation only). A robot without an
 * entry is shown without a picture; nothing else depends on this map.
 */
import boosterT2 from "@/assets/booster_t2.png";

const IMAGES: Record<string, { src: string; alt: string }> = {
  booster_t2: { src: boosterT2, alt: "Booster T2 humanoid robot rendered from its URDF model" },
};

export function robotImage(robotId: string): { src: string; alt: string } | null {
  return IMAGES[robotId] ?? null;
}

/** Camera slots per robot id (names only; no stream is integrated yet). */
const CAMERAS: Record<string, string[]> = {
  booster_t2: ["Head stereo camera (color)", "Abdominal / waist stereo camera (color)"],
};

export function robotCameras(robotId: string): string[] {
  return CAMERAS[robotId] ?? [];
}
