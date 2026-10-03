import { useRef } from "react";
import type { DashboardSnapshot, RobotTopicKey } from "@/types/api";
import { formatAge } from "@/utils/format";
import type { Tone } from "@/utils/status";
import { useLiveView, type LiveView } from "./useLiveView";

export interface TopicHealth {
  tone: Tone;
  /** Short status text for panel headers: OK / Stale / No data / Paused. */
  label: string;
  live: boolean;
  detail: string;
}

export interface SensorView {
  live: LiveView;
  /** The snapshot on screen: the latest one, or the one held while paused. */
  snap: DashboardSnapshot | null;
  paused: boolean;
  /** Browser time when the held snapshot was taken (paused only). */
  heldAt: number | null;
  topic: (key: RobotTopicKey) => TopicHealth;
}

/**
 * Sensor page data with Auto Refresh. While paused the page keeps showing
 * the snapshot from the moment of pausing, and every status reads "Paused"
 * so held values are never presented as live.
 */
export function useSensorView(autoRefresh: boolean): SensorView {
  const live = useLiveView();
  const held = useRef<{ snap: DashboardSnapshot | null; at: number; robot: string | null } | null>(null);
  const robot = live.identity.activeRobotId;
  // Held values belong to the robot that was active when paused: drop them on a switch.
  if (autoRefresh || (held.current && held.current.robot !== robot)) held.current = null;
  if (!autoRefresh) held.current ??= { snap: live.snapshot, at: Date.now(), robot };

  const snap = held.current ? held.current.snap : live.snapshot;
  const paused = held.current !== null;

  const topic = (key: RobotTopicKey): TopicHealth => {
    const t = live.snapshot?.robot_state.topics.find((x) => x.key === key);
    const name = t?.topic ?? key;
    if (paused) return { tone: "neutral", label: "Paused", live: false, detail: `${name}: auto refresh is off` };
    if (!t) return { tone: "neutral", label: "No data", live: false, detail: `${name}: not reported` };
    if (t.error) return { tone: "error", label: "Error", live: false, detail: `${name}: ${t.error}` };
    const age = live.ageOf(t.freshness);
    if (!age.received) return { tone: "neutral", label: "No data", live: false, detail: `${name}: nothing received` };
    // Event topics (stale_after_ms 0) publish on change only: received = current.
    const stale = t.freshness.stale_after_ms === 0 ? live.frozen !== null : age.stale;
    if (stale) return { tone: "warn", label: "Stale", live: false, detail: `${name}: last update ${formatAge(age.ageMs)} ago` };
    const rate = t.rate_hz ? ` at ${t.rate_hz.toFixed(0)} Hz` : "";
    return { tone: "ok", label: "OK", live: true, detail: `${name}${rate}, ${formatAge(age.ageMs)} ago` };
  };

  return { live, snap, paused, heldAt: held.current?.at ?? null, topic };
}
