/**
 * Stage 23: sensor reads are robot-scoped. A late reply for the previous
 * robot is dropped, a reply naming another robot is refused, a robot switch
 * drops the previous robot's snapshot, and freshness ages locally.
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import { api, sensorsUrl } from "@/services/apiClient";
import { useRobotStore } from "@/stores/robotStore";
import { useSensorStore } from "@/stores/sensorStore";
import boosterMock from "@/test/fixtures/sensors_booster_mock.json";
import unitreeLive from "@/test/fixtures/sensors_unitree_live.json";
import registered from "@/test/fixtures/robots.json";
import type { Freshness } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import type { SensorSnapshot } from "@/types/sensors";
import { sensorAge, sensorHealth } from "@/utils/sensorView";
import { loadSensors, type SensorsSink } from "./robotSensors";

const booster = boosterMock as SensorSnapshot;
const unitree = unitreeLive as SensorSnapshot;

function sink() {
  const calls: { snapshot: SensorSnapshot[]; error: (string | null)[] } = { snapshot: [], error: [] };
  const s: SensorsSink = { setSnapshot: (snap) => calls.snapshot.push(snap), setError: (e) => calls.error.push(e) };
  return { s, calls };
}

describe("loadSensors", () => {
  it("stores the snapshot of the robot it asked for", async () => {
    const { s, calls } = sink();
    await loadSensors({ robotId: "booster_t2", read: async () => booster, isCurrent: () => true }, s);
    expect(calls.snapshot).toEqual([booster]);
  });

  it("drops a late reply for a robot that is no longer shown (switch during the read)", async () => {
    const { s, calls } = sink();
    let current = "booster_t2";
    let release!: (v: SensorSnapshot) => void;
    const pending = loadSensors(
      { robotId: "booster_t2", read: () => new Promise((r) => (release = r)), isCurrent: () => current === "booster_t2" },
      s,
    );
    current = "unitree_r1";
    release(booster);
    await pending;
    expect(calls).toEqual({ snapshot: [], error: [] });
  });

  it("refuses a reply that names another robot", async () => {
    const { s, calls } = sink();
    await loadSensors({ robotId: "unitree_r1", read: async () => booster, isCurrent: () => true }, s);
    expect(calls.snapshot).toEqual([]);
    expect(calls.error[0]).toContain("booster_t2 received for unitree_r1");
  });

  it("reports an error only for the current robot", async () => {
    const { s, calls } = sink();
    await loadSensors({ robotId: "booster_t2", read: () => Promise.reject(new Error("x")), isCurrent: () => false }, s);
    expect(calls.error).toEqual([]);
  });
});

describe("sensor store", () => {
  const ROBOTS = (registered as RobotDescriptor[]).map((r) => ({ ...r, integration_state: "available" as const, selectable: true }));

  it("a robot switch drops the previous robot's snapshot", () => {
    useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", pending: null, selectError: null });
    useSensorStore.getState().setSnapshot(booster, 1);
    useRobotStore.setState({ active: ROBOTS[1]! });
    expect(useSensorStore.getState()).toMatchObject({ snapshot: null, receivedAt: null, error: null });
  });
});

describe("sensor client", () => {
  afterEach(() => vi.unstubAllGlobals());

  it("reads the robot-scoped route and never `active`", async () => {
    const urls: string[] = [];
    vi.stubGlobal("fetch", (url: string) => {
      urls.push(url);
      return Promise.resolve(new Response(JSON.stringify(unitree), { status: 200, headers: { "Content-Type": "application/json" } }));
    });
    await expect(api.sensors("unitree_r1")).resolves.toMatchObject({ robot_id: "unitree_r1" });
    await expect(api.sensors("active" as never)).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
    expect(urls).toEqual([sensorsUrl("unitree_r1")]);
    expect(sensorsUrl("unitree_r1")).toBe("/api/robots/unitree_r1/sensors");
  });
});

describe("sensor freshness", () => {
  const f = (age: number | null, after = 1000, received = true): Freshness => ({
    received,
    last_update: null,
    age_ms: age,
    stale: received ? after > 0 && age! > after : true,
    stale_after_ms: after,
  });
  const live = { label: "IMU", state: "LIVE" as const, origin: "ROBOT" as const, source: "rt/secondary_imu", freshness: f(100) };
  const opts = { paused: false, capability: "supported" as const };

  it("ages between responses: live data past its threshold reads Stale", () => {
    expect(sensorAge(f(100), 200, false)).toEqual({ received: true, ageMs: 300, stale: false });
    expect(sensorAge(f(100), 1200, false)!.stale).toBe(true);
    expect(sensorHealth(live, sensorAge(f(100), 200, false), opts)).toMatchObject({ label: "Live", live: true });
    expect(sensorHealth(live, sensorAge(f(100), 1200, false), opts)).toMatchObject({ state: "STALE", label: "Stale", live: false });
  });

  it("an event source is never stale by age, but is when reads stopped", () => {
    expect(sensorAge(f(60_000, 0), 5_000, false)!.stale).toBe(false);
    expect(sensorAge(f(60_000, 0), 5_000, true)!.stale).toBe(true);
  });

  it("nothing received is not live; mock data says so; paused data is not live", () => {
    expect(sensorAge(f(null, 1000, false), 0, false)).toEqual({ received: false, ageMs: null, stale: true });
    expect(sensorHealth({ ...live, origin: "MOCK" }, sensorAge(f(10), 0, false), opts)).toMatchObject({ label: "Mock", tone: "mock" });
    expect(sensorHealth(live, sensorAge(f(10), 0, false), { ...opts, paused: true })).toMatchObject({ label: "Paused", live: false });
  });

  it("states without data say why, test-later robots say so", () => {
    const missing = { ...live, state: "UNAVAILABLE" as const, freshness: null, reason: "runtime not loaded" };
    expect(sensorHealth(missing, null, opts)).toMatchObject({ label: "Not available", detail: "runtime not loaded", live: false });
    expect(sensorHealth(missing, null, { ...opts, capability: "test_later" }).detail).toBe("runtime not loaded · hardware test later");
    expect(sensorHealth({ ...missing, state: "NOT_REPORTED", reason: "" }, null, opts).label).toBe("Not reported");
  });
});
