/**
 * Stage 04 active-robot store, exercised through the real apiClient with a
 * stubbed fetch. Fixture robots.json is the backend's real /api/robots body.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor } from "@/types/robots";
import { selectionBlockReason, useRobotStore } from "./robotStore";

const ROBOTS = registered as RobotDescriptor[];
const booster = ROBOTS.find((r) => r.id === "booster_t2")!;
const unitree = ROBOTS.find((r) => r.id === "unitree_r1")!;
// Test-only variant: a second robot the registry would accept.
const unitreeAvailable: RobotDescriptor = { ...unitree, integration_state: "available", selectable: true };
// A robot the registry would refuse (Unitree was integration pending before Stage 19).
const unitreePending: RobotDescriptor = { ...unitree, integration_state: "integration_pending", selectable: false };

interface Backend {
  robots: RobotDescriptor[];
  activeId: string;
  selectStatus?: number;
  failList?: boolean;
}

let calls: string[] = [];

function serve(backend: Backend) {
  const json = (status: number, body: unknown) =>
    Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } }));
  vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
    const method = init?.method ?? "GET";
    calls.push(`${method} ${url}`);
    if (url === "/api/robots") return backend.failList ? json(500, { detail: "registry exploded" }) : json(200, backend.robots);
    if (url === "/api/robots/active") return json(200, { robot: backend.robots.find((r) => r.id === backend.activeId) ?? { id: backend.activeId } });
    const id = url.replace("/api/robots/active/", "");
    if (backend.selectStatus && backend.selectStatus !== 200) return json(backend.selectStatus, { detail: `${id} rejected` });
    backend.activeId = id;
    return json(200, { robot: backend.robots.find((r) => r.id === id) });
  });
}

const state = () => useRobotStore.getState();

describe("robot store", () => {
  beforeEach(() => {
    calls = [];
    useRobotStore.setState({ robots: [], active: null, status: "idle", error: null, pending: null, selectError: null });
  });
  afterEach(() => vi.unstubAllGlobals());

  it("loads the registered robots and shows Booster as the initial active robot", async () => {
    serve({ robots: ROBOTS, activeId: "booster_t2" });
    await state().load();
    expect(state().status).toBe("ready");
    expect(state().robots.map((r) => r.name)).toEqual(["Booster T2", "Unitree R1"]);
    expect(state().active?.id).toBe("booster_t2");
  });

  it("reports an empty registry instead of inventing a robot", async () => {
    serve({ robots: [], activeId: "booster_t2" });
    await state().load();
    expect(state().status).toBe("error");
    expect(state().active).toBeNull();
    expect(state().error).toMatch(/No robots are registered/);
  });

  it("reports an active robot that is not registered", async () => {
    serve({ robots: ROBOTS, activeId: "asimov" });
    await state().load();
    expect(state().status).toBe("error");
    expect(state().active).toBeNull();
    expect(state().error).toMatch(/"asimov"/);
  });

  it("surfaces an API failure", async () => {
    serve({ robots: ROBOTS, activeId: "booster_t2", failList: true });
    await state().load();
    expect(state().status).toBe("error");
    expect(state().error).toBe("registry exploded");
  });

  it("does not send a request for a robot the registry would reject", async () => {
    serve({ robots: [booster, unitreePending], activeId: "booster_t2" });
    await state().load();
    calls = [];
    await state().select("unitree_r1");
    expect(calls).toEqual([]);
    expect(state().active?.id).toBe("booster_t2");
    expect(state().selectError).toMatch(/integration pending/);
  });

  it("changes the shared active robot after a successful update", async () => {
    const backend = { robots: [booster, unitreeAvailable], activeId: "booster_t2" };
    serve(backend);
    await state().load();
    await state().select("unitree_r1");
    expect(state().active?.id).toBe("unitree_r1");
    expect(state().pending).toBeNull();
    expect(state().selectError).toBeNull();
    expect(backend.activeId).toBe("unitree_r1");
  });

  it("keeps the previous active robot when the update fails", async () => {
    serve({ robots: [booster, unitreeAvailable], activeId: "booster_t2", selectStatus: 409 });
    await state().load();
    await state().select("unitree_r1");
    expect(state().active?.id).toBe("booster_t2");
    expect(state().selectError).toBe("Could not select Unitree R1: unitree_r1 rejected");
  });

  it("only talks to the robot registry API (no runtime or command endpoints)", async () => {
    serve({ robots: [booster, unitreeAvailable], activeId: "booster_t2" });
    await state().load();
    await state().select("unitree_r1");
    await state().select("booster_t2");
    expect(calls.every((c) => /^(GET|POST) \/api\/robots(\/active(\/[a-z0-9_]+)?)?$/.test(c))).toBe(true);
    expect(calls.filter((c) => c.startsWith("POST"))).toEqual(["POST /api/robots/active/unitree_r1", "POST /api/robots/active/booster_t2"]);
  });

  it("explains why a robot cannot be selected", () => {
    expect(selectionBlockReason(booster)).toBeNull();
    expect(selectionBlockReason(unitree)).toBeNull(); // Stage 19: selectable
    expect(selectionBlockReason(unitreePending)).toMatch(/Unitree R1: integration pending/);
    expect(selectionBlockReason({ ...booster, integration_state: "unavailable", selectable: false })).toMatch(/unavailable/);
  });
});
