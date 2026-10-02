import { useCallback } from "react";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot, Freshness } from "@/types/api";
import { frozenReason } from "@/utils/status";
import { useNow } from "./useNow";

export interface DataAge {
  received: boolean;
  /** Age now, extrapolated locally between snapshots. */
  ageMs: number | null;
  stale: boolean;
}

export interface LiveView {
  snapshot: DashboardSnapshot | null;
  /** Non-null when values on screen are not live (link lost / delayed). */
  frozen: string | null;
  snapshotAgeMs: number | null;
  ageOf: (freshness: Freshness) => DataAge;
}

/**
 * Latest snapshot plus everything needed to avoid presenting old data as
 * live. Ages keep counting between snapshots using the browser's monotonic
 * clock (no dependence on server/browser clock agreement).
 */
export function useLiveView(): LiveView {
  const now = useNow(250);
  const snapshot = useTelemetryStore((s) => s.snapshot);
  const receivedAt = useTelemetryStore((s) => s.snapshotReceivedAt);
  const socket = useTelemetryStore((s) => s.connection.socket);

  const snapshotAgeMs = receivedAt === null ? null : Math.max(0, now - receivedAt);
  const frozen = frozenReason(socket, snapshotAgeMs);

  const ageOf = useCallback(
    (f: Freshness): DataAge => {
      if (!f.received || f.age_ms === null) return { received: false, ageMs: null, stale: true };
      const ageMs = f.age_ms + (snapshotAgeMs ?? 0);
      return { received: true, ageMs, stale: f.stale || ageMs > f.stale_after_ms || frozen !== null };
    },
    [snapshotAgeMs, frozen],
  );

  return { snapshot, frozen, snapshotAgeMs, ageOf };
}
