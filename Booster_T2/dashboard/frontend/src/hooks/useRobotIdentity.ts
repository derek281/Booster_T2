import { useMemo } from "react";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardConfig } from "@/types/api";
import type { RobotId } from "@/types/robots";
import { robotNameLookup, validateRobotIdentity, type RobotIdentityCheck } from "@/utils/robotIdentity";

/** Active robot id from the one active-robot store (Stage 04). */
export function useActiveRobotId(): RobotId | null {
  return useRobotStore((s) => s.active?.id ?? null);
}

/** Identity check of a payload's robot_id against the active robot. */
export function useRobotIdentity(payloadRobotId: unknown): RobotIdentityCheck {
  const active = useActiveRobotId();
  const robots = useRobotStore((s) => s.robots);
  return useMemo(
    () => validateRobotIdentity(active, payloadRobotId, robotNameLookup(robots)),
    [active, payloadRobotId, robots],
  );
}

/**
 * Backend config whose robot-specific part belongs to the active robot, or
 * null. Global settings (version, mode, network, ...) can use the raw config.
 */
export function useRobotConfig(): DashboardConfig | null {
  const config = useTelemetryStore((s) => s.config);
  const identity = useRobotIdentity(config ? config.feed_robot_id : undefined);
  return config && identity.state === "MATCH" ? config : null;
}
