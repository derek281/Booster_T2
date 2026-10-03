/**
 * Single source of truth for how a status string looks.
 * Every badge, card and indicator maps through `toneFor`, so the colour
 * language stays consistent across pages.
 */

export type Tone =
  | "ok" // healthy / available
  | "info" // informational / transitional
  | "warn" // needs attention
  | "error" // fault
  | "stale" // data too old to trust
  | "mock" // simulated data
  | "dryrun" // evaluated but not executed
  | "active" // physical execution, deliberately loud
  | "neutral" // unknown / not configured / idle / unsupported
  | "pending"; // integration pending: the robot has it, the dashboard not yet

const TONES: Record<string, Tone> = {
  // generic
  OK: "ok",
  CONNECTED: "ok",
  AVAILABLE: "ok",
  FRESH: "ok",
  READY: "ok",
  ACTIVE: "ok",
  IDLE: "neutral",
  DEGRADED: "warn",
  RECONNECTING: "warn",
  CONNECTING: "info",
  STARTUP: "info",
  PAUSED: "warn",
  STALE: "stale",
  ERROR: "error",
  CRITICAL: "error",
  // Not connected is not a fault by itself; ERROR stays red.
  OFFLINE: "neutral",
  DISCONNECTED: "error",
  SHUTDOWN: "warn",
  UNKNOWN: "neutral",
  UNAVAILABLE: "neutral",
  NOT_CONFIGURED: "neutral",
  TEST_LATER: "info",
  UNSUPPORTED: "neutral",
  INTEGRATION_PENDING: "pending",
  NO_DATA: "neutral",
  MOCK: "mock",
  // health level (Stage 11) and runtime lifecycle (Stage 10)
  HEALTHY: "ok",
  UNHEALTHY: "error",
  RUNNING: "ok",
  LOADED: "neutral",
  UNLOADED: "neutral",
  LOADING: "info",
  STARTING: "info",
  STOPPING: "info",
  FAILED: "error",
  DISABLED: "neutral",
  // execution / teleop
  DRY_RUN: "dryrun",
  EXEC_REQUESTED: "active",
  // Real physical execution is the loudest state on the dashboard.
  EXECUTING: "error",
  STOP_REQUIRED: "warn",
  // severities
  DEBUG: "neutral",
  INFO: "info",
  WARN: "warn",
};

export function toneFor(state: string | null | undefined): Tone {
  if (!state) return "neutral";
  return TONES[state] ?? "neutral";
}

/** Application state machine states, as shown in the mockup (IDLE = blue). */
export function appStateTone(state: string | null | undefined): Tone {
  switch (state) {
    case "STARTUP":
    case "IDLE":
    case "READY":
      return "info";
    case "ACTIVE":
      return "ok";
    case "PAUSED":
    case "SHUTDOWN":
      return "warn";
    case "ERROR":
      return "error";
    default:
      return toneFor(state);
  }
}

/** Booster RobotMode (SDK robot_shared.hpp). DAMPING: motors limp, may fall. */
export function robotModeTone(mode: string | null | undefined): Tone {
  switch (mode) {
    case "DAMPING":
      return "warn";
    case "PREPARE":
      return "info";
    case "WALKING":
      return "ok";
    case "CUSTOM":
    case "SOCCER":
      return "info";
    default:
      return toneFor(mode);
  }
}

/** Booster FallDownState. */
export function fallTone(state: string | null | undefined): Tone {
  switch (state) {
    case "IS_READY":
      return "ok";
    case "IS_GETTING_UP":
      return "warn";
    case "IS_FALLING":
    case "HAS_FALLEN":
      return "error";
    default:
      return toneFor(state);
  }
}

/** "NOT_CONFIGURED" -> "Not configured", for dot+text status values. */
export function titleLabel(state: string | null | undefined): string {
  if (!state) return "N/A";
  if (state === "UNAVAILABLE") return "N/A";
  if (state === "OK") return "OK";
  if (state === "MOCK") return "Mock";
  const words = state.replace(/_/g, " ").toLowerCase();
  return words.charAt(0).toUpperCase() + words.slice(1);
}

/** "STOP_REQUIRED" -> "STOP REQUIRED". */
export function stateLabel(state: string | null | undefined): string {
  if (!state || state === "UNAVAILABLE") return "N/A";
  if (state === "EXEC_REQUESTED") return "EXEC REQUESTED";
  return state.replace(/_/g, " ");
}

/**
 * Data shown while the browser<->backend link is down or the snapshot is old
 * must not look live. Returns the reason the view is frozen, or null.
 */
export const SNAPSHOT_STALE_MS = 2500;

export function frozenReason(
  socket: string,
  snapshotAgeMs: number | null,
): string | null {
  if (snapshotAgeMs === null) return "No telemetry received yet";
  if (socket !== "CONNECTED") return "Backend link lost: showing last known values";
  if (snapshotAgeMs > SNAPSHOT_STALE_MS) return "Telemetry delayed: showing last known values";
  return null;
}

/** Teleop ACTIVE means real execution and must look different from app ACTIVE. */
export function teleopTone(state: string | null | undefined): Tone {
  return state === "ACTIVE" ? "active" : toneFor(state);
}
