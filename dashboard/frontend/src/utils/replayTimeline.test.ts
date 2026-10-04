/** Stage 29: the replay timeline is deterministic on an injected clock (no sleeps). */
import { describe, expect, it } from "vitest";
import { fail, idleTimeline, pause, play, positionAt, seek, setRate, settle, stop, tick } from "./replayTimeline";

const S = 1e9; // ns per second
const t0 = idleTimeline(10 * S);

describe("replay timeline", () => {
  it("starts stopped at 0 and plays from the anchor at the chosen rate", () => {
    expect(t0).toMatchObject({ status: "STOPPED", positionNs: 0, rate: 1 });
    const p = play(t0, 1000);
    expect(tick(p, 3000)).toMatchObject({ status: "PLAYING", positionNs: 2 * S });
    expect(positionAt(setRate(p, 4, 1000), 1500)).toBe(2 * S);
  });

  it("pause holds the position; play resumes from it", () => {
    const paused = pause(play(t0, 0), 2500);
    expect(paused).toMatchObject({ status: "PAUSED", positionNs: 2.5 * S, anchor: null });
    expect(tick(paused, 99_999)).toBe(paused); // no motion while paused
    expect(tick(play(paused, 10_000), 11_000).positionNs).toBe(3.5 * S);
  });

  it("a rate change keeps the position and changes only the speed", () => {
    const p = setRate(play(t0, 0), 0.25, 2000); // 2 s at 1x
    expect(p.positionNs).toBe(2 * S);
    expect(tick(p, 6000).positionNs).toBe(3 * S); // + 4 s wall at 0.25x
  });

  it("ends at the session end and replays from the start on play", () => {
    const ended = tick(play(t0, 0), 60_000);
    expect(ended).toMatchObject({ status: "ENDED", positionNs: 10 * S });
    expect(play(ended, 0).positionNs).toBe(0);
  });

  it("seek clamps, waits for the state, then resumes only if it was playing", () => {
    const s = seek(play(t0, 0), 42 * S);
    expect(s).toMatchObject({ status: "SEEKING", positionNs: 10 * S, resume: true });
    expect(settle(s, 5)).toMatchObject({ status: "ENDED" });
    const back = settle(seek(play(t0, 0), 4 * S), 100);
    expect(back).toMatchObject({ status: "PLAYING", positionNs: 4 * S });
    expect(tick(back, 1100).positionNs).toBe(5 * S);
    expect(settle(seek(t0, 3 * S), 0)).toMatchObject({ status: "PAUSED", positionNs: 3 * S });
    expect(seek(t0, -5)).toMatchObject({ positionNs: 0 });
  });

  it("stop returns to 0; an error stays an error", () => {
    expect(stop(tick(play(t0, 0), 3000))).toMatchObject({ status: "STOPPED", positionNs: 0 });
    const e = fail(t0, "Session is invalid");
    expect(play(e, 0)).toBe(e);
    expect(seek(e, S)).toBe(e);
    expect(play(idleTimeline(0), 0).status).toBe("STOPPED"); // nothing to play
  });
});
