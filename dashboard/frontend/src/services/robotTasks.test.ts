/**
 * Stage 28: AI task commands are bound to one explicitly named robot. A late
 * result for a robot that is no longer shown is dropped, a task naming another
 * robot is refused, and only software modes can be proposed.
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import tasks from "@/test/fixtures/ai_tasks_booster.json";
import type { Task, TaskList } from "@/types/aiTasks";
import { aiUrls, api, type AiClient } from "./apiClient";
import { cancelTask, proposeTask, runTask, type TaskResultView } from "./robotTasks";

const task = (tasks as TaskList).tasks[0]!;

function view() {
  const calls = { result: [] as Task[], error: [] as (string | null)[] };
  const v: TaskResultView = { result: (t) => calls.result.push(t), error: (e) => calls.error.push(e), pending: () => undefined };
  return { v, calls };
}

const client = (t: Task | Promise<Task>): AiClient => ({
  robotId: "booster_t2",
  context: () => Promise.reject(new Error("unused")),
  conversation: () => Promise.reject(new Error("unused")),
  tasks: () => Promise.reject(new Error("unused")),
  propose: () => Promise.resolve(t),
  run: () => Promise.resolve(t),
  cancel: () => Promise.resolve(t),
});

describe("AI task commands", () => {
  afterEach(() => vi.unstubAllGlobals());

  it("shows the task of the robot it was sent to", async () => {
    const { v, calls } = view();
    await runTask({ client: client(task), isCurrent: () => true }, v, task.task_id);
    expect(calls.result).toEqual([task]);
  });

  it("drops a late result after a robot switch (the task stays with its robot)", async () => {
    const { v, calls } = view();
    let current = true;
    let release!: (t: Task) => void;
    const pending = proposeTask({ client: client(new Promise((r) => (release = r))), isCurrent: () => current }, v, "wave", "simulate");
    current = false;
    release(task);
    await pending;
    expect(calls.result).toEqual([]);
    expect(calls.error).toEqual([]);
  });

  it("refuses a task that names another robot (task A never shown as B's)", async () => {
    const { v, calls } = view();
    await cancelTask({ client: client({ ...task, robot_id: "unitree_r1" }), isCurrent: () => true }, v, task.task_id);
    expect(calls.result).toEqual([]);
    expect(calls.error[0]).toContain("unitree_r1 received for booster_t2");
  });

  it("goes to the robot-scoped AI routes with intent and a software mode, and refuses `active`", async () => {
    const sent: { url: string; body: unknown }[] = [];
    vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
      sent.push({ url, body: init.body ? JSON.parse(String(init.body)) : null });
      return Promise.resolve(new Response(JSON.stringify(task), { status: 200, headers: { "Content-Type": "application/json" } }));
    });
    await api.ai("booster_t2").propose("wave", "simulate");
    await api.ai("booster_t2").run("t-1");
    await expect(api.ai("active" as never).propose("wave", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
    expect(sent).toEqual([
      { url: aiUrls.tasks("booster_t2"), body: { intent: "wave", mode: "simulate" } },
      { url: aiUrls.run("booster_t2", "t-1"), body: null },
    ]);
  });
});
