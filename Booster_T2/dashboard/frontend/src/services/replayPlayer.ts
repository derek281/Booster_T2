/**
 * Replay playback actions (Stage 29), free of React so they are testable with a
 * fake clock. They read recorded data only: there is no command client here.
 * A state reply for a session or position that is no longer current is dropped,
 * so seeking never shows state from a later (or earlier) position.
 */
import { api, ApiError } from "@/services/apiClient";
import { useReplayStore } from "@/stores/replayStore";
import type { ReplaySessionInfo } from "@/types/replay";
import { fail, idleTimeline, pause, play, seek, setRate, settle, stop, tick, type Rate, type Timeline } from "@/utils/replayTimeline";

const message = (err: unknown) => (err instanceof ApiError ? err.message : "Replay read failed");
let token = 0;

export async function loadSessions(): Promise<void> {
  try {
    useReplayStore.setState({ sessions: await api.replay.sessions(), sessionsError: null });
  } catch (err) {
    useReplayStore.setState({ sessionsError: message(err) });
  }
}

/** Load the replay-visible state at `offsetNs`; replies for an older request are dropped. */
export async function loadState(sessionId: string, offsetNs: number, now: () => number): Promise<void> {
  const mine = ++token;
  try {
    const state = await api.replay.state(sessionId, offsetNs);
    const s = useReplayStore.getState();
    if (mine !== token || s.selectedId !== sessionId || state.session_id !== sessionId) return;
    useReplayStore.setState({ state, stateError: null, timeline: settle(s.timeline, now()) });
  } catch (err) {
    if (mine === token) useReplayStore.setState({ stateError: message(err) });
  }
}

export function selectSession(session: ReplaySessionInfo | null, now: () => number): void {
  token++;
  if (!session) {
    useReplayStore.setState({ selectedId: null, timeline: idleTimeline(), state: null, stateError: null });
    return;
  }
  const base = idleTimeline(session.duration_ns ?? 0);
  if (session.status !== "valid") {
    useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: fail(base, `Session is ${session.status}`) });
    return;
  }
  useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: base });
  void loadState(session.session_id, 0, now);
}

/** Change only the timeline. */
const update = (fn: (s: { timeline: Timeline }) => { timeline: Timeline }) => useReplayStore.setState((s) => fn(s));

export const replayControls = {
  play: (now: number) => update((s) => ({ timeline: play(s.timeline, now) })),
  pause: (now: number) => update((s) => ({ timeline: pause(s.timeline, now) })),
  stop: (now: () => number) => {
    update((s) => ({ timeline: stop(s.timeline) }));
    const id = useReplayStore.getState().selectedId;
    if (id) void loadState(id, 0, now);
  },
  rate: (rate: Rate, now: number) => update((s) => ({ timeline: setRate(s.timeline, rate, now) })),
  seek: (positionNs: number, now: () => number) => {
    update((s) => ({ timeline: seek(s.timeline, positionNs) }));
    const { selectedId, timeline } = useReplayStore.getState();
    if (selectedId) void loadState(selectedId, timeline.positionNs, now);
  },
  /** One playback step: advance the position and read the state there. */
  tick: (now: () => number) => {
    const before = useReplayStore.getState().timeline;
    update((s) => ({ timeline: tick(s.timeline, now()) }));
    const { selectedId, timeline } = useReplayStore.getState();
    if (selectedId && timeline.positionNs !== before.positionNs) void loadState(selectedId, timeline.positionNs, now);
  },
};
