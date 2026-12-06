/**
 * Teleop availability for display (Stage 13). Pure mapping of the active
 * robot's Stage 10/11 health (`capabilityAvailability`, shared with Motions
 * since Stage 15); the backend decides whether commands are accepted
 * (`runtime.commands_enabled`), this only words it for the page and adds
 * the teleop facts: whether motion and STOP are accepted.
 */
import type { RobotHealthSnapshot } from "@/types/health";
import { capabilityAvailability, type AvailabilityState, type CapabilityAvailability, type CapabilityWording } from "./capabilityAvailability";

export { executionBadges, type ExecutionBadge } from "./capabilityAvailability";

export type TeleopAvailabilityState = AvailabilityState;

export interface TeleopAvailability extends CapabilityAvailability {
  /** The backend accepts motion commands now. */
  canDrive: boolean;
  /** The backend accepts STOP now (whenever it accepts motion, and while connecting). */
  stopAccepted: boolean;
}

export const TELEOP_WORDING: CapabilityWording = {
  key: "teleop",
  kind: "movement",
  name: "teleop",
  requests: "teleop requests",
  accepted: (mode) => (mode === "MOCK" ? "commands go to the mock feed" : mode === "PHYSICAL" ? "commands go to the ROS teleop core for SDK execution" : "commands are validated only (dry run)"),
};

export function teleopAvailability(health: RobotHealthSnapshot | null, stale: string | null): TeleopAvailability {
  const base = capabilityAvailability(health, stale, TELEOP_WORDING);
  const r = health?.runtime;
  const running = r?.runtime_state === "RUNNING";
  // Stage 10 guard: with the runtime running, only CONNECTING / RECONNECTING
  // refuse motion while still accepting STOP; any other block refuses STOP too.
  // A stale status shows nothing as drivable but keeps STOP while running.
  // STOP has its own row in the backend policy (Stage 21); before Stage 21 data: the Stage 10 rule.
  const stop = r?.command_permissions?.find((p) => p.kind === "stop");
  const connecting = r?.connection_state === "CONNECTING" || r?.connection_state === "RECONNECTING";
  const stopAccepted = base.hasPath && running && (stop ? stop.allowed : stale !== null || base.canCommand || connecting);
  return { ...base, canDrive: base.canCommand, stopAccepted };
}
