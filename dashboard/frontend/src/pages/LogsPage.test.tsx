import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { NO_FILTERS, useLogsStore } from "@/stores/logsStore";
import { useRobotStore } from "@/stores/robotStore";
import mixed from "@/test/fixtures/logs_mixed.json";
import registered from "@/test/fixtures/robots.json";
import type { LogEntry } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import { LogsPage } from "./LogsPage";

const entries = mixed as LogEntry[];
const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

function render(state: Partial<ReturnType<typeof useLogsStore.getState>> = {}) {
  useRobotStore.setState({ robots: registered as RobotDescriptor[], active: (registered as RobotDescriptor[])[1]!, status: "ready" });
  useLogsStore.setState({ filters: NO_FILTERS, entries, error: null, selectedSeq: null, paused: true, audit: null, auditError: null, ...state });
  return renderToString(
    <MemoryRouter>
      <LogsPage />
    </MemoryRouter>,
  );
}
const rows = (html: string) => (html.match(/<tr( class="[^"]*")?><td class="mono">[\s\S]*?<\/tr>/g) ?? []).map(text);

describe("LogsPage (Stage 30)", () => {
  beforeEach(() => useLogsStore.setState({ entries: [] }));

  it("renders filters, severity summary, table, details and native audit", () => {
    const html = render();
    for (const t of ["Filters", "Log", "Entry Details", "Robot Native Audit"]) expect(html).toContain(`>${t}</h2>`);
    expect(text(html)).toMatch(/ERROR 1/);
    expect(text(html)).toContain("lost on backend restart");
  });

  it("names every entry's own robot; global entries are global, never the active robot's", () => {
    const table = rows(render());
    expect(table.length).toBe(entries.length);
    expect(table.some((r) => /booster_t2 motion/.test(r))).toBe(true);
    expect(table.some((r) => /unitree_r1 motion/.test(r))).toBe(true);
    const started = table.find((r) => r.includes("Backend") && r.includes("started"))!;
    expect(started).toContain("global"); // the active robot is Unitree: not used for a global entry
    expect(started).not.toContain("unitree_r1");
  });

  it("shows newest first", () => {
    const table = rows(render());
    expect(table[0]).toContain("script"); // the last entry recorded
  });

  it("messages are text: a script tag is escaped and the server already redacted the secret", () => {
    const html = render();
    expect(html).not.toContain("<script>");
    expect(html).toContain("&lt;script&gt;");
    expect(html).not.toContain("hunter2");
  });

  it("the selected entry shows its correlation ids as links and details as text", () => {
    const task = entries.find((e) => e.code === "task_run")!;
    const html = render({ selectedSeq: task.seq });
    const t = text(html);
    expect(t).toContain(`Task id ${task.task_id}`);
    expect(html).toMatch(/class="logs__link mono"[^>]*>booster_t2-task-/);
    expect(t).toContain("dispatched_requests");
  });

  it("a robot's native audit is shown only for a selected robot", () => {
    expect(text(render())).toContain("Select a robot to see its own audit records");
    const html = render({
      filters: { ...NO_FILTERS, robot: "unitree_r1" },
      audit: { robot_id: "unitree_r1", available: true, detail: "No R1 command audit recorded yet", location: "logs/command_sessions", entries: [], truncated: false },
    });
    expect(text(html)).toContain("No R1 command audit recorded yet");
  });

  it("filters offer all, each robot and global", () => {
    const html = render();
    expect(html).toMatch(/<option value="" selected="">All<\/option><option value="booster_t2">Booster T2<\/option><option value="unitree_r1">Unitree R1<\/option><option value="global">Global \/ backend<\/option>/);
  });
});
