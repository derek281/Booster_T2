/**
 * Stage 15: motion reads and requests name their robot
 * (`/api/robots/{robot_id}/motions/...`), never the legacy `/api/motions/*`
 * aliases, and a response for a robot that is no longer shown is dropped.
 * Requests go through the real apiClient and services/robotMotions with a
 * recording (optionally held) fetch; bodies are copied from the backend.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import catalogFixture from "@/test/fixtures/motion_catalog.json";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import statusFixture from "@/test/fixtures/motion_status.json";
import type { MotionCatalog, MotionRequestRecord } from "@/types/motions";
import type { RobotId } from "@/types/robots";
import { api, ApiError } from "./apiClient";
import { loadCatalog, loadLog, loadStatus, motionsRobot, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions";

interface Sent {
  url: string;
  method: string;
  body: unknown;
}
let sent: Sent[] = [];
let held: (() => void)[] = [];

/** Records every request; with `hold`, replies only when release() is called. */
function recordFetch(status = 200, reply: unknown = {}, hold = false) {
  sent = [];
  held = [];
  vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
    sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined });
    const response = () => new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } });
    return hold ? new Promise<Response>((resolve) => held.push(() => resolve(response()))) : Promise.resolve(response());
  });
}
const release = async () => {
  held.forEach((r) => r());
  await new Promise((r) => setTimeout(r, 0));
};

/** A view that records what it was told, in order. */
function recordingView() {
  const calls: [string, unknown][] = [];
  const at = (name: string) => (value: unknown) => void calls.push([name, value]);
  const view: MotionsView = {
    catalog: at("catalog"),
    catalogError: at("catalogError"),
    loading: at("loading"),
    log: at("log"),
    last: at("last"),
    pending: at("pending"),
    requestError: at("requestError"),
    status: at("status"),
    statusError: at("statusError"),
  };
  return { view, calls, names: () => calls.map(([n]) => n) };
}

/** The page shows `shown.robot`; a target for `robotId` is current only while it is that robot. */
const shown = { robot: "booster_t2" as RobotId };
const target = (robotId: RobotId): MotionsTarget => ({ client: api.motions(robotId), isCurrent: () => shown.robot === robotId });

beforeEach(() => {
  shown.robot = "booster_t2";
});
afterEach(() => vi.unstubAllGlobals());

describe("motions client (Stage 15)", () => {
  it("names the robot in every motion route", async () => {
    recordFetch(200, []);
    const m = api.motions("booster_t2");
    await m.catalog();
    await m.log(20);
    await m.request("wave_hand");
    await m.request("hand_grasp_left", "dry_run", 0.4);
    await m.status();
    expect(sent).toEqual([
      { url: "/api/robots/booster_t2/motions/catalog", method: "GET", body: undefined },
      { url: "/api/robots/booster_t2/motions/log?limit=20", method: "GET", body: undefined },
      { url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "dry_run" } },
      { url: "/api/robots/booster_t2/motions/hand_grasp_left/request", method: "POST", body: { mode: "dry_run", closure: 0.4 } },
      { url: "/api/robots/booster_t2/motions/status", method: "GET", body: undefined },
    ]);
    expect(sent.some((s) => s.url.startsWith("/api/motions/"))).toBe(false);
  });

  it("refuses 'active' for requests and reads without sending anything", async () => {
    recordFetch();
    const m = api.motions("active" as RobotId);
    for (const call of [() => m.request("wave_hand"), () => m.catalog(), () => m.log(), () => m.status()]) {
      const err = (await call().catch((e: unknown) => e)) as ApiError;
      expect(err).toBeInstanceOf(ApiError);
      expect(err.code).toBe("EXPLICIT_ROBOT_REQUIRED");
    }
    expect(sent).toEqual([]);
  });

  it("escapes robot and action ids into one path segment each", async () => {
    recordFetch(200, {});
    await api.motions("booster_t2").request("a/../b");
    expect(sent[0]!.url).toBe("/api/robots/booster_t2/motions/a%2F..%2Fb/request");
  });
});

describe("robot switch (Stage 15)", () => {
  it("reads and requests only for the active robot with a motions path", () => {
    expect(motionsRobot("booster_t2", true)).toBe("booster_t2");
    expect(motionsRobot("unitree_r1", false)).toBeNull(); // integration pending: no request at all
    expect(motionsRobot(null, true)).toBeNull();
  });

  it("a dry run for the shown robot updates its view", async () => {
    recordFetch(200, dampingRecord);
    const { view, calls, names } = recordingView();
    await requestDryRun(target("booster_t2"), view, "mode_damping");
    expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]);
    expect(calls[2]![1]).toEqual(dampingRecord as MotionRequestRecord);
    // The page only ever dry-runs: the request body says so.
    expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/mode_damping/request", body: { mode: "dry_run" } });
  });

  it("a request built for robot A stays on A, and A's late result never reaches B's view", async () => {
    recordFetch(200, dampingRecord, true);
    const { view, names } = recordingView();
    const inFlight = requestDryRun(target("booster_t2"), view, "mode_damping");
    shown.robot = "unitree_r1"; // the operator switches robots while A's request is in flight
    await release();
    await inFlight;
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/motions/mode_damping/request"]);
    expect(names()).toEqual(["pending", "requestError"]); // set before sending; nothing after the switch
  });

  it("future requests follow the selection", async () => {
    recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message: "Unitree R1: motions integration is pending", robot_id: "unitree_r1", retryable: false, details: null } });
    shown.robot = "unitree_r1";
    const { view, calls } = recordingView();
    await loadCatalog(target("unitree_r1"), view);
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/unitree_r1/motions/catalog"]);
    expect(calls).toContainEqual(["catalogError", "Unitree R1: motions integration is pending"]);
  });

  it("a stale catalog, log or error of the previous robot is dropped", async () => {
    recordFetch(200, catalogFixture as MotionCatalog, true);
    const { view, names } = recordingView();
    const catalog = loadCatalog(target("booster_t2"), view);
    const log = loadLog(target("booster_t2"), view);
    shown.robot = "unitree_r1";
    await release();
    await Promise.all([catalog, log]);
    expect(names()).toEqual(["loading"]); // only the start, before the switch

    recordFetch(200, statusFixture, true);
    const stale = recordingView();
    const status = loadStatus(target("booster_t2"), stale.view);
    shown.robot = "unitree_r1";
    await release();
    await status;
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/motions/status"]);
    expect(stale.names()).toEqual([]); // A's motion status never reaches B's view

    recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "switching", robot_id: "booster_t2", retryable: true, details: null } }, true);
    const late = recordingView();
    const refused = requestDryRun(target("booster_t2"), late.view, "wave_hand");
    await release();
    await refused;
    expect(late.names()).toEqual(["pending", "requestError"]);
  });
});

describe("backend refusals keep the common error model", () => {
  it("a refused dry run shows the backend's message", async () => {
    const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";
    recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection" } } });
    const { view, calls } = recordingView();
    await requestDryRun(target("booster_t2"), view, "wave_hand");
    expect(calls).toContainEqual(["requestError", message]);
    expect(calls.at(-1)).toEqual(["pending", null]);
  });

  it("an unknown motion is a 404 with the common body", async () => {
    recordFetch(404, { detail: { code: "NOT_FOUND", message: "Unknown motion 'backflip'", robot_id: "booster_t2", retryable: false, details: { action_id: "backflip" } } });
    const err = (await api.motions("booster_t2").request("backflip").catch((e: unknown) => e)) as ApiError;
    expect([err.status, err.code, err.message, err.robotId]).toEqual([404, "NOT_FOUND", "Unknown motion 'backflip'", "booster_t2"]);
  });
});

describe("simulation requests (Stage 18)", () => {
  it("sends mode simulate to the robot-scoped route", async () => {
    recordFetch(200, dampingRecord);
    const { view, names } = recordingView();
    await requestSimulation(target("booster_t2"), view, "wave_hand");
    expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "simulate" } });
    expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]);
  });

  it("a simulation started for robot A never reports into robot B's view", async () => {
    recordFetch(200, dampingRecord, true);
    const { view, names } = recordingView();
    const inFlight = requestSimulation(target("booster_t2"), view, "wave_hand");
    shown.robot = "unitree_r1";
    await release();
    await inFlight;
    expect(names()).toEqual(["pending", "requestError"]);
  });

  it("a second motion while one runs shows the backend's conflict", async () => {
    const message = "Wave Hand (sim-1) is still running; one action at a time";
    recordFetch(409, { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: { reason: "busy", active_request_id: "sim-1" } } });
    const { view, calls } = recordingView();
    await requestSimulation(target("booster_t2"), view, "handshake");
    expect(calls).toContainEqual(["requestError", message]);
  });
});
