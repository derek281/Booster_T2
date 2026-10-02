/**
 * Rolling history of the teleop core's accepted command for the Live
 * Telemetry charts. Built only from received snapshots; a sample whose
 * teleop data is stale or missing is stored as null so charts show a gap
 * instead of a fabricated line.
 */
import type { DashboardSnapshot } from "@/types/api";

export const HISTORY_WINDOW_MS = 12_000;

export interface TelemetrySample {
  /** performance.now() when the snapshot arrived. */
  t: number;
  vx: number | null;
  vy: number | null;
  vyaw: number | null;
}

export function sampleFromSnapshot(snapshot: DashboardSnapshot, t: number): TelemetrySample {
  const { teleop } = snapshot;
  const live = teleop.freshness.received && !teleop.freshness.stale && teleop.command !== null;
  return {
    t,
    vx: live ? teleop.command!.vx : null,
    vy: live ? teleop.command!.vy : null,
    vyaw: live ? teleop.command!.vyaw : null,
  };
}

export function appendSample(history: TelemetrySample[], sample: TelemetrySample): TelemetrySample[] {
  const cutoff = sample.t - HISTORY_WINDOW_MS;
  const kept = history.filter((s) => s.t >= cutoff);
  kept.push(sample);
  return kept;
}
