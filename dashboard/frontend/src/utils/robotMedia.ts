/**
 * Optional pictures per robot id (presentation only). A robot without an
 * entry is shown without a picture; nothing else depends on this map.
 */
import boosterT2Back from "@/assets/booster_t2_back.png";
import boosterT2 from "@/assets/booster_t2.png";
import boosterT2Side from "@/assets/booster_t2_side.png";

const IMAGES: Record<string, { src: string; alt: string }> = {
  booster_t2: { src: boosterT2, alt: "Booster T2 humanoid robot rendered from its URDF model" },
};

export function robotImage(robotId: string): { src: string; alt: string } | null {
  return IMAGES[robotId] ?? null;
}

/** Camera slots per robot id: panel titles until the backend names the stream (GET .../cameras, in slot order). */
const CAMERAS: Record<string, string[]> = {
  booster_t2: ["Head stereo camera (color)", "Abdominal / waist stereo camera (depth)"],
};

export function robotCameras(robotId: string): string[] {
  return CAMERAS[robotId] ?? [];
}

export interface ModelView {
  key: string;
  label: string;
  src: string;
}

/** Robot model renders per robot id (Motions page); none = no model panel. */
const MODEL_VIEWS: Record<string, ModelView[]> = {
  booster_t2: [
    { key: "front", label: "Front View", src: boosterT2 },
    { key: "side", label: "Side View", src: boosterT2Side },
    { key: "back", label: "Back View", src: boosterT2Back },
  ],
};

export function robotModelViews(robotId: string): ModelView[] {
  return MODEL_VIEWS[robotId] ?? [];
}
