/**
 * Stage 27: manipulation requests are bound to one explicitly named robot,
 * one catalog action id and an explicit mode. A late result for a robot that
 * is no longer shown is dropped and a result naming another robot is refused.
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import simulate from "@/test/fixtures/manipulation_interface_simulate.json";
import type { ManipulationSnapshot } from "@/types/manipulation";
import type { MotionRequestRecord } from "@/types/motions";
import { api, manipulationUrls, type ManipulationClient } from "./apiClient";
import { sendManipulation, type ManipulationResultView } from "./robotManipulation";

const record = (simulate as ManipulationSnapshot).last_request!;

function view() {
  const calls = { result: [] as MotionRequestRecord[], error: [] as (string | null)[], pending: [] as (string | null)[] };
  const v: ManipulationResultView = { result: (r) => calls.result.push(r), error: (e) => calls.error.push(e), pending: (p) => calls.pending.push(p) };
  return { v, calls };
}

const client = (r: MotionRequestRecord | Promise<MotionRequestRecord>): ManipulationClient => ({
  robotId: "booster_t2",
  state: () => Promise.reject(new Error("unused")),
  request: () => Promise.resolve(r),
});

describe("manipulation requests", () => {
  afterEach(() => vi.unstubAllGlobals());

  it("shows the result of the robot it was sent to", async () => {
    const { v, calls } = view();
    await sendManipulation({ client: client(record), isCurrent: () => true }, v, "hand_open_left", "simulate");
    expect(calls.result).toEqual([record]);
    expect(calls.pending).toEqual(["hand_open_left", null]);
  });

  it("drops a late result after a robot switch (stale result ignored)", async () => {
    const { v, calls } = view();
    let current = true;
    let release!: (r: MotionRequestRecord) => void;
    const pending = sendManipulation({ client: client(new Promise((r) => (release = r))), isCurrent: () => current }, v, "hand_open_left", "dry_run");
    current = false; // the operator switched robots
    release(record);
    await pending;
    expect(calls.result).toEqual([]);
    expect(calls.error).toEqual([]);
  });

  it("refuses a result that names another robot (a request stays bound to its robot)", async () => {
    const { v, calls } = view();
    await sendManipulation({ client: client({ ...record, robot_id: "unitree_r1" }), isCurrent: () => true }, v, "hand_open_left", "dry_run");
    expect(calls.result).toEqual([]);
    expect(calls.error[0]).toContain("unitree_r1 received for booster_t2");
  });

  it("goes to the robot-scoped manipulation route with an explicit action and mode, and refuses `active`", async () => {
    const sent: { url: string; body: unknown }[] = [];
    vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
      sent.push({ url, body: JSON.parse(String(init.body)) });
      return Promise.resolve(new Response(JSON.stringify(record), { status: 200, headers: { "Content-Type": "application/json" } }));
    });
    await api.manipulation("booster_t2").request("hand_grasp_left", "dry_run", 0.4, "web-1");
    await expect(api.manipulation("active" as never).request("hand_open_left", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
    expect(sent).toEqual([
      { url: manipulationUrls.request("booster_t2"), body: { action_id: "hand_grasp_left", mode: "dry_run", closure: 0.4, request_id: "web-1" } },
    ]);
    expect(JSON.stringify(sent)).not.toMatch(/joint|motor|lowcmd|pose/i);
  });
});
