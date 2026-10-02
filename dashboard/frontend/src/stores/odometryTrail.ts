/**
 * Odometry trail for the Navigation map (pure functions, no I/O).
 *
 * Only fresh /odometer_state values are recorded, so a stale or missing
 * topic never extends the trail. Trail points are thinned by distance;
 * a short window of raw samples gives the current speed.
 */
import type { DashboardSnapshot } from "@/types/api";

export interface OdomPoint {
  /** performance.now() when the snapshot arrived. */
  t: number;
  x: number;
  y: number;
  theta: number;
}

export interface OdometryTrail {
  points: OdomPoint[];
  /** Raw samples of the last SPEED_WINDOW_MS. */
  recent: OdomPoint[];
}

export const MAX_TRAIL_POINTS = 3000;
export const MIN_STEP_M = 0.01;
export const SPEED_WINDOW_MS = 1000;
/** A jump larger than this between fresh samples is an odometry reset. */
export const RESET_JUMP_M = 2.0;

export const emptyTrail: OdometryTrail = { points: [], recent: [] };

export function odomPointFromSnapshot(snapshot: DashboardSnapshot, now: number): OdomPoint | null {
  const rs = snapshot.robot_state;
  const topic = rs.topics.find((t) => t.key === "odometer");
  const o = rs.odometry;
  if (!topic || !topic.freshness.received || topic.freshness.stale || !o) return null;
  if (o.x === null || o.y === null || o.theta === null) return null;
  return { t: now, x: o.x, y: o.y, theta: o.theta };
}

const dist = (a: OdomPoint, b: OdomPoint) => Math.hypot(a.x - b.x, a.y - b.y);

export function appendOdom(trail: OdometryTrail, p: OdomPoint | null): OdometryTrail {
  if (!p) return trail;
  const last = trail.points[trail.points.length - 1];
  const recent = [...trail.recent.filter((r) => p.t - r.t <= SPEED_WINDOW_MS), p];
  if (last && dist(last, p) > RESET_JUMP_M) return { points: [p], recent: [p] };
  // Keep the latest heading even when the robot only turns in place.
  if (last && dist(last, p) < MIN_STEP_M) return { points: [...trail.points.slice(0, -1), { ...last, theta: p.theta, t: p.t }], recent };
  return { points: [...trail.points, p].slice(-MAX_TRAIL_POINTS), recent };
}

/** Planar speed over the recent window (m/s), null without two samples. */
export function odomSpeed(trail: OdometryTrail): number | null {
  const r = trail.recent;
  if (r.length < 2) return null;
  const dt = (r[r.length - 1]!.t - r[0]!.t) / 1000;
  return dt > 0 ? dist(r[0]!, r[r.length - 1]!) / dt : null;
}

/** Distance travelled along the recorded trail (m). */
export function trailLength(points: OdomPoint[]): number {
  let total = 0;
  for (let i = 1; i < points.length; i++) total += dist(points[i - 1]!, points[i]!);
  return total;
}
