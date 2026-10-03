/**
 * Stage 26: navigation commands are bound to one explicitly named robot. A late
 * result for a robot that is no longer shown is dropped, a result naming another
 * robot is refused, and there is no teleop fallback.
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import active from "@/test/fixtures/navigation_interface_active.json";
import type { NavigationGoalRecord, NavigationSnapshot } from "@/types/navigation";
import { api, navigationUrls, type NavigationClient } from "./apiClient";
import { sendGoal, sendNavigationStop, type NavigationResultView } from "./robotNavigation";

const goal = (active as NavigationSnapshot).goal!;
const POSE = { frame: "map", x: 1, y: 2, yaw: 0 };

function view() {
  const calls = { result: [] as NavigationGoalRecord[], error: [] as (string | null)[], pending: [] as boolean[] };
  const v: NavigationResultView = { result: (r) => calls.result.push(r), error: (e) => calls.error.push(e), pending: (p) => calls.pending.push(p) };
  return { v, calls };
}

const client = (record: NavigationGoalRecord | Promise<NavigationGoalRecord>, robotId: "booster_t2" | "unitree_r1" = "booster_t2"): NavigationClient => ({
  robotId,
  state: () => Promise.reject(new Error("unused")),
  goal: () => Promise.resolve(record),
  cancel: () => Promise.resolve(record),
});

describe("navigation commands", () => {
  afterEach(() => vi.unstubAllGlobals());

  it("shows the result of the robot it was sent to", async () => {
    const { v, calls } = view();
    await sendGoal({ client: client(goal), isCurrent: () => true }, v, POSE, "simulate");
    expect(calls.result).toEqual([goal]);
  });

  it("drops a late result after a robot switch (stale result ignored)", async () => {
    const { v, calls } = view();
    let current = true;
    let release!: (r: NavigationGoalRecord) => void;
    const pending = sendGoal({ client: client(new Promise((r) => (release = r))), isCurrent: () => current }, v, POSE, "simulate");
    current = false; // the operator switched robots
    release(goal);
    await pending;
    expect(calls.result).toEqual([]);
    expect(calls.error).toEqual([]);
  });

  it("refuses a result that names another robot (a goal stays bound to its robot)", async () => {
    const { v, calls } = view();
    await sendNavigationStop({ client: client({ ...goal, robot_id: "unitree_r1" }), isCurrent: () => true }, v);
    expect(calls.result).toEqual([]);
    expect(calls.error[0]).toContain("unitree_r1 received for booster_t2");
  });

  it("goes to the robot-scoped navigation routes and refuses `active`", async () => {
    const urls: string[] = [];
    vi.stubGlobal("fetch", (url: string) => {
      urls.push(url);
      return Promise.resolve(new Response(JSON.stringify(goal), { status: 200, headers: { "Content-Type": "application/json" } }));
    });
    await api.navigation("booster_t2").goal(POSE, "dry_run", "web-1");
    await api.navigation("booster_t2").cancel(goal.goal_id);
    await expect(api.navigation("active" as never).cancel()).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
    expect(urls).toEqual([navigationUrls.goal("booster_t2"), navigationUrls.cancel("booster_t2")]);
    expect(urls.some((u) => u.includes("teleop"))).toBe(false);
  });
});
