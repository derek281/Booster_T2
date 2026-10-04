import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useReplayStore } from "@/stores/replayStore";
import sessionsFixture from "@/test/fixtures/replay_sessions.json";
import emptyFixture from "@/test/fixtures/replay_sessions_empty.json";
import commandsEnd from "@/test/fixtures/replay_state_commands_end.json";
import stateMid from "@/test/fixtures/replay_state_booster_mid.json";
import type { ReplaySessionList, ReplayState } from "@/types/replay";
import { idleTimeline } from "@/utils/replayTimeline";
import { ReplayPage } from "./ReplayPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const list = sessionsFixture as ReplaySessionList;

function render(sessions: ReplaySessionList, selectedId: string | null = null, state: ReplayState | null = null) {
  const session = sessions.sessions.find((s) => s.session_id === selectedId);
  useReplayStore.setState({ sessions, selectedId, state, timeline: idleTimeline(session?.duration_ns ?? 0), sessionsError: null, stateError: null });
  return renderToString(
    <MemoryRouter>
      <ReplayPage />
    </MemoryRouter>,
  );
}
const buttons = (html: string) => (html.match(/<button[^>]*>[\s\S]*?<\/button>/g) ?? []).map((b) => text(b).trim());

describe("ReplayPage (Stage 29)", () => {
  beforeEach(() => useReplayStore.setState({ sessions: null, selectedId: null, state: null }));

  it("with no recordings it says so and invents nothing", () => {
    const html = render(emptyFixture as ReplaySessionList);
    expect(text(html)).toContain("No recorded sessions");
    expect(text(html)).toContain("Booster T2 telemetry (Section 30 JSONL)");
    expect(html).toContain(">REPLAY<");
    expect(html).not.toContain("Recorded State");
  });

  it("lists every session with the robot that recorded it and its status", () => {
    const t = text(render(list));
    for (const s of ["booster_t2-telemetry Booster T2 valid", "unitree-walk-1 Unitree R1 valid", "malformed Booster T2 invalid", "future_schema"]) {
      expect(t).toContain(s);
    }
  });

  it("a selected session: metadata, timeline, recorded state (REPLAY) and no command control", () => {
    const html = render(list, "booster_t2-telemetry", stateMid as ReplayState);
    const t = text(html);
    expect(t).toContain("Recorded by Booster T2");
    expect(t).toContain("Recorded data, not live robot telemetry");
    expect(t).toMatch(/odometry 0\.40 s #5 \{&quot;x&quot;:0\.05/);
    expect(t).toContain("nothing interpolated");
    expect(buttons(html).filter((b) => !/^booster_t2|^unitree|^empty|^partial|^booster-commands|^stale|^malformed|^out-of|^dup|^unknown|^future/.test(b))).toEqual(["Refresh", "Play", "Stop"]);
  });

  it("recorded commands are labelled as history and their payload is text, never markup", () => {
    const state = structuredClone(commandsEnd) as ReplayState;
    state.events[0]!.payload = { note: "<script>alert('x')</script>" };
    const html = render(list, "booster-commands", state);
    expect(text(html)).toContain("They are never sent to a robot");
    expect((html.match(/RECORDED COMMAND/g) ?? []).length).toBe(5);
    expect(html).not.toContain("<script>");
    expect(html).toContain("&lt;script&gt;");
  });

  it("an invalid session shows its issues and cannot be played", () => {
    useReplayStore.setState({ timeline: { ...idleTimeline(0), status: "ERROR", error: "Session is invalid" } });
    const session = list.sessions.find((s) => s.session_id === "out-of-order")!;
    useReplayStore.setState({ sessions: list, selectedId: session.session_id, state: null });
    const html = renderToString(
      <MemoryRouter>
        <ReplayPage />
      </MemoryRouter>,
    );
    expect(text(html)).toContain("timestamp_regression");
    expect(html).toMatch(/<button[^>]*disabled[^>]*>Play</);
  });
});
