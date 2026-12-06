/**
 * Stage 29: replay playback reads recorded data only; it never touches a live
 * store or a command client, a stale state reply never shows, and the active
 * robot never changes the selected session or its owner.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { useRobotStore } from "@/stores/robotStore";
import { useReplayStore } from "@/stores/replayStore";
import { useSensorStore } from "@/stores/sensorStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import registered from "@/test/fixtures/robots.json";
import sessionsFixture from "@/test/fixtures/replay_sessions.json";
import stateMid from "@/test/fixtures/replay_state_booster_mid.json";
import type { RobotDescriptor } from "@/types/robots";
import type { ReplaySessionInfo, ReplaySessionList, ReplayState } from "@/types/replay";
import { idleTimeline } from "@/utils/replayTimeline";
import { loadState, replayControls, selectSession } from "./replayPlayer";

const sessions = (sessionsFixture as ReplaySessionList).sessions;
const booster = sessions.find((s) => s.session_id === "booster_t2-telemetry")! as ReplaySessionInfo;
const malformed = sessions.find((s) => s.session_id === "malformed")! as ReplaySessionInfo;
const ROBOTS = registered as RobotDescriptor[];

function respond(body: unknown) {
  const urls: string[] = [];
  vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
    urls.push(`${init?.method ?? "GET"} ${url}`);
    return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "Content-Type": "application/json" } }));
  });
  return urls;
}

describe("replay playback", () => {
  beforeEach(() => useReplayStore.setState({ sessions: null, selectedId: null, timeline: idleTimeline(), state: null, stateError: null }));
  afterEach(() => vi.unstubAllGlobals());

  it("selecting a valid session loads its state at 0; an invalid one is an error and loads nothing", async () => {
    const urls = respond(stateMid);
    selectSession(booster, () => 0);
    await vi.waitFor(() => expect(useReplayStore.getState().state).not.toBeNull());
    expect(urls).toEqual([`GET /api/replay/sessions/booster_t2-telemetry/state?offset_ns=0`]);
    selectSession(malformed, () => 0);
    expect(useReplayStore.getState()).toMatchObject({ state: null, timeline: { status: "ERROR" } });
    expect(urls).toHaveLength(1);
  });

  it("only GETs replay routes: no command, teleop or live route is ever called", async () => {
    const urls = respond(stateMid);
    selectSession(booster, () => 0);
    replayControls.play(0);
    replayControls.tick(() => 400);
    replayControls.seek(200_000_000, () => 500);
    replayControls.rate(4, 600);
    replayControls.pause(700);
    replayControls.stop(() => 800);
    await vi.waitFor(() => expect(urls.length).toBeGreaterThanOrEqual(4));
    expect(urls.every((u) => u.startsWith("GET /api/replay/"))).toBe(true);
  });

  it("a late state reply after a seek or another selection is dropped (no state from another position)", async () => {
    let release!: (r: Response) => void;
    vi.stubGlobal("fetch", () => new Promise<Response>((r) => (release = r)));
    useReplayStore.setState({ selectedId: booster.session_id, timeline: idleTimeline(booster.duration_ns!) });
    const first = loadState(booster.session_id, 900_000_000, () => 0); // an older position
    const later = { ...(stateMid as ReplayState), offset_ns: 100 };
    vi.stubGlobal("fetch", () => Promise.resolve(new Response(JSON.stringify(later), { status: 200, headers: { "Content-Type": "application/json" } })));
    await loadState(booster.session_id, 100, () => 0); // the current seek
    release(new Response(JSON.stringify({ ...(stateMid as ReplayState), offset_ns: 900_000_000 }), { status: 200, headers: { "Content-Type": "application/json" } }));
    await first;
    expect(useReplayStore.getState().state?.offset_ns).toBe(100);
  });

  it("replay never writes live stores and a robot switch does not change the replay", async () => {
    respond(stateMid);
    useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready" });
    const telemetry = useTelemetryStore.getState().snapshot;
    const sensors = useSensorStore.getState().snapshot;
    selectSession(booster, () => 0);
    await vi.waitFor(() => expect(useReplayStore.getState().state).not.toBeNull());
    useRobotStore.setState({ active: { ...ROBOTS[1]!, integration_state: "available", selectable: true } });
    expect(useReplayStore.getState()).toMatchObject({ selectedId: "booster_t2-telemetry", state: { robot_id: "booster_t2", source: "REPLAY" } });
    expect(useTelemetryStore.getState().snapshot).toBe(telemetry);
    expect(useSensorStore.getState().snapshot).toBe(sensors);
  });
});
