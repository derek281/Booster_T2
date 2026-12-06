/**
 * Stage 20: request identity, retries, stale status and lifecycle display on
 * the frontend. Real apiClient and services/robotMotions; fetch is scripted.
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import statusRunning from "@/test/fixtures/motion_status_running.json";
import type { MotionRequestRecord, MotionState } from "@/types/motions";
import { isActiveState, motionStateView } from "@/utils/motionView";
import { api } from "./apiClient";
import { loadStatus, newRequestId, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions";

type Step = { status: number; body: unknown } | "network" | "timeout";
let posts: { url: string; body: Record<string, unknown> }[] = [];
let gets: string[] = [];

/** Each POST takes the next scripted step; GETs answer 200 with `getBody`. */
function script(steps: Step[], getBody: unknown = []) {
  posts = [];
  gets = [];
  vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
    if ((init?.method ?? "GET") === "GET") {
      gets.push(url);
      return Promise.resolve(new Response(JSON.stringify(getBody), { status: 200 }));
    }
    posts.push({ url, body: JSON.parse(init!.body as string) });
    const step = steps.shift() ?? { status: 200, body: dampingRecord };
    if (step === "network") return Promise.reject(new TypeError("Failed to fetch"));
    if (step === "timeout") return Promise.reject(new DOMException("aborted", "AbortError"));
    return Promise.resolve(new Response(JSON.stringify(step.body), { status: step.status }));
  });
}

function view() {
  const calls: [string, unknown][] = [];
  const at = (name: string) => (v: unknown) => void calls.push([name, v]);
  const v: MotionsView = {
    catalog: at("catalog"), catalogError: at("catalogError"), loading: at("loading"), log: at("log"), last: at("last"),
    pending: at("pending"), requestError: at("requestError"), status: at("status"), statusError: at("statusError"),
  };
  return { v, calls, value: (name: string) => calls.filter(([n]) => n === name).at(-1)?.[1] };
}

const target: MotionsTarget = { client: api.motions("booster_t2"), isCurrent: () => true };

afterEach(() => vi.unstubAllGlobals());

describe("request identity (Stage 20)", () => {
  it("gives every operator action its own request id", async () => {
    script([]);
    await requestDryRun(target, view().v, "wave_hand");
    await requestSimulation(target, view().v, "wave_hand");
    const ids = posts.map((p) => p.body.request_id as string);
    expect(ids).toHaveLength(2);
    expect(ids[0]).not.toBe(ids[1]);
    expect(ids.every((id) => /^web-[A-Za-z0-9._:-]+$/.test(id) && id.length <= 64)).toBe(true);
    expect(newRequestId()).not.toBe(newRequestId());
  });

  it("retries once with the same id when no response arrives, so nothing runs twice", async () => {
    for (const failure of ["network", "timeout"] as const) {
      script([failure, { status: 200, body: dampingRecord }]);
      const { v, value } = view();
      await requestSimulation(target, v, "wave_hand");
      expect(posts).toHaveLength(2);
      expect(posts[0]!.body.request_id).toBe(posts[1]!.body.request_id);
      expect(value("last")).toEqual(dampingRecord as MotionRequestRecord);
      expect(value("requestError")).toBeNull();
    }
  });

  it("says the request may have run when no response ever arrives, and reloads its outcome", async () => {
    script(["network", "network"]);
    const { v, value } = view();
    await requestSimulation(target, v, "wave_hand");
    const id = posts[0]!.body.request_id as string;
    expect(posts.map((p) => p.body.request_id)).toEqual([id, id]);
    expect(value("requestError")).toBe(`No response from the backend: request ${id} may have run; the motion status and log show its outcome`);
    expect(gets).toEqual(["/api/robots/booster_t2/motions/log?limit=50", "/api/robots/booster_t2/motions/status"]);
  });

  it("never retries a refusal: an HTTP answer is final", async () => {
    const message = "Wave Hand (a) is still running; one action at a time";
    script([{ status: 409, body: { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: null } } }]);
    const { v, value } = view();
    await requestSimulation(target, v, "handshake");
    expect(posts).toHaveLength(1);
    expect(value("requestError")).toBe(message);
  });
});

describe("stale status (Stage 20)", () => {
  it("keeps the last known status visible but marks it not current, until the backend answers again", async () => {
    vi.stubGlobal("fetch", () => Promise.reject(new TypeError("Failed to fetch")));
    const { v, calls, value } = view();
    await loadStatus(target, v);
    expect(calls).toEqual([["statusError", "Backend unreachable"]]); // no status overwrite: last known stays
    vi.stubGlobal("fetch", () => Promise.resolve(new Response(JSON.stringify(statusRunning), { status: 200 })));
    await loadStatus(target, v);
    expect(value("status")).toEqual(statusRunning);
    expect(value("statusError")).toBeNull(); // reconnected
  });
});

describe("lifecycle display (Stage 20)", () => {
  const ALL: MotionState[] = ["VALIDATED", "REJECTED", "ACCEPTED", "RUNNING", "COMPLETED", "ACKNOWLEDGED", "FAILED", "TIMED_OUT", "UNCONFIRMED"];

  it.each(ALL)("%s has its own label and is active only while in progress", (state) => {
    const view = motionStateView(state);
    expect(view.label).toBe(state.replace("_", " "));
    expect(isActiveState(state)).toBe(state === "ACCEPTED" || state === "RUNNING");
    expect(view.text === "Completed").toBe(state === "COMPLETED");
  });

  it("never words an unconfirmed or acknowledged outcome as finished", () => {
    expect(motionStateView("UNCONFIRMED").text).toBe("Outcome unknown");
    expect(motionStateView("ACKNOWLEDGED").text).toBe("Acknowledged (completion not reported)");
    expect(motionStateView("FAILED").tone).toBe("error");
    expect(motionStateView("TIMED_OUT").tone).toBe("warn");
  });
});
