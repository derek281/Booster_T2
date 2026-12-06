import { useEffect } from "react";
import { loadSessions, replayControls } from "@/services/replayPlayer";
import { useReplayStore } from "@/stores/replayStore";

/** Playback step while playing (UI only). */
export const REPLAY_TICK_MS = 100;

/** Recorded sessions and the replay timeline (Stage 29). Independent of the active robot. */
export function useReplay() {
  const status = useReplayStore((s) => s.timeline.status);
  useEffect(() => {
    void loadSessions();
  }, []);
  useEffect(() => {
    if (status !== "PLAYING") return;
    const timer = setInterval(() => replayControls.tick(Date.now), REPLAY_TICK_MS);
    return () => clearInterval(timer);
  }, [status]);
  return useReplayStore();
}
