import type { CameraStream } from "@/types/cameras";

const POSITION_ORDER: Record<string, number> = { head: 0, waist: 1 };

/**
 * The robot's streams grouped into cameras for the Teleop slots: head first,
 * then waist, then any other camera; colour before depth within a camera.
 */
export function cameraGroups(streams: CameraStream[]): CameraStream[][] {
  const byCamera = new Map<string, CameraStream[]>();
  for (const s of streams) {
    const id = s.camera || s.key;
    byCamera.set(id, [...(byCamera.get(id) ?? []), s]);
  }
  const rank = (group: CameraStream[]) => POSITION_ORDER[group[0]!.position] ?? 2;
  return [...byCamera.values()]
    .map((group) => [...group].sort((a, b) => Number(a.kind !== "color") - Number(b.kind !== "color")))
    .sort((a, b) => rank(a) - rank(b));
}
