import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import {
  RecordedEventsPanel,
  ReplayIssuesPanel,
  ReplayModeBanner,
  ReplaySummaryPanel,
  SessionMetaPanel,
  SessionPanel,
  TimelinePanel,
} from "@/components/replay/ReplayPanels";
import { useReplay } from "@/hooks/useReplay";

/**
 * Recorded-session replay (Stage 29). Observational: recorded data of the robot
 * that recorded each session, kept apart from all live state; recorded command
 * events are shown and never re-issued.
 */
export function ReplayPage() {
  const replay = useReplay();
  const sessions = replay.sessions?.sessions ?? [];
  const session = sessions.find((s) => s.session_id === replay.selectedId) ?? null;
  return (
    <div className="page replay">
      <PageHeader title="Replay" subtitle="Recorded sessions of every robot, played back on screen only" />
      <ReplayModeBanner />
      <div className="replay__grid">
        <SessionPanel sessions={sessions} selectedId={replay.selectedId} error={replay.sessionsError} />
        {session ? (
          <>
            <SessionMetaPanel session={session} />
            <TimelinePanel timeline={replay.timeline} />
            <ReplaySummaryPanel state={replay.state} session={session} />
            <RecordedEventsPanel state={replay.state} />
            <ReplayIssuesPanel issues={[...session.issues]} stateError={replay.stateError} />
          </>
        ) : (
          <div className="rp-meta">
            <EmptyState
              title={sessions.length ? "Select a recorded session" : "No recorded sessions"}
              description={
                sessions.length
                  ? "Choose a session to play it back."
                  : `Recordings are read from: ${(replay.sessions?.roots ?? []).join("; ") || "no configured roots"}.`
              }
            />
          </div>
        )}
      </div>
    </div>
  );
}
