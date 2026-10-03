/**
 * Stage 14: the frontend teleop client names its robot in every request
 * (`/api/robots/{robot_id}/teleop/...`) and never uses the legacy
 * `/api/teleop/*` aliases. Requests go through the real apiClient with a
 * recording fetch; error bodies are copied from the backend.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { useRobotStore } from "@/stores/robotStore";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { api, ApiError, teleopCommandUrl } from "./apiClient";

const ROBOTS = registered as RobotDescriptor[];
const [booster, unitree] = [ROBOTS[0]!, ROBOTS[1]!];

interface Sent {
  url: string;
  method: string;
  body: unknown;
}
let sent: Sent[] = [];

function recordFetch(status = 200, reply: unknown = { accepted: true }) {
  sent = [];
  vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
    sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined });
    return Promise.resolve(new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } }));
  });
}

afterEach(() => vi.unstubAllGlobals());

describe("teleop client (Stage 14)", () => {
  beforeEach(() => recordFetch());

  it("sends every teleop command to the robot-scoped route of the named robot", async () => {
    const t = api.teleop("booster_t2");
    await t.cmdVel(0.08, 0, 0.15);
    await t.deadman(true);
    await t.executeRequest(true);
    await t.stop();
    expect(sent).toEqual([
      { url: "/api/robots/booster_t2/teleop/cmd-vel", method: "POST", body: { vx: 0.08, vy: 0, vyaw: 0.15 } },
      { url: "/api/robots/booster_t2/teleop/deadman", method: "POST", body: { held: true } },
      { url: "/api/robots/booster_t2/teleop/execute-request", method: "POST", body: { requested: true } },
      { url: "/api/robots/booster_t2/teleop/stop", method: "POST", body: undefined },
    ]);
    expect(sent.some((s) => s.url.startsWith("/api/teleop/"))).toBe(false);
  });

  it("refuses 'active' as a command target without sending anything", async () => {
    const err = await api.teleop("active" as RobotId).stop().catch((e: unknown) => e);
    expect(err).toBeInstanceOf(ApiError);
    expect((err as ApiError).code).toBe("EXPLICIT_ROBOT_REQUIRED");
    expect((err as ApiError).retryable).toBe(false);
    expect(sent).toEqual([]);
  });

  it("keeps a request built for one robot on that robot after the selection changes", async () => {
    useRobotStore.setState({ robots: ROBOTS, active: booster });
    const forBooster = api.teleop(useRobotStore.getState().active!.id);
    useRobotStore.setState({ active: unitree });
    await forBooster.stop();
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/stop"]);
    // Future requests are built for the newly selected robot.
    await api.teleop(useRobotStore.getState().active!.id).stop();
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/stop", "/api/robots/unitree_r1/teleop/stop"]);
  });

  it("escapes the robot id into one path segment", () => {
    expect(teleopCommandUrl("x/../y" as RobotId, "stop")).toBe("/api/robots/x%2F..%2Fy/teleop/stop");
  });
});

describe("backend refusals keep the common error model", () => {
  it("a connecting robot refuses motion: retryable, with the backend's reason", async () => {
    const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";
    recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection", connection_state: "CONNECTING" } } });
    const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) => e)) as ApiError;
    expect([err.status, err.code, err.message, err.robotId, err.retryable]).toEqual([503, "RUNTIME_UNAVAILABLE", message, "booster_t2", true]);
  });

  it("an integration-pending robot refuses teleop with its own id", async () => {
    const message = "Unitree R1: teleop integration is pending";
    recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message, robot_id: "unitree_r1", retryable: false, details: { capability: "teleop", integration_state: "integration_pending" } } });
    const err = (await api.teleop("unitree_r1").stop().catch((e: unknown) => e)) as ApiError;
    expect([err.status, err.code, err.message, err.robotId]).toEqual([409, "ROBOT_INTEGRATION_PENDING", message, "unitree_r1"]);
  });

  it("a request for a robot that is no longer active is refused, not redirected", async () => {
    const message = "cmd_vel refused: the active robot is unitree_r1, but this command path serves booster_t2";
    recordFetch(409, { detail: { code: "ROBOT_COMMAND_TARGET_MISMATCH", message, robot_id: "booster_t2", retryable: false, details: null } });
    const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) => e)) as ApiError;
    expect([err.code, err.robotId]).toEqual(["ROBOT_COMMAND_TARGET_MISMATCH", "booster_t2"]);
    expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/cmd-vel"]);
  });
});
