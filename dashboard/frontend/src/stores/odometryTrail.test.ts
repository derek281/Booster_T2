import { describe, expect, it } from "vitest";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import type { DashboardSnapshot } from "@/types/api";
import { appendOdom, emptyTrail, MIN_STEP_M, odomPointFromSnapshot, odomSpeed, trailLength, type OdomPoint } from "./odometryTrail";

const p = (t: number, x: number, y = 0, theta = 0): OdomPoint => ({ t, x, y, theta });

function snapWith(stale: boolean, x: number | null): DashboardSnapshot {
  const s = structuredClone(mockSnapshot) as DashboardSnapshot;
  s.robot_state.odometry = { x, y: 0, theta: 0 };
  const topic = s.robot_state.topics.find((t) => t.key === "odometer")!;
  topic.freshness = { ...topic.freshness, received: true, stale };
  return s;
}

describe("odometry trail", () => {
  it("records only fresh, complete odometry", () => {
    expect(odomPointFromSnapshot(snapWith(false, 1.5), 10)).toEqual(p(10, 1.5));
    expect(odomPointFromSnapshot(snapWith(true, 1.5), 10)).toBeNull();
    expect(odomPointFromSnapshot(snapWith(false, null), 10)).toBeNull();
  });

  it("thins points closer than the minimum step but keeps the latest heading", () => {
    let trail = appendOdom(emptyTrail, p(0, 0));
    trail = appendOdom(trail, p(100, MIN_STEP_M / 2, 0, 1.2));
    expect(trail.points).toHaveLength(1);
    expect(trail.points[0]!.theta).toBe(1.2);
    trail = appendOdom(trail, p(200, 0.5));
    expect(trail.points).toHaveLength(2);
    expect(trailLength(trail.points)).toBeCloseTo(0.5);
  });

  it("restarts on an odometry reset jump", () => {
    let trail = appendOdom(appendOdom(emptyTrail, p(0, 0)), p(100, 0.5));
    trail = appendOdom(trail, p(200, 10));
    expect(trail.points).toEqual([p(200, 10)]);
  });

  it("derives speed over the last second and none from one sample", () => {
    expect(odomSpeed(appendOdom(emptyTrail, p(0, 0)))).toBeNull();
    let trail = emptyTrail;
    for (let i = 0; i <= 10; i++) trail = appendOdom(trail, p(i * 100, i * 0.03));
    expect(odomSpeed(trail)).toBeCloseTo(0.3);
    expect(appendOdom(trail, null)).toBe(trail);
  });
});
