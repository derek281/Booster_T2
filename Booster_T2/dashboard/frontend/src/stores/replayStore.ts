/**
 * Replay state (Stage 29): its own store, separate from every live store
 * (telemetry, health, runtime, robot-scoped snapshots). It is keyed by the
 * selected recorded session, not by the active robot: selecting another robot
 * changes nothing here, and nothing here is ever written into a live store.
 */
import { create } from "zustand";
import type { ReplaySessionList, ReplayState } from "@/types/replay";
import { idleTimeline, type Timeline } from "@/utils/replayTimeline";

export interface ReplayStoreState {
  sessions: ReplaySessionList | null;
  sessionsError: string | null;
  selectedId: string | null;
  timeline: Timeline;
  /** The replay-visible state at the timeline position (selected session only). */
  state: ReplayState | null;
  stateError: string | null;
}

export const useReplayStore = create<ReplayStoreState>()(() => ({
  sessions: null,
  sessionsError: null,
  selectedId: null,
  timeline: idleTimeline(),
  state: null,
  stateError: null,
}));
