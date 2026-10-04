import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useAiContextStore, useAiConversationStore, useAiTasksStore } from "@/stores/aiStore";
import { useRobotStore } from "@/stores/robotStore";
import contextBooster from "@/test/fixtures/ai_context_booster.json";
import contextUnitree from "@/test/fixtures/ai_context_unitree.json";
import conversationBooster from "@/test/fixtures/ai_conversation_booster.json";
import tasksBooster from "@/test/fixtures/ai_tasks_booster.json";
import registered from "@/test/fixtures/robots.json";
import type { AiState } from "@/types/ai";
import type { AiContext, TaskList } from "@/types/aiTasks";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { AiPage } from "./AiPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const clone = <T,>(s: unknown) => structuredClone(s) as T;

function load(context: AiContext | null, tasks: TaskList | null = null, conversation: AiState | null = null, active: RobotId = context?.robot_id ?? "booster_t2") {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  const now = performance.now();
  useAiContextStore.setState({ snapshot: context, receivedAt: context ? now : null, error: null });
  useAiTasksStore.setState({ snapshot: tasks, receivedAt: tasks ? now : null, error: null });
  useAiConversationStore.setState({ snapshot: conversation, receivedAt: conversation ? now : null, error: conversation ? null : "Robot AI conversation: Unitree R1 is integration_pending" });
  return renderToString(
    <MemoryRouter>
      <AiPage />
    </MemoryRouter>,
  );
}

const panel = (html: string, title: string) => {
  const start = html.indexOf(`aria-label="${title}"`);
  expect(start, title).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
const buttons = (html: string) => (html.match(/<button[^>]*>[\s\S]*?<\/button>/g) ?? []).map((b) => text(b).trim());

describe("AiPage (Stage 28)", () => {
  beforeEach(() => {
    useAiContextStore.setState({ snapshot: null, receivedAt: null, error: null });
    useAiTasksStore.setState({ snapshot: null, receivedAt: null, error: null });
  });

  it("renders context, availability, intent, plan, status, issues, history and conversation in order", () => {
    const html = load(clone(contextBooster), clone(tasksBooster), clone(conversationBooster));
    let last = -1;
    for (const t of ["Robot Context", "AI Availability", "Task Intent", "Generated Plan", "Task Status", "Issues", "Recent Tasks", "Robot AI Conversation"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
  });

  it("shows only common state, never vendor detail, and states that the AI has no physical authority", () => {
    const html = load(clone(contextBooster), clone(tasksBooster), clone(conversationBooster));
    const ctx = text(panel(html, "Robot Context"));
    expect(ctx).toContain("Booster T2");
    expect(ctx).toContain("disabled by policy (the AI cannot enable it)");
    expect(html).not.toMatch(/sdk_call|ChangeMode|B1LocoClient|LowCmd/);
    const avail = text(panel(html, "AI Availability"));
    expect(avail).toContain("mock");
    expect(avail).toContain("none integrated");
    expect(avail).toContain("proposes only");
  });

  it("offers only software modes for new tasks; physical is stated unavailable", () => {
    const input = panel(load(clone(contextBooster), clone(tasksBooster)), "Task Intent");
    expect(buttons(input)).toEqual(["Propose plan", "Dry run", "Simulate"]);
    expect(text(input)).toContain("Physical: unavailable");
  });

  it("shows the newest task: a running simulation step, its request and the Continue / Cancel controls", () => {
    const html = load(clone(contextBooster), clone(tasksBooster));
    const plan = text(panel(html, "Generated Plan"));
    expect(plan).toContain("Inspect · informational");
    expect(plan).toContain("Motion · software simulation");
    expect(plan).toMatch(/request booster_t2-task-\d+-s2/);
    expect(buttons(panel(html, "Task Status"))).toEqual(["Continue", "Cancel task"]);
  });

  it("distinguishes informational steps from proposed commands", () => {
    const html = load(clone(contextBooster), clone(tasksBooster));
    expect(html).toMatch(/class="aistep aistep--info"/);
    expect(html).toMatch(/class="aistep aistep--command"/);
  });

  it("a rejected protected task shows the reason and offers no Run", async () => {
    const tasks = clone<TaskList>(tasksBooster);
    const rejected = tasks.tasks.find((t) => t.reason === "action_protected")!;
    tasks.tasks = [rejected, ...tasks.tasks.filter((t) => t !== rejected)];
    const html = load(clone(contextBooster), tasks);
    expect(text(panel(html, "Generated Plan"))).toContain("action_protected");
    expect(buttons(panel(html, "Task Status"))).toEqual([]);
    expect(text(panel(html, "Issues"))).toContain("action_protected");
  });

  it("recent tasks list belongs to the active robot", () => {
    const html = load(clone(contextBooster), clone(tasksBooster));
    expect((panel(html, "Recent Tasks").match(/aihistory__item/g) ?? []).length).toBeGreaterThanOrEqual(4);
  });

  it("Unitree: its own context, no Booster actions, conversation integration pending", () => {
    const html = load(clone(contextUnitree), null, null, "unitree_r1");
    expect(text(panel(html, "Robot Context"))).toContain("Unitree R1");
    expect(text(panel(html, "Robot AI Conversation"))).toContain("integration_pending");
    expect(html).not.toMatch(/wave_hand"|Booster/);
  });

  it("another robot's AI context and tasks are never shown for the active robot", () => {
    const html = load(clone(contextBooster), clone(tasksBooster), null, "unitree_r1");
    expect(html).toContain("No AI context for Unitree R1");
    expect(html).not.toContain("booster_t2-task-");
  });

  it("a robot switch drops the previous robot's AI context and tasks", () => {
    load(clone(contextBooster), clone(tasksBooster));
    useRobotStore.setState({ active: robot("unitree_r1") });
    expect(useAiContextStore.getState().snapshot).toBeNull();
    expect(useAiTasksStore.getState().snapshot).toBeNull();
  });
});
