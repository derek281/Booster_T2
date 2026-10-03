/**
 * How a sensor group or source is shown (Stage 23), free of React.
 *
 * Freshness is the backend's Stage 11 `Freshness` of the group's source; between
 * two reads the age keeps counting locally, so a value that outlives its stale
 * threshold reads Stale even before the next response (no second timer policy:
 * the threshold is the source's own `stale_after_ms`).
 */
import type { Freshness } from "@/types/api";
import type { CapabilitySupport } from "@/types/robots";
import type { SensorOrigin, SensorState } from "@/types/sensors";
import { formatAge } from "./format";
import type { Tone } from "./status";

export interface SensorAge {
  received: boolean;
  ageMs: number | null;
  stale: boolean;
}

/** Age now: the reported age plus the time since the response arrived. */
export function sensorAge(f: Freshness | null, sinceResponseMs: number | null, frozen: boolean): SensorAge | null {
  if (!f) return null;
  if (!f.received || f.age_ms === null) return { received: false, ageMs: null, stale: true };
  const ageMs = f.age_ms + (sinceResponseMs ?? 0);
  // stale_after_ms 0 marks an event source (published on change): never stale by age.
  const overdue = f.stale_after_ms > 0 && ageMs > f.stale_after_ms;
  return { received: true, ageMs, stale: f.stale || overdue || frozen };
}

export const SENSOR_STATE_LABEL: Record<SensorState, string> = {
  LIVE: "Live",
  STALE: "Stale",
  NO_DATA: "No data",
  ERROR: "Error",
  UNAVAILABLE: "Not available",
  NOT_REPORTED: "Not reported",
  INTEGRATION_PENDING: "Integration pending",
  UNSUPPORTED: "Not supported",
};

const TONE: Record<SensorState, Tone> = {
  LIVE: "ok",
  STALE: "stale",
  NO_DATA: "neutral",
  ERROR: "error",
  UNAVAILABLE: "neutral",
  NOT_REPORTED: "neutral",
  INTEGRATION_PENDING: "pending",
  UNSUPPORTED: "neutral",
};

export interface SensorItem {
  label: string;
  state: SensorState;
  origin: SensorOrigin;
  source: string | null;
  freshness: Freshness | null;
  /** Group reason / robot sensor detail. */
  reason?: string;
  detail?: string;
}

export interface SensorHealth {
  /** Effective state: LIVE turns STALE once the data outlives its threshold. */
  state: SensorState;
  tone: Tone;
  label: string;
  /** True only for fresh, unpaused data. */
  live: boolean;
  detail: string;
}

export interface HealthOptions {
  paused: boolean;
  capability: CapabilitySupport | null;
}

export function sensorHealth(item: SensorItem, age: SensorAge | null, { paused, capability }: HealthOptions): SensorHealth {
  const name = item.source ?? item.label;
  const why = item.reason || item.detail || "";
  let state = item.state;
  if (state === "LIVE" && age?.stale) state = "STALE";
  const hasData = state === "LIVE" || state === "STALE";
  if (paused && hasData) {
    return { state, tone: "neutral", label: "Paused", live: false, detail: `${name}: auto refresh is off` };
  }
  if (state === "LIVE") {
    const mock = item.origin === "MOCK";
    return {
      state,
      tone: mock ? "mock" : "ok",
      label: mock ? "Mock" : "Live",
      live: true,
      detail: `${name}${age?.ageMs != null ? `, ${formatAge(age.ageMs)} ago` : ""}${mock ? " (simulated)" : ""}`,
    };
  }
  if (state === "STALE") {
    const ago = age?.ageMs != null ? `last update ${formatAge(age.ageMs)} ago` : "stale";
    return { state, tone: TONE.STALE, label: SENSOR_STATE_LABEL.STALE, live: false, detail: `${name}: ${ago}` };
  }
  // Implemented without hardware: say so wherever the robot gives no data yet.
  const later = capability === "test_later" && state === "UNAVAILABLE" ? " · hardware test later" : "";
  return { state, tone: TONE[state], label: SENSOR_STATE_LABEL[state], live: false, detail: `${why || SENSOR_STATE_LABEL[state]}${later}` };
}
