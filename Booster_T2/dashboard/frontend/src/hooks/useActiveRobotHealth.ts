import { useNow } from "@/hooks/useNow";
import { healthStaleReason, robotHealth, useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import type { RobotHealthSnapshot } from "@/types/health";
import type { RobotDescriptor } from "@/types/robots";

export interface ActiveRobotHealth {
  /** The selected robot (robot store), null until the registry is loaded. */
  robot: RobotDescriptor | null;
  /** Its Stage 11 health from the shared store, null before the first read. */
  health: RobotHealthSnapshot | null;
  /** Why the health shown is not current (delayed, failed), or null. */
  stale: string | null;
  /** Last health read error, if any. */
  error: string | null;
  /** performance.now() of the last successful health read. */
  receivedAt: number | null;
  /** performance.now(), refreshed every second. */
  now: number;
}

/**
 * The active robot plus its health, from the two shared stores. No request of
 * its own: the App-level poller fills the health store (Stage 11).
 */
export function useActiveRobotHealth(): ActiveRobotHealth {
  const now = useNow(1000);
  const robot = useRobotStore((s) => s.active);
  const all = useHealthStore((s) => s.health);
  const receivedAt = useHealthStore((s) => s.receivedAt);
  const error = useHealthStore((s) => s.error);
  return {
    robot,
    health: robotHealth(all, robot?.id),
    stale: healthStaleReason(receivedAt, now, error),
    error,
    receivedAt,
    now,
  };
}
