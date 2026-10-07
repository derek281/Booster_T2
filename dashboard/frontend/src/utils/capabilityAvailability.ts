/**
 * Availability of one command capability (teleop, motions) for display.
 * Pure mapping of the active robot's Stage 10/11 health: the capability's
 * support and path come from `health.capabilities`, whether commands are
 * accepted now from `runtime.commands_enabled` (the backend's guard). Stage 13
 * introduced it for Teleop; Stage 15 shares it with Motions.
 */
import type { ExecutionMode } from "@/types/common";
import { commandPermission, type CommandKind, type RobotHealthSnapshot } from "@/types/health";
import type { CapabilityKey } from "@/types/robots";
import type { Tone } from "./status";

export type AvailabilityState =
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

export interface CapabilityAvailability {
  state: AvailabilityState;
  label: string;
  tone: Tone;
  /** One line for the operator: why, or what works. */
  reason: string;
  /** The active robot has a dashboard path for this capability. */
  hasPath: boolean;
  /** The backend accepts this capability's commands now. */
  canCommand: boolean;
}

/** How a capability is worded. */
export interface CapabilityWording {
  key: CapabilityKey;
  /** The backend command kind this page sends (Stage 21): teleop "movement", motions "software". */
  kind: CommandKind;
  /** "teleop", "motions": in "does not support …", "… integration is pending". */
  name: string;
  /** "teleop requests", "motion requests". */
  requests: string;
  /** What an accepted command does in this execution mode. */
  accepted: (mode: ExecutionMode | null) => string;
}

const LOOK: Record<AvailabilityState, { label: string; tone: Tone }> = {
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

function make(state: AvailabilityState, reason: string, hasPath: boolean, canCommand: boolean): CapabilityAvailability {
  return { state, ...LOOK[state], reason, hasPath, canCommand };
}

/**
 * Order: no health, capability support (unsupported / integration pending /
 * test later: no path), path missing, stale status, runtime not running,
 * connection not CONNECTED, commands refused, available.
 */
export function capabilityAvailability(
  health: RobotHealthSnapshot | null,
  stale: string | null,
  wording: CapabilityWording,
): CapabilityAvailability {
  if (!health) return make("UNKNOWN", stale ?? "Waiting for the robot status", false, false);
  const cap = health.capabilities.find((c) => c.key === wording.key);
  const name = health.name;
  if (!cap || cap.support === "unsupported") return make("UNSUPPORTED", `${name} does not support ${wording.name}`, false, false);
  if (cap.support === "integration_pending") {
    return make("INTEGRATION_PENDING", `${name}: ${wording.name} integration is pending. The dashboard has no command path for this robot yet.`, false, false);
  }
  // Implemented, not hardware-tested: usable in software when its path exists (Stage 19); the TEST LATER badge says so.
  if (cap.support === "test_later" && cap.available !== true) {
    return make("TEST_LATER", `${name}: ${wording.name} is implemented but not hardware-tested`, false, false);
  }

  const r = health.runtime;
  const running = r.runtime_state === "RUNNING";
  if (cap.available !== true) return make(running ? "COMMANDS_DISABLED" : "RUNTIME_UNAVAILABLE", cap.detail, false, false);
  if (stale) return make("UNKNOWN", `${stale}: commands are not sent until the status is current`, true, false);
  // The backend decides (Stage 21 command policy); nothing here re-derives permission from the link.
  const permission = commandPermission(r, wording.kind);
  if (permission.allowed) {
    const link = running && r.connection_state === "CONNECTED" ? "" : ` (robot ${running ? r.connection_state.toLowerCase() : `runtime ${r.runtime_state.toLowerCase()}`}${wording.kind === "software" ? ": software only" : "; local command path ready"})`;
    return make("AVAILABLE", `${name} accepts ${wording.requests}; ${wording.accepted(r.execution_mode)}${link}`, true, true);
  }
  const why = permission.message ?? "commands are not accepted now";
  if (!running) return make("RUNTIME_UNAVAILABLE", why, true, false);
  if (r.connection_state !== "CONNECTED") return make(r.connection_state, `${health.detail}; ${why}`, true, false);
  return make("COMMANDS_DISABLED", why, true, false);
}

export interface ExecutionBadge {
  key: string;
  label: string;
  tone: Tone;
  title: string;
}

/** MOCK / DRY RUN / TEST LATER / PHYSICAL DISABLED, from the backend's execution facts. */
export function executionBadges(health: RobotHealthSnapshot | null, key: CapabilityKey = "teleop"): ExecutionBadge[] {
  if (!health) return [];
  const r = health.runtime;
  const badges: ExecutionBadge[] = [];
  if (r.execution_mode === "MOCK") {
    badges.push({ key: "mock", label: "MOCK", tone: "mock", title: "The backend serves the mock robot feed; no robot moves" });
  } else if (r.execution_mode === "DRY_RUN") {
    badges.push({ key: "dry", label: "DRY RUN", tone: "dryrun", title: "Requests are validated only; nothing executes physically" });
  }
  if (r.execution_mode === "PHYSICAL") {
    badges.push({ key: "physical", label: "SDK EXECUTION", tone: "warn", title: "Motion requests use the configured SDK hardware path; the robot reports acknowledgement or failure" });
  }
  if (health.capabilities.find((c) => c.key === key)?.support === "test_later") {
    badges.push({ key: "later", label: "TEST LATER", tone: "info", title: "Implemented, not hardware-tested" });
  }
  if (!r.physical_commands_enabled) {
    badges.push({ key: "physical-disabled", label: "PHYSICAL DISABLED", tone: "neutral", title: "Physical execution is disabled for this robot" });
  }
  return badges;
}
