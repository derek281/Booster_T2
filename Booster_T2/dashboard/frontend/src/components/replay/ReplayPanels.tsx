import { useState, type ReactNode } from "react";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { api, ApiError } from "@/services/apiClient";
import { loadSessions, replayControls, selectSession } from "@/services/replayPlayer";
import { useRobotStore } from "@/stores/robotStore";
import type { ReplayFrame, ReplayIssue, ReplaySessionInfo, ReplayState } from "@/types/replay";
import type { RobotId } from "@/types/robots";
import { EMPTY } from "@/utils/format";
import { RATES, type Rate, type Timeline } from "@/utils/replayTimeline";
import type { Tone } from "@/utils/status";

const STATUS_TONE: Record<ReplaySessionInfo["status"], Tone> = { valid: "ok", empty: "neutral", invalid: "error", unsupported_schema: "error" };
const ISSUE_TONE: Record<ReplayIssue["severity"], Tone> = { info: "neutral", warning: "warn", error: "error" };
const seconds = (ns: number | null) => (ns === null ? EMPTY : `${(ns / 1e9).toFixed(2)} s`);
const now = () => Date.now();
/** Recorded payloads are shown as text (React escapes it); nothing in them is interpreted. */
const payloadText = (p: Record<string, unknown>) => JSON.stringify(p);

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="mrows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

/** Recorded, not live: shown on every replay view. */
export function ReplayModeBanner() {
  return (
    <div className="replay__banner" role="note">
      <StatusBadge state="REPLAY" tone="info" label="REPLAY" />
      <span>Recorded data, not live robot telemetry. Nothing on this page commands a robot.</span>
    </div>
  );
}

/** Recorded sessions of every robot, each with the robot that recorded it, plus a data-only import. */
export function SessionPanel({ sessions, selectedId, error }: { sessions: ReplaySessionInfo[]; selectedId: string | null; error: string | null }) {
  return (
    <Panel title="Recorded Sessions" className="rp-sessions" meta={<button type="button" className="btn btn--sm" onClick={() => void loadSessions()}>Refresh</button>}>
      {error && <p className="inline-error tone-error">{error}</p>}
      {sessions.length === 0 ? (
        <p className="muted replay__empty">No recorded sessions</p>
      ) : (
        <ul className="replay__sessions">
          {sessions.map((s) => (
            <li key={s.session_id}>
              <button type="button" className={`replay__session ${selectedId === s.session_id ? "replay__session--on" : ""}`} onClick={() => selectSession(s, now)}>
                <span className="replay__sid mono">{s.session_id}</span>
                <span className="muted">{s.robot_display_name ?? "unknown robot"}</span>
                <StatusDot state={null} tone={STATUS_TONE[s.status]} label={s.status} />
              </button>
            </li>
          ))}
        </ul>
      )}
      <ImportForm />
    </Panel>
  );
}

function ImportForm() {
  const [result, setResult] = useState<string | null>(null);
  const [robot, setRobot] = useState<"" | RobotId>("");
  // The registered robots (not the active selection): a recording names the robot that made it.
  const robots = useRobotStore((s) => s.robots);
  const onFile = async (file: File | undefined) => {
    if (!file) return;
    try {
      const r = await api.replay.import(file.name.replace(/\.jsonl?$/i, "").replace(/[^A-Za-z0-9_-]/g, "_").slice(0, 60) || "session", await file.text(), robot || undefined);
      setResult(`Imported ${r.session.session_id} (${r.stored_as})`);
      void loadSessions();
    } catch (err) {
      setResult(err instanceof ApiError ? err.message : "Import failed");
    }
  };
  return (
    <div className="replay__import">
      <label className="mform__label">
        Import a recording (data only)
        <input type="file" accept=".jsonl,.json" onChange={(e) => void onFile(e.target.files?.[0])} aria-label="Replay file" />
      </label>
      <label className="muted replay__importrobot">
        Recording robot (files without a session header)
        <select value={robot} onChange={(e) => setRobot(e.target.value as RobotId | "")}>
          <option value="">named in the file</option>
          {robots.map((r) => (
            <option key={r.id} value={r.id}>
              {r.name}
            </option>
          ))}
        </select>
      </label>
      {result && <p className="muted" role="status">{result}</p>}
    </div>
  );
}

export function SessionMetaPanel({ session }: { session: ReplaySessionInfo }) {
  return (
    <Panel title="Session" className="rp-meta" meta={<StatusBadge state={session.status} tone={STATUS_TONE[session.status]} label={session.status.toUpperCase()} size="sm" />}>
      <Rows
        rows={[
          ["Recorded by", session.robot_display_name ?? "unknown"],
          ["Session", <span key="s" className="mono">{session.session_id}</span>],
          ["Format", `${session.source_type} · schema ${session.schema_version}`],
          ["File", <span key="f" className="mono">{session.file_name}</span>],
          ["Duration", seconds(session.duration_ns)],
          ["Frames", String(session.frame_count)],
          ["Streams", session.available_streams.map((s) => `${s.name} (${s.frames})`).join(", ") || EMPTY],
        ]}
      />
      {session.notes && <p className="muted">{session.notes}</p>}
    </Panel>
  );
}

/** Play / pause / stop, speed and seek: playback on screen only. */
export function TimelinePanel({ timeline }: { timeline: Timeline }) {
  const playing = timeline.status === "PLAYING";
  const disabled = timeline.status === "ERROR" || timeline.durationNs <= 0;
  return (
    <Panel title="Timeline" className="rp-timeline" meta={<StatusBadge state={timeline.status} label={timeline.status} size="sm" />}>
      <div className="replay__controls">
        <button type="button" className="mbtn mbtn--accent" disabled={disabled} onClick={() => (playing ? replayControls.pause(now()) : replayControls.play(now()))}>
          {playing ? "Pause" : "Play"}
        </button>
        <button type="button" className="mbtn" disabled={disabled} onClick={() => replayControls.stop(now)}>
          Stop
        </button>
        <label className="replay__rate">
          Speed
          <select value={timeline.rate} disabled={disabled} onChange={(e) => replayControls.rate(Number(e.target.value) as Rate, now())} aria-label="Playback speed">
            {RATES.map((r) => (
              <option key={r} value={r}>
                {r}×
              </option>
            ))}
          </select>
        </label>
        <span className="mono replay__time">
          {seconds(timeline.positionNs)} / {seconds(timeline.durationNs)}
        </span>
      </div>
      <input
        type="range"
        className="replay__seek"
        min={0}
        max={Math.max(1, timeline.durationNs)}
        step={Math.max(1, Math.round(timeline.durationNs / 1000))}
        value={timeline.positionNs}
        disabled={disabled}
        onChange={(e) => replayControls.seek(Number(e.target.value), now)}
        aria-label="Seek"
      />
      {timeline.error && <p className="inline-error tone-error">{timeline.error}</p>}
    </Panel>
  );
}

function FrameRow({ f }: { f: ReplayFrame }) {
  return (
    <tr>
      <td className="mono">{f.stream}</td>
      <td className="mono">{seconds(f.offset_ns)}</td>
      <td className="mono">#{f.sequence}</td>
      <td className="mono replay__payload">{payloadText(f.payload)}</td>
    </tr>
  );
}

/** The latest recorded value of each stream at the position (REPLAY, recorded by the session's robot). */
export function ReplaySummaryPanel({ state, session }: { state: ReplayState | null; session: ReplaySessionInfo }) {
  return (
    <Panel title="Recorded State" className="rp-state" meta={<StatusBadge state="REPLAY" tone="info" label="REPLAY" size="sm" />}>
      <p className="muted replay__note">
        {session.robot_display_name ?? "Unknown robot"} at {seconds(state?.offset_ns ?? null)}: latest recorded frame per stream, nothing interpolated.
      </p>
      {state && state.streams.length ? (
        <div className="table-wrap">
          <table className="data-table data-table--dense">
            <thead>
              <tr>
                <th>Stream</th>
                <th>At</th>
                <th>Frame</th>
                <th>Recorded value</th>
              </tr>
            </thead>
            <tbody>
              {state.streams.map((f) => (
                <FrameRow key={f.stream} f={f} />
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <p className="muted replay__empty">No recorded state at this position.</p>
      )}
    </Panel>
  );
}

/** Recorded command and log events up to the position: history only, never re-issued. */
export function RecordedEventsPanel({ state }: { state: ReplayState | null }) {
  const events = state?.events ?? [];
  return (
    <Panel title="Recorded Events" className="rp-events">
      <p className="muted replay__note">Recorded events are shown as history. They are never sent to a robot.</p>
      {events.length ? (
        <ul className="replay__events">
          {[...events].reverse().map((e) => (
            <li key={e.sequence}>
              <StatusBadge state={e.kind} label={e.kind === "command_event" ? "RECORDED COMMAND" : e.kind.toUpperCase()} size="sm" />
              <span className="mono">{e.stream}</span>
              <span className="mono muted">{seconds(e.offset_ns)}</span>
              <span className="mono replay__payload">{payloadText(e.payload)}</span>
            </li>
          ))}
        </ul>
      ) : (
        <p className="muted replay__empty">No recorded events up to this position.</p>
      )}
    </Panel>
  );
}

export function ReplayIssuesPanel({ issues, stateError }: { issues: ReplayIssue[]; stateError: string | null }) {
  const all = [...issues, ...(stateError ? [{ severity: "error" as const, code: "read_failed", message: stateError, line: null }] : [])];
  return (
    <Panel title="Issues" className="rp-issues">
      <ul className="safety__issues">
        {all.length ? (
          all.map((i, n) => (
            <li key={n}>
              <StatusDot state={null} tone={ISSUE_TONE[i.severity]} label={i.code} />
              <span>
                {i.message}
                {i.line !== null && <span className="muted"> (line {i.line})</span>}
              </span>
            </li>
          ))
        ) : (
          <li className="muted">No issues.</li>
        )}
      </ul>
    </Panel>
  );
}
