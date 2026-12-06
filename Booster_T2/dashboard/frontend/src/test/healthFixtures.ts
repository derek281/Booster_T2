/**
 * Health variants for page tests, derived from the backend's real
 * /api/health body (health_mock.json, mock mode). Each variant changes only
 * the fields it is about.
 */
import healthJson from "@/test/fixtures/health_mock.json";
import type { HealthResponse } from "@/types/api";
import type { CommandKind, CommandPermission, RobotHealthSnapshot, RobotIssue, RobotRuntimeSnapshot } from "@/types/health";

export const HEALTH = healthJson as HealthResponse;

type RobotPatch = Partial<Omit<RobotHealthSnapshot, "runtime">> & { runtime?: Partial<RobotRuntimeSnapshot> };

export function robotEntry(robotId: string, patch: RobotPatch = {}): RobotHealthSnapshot {
  const base = structuredClone(HEALTH.robots.find((r) => r.robot_id === robotId)!);
  const { runtime, ...rest } = patch;
  return { ...base, ...rest, runtime: { ...base.runtime, ...runtime } };
}

/** A whole /api/health body with `active` selected and the given robot patched. */
export function healthWith(active: string, patches: Record<string, RobotPatch> = {}): HealthResponse {
  return {
    ...structuredClone(HEALTH),
    active_robot_id: active as HealthResponse["active_robot_id"],
    robots: HEALTH.robots.map((r) => ({ ...robotEntry(r.robot_id, patches[r.robot_id]), selected: r.robot_id === active })),
  };
}

export const issue = (code: string, severity: RobotIssue["severity"], message: string, subsystem = "robot"): RobotIssue => ({
  code,
  severity,
  message,
  subsystem,
  retryable: false,
  timestamp: 0,
});

/** Booster in ROS mode (dry run), with its hops; telemetry as given. */
export function boosterRos(runtime: Partial<RobotRuntimeSnapshot> = {}, patch: RobotPatch = {}): RobotPatch {
  return {
    ...patch,
    runtime: {
      data_source: "ROS",
      execution_mode: "DRY_RUN",
      transport_initialized: true,
      hops: [
        { key: "ros", label: "ROS 2", state: "CONNECTED", detail: "Bridge and teleop nodes found" },
        { key: "robot", label: "Robot", state: "CONNECTED", detail: "Robot topics live" },
      ],
      ...runtime,
    },
  };
}

/**
 * The backend's per-kind permissions (Stage 21) with ``kinds`` refused for ``reason``;
 * the others allowed. Tests state what the backend decided; the UI must follow it.
 */
export function refused(kinds: CommandKind[], reason: string, message: string): CommandPermission[] {
  return (["movement", "stop", "software"] as const).map((kind) =>
    kinds.includes(kind)
      ? { kind, allowed: false, code: "RUNTIME_UNAVAILABLE", reason, message }
      : { kind, allowed: true, code: null, reason: null, message: null },
  );
}
