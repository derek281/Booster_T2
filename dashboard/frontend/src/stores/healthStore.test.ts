/**
 * Stage 11 health store: one shared source for backend + robot health.
 * Fixture health_mock.json is the backend's real /api/health body (mock mode).
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import healthJson from "@/test/fixtures/health_mock.json";
import registered from "@/test/fixtures/robots.json";
import type { HealthResponse } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import { HEALTH_STALE_MS, healthStaleReason, robotHealth, startHealthPolling, useHealthStore } from "./healthStore";
import { useRobotStore } from "./robotStore";

const HEALTH = healthJson as HealthResponse;
const ROBOTS = registered as RobotDescriptor[];

let calls: string[] = [];
let body: unknown = HEALTH;
let status = 200;
let gate: Promise<void> | null = null;

function serve() {
  vi.stubGlobal("fetch", async (url: string) => {
    calls.push(url);
    if (gate) await gate;
    if (url === "/api/robots") return new Response(JSON.stringify(ROBOTS), { status: 200 });
    if (url === "/api/robots/active") return new Response(JSON.stringify({ robot: ROBOTS[1] }), { status: 200 });
    return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
  });
}

describe("health store", () => {
  beforeEach(() => {
    calls = [];
    body = HEALTH;
    status = 200;
    gate = null;
    useHealthStore.setState({ health: null, receivedAt: null, error: null });
    useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", error: null, pending: null, selectError: null });
    serve();
  });
  afterEach(() => {
    vi.unstubAllGlobals();
    vi.useRealTimers();
  });

  it("reads /api/health into the one shared store", async () => {
    await useHealthStore.getState().refresh();
    const { health, receivedAt, error } = useHealthStore.getState();
    expect(calls).toEqual(["/api/health"]);
    expect(health?.active_robot_id).toBe("booster_t2");
    expect(receivedAt).not.toBeNull();
    expect(error).toBeNull();
  });

  it("keeps the last good health on an error and reports it", async () => {
    await useHealthStore.getState().refresh();
    body = { detail: { code: "HTTP_ERROR", message: "backend sad", robot_id: null, retryable: true, details: null } };
    status = 500;
    await useHealthStore.getState().refresh();
    const state = useHealthStore.getState();
    expect(state.health?.robots).toHaveLength(2);
    expect(state.error).toBe("backend sad");
  });

  it("never overlaps requests", async () => {
    let open!: () => void;
    gate = new Promise((resolve) => (open = resolve));
    const first = useHealthStore.getState().refresh();
    const second = useHealthStore.getState().refresh();
    expect(second).toBe(first);
    open();
    await first;
    expect(calls).toEqual(["/api/health"]);
  });

  it("polls from one timer and stops", async () => {
    vi.useFakeTimers();
    const stop = startHealthPolling(1000);
    await vi.advanceTimersByTimeAsync(3000);
    stop();
    const count = calls.length;
    await vi.advanceTimersByTimeAsync(3000);
    expect(count).toBeGreaterThanOrEqual(3);
    expect(calls.length).toBe(count);
  });

  it("reloads the robot store when the backend reports another active robot (G21)", async () => {
    body = { ...HEALTH, active_robot_id: "unitree_r1" };
    await useHealthStore.getState().refresh();
    await vi.waitFor(() => expect(useRobotStore.getState().active?.id).toBe("unitree_r1"));
    expect(calls).toContain("/api/robots/active");
  });

  it("does not reconcile while a selection is in flight", async () => {
    useRobotStore.setState({ pending: "booster_t2" });
    body = { ...HEALTH, active_robot_id: "unitree_r1" };
    await useHealthStore.getState().refresh();
    expect(calls).toEqual(["/api/health"]);
  });

  it("finds a robot's health without mixing robots", () => {
    expect(robotHealth(HEALTH, "unitree_r1")?.status).toBe("OFFLINE"); // Stage 19: available, runtime not loaded here
    expect(robotHealth(HEALTH, "booster_t2")?.status).toBe("CONNECTED");
    expect(robotHealth(HEALTH, undefined)).toBeNull();
    expect(robotHealth(null, "booster_t2")).toBeNull();
  });

  it("marks old or missing health as not current", () => {
    expect(healthStaleReason(null, 0, null)).toBe("No status received yet");
    expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS - 1, null)).toBeNull();
    expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS + 1, "Backend unreachable")).toBe("Status delayed: Backend unreachable");
  });
});
