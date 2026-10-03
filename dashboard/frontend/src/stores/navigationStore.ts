/**
 * The active robot's navigation state (Stage 26) and the pose trail drawn on
 * the map. Both are robot-scoped: a robot switch drops them, so one robot's
 * pose, trail or goal is never shown for another.
 */
import { create } from "zustand";
import type { NavigationSnapshot } from "@/types/navigation";
import { appendOdom, emptyTrail, type OdometryTrail, type OdomPoint } from "./odometryTrail";
import { createRobotScopedStore } from "./robotScopedStore";
import { useRobotStore } from "./robotStore";

export const useNavigationStore = createRobotScopedStore<NavigationSnapshot>();

/** A trail point from a snapshot: only a live pose with both coordinates (stale poses never extend it). */
export function poseSample(snapshot: NavigationSnapshot, now: number): OdomPoint | null {
  const pose = snapshot.pose;
  if (pose.state !== "LIVE" || !pose.values) return null;
  return { t: now, x: pose.values.x, y: pose.values.y, theta: pose.values.yaw ?? 0 };
}

interface TrailState {
  /** Robot and frame the trail belongs to; a new frame starts a new trail. */
  robotId: string | null;
  frame: string | null;
  trail: OdometryTrail;
  add: (snapshot: NavigationSnapshot, now: number) => void;
  clear: () => void;
}

export const useNavigationTrailStore = create<TrailState>()((set) => ({
  robotId: null,
  frame: null,
  trail: emptyTrail,
  add: (snapshot, now) =>
    set((s) => {
      const point = poseSample(snapshot, now);
      if (!point) return s;
      const frame = snapshot.pose.values!.frame;
      const same = s.robotId === snapshot.robot_id && s.frame === frame;
      return { robotId: snapshot.robot_id, frame, trail: appendOdom(same ? s.trail : emptyTrail, point) };
    }),
  clear: () => set({ trail: emptyTrail }),
}));

useRobotStore.subscribe((state, prev) => {
  if (prev.active?.id !== state.active?.id) useNavigationTrailStore.setState({ robotId: null, frame: null, trail: emptyTrail });
});
