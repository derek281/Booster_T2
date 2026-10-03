/**
 * Stage 05.04 cache isolation: robot-scoped history follows the active robot.
 * A successful switch drops the previous robot's history; a failed switch
 * keeps it. The raw snapshot is kept but only matching samples accumulate.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import mockSnapshotJson from "@/test/fixtures/snapshot_mock.json";
import registered from "@/test/fixtures/robots.json";
import type { DashboardSnapshot } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import navLiveJson from "@/test/fixtures/navigation_booster_odometry.json";
import type { NavigationSnapshot } from "@/types/navigation";
import { useNavigationTrailStore } from "./navigationStore";
import { useRobotStore } from "./robotStore";
import { useTelemetryStore } from "./telemetryStore";

const ROBOTS = registered as RobotDescriptor[];
const booster = ROBOTS[0]!;
const unitreeAvailable: RobotDescriptor = { ...ROBOTS[1]!, integration_state: "available", selectable: true };
const snapshot = mockSnapshotJson as DashboardSnapshot;
const navLive = navLiveJson as NavigationSnapshot;

function serve(selectStatus: number) {
  vi.stubGlobal("fetch", (url: string) => {
    const robot = url.endsWith("unitree_r1") ? unitreeAvailable : booster;
    return Promise.resolve(
      new Response(JSON.stringify(selectStatus === 200 ? { robot } : { detail: "rejected" }), {
        status: selectStatus,
        headers: { "Content-Type": "application/json" },
      }),
    );
  });
}

const tel = () => useTelemetryStore.getState();

describe("robot-scoped telemetry caches", () => {
  beforeEach(() => {
    useRobotStore.setState({ robots: [booster, unitreeAvailable], active: booster, status: "ready", pending: null, selectError: null });
    useTelemetryStore.setState({ snapshot: null });
    tel().resetRobotData();
  });
  afterEach(() => vi.unstubAllGlobals());

  it("accumulates history only for the active robot's snapshots", () => {
    tel().setSnapshot(snapshot);
    expect(tel().history).toHaveLength(1);
    useRobotStore.setState({ active: unitreeAvailable });
    tel().setSnapshot(snapshot); // Booster data while Unitree is active
    expect(tel().history).toHaveLength(0); // reset by the switch, nothing added
    expect(tel().snapshot?.robot_id).toBe("booster_t2"); // raw kept, never relabelled
  });

  it("a successful switch drops the previous robot's history and trail", async () => {
    tel().setSnapshot(snapshot);
    tel().setSnapshot(snapshot);
    useNavigationTrailStore.getState().add(navLive, 1);
    expect(useNavigationTrailStore.getState().trail.points).toHaveLength(1);
    expect(tel().history.length).toBeGreaterThan(0);
    serve(200);
    await useRobotStore.getState().select("unitree_r1");
    expect(useRobotStore.getState().active?.id).toBe("unitree_r1");
    expect(tel().history).toEqual([]);
    expect(useNavigationTrailStore.getState().trail.points).toEqual([]);
  });

  it("a failed switch keeps the active robot and its history", async () => {
    tel().setSnapshot(snapshot);
    const before = tel().history;
    serve(409);
    await useRobotStore.getState().select("unitree_r1");
    expect(useRobotStore.getState().active?.id).toBe("booster_t2");
    expect(useRobotStore.getState().selectError).toMatch(/rejected/);
    expect(tel().history).toBe(before);
  });

  it("re-selecting the same robot is not a switch", async () => {
    tel().setSnapshot(snapshot);
    serve(200);
    await useRobotStore.getState().select("booster_t2");
    expect(tel().history).toHaveLength(1);
  });
});
