import { describe, expect, it } from "vitest";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import type { DashboardSnapshot } from "@/types/api";
import { appendSample, HISTORY_WINDOW_MS, sampleFromSnapshot } from "./telemetryHistory";

describe("telemetry history", () => {
  it("records live teleop commands", () => {
    const s = sampleFromSnapshot(mockSnapshot as DashboardSnapshot, 1000);
    expect(s.vx).not.toBeNull();
  });

  it("records a gap (null), never a value, when teleop data is missing", () => {
    const s = sampleFromSnapshot(rosNoData as DashboardSnapshot, 1000);
    expect([s.vx, s.vy, s.vyaw]).toEqual([null, null, null]);
  });

  it("records a gap when teleop data is stale", () => {
    const stale = structuredClone(mockSnapshot) as DashboardSnapshot;
    stale.teleop.freshness.stale = true;
    expect(sampleFromSnapshot(stale, 0).vx).toBeNull();
  });

  it("keeps only the rolling window", () => {
    let h = appendSample([], { t: 0, vx: 0, vy: 0, vyaw: 0 });
    h = appendSample(h, { t: HISTORY_WINDOW_MS + 1, vx: 0.1, vy: 0, vyaw: 0 });
    expect(h).toHaveLength(1);
    expect(h[0]!.vx).toBe(0.1);
  });
});
