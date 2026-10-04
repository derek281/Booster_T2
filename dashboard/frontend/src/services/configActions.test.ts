/**
 * Stage 32: an import is previewed first and applied only by an explicit action,
 * from the revision on screen; a refused file cannot be applied; rollback and
 * apply name the revision. Nothing is changed by a preview.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { useConfigStore } from "@/stores/configStore";
import preview from "@/test/fixtures/config_import_preview.json";
import rejectedPreview from "@/test/fixtures/config_import_rejected.json";
import schema from "@/test/fixtures/config_schema.json";
import type { ConfigView } from "@/types/config";
import { applyImport, discardImport, previewImport, rollbackConfig } from "./configActions";

const view = structuredClone(schema) as ConfigView;
const CONTENT = '{"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}';

function stub(body: unknown, status = 200) {
  const sent: { url: string; method: string; body: unknown }[] = [];
  vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
    sent.push({ url, method: init.method ?? "GET", body: init.body ? JSON.parse(String(init.body)) : null });
    return Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } }));
  });
  return sent;
}

describe("configuration import / rollback", () => {
  beforeEach(() => useConfigStore.setState({ view, drafts: {}, rejected: [], result: null, error: null, importText: null, importName: null, preview: null }));
  afterEach(() => vi.unstubAllGlobals());

  it("a preview changes nothing and keeps the file text for an explicit apply", async () => {
    const sent = stub(preview);
    await previewImport("cfg.json", CONTENT);
    expect(sent).toEqual([{ url: "/api/config/import/preview", method: "POST", body: { content: CONTENT } }]);
    expect(useConfigStore.getState()).toMatchObject({ importName: "cfg.json", importText: CONTENT, preview: { can_apply: true } });
    expect(useConfigStore.getState().view?.revision).toBe(view.revision);
  });

  it("apply sends the previewed text with the revision on screen", async () => {
    stub(preview);
    await previewImport("cfg.json", CONTENT);
    const sent = stub({ revision: view.revision + 1, applied: ["dashboard.telemetry_hz"], pending_restart: [], environment_overridden: [], view });
    await applyImport();
    expect(sent).toEqual([{ url: "/api/config/import/apply", method: "POST", body: { content: CONTENT, expected_revision: view.revision } }]);
    expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null, result: { applied: ["dashboard.telemetry_hz"] } });
  });

  it("a file with refused values cannot be applied", async () => {
    stub(rejectedPreview);
    await previewImport("bad.json", CONTENT);
    expect(useConfigStore.getState().preview?.rejected.map((r) => r.reason)).toEqual(["protected"]);
    const sent = stub({});
    await applyImport();
    expect(sent).toEqual([]); // nothing sent
  });

  it("discard forgets the import; rollback names the revision", async () => {
    stub(preview);
    await previewImport("cfg.json", CONTENT);
    discardImport();
    expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null });
    const sent = stub({ revision: view.revision + 1, applied: [], pending_restart: [], environment_overridden: [], view });
    await rollbackConfig();
    expect(sent).toEqual([{ url: "/api/config/rollback", method: "POST", body: { expected_revision: view.revision } }]);
  });
});
