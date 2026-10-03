/**
 * Teleop availability for display (Stage 13). Pure mapping of the active
 * robot's Stage 10/11 health; the backend decides whether commands are
 * accepted (`runtime.commands_enabled`), this only words it for the page.
 */
import type { RobotHealthSnapshot } from "@/types/health";
import type { Tone } from "./status";

export type TeleopAvailabilityState =
  | "AVAILABLE"
  | "COMMANDS_DISABLED"
  | "RUNTIME_UNAVAILABLE"
  | "OFFLINE"
  | "CONNECTING"
  | "RECONNECTING"
  | "DEGRADED"
  | "STALE"
  | "ERROR"
  | "UNSUPPORTED"
  | "INTEGRATION_PENDING"
  | "TEST_LATER"
  | "UNKNOWN";

export interface TeleopAvailability {
  state: TeleopAvailabilityState;
  label: string;
  tone: Tone;
  /** One line for the operator: why, or what works. */
  reason: string;
  /** The active robot has a dashboard teleop path (keyboard input may reach it). */
  hasPath: boolean;
  /** The backend accepts motion commands now. */
  canDrive: boolean;
  /** The backend accepts STOP now (whenever it accepts motion, and while connecting). */
  stopAccepted: boolean;
}

const LOOK: Record<TeleopAvailabilityState, { label: string; tone: Tone }> = {
  AVAILABLE: { label: "Available", tone: "ok" },
  COMMANDS_DISABLED: { label: "Commands disabled", tone: "warn" },
  RUNTIME_UNAVAILABLE: { label: "Runtime unavailable", tone: "neutral" },
  OFFLINE: { label: "Offline", tone: "neutral" },
  CONNECTING: { label: "Connecting", tone: "info" },
  RECONNECTING: { label: "Reconnecting", tone: "warn" },
  DEGRADED: { label: "Degraded", tone: "warn" },
  STALE: { label: "Stale", tone: "stale" },
  ERROR: { label: "Error", tone: "error" },
  UNSUPPORTED: { label: "Unsupported", tone: "neutral" },
  INTEGRATION_PENDING: { label: "Integration pending", tone: "pending" },
  TEST_LATER: { label: "Test later", tone: "info" },
  UNKNOWN: { label: "Unknown", tone: "neutral" },
};

function make(
  state: TeleopAvailabilityState,
  reason: string,
  flags: { hasPath: boolean; canDrive: boolean; stopAccepted: boolean },
): TeleopAvailability {
  return { state, ...LOOK[state], reason, ...flags };
}

const NONE = { hasPath: false, canDrive: false, stopAccepted: false };

export function teleopAvailability(health: RobotHealthSnapshot | null, stale: string | null): TeleopAvailability {
  if (!health) return make("UNKNOWN", stale ?? "Waiting for the robot status", NONE);
  const cap = health.capabilities.find((c) => c.key === "teleop");
  const name = health.name;
  if (!cap || cap.support === "unsupported") return make("UNSUPPORTED", `${name} does not support teleop`, NONE);
  if (cap.support === "integration_pending") {
    return make("INTEGRATION_PENDING", `${name}: teleop integration is pending. The dashboard has no command path for this robot yet.`, NONE);
  }
  if (cap.support === "test_later") return make("TEST_LATER", `${name}: teleop is implemented but not hardware-tested`, NONE);

  const r = health.runtime;
  const hasPath = cap.available === true;
  const running = r.runtime_state === "RUNNING";
  if (!hasPath) {
    return make(running ? "COMMANDS_DISABLED" : "RUNTIME_UNAVAILABLE", cap.detail, NONE);
  }
  const stopAccepted = running;
  if (stale) return make("UNKNOWN", `${stale}: commands are not sent until the status is current`, { hasPath, canDrive: false, stopAccepted });
  if (!running) {
    return make("RUNTIME_UNAVAILABLE", r.command_block_reason ?? `The ${name} runtime is ${r.runtime_state.toLowerCase()}`, {
      hasPath,
      canDrive: false,
      stopAccepted: false,
    });
  }
  const canDrive = r.commands_enabled;
  // Stage 10 guard: with the runtime running, only CONNECTING / RECONNECTING
  // refuse motion while still accepting STOP; any other block refuses STOP too.
  const flags = {
    hasPath,
    canDrive,
    stopAccepted: canDrive || r.connection_state === "CONNECTING" || r.connection_state === "RECONNECTING",
  };
  const commands = canDrive
    ? r.execution_mode === "MOCK"
      ? "commands go to the mock feed"
      : "commands are validated only (dry run)"
    : (r.command_block_reason ?? "commands are not accepted now");
  const conn = r.connection_state;
  if (conn !== "CONNECTED") return make(conn, `${health.detail}; ${commands}`, flags);
  if (!canDrive) return make("COMMANDS_DISABLED", commands, flags);
  return make("AVAILABLE", `${name} accepts teleop requests; ${commands}`, flags);
}

export interface ExecutionBadge {
  key: string;
  label: string;
  tone: Tone;
  title: string;
}

/** MOCK / DRY RUN / TEST LATER / PHYSICAL DISABLED, from the backend's execution facts. */
export function executionBadges(health: RobotHealthSnapshot | null): ExecutionBadge[] {
  if (!health) return [];
  const r = health.runtime;
  const badges: ExecutionBadge[] = [];
  if (r.execution_mode === "MOCK") {
    badges.push({ key: "mock", label: "MOCK", tone: "mock", title: "Teleop is handled by the backend mock feed; no robot moves" });
  } else if (r.execution_mode === "DRY_RUN") {
    badges.push({ key: "dry", label: "DRY RUN", tone: "dryrun", title: "Requests are validated by the robot's teleop path; nothing executes physically" });
  }
  if (health.capabilities.find((c) => c.key === "teleop")?.support === "test_later") {
    badges.push({ key: "later", label: "TEST LATER", tone: "info", title: "Implemented, not hardware-tested" });
  }
  if (!r.physical_commands_enabled) {
    badges.push({ key: "physical", label: "PHYSICAL DISABLED", tone: "neutral", title: "Physical execution is disabled for this robot" });
  }
  return badges;
}

export type DeadmanState = "ACTIVE" | "INACTIVE" | "REQUIRED" | "DISABLED" | "UNAVAILABLE";

export interface DeadmanView {
  state: DeadmanState;
  label: string;
  tone: Tone;
  detail: string;
}

/** Deadman as the operator holds it (Z), plus what the robot's teleop path last reported. */
export function deadmanView(args: {
  hasPath: boolean;
  held: boolean;
  stopLatched: boolean;
  blockReason: string | null;
  reported: boolean | null;
}): DeadmanView {
  const reported = args.reported === null ? "not reported" : args.reported ? "ON" : "OFF";
  if (!args.hasPath) return { state: "UNAVAILABLE", label: "Unavailable", tone: "neutral", detail: "No teleop path for the active robot" };
  if (args.stopLatched) {
    return { state: "REQUIRED", label: "Required", tone: "warn", detail: "STOP latched: release keys and press Z again to resume" };
  }
  if (args.blockReason) return { state: "DISABLED", label: "Disabled", tone: "neutral", detail: args.blockReason };
  if (args.held) return { state: "ACTIVE", label: "Active", tone: "ok", detail: `Z held · teleop path reports ${reported}` };
  return { state: "INACTIVE", label: "Inactive", tone: "neutral", detail: `Hold Z to enable motion · teleop path reports ${reported}` };
}
