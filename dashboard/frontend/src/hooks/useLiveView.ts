import { useCallback } from "react";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot, Freshness } from "@/types/api";
import type { RobotIdentityCheck } from "@/utils/robotIdentity";
import { frozenReason } from "@/utils/status";
import { useRobotIdentity } from "./useRobotIdentity";
import { useNow } from "./useNow";

export interface DataAge {
  received: boolean;
  /** Age now, extrapolated locally between snapshots. */
  ageMs: number | null;
  stale: boolean;
}

export interface LiveView {
  /** Latest snapshot, only when it belongs to the active robot (Stage 05). */
  snapshot: DashboardSnapshot | null;
  /** Non-null when values on screen are not live (link lost / delayed / other robot). */
  frozen: string | null;
  /** Identity of the latest snapshot against the active robot. */
  identity: RobotIdentityCheck;
  snapshotAgeMs: number | null;
  ageOf: (freshness: Freshness) => DataAge;
}

/**
 * Latest snapshot plus everything needed to avoid presenting old data as
 * live. Ages keep counting between snapshots using the browser's monotonic
 * clock (no dependence on server/browser clock agreement).
 *
 * Robot identity gate (Stage 05): the snapshot is handed to pages only when
 * its robot_id matches the active robot. Otherwise pages get no snapshot and
 * `frozen` says why, so another robot's data never shows as the active one.
 */
export function useLiveView(): LiveView {
  const now = useNow(250);
  const raw = useTelemetryStore((s) => s.snapshot);
  const receivedAt = useTelemetryStore((s) => s.snapshotReceivedAt);
  const socket = useTelemetryStore((s) => s.connection.socket);
  const identity = useRobotIdentity(raw ? raw.robot_id : undefined);
  const snapshot = identity.state === "MATCH" ? raw : null;

  const snapshotAgeMs = receivedAt === null ? null : Math.max(0, now - receivedAt);
  const frozen = raw && identity.reason ? identity.reason : frozenReason(socket, snapshotAgeMs);

  const ageOf = useCallback(
    (f: Freshness): DataAge => {
      if (!f.received || f.age_ms === null) return { received: false, ageMs: null, stale: true };
      const ageMs = f.age_ms + (snapshotAgeMs ?? 0);
      return { received: true, ageMs, stale: f.stale || ageMs > f.stale_after_ms || frozen !== null };
    },
    [snapshotAgeMs, frozen],
  );

  return { snapshot, frozen, identity, snapshotAgeMs, ageOf };
}
