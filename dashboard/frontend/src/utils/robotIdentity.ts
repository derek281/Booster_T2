/**
 * Robot identity validation (Stage 05.04): the one rule every page uses
 * before rendering robot-specific data.
 *
 *   payload.robot_id  = robot that PRODUCED the data (set by the backend)
 *   activeRobotId     = robot the user selected (useRobotStore)
 *
 * Robot data renders only on MATCH. Nothing here rewrites a payload's
 * robot_id, changes the active robot, or accepts a missing identity.
 */
import type { RobotDescriptor, RobotId } from "@/types/robots";

export type RobotIdentityState = "MATCH" | "MISMATCH" | "MISSING_IDENTITY" | "NO_ACTIVE_ROBOT";

export interface RobotIdentityCheck {
  state: RobotIdentityState;
  activeRobotId: RobotId | null;
  /** The payload's claimed producer, if it had a usable one. */
  payloadRobotId: string | null;
  /** Why the data must not be shown; null on MATCH. */
  reason: string | null;
}

type NameLookup = (id: string) => string;
const plainName: NameLookup = (id) => id;

export function validateRobotIdentity(
  activeRobotId: RobotId | null | undefined,
  payloadRobotId: unknown,
  nameOf: NameLookup = plainName,
): RobotIdentityCheck {
  const active = activeRobotId ?? null;
  const payload = typeof payloadRobotId === "string" && payloadRobotId.length > 0 ? payloadRobotId : null;
  if (active === null) {
    return { state: "NO_ACTIVE_ROBOT", activeRobotId: null, payloadRobotId: payload, reason: "No active robot: robot data is not shown" };
  }
  if (payload === null) {
    return {
      state: "MISSING_IDENTITY",
      activeRobotId: active,
      payloadRobotId: null,
      reason: "Robot data without a robot identity was rejected",
    };
  }
  if (payload !== active) {
    return {
      state: "MISMATCH",
      activeRobotId: active,
      payloadRobotId: payload,
      reason: `Data belongs to ${nameOf(payload)}, not the active robot ${nameOf(active)}: not shown`,
    };
  }
  return { state: "MATCH", activeRobotId: active, payloadRobotId: payload, reason: null };
}

/** The payload if it belongs to the active robot, otherwise null. Never relabels. */
export function scopedToActiveRobot<T extends { robot_id?: unknown }>(
  activeRobotId: RobotId | null | undefined,
  payload: T | null | undefined,
): T | null {
  if (!payload) return null;
  return validateRobotIdentity(activeRobotId, payload.robot_id).state === "MATCH" ? payload : null;
}

/** Display-name lookup from the registry list (falls back to the id). */
export function robotNameLookup(robots: readonly RobotDescriptor[]): NameLookup {
  return (id) => robots.find((r) => r.id === id)?.name ?? id;
}
