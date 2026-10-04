/**
 * Deterministic replay timeline (Stage 29): a pure state machine driven by an
 * injected clock (`now`, milliseconds). Playback speed changes how fast the
 * position moves through the recording on screen; it touches no robot.
 *
 * Positions are offsets from the session start in nanoseconds (exact numbers).
 */
export type TimelineStatus = "STOPPED" | "PLAYING" | "PAUSED" | "SEEKING" | "ENDED" | "ERROR";
export const RATES = [0.25, 0.5, 1, 2, 4] as const;
export type Rate = (typeof RATES)[number];

export interface Timeline {
  status: TimelineStatus;
  durationNs: number;
  positionNs: number;
  rate: Rate;
  /** While PLAYING: wall time and position the motion is measured from. */
  anchor: { wallMs: number; positionNs: number } | null;
  /** While SEEKING: whether playback resumes after the seek settles. */
  resume: boolean;
  error: string | null;
}

export const idleTimeline = (durationNs = 0): Timeline => ({
  status: "STOPPED",
  durationNs: Math.max(0, durationNs),
  positionNs: 0,
  rate: 1,
  anchor: null,
  resume: false,
  error: null,
});

const clamp = (t: Timeline, ns: number) => Math.min(Math.max(0, ns), t.durationNs);

/** The position at `now` (no state change). */
export function positionAt(t: Timeline, now: number): number {
  if (t.status !== "PLAYING" || !t.anchor) return t.positionNs;
  return clamp(t, t.anchor.positionNs + (now - t.anchor.wallMs) * 1e6 * t.rate);
}

export function play(t: Timeline, now: number): Timeline {
  if (t.status === "ERROR" || t.durationNs <= 0) return t;
  const from = t.status === "ENDED" ? 0 : t.positionNs;
  return { ...t, status: "PLAYING", positionNs: from, anchor: { wallMs: now, positionNs: from }, resume: false };
}

export function pause(t: Timeline, now: number): Timeline {
  if (t.status !== "PLAYING") return t;
  return { ...t, status: "PAUSED", positionNs: positionAt(t, now), anchor: null };
}

export function stop(t: Timeline): Timeline {
  if (t.status === "ERROR") return t;
  return { ...t, status: "STOPPED", positionNs: 0, anchor: null, resume: false };
}

/** Jump to a position; the replay state is reloaded there before playback resumes (`settle`). */
export function seek(t: Timeline, positionNs: number): Timeline {
  if (t.status === "ERROR") return t;
  const resume = t.status === "PLAYING" || (t.status === "SEEKING" && t.resume);
  return { ...t, status: "SEEKING", positionNs: clamp(t, positionNs), anchor: null, resume };
}

/** The state at the seek position has arrived. */
export function settle(t: Timeline, now: number): Timeline {
  if (t.status !== "SEEKING") return t;
  if (t.positionNs >= t.durationNs) return { ...t, status: "ENDED", resume: false };
  return t.resume
    ? { ...t, status: "PLAYING", anchor: { wallMs: now, positionNs: t.positionNs }, resume: false }
    : { ...t, status: "PAUSED", resume: false };
}

export function setRate(t: Timeline, rate: Rate, now: number): Timeline {
  if (t.status !== "PLAYING") return { ...t, rate };
  const at = positionAt(t, now);
  return { ...t, rate, positionNs: at, anchor: { wallMs: now, positionNs: at } };
}

/** Advance a playing timeline to `now`; it ends at the session's end. */
export function tick(t: Timeline, now: number): Timeline {
  if (t.status !== "PLAYING") return t;
  const at = positionAt(t, now);
  if (at >= t.durationNs) return { ...t, status: "ENDED", positionNs: t.durationNs, anchor: null };
  return { ...t, positionNs: at };
}

export function fail(t: Timeline, error: string): Timeline {
  return { ...t, status: "ERROR", anchor: null, error };
}
