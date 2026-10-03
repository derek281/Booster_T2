import { describe, expect, it } from "vitest";
import live from "@/test/fixtures/navigation_booster_odometry.json";
import stale from "@/test/fixtures/navigation_booster_stale.json";
import unsupported from "@/test/fixtures/navigation_unitree_unsupported.json";
import type { NavigationSnapshot } from "@/types/navigation";
import { poseSample } from "./navigationStore";
import { appendOdom, emptyTrail, MIN_STEP_M, odomSpeed, trailLength, type OdomPoint } from "./odometryTrail";

const p = (t: number, x: number, y = 0, theta = 0): OdomPoint => ({ t, x, y, theta });

describe("odometry trail", () => {
  it("records only live poses (Stage 26 navigation snapshot)", () => {
    expect(poseSample(live as NavigationSnapshot, 10)).toEqual(p(10, 1, 2, 0.5));
    expect(poseSample(stale as NavigationSnapshot, 10)).toBeNull();
    expect(poseSample(unsupported as NavigationSnapshot, 10)).toBeNull();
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
