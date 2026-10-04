import type { ReactNode } from "react";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { correlate, refreshLogs, setFilters } from "@/services/logsQuery";
import { NO_FILTERS, useLogsStore, type LogFilters } from "@/stores/logsStore";
import { useRobotStore } from "@/stores/robotStore";
import type { LogCategory, LogEntry, NativeAudit, Severity } from "@/types/api";
import { EMPTY } from "@/utils/format";
import type { Tone } from "@/utils/status";

const SEVERITIES: Severity[] = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"];
const TONE: Record<Severity, Tone> = { DEBUG: "neutral", INFO: "info", WARN: "warn", ERROR: "error", CRITICAL: "error" };
const CATEGORIES: LogCategory[] = [
  "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety",
  "perception", "navigation", "ai", "replay", "configuration", "audit",
];
const time = (ms: number) => new Date(ms).toLocaleTimeString(undefined, { hour12: false });

function TextFilter({ label, field, value }: { label: string; field: keyof LogFilters; value: string }) {
  return (
    <label className="logs__filter">
      <span>{label}</span>
      <input value={value} onChange={(e) => setFilters({ [field]: e.target.value } as Partial<LogFilters>)} aria-label={label} maxLength={96} />
    </label>
  );
}

/** Robot (all / each robot / global), level, category, subsystem, text and correlation ids. */
export function LogFiltersPanel({ filters, paused }: { filters: LogFilters; paused: boolean }) {
  const robots = useRobotStore((s) => s.robots);
  return (
    <Panel
      title="Filters"
      className="lg-filters"
      meta={
        <>
          <button type="button" className="btn btn--sm" onClick={() => useLogsStore.setState({ paused: !paused })}>
            {paused ? "Resume" : "Pause"}
          </button>
          <button type="button" className="btn btn--sm" onClick={() => setFilters(NO_FILTERS)}>
            Clear filters
          </button>
        </>
      }
      bodyClassName="logs__filters"
    >
      <label className="logs__filter">
        <span>Robot</span>
        <select value={filters.robot} onChange={(e) => setFilters({ robot: e.target.value })} aria-label="Robot">
          <option value="">All</option>
          {robots.map((r) => (
            <option key={r.id} value={r.id}>
              {r.name}
            </option>
          ))}
          <option value="global">Global / backend</option>
        </select>
      </label>
      <label className="logs__filter">
        <span>Level</span>
        <select value={filters.minSeverity} onChange={(e) => setFilters({ minSeverity: e.target.value as Severity })} aria-label="Minimum level">
          {SEVERITIES.map((s) => (
            <option key={s} value={s}>
              {s}+
            </option>
          ))}
        </select>
      </label>
      <label className="logs__filter">
        <span>Category</span>
        <select value={filters.category} onChange={(e) => setFilters({ category: e.target.value as LogFilters["category"] })} aria-label="Category">
          <option value="">All</option>
          {CATEGORIES.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>
      </label>
      <TextFilter label="Subsystem" field="subsystem" value={filters.subsystem} />
      <TextFilter label="Search" field="search" value={filters.search} />
      <TextFilter label="Request id" field="requestId" value={filters.requestId} />
      <TextFilter label="Task id" field="taskId" value={filters.taskId} />
      <TextFilter label="Session id" field="sessionId" value={filters.sessionId} />
    </Panel>
  );
}

/** Counts per level of the entries shown. */
export function SeveritySummary({ entries }: { entries: LogEntry[] }) {
  return (
    <div className="logs__summary" aria-label="Severity summary">
      {SEVERITIES.map((s) => (
        <span key={s} className={`logs__count tone-${TONE[s]}`}>
          {s} <strong className="mono">{entries.filter((e) => e.severity === s).length}</strong>
        </span>
      ))}
    </div>
  );
}

const robotLabel = (e: LogEntry) => e.robot_id ?? "global";

/** Newest first; messages are plain text (React escapes them; no markup is rendered). */
export function LogTablePanel({ entries, selectedSeq, error }: { entries: LogEntry[]; selectedSeq: number | null; error: string | null }) {
  const rows = [...entries].reverse();
  return (
    <Panel title="Log" className="lg-table" meta={<button type="button" className="btn btn--sm" onClick={() => void refreshLogs()}>Refresh</button>}>
      <SeveritySummary entries={entries} />
      {error && <p className="inline-error tone-error">{error}</p>}
      {rows.length === 0 ? (
        <p className="muted logs__empty">No log entries match these filters.</p>
      ) : (
        <div className="table-wrap logs__wrap">
          <table className="data-table data-table--dense logs__table">
            <thead>
              <tr>
                <th>Time</th>
                <th>Level</th>
                <th>Robot</th>
                <th>Category</th>
                <th>Subsystem</th>
                <th>Message</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((e) => (
                <tr key={e.seq} className={selectedSeq === e.seq ? "logs__row--on" : undefined} onClick={() => useLogsStore.setState({ selectedSeq: e.seq })}>
                  <td className="mono">{time(e.timestamp)}</td>
                  <td className={`tone-${TONE[e.severity]}`}>{e.severity}</td>
                  <td className="mono">{robotLabel(e)}</td>
                  <td>{e.category ?? EMPTY}</td>
                  <td className="mono">{e.subsystem}</td>
                  <td className="logs__msg">{e.message}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}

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

function Correlation({ kind, id }: { kind: "requestId" | "taskId" | "sessionId"; id: string | null | undefined }) {
  if (!id) return <>{EMPTY}</>;
  return (
    <button type="button" className="logs__link mono" onClick={() => correlate(kind, id)} title="Show every entry with this id">
      {id}
    </button>
  );
}

/** The selected entry: every field, details as text, and its correlation ids. */
export function LogDetailPanel({ entry }: { entry: LogEntry | null }) {
  return (
    <Panel title="Entry Details" className="lg-detail">
      {!entry ? (
        <p className="muted logs__empty">Select an entry.</p>
      ) : (
        <>
          <Rows
            rows={[
              ["Sequence", <span key="q" className="mono">{entry.seq}</span>],
              ["Time", new Date(entry.timestamp).toISOString()],
              ["Level", <StatusBadge key="l" state={entry.severity} tone={TONE[entry.severity]} label={entry.severity} size="sm" />],
              ["Robot", entry.robot_id ?? "global (no robot)"],
              ["Category", entry.category ?? EMPTY],
              ["Code", entry.code ?? EMPTY],
              ["Execution mode", entry.execution_mode ?? EMPTY],
              ["Source", entry.source ?? "dashboard"],
              ["Request id", <Correlation key="r" kind="requestId" id={entry.request_id} />],
              ["Task id", <Correlation key="t" kind="taskId" id={entry.task_id} />],
              ["Session id", <Correlation key="s" kind="sessionId" id={entry.session_id} />],
            ]}
          />
          <p className="logs__message">{entry.message}</p>
          {entry.details && Object.keys(entry.details).length > 0 && <pre className="logs__details mono">{JSON.stringify(entry.details, null, 2)}</pre>}
        </>
      )}
    </Panel>
  );
}

/** The selected robot's own project audit (read-only), when it has one. */
export function NativeAuditPanel({ audit, error, robot }: { audit: NativeAudit | null; error: string | null; robot: string }) {
  return (
    <Panel title="Robot Native Audit" className="lg-audit">
      {!robot || robot === "global" ? (
        <p className="muted logs__empty">Select a robot to see its own audit records (read-only).</p>
      ) : error ? (
        <p className="inline-error tone-error">{error}</p>
      ) : !audit ? (
        <p className="muted logs__empty">Reading…</p>
      ) : (
        <>
          <p className="muted logs__empty">
            {audit.detail}
            {audit.location && <span className="mono"> ({audit.location})</span>}
          </p>
          {audit.entries.length > 0 && (
            <ul className="logs__audit">
              {[...audit.entries].reverse().map((e) => (
                <li key={e.seq}>
                  <span className="mono">{time(e.timestamp)}</span>
                  <span className={`tone-${TONE[e.severity]}`}>{e.severity}</span>
                  <span>{e.message}</span>
                </li>
              ))}
            </ul>
          )}
        </>
      )}
    </Panel>
  );
}
