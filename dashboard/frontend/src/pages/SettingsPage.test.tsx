import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { applyDrafts, setDraft } from "@/services/configActions";
import { useConfigStore } from "@/stores/configStore";
import importPreview from "@/test/fixtures/config_import_preview.json";
import importRejected from "@/test/fixtures/config_import_rejected.json";
import pending from "@/test/fixtures/config_schema_pending.json";
import rejectedFixture from "@/test/fixtures/config_rejected.json";
import schema from "@/test/fixtures/config_schema.json";
import type { ConfigView } from "@/types/config";
import { SettingsPage } from "./SettingsPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const view = (v: unknown) => structuredClone(v) as ConfigView;

function render(v: ConfigView | null, extra: Partial<ReturnType<typeof useConfigStore.getState>> = {}) {
  useConfigStore.setState({ view: v, error: null, drafts: {}, result: null, rejected: [], saving: false, ...extra });
  return renderToString(
    <MemoryRouter>
      <SettingsPage />
    </MemoryRouter>,
  );
}
const section = (html: string, title: string) => {
  const start = html.indexOf(`aria-label="${title}"`);
  expect(start, title).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
const row = (html: string, key: string) => {
  const at = html.indexOf(`>${key}<`);
  expect(at, key).toBeGreaterThan(-1);
  return text(html.slice(html.lastIndexOf("<tr", at), html.indexOf("</tr>", at)));
};

describe("SettingsPage (Stage 31)", () => {
  beforeEach(() => useConfigStore.setState({ view: null, drafts: {}, rejected: [], result: null, error: null }));
  afterEach(() => vi.unstubAllGlobals());

  it("renders dashboard, common, each robot and protected sections plus changes and this browser", () => {
    const html = render(view(schema));
    let last = -1;
    for (const t of ["Dashboard", "Common policy", "Booster T2", "Unitree R1", "Protected runtime status"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
    expect(html).toContain(">Changes</h2>");
    expect(html).toContain(">This Browser</h2>");
  });

  it("each field shows its value, source and editability; environment wins over a configured value", () => {
    const html = render(view(schema));
    expect(row(html, "dashboard.telemetry_hz")).toMatch(/5 Hz.*environment.*Overridden by DASHBOARD_TELEMETRY_HZ/);
    expect(row(html, "booster_t2.limits.vx_max")).toContain("read-only: Safety-relevant");
    expect(row(html, "booster_t2.robot_topics.low_state")).toContain("restart required");
    expect(row(html, "unitree_r1.network_interface")).toContain("read-only");
  });

  it("protected runtime facts have no input", () => {
    const protectedHtml = section(render(view(schema)), "Protected runtime status");
    expect(protectedHtml).toContain("READ-ONLY FACTS");
    expect(protectedHtml).not.toMatch(/<input|<select/);
    expect(text(protectedHtml)).toContain("protected.booster_t2.hardware_acceptance NOT_ACCEPTED");
    expect(text(protectedHtml)).toMatch(/protected.unitree_r1.prerequisite.armed — runtime/); // unknown, never faked
  });

  it("a restart-required change is shown pending, never as active", () => {
    const r = row(render(view(pending)), "booster_t2.stale.robot_state_ms");
    expect(r).toMatch(/1000 ms configured 1500 ms \(after restart\)/);
    expect(r).toContain("RESTART PENDING");
  });

  it("only editable fields get inputs, and the Booster identity appears only in the Booster section", () => {
    const html = render(view(schema));
    expect(section(html, "Dashboard")).not.toContain("T2 · 31 DoF");
    expect(section(html, "Common policy")).not.toContain("T2");
    expect(section(html, "Booster T2")).toContain("T2 · 31 DoF");
    expect(section(html, "Unitree R1")).not.toMatch(/<input|<select/); // environment-owned
    const editable = view(schema).sections.flatMap((s) => s.fields).filter((f) => f.editable).length;
    expect((html.match(/aria-label="[^"]*\((booster_t2|dashboard|unitree_r1|common)\.[^"]*\)"/g) ?? []).length).toBe(editable);
  });

  it("refused values are listed with their reason and nothing is applied", async () => {
    vi.stubGlobal("fetch", () =>
      Promise.resolve(new Response(JSON.stringify(rejectedFixture), { status: 422, headers: { "Content-Type": "application/json" } })),
    );
    useConfigStore.setState({ view: view(schema), drafts: {}, rejected: [], result: null, error: null });
    setDraft("booster_t2.limits.vx_max", 9);
    await applyDrafts();
    const s = useConfigStore.getState();
    expect(s.rejected.map((r) => [r.key, r.reason])).toEqual([
      ["booster_t2.limits.vx_max", "read_only"],
      ["protected.booster_t2.hardware_acceptance", "protected"],
    ]);
    expect(s.drafts).toEqual({ "booster_t2.limits.vx_max": 9 }); // kept for correction, not applied
    expect(s.view?.revision).toBe(view(schema).revision);
  });

  it("a change is sent with the revision it was made on", async () => {
    const sent: unknown[] = [];
    vi.stubGlobal("fetch", (_url: string, init: RequestInit) => {
      sent.push(JSON.parse(String(init.body)));
      return Promise.resolve(new Response(JSON.stringify({ revision: 1, applied: ["booster_t2.teleop_defaults.vx"], pending_restart: [], environment_overridden: [], view: view(pending) }), {
        status: 200,
        headers: { "Content-Type": "application/json" },
      }));
    });
    useConfigStore.setState({ view: view(schema), drafts: {}, rejected: [], result: null, error: null });
    setDraft("booster_t2.teleop_defaults.vx", 0.1);
    await applyDrafts();
    expect(sent).toEqual([{ expected_revision: 0, values: { "booster_t2.teleop_defaults.vx": 0.1 } }]);
    expect(useConfigStore.getState()).toMatchObject({ drafts: {}, result: { applied: ["booster_t2.teleop_defaults.vx"] } });
  });

  it("the import preview lists changes, restart needs and refusals; a refused file has no enabled Apply", () => {
    const ok = text(section(render(view(schema), { preview: structuredClone(importPreview), importName: "cfg.json" } as never), "Saved Configuration"));
    expect(ok).toMatch(/dashboard\.telemetry_hz ?: 5 → 6/);
    expect(ok).toMatch(/booster_t2\.stale\.robot_state_ms ?: 1000 → 1500 \(after restart\)/);
    const html = section(render(view(schema), { preview: structuredClone(importRejected), importName: "bad.json" } as never), "Saved Configuration");
    expect(text(html)).toMatch(/protected\.booster_t2\.hardware_acceptance ?: protected/);
    expect(html).toMatch(/<button[^>]*disabled[^>]*>Apply import</);
  });
});
