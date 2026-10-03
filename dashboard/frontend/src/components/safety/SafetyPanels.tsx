import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { FactStatus, HazardousAction, SafetyFact, SafetyIssue, SafetySnapshot } from "@/types/safety";
import { EMPTY } from "@/utils/format";
import { FACT_SOURCE_LABEL, FACT_STATUS_LABEL, FACT_STATUS_TONE } from "@/utils/safetyView";

export function FactStatusBadge({ status, title }: { status: FactStatus; title?: string }) {
  return <StatusBadge state={status} tone={FACT_STATUS_TONE[status]} label={FACT_STATUS_LABEL[status]} size="sm" title={title} />;
}

/** Facts as a table: each with its own status, value and source (policy / runtime / robot / not reported). */
export function FactTable({ facts, empty = "Nothing reported" }: { facts: SafetyFact[]; empty?: string }) {
  if (facts.length === 0) return <p className="muted safety__empty">{empty}</p>;
  return (
    <div className="table-wrap">
      <table className="data-table data-table--dense safety__facts">
        <thead>
          <tr>
            <th>Fact</th>
            <th>Status</th>
            <th>Value</th>
            <th>Source</th>
            <th>Detail</th>
          </tr>
        </thead>
        <tbody>
          {facts.map((f) => (
            <tr key={f.key} data-fact={f.key} data-status={f.status}>
              <td className="safety__fact">{f.label}</td>
              <td>
                <FactStatusBadge status={f.status} />
              </td>
              <td className="mono">{f.value ?? EMPTY}</td>
              <td className={`safety__source safety__source--${f.source.toLowerCase()}`}>
                {FACT_SOURCE_LABEL[f.source]}
                {f.simulated && <span className="safety__sim"> (simulated)</span>}
              </td>
              <td className="muted">{f.detail || EMPTY}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function FactPanel({ title, facts, className, empty }: { title: string; facts: SafetyFact[]; className: string; empty?: string }) {
  return (
    <Panel title={title} className={className}>
      <FactTable facts={facts} empty={empty} />
    </Panel>
  );
}

function Tile({ label, status, value, note }: { label: string; status: FactStatus; value?: string; note?: string }) {
  return (
    <div className="safety__tile" data-tile={label}>
      <span className="safety__tile-label">{label}</span>
      <FactStatusBadge status={status} />
      {value && <span className="safety__tile-value mono">{value}</span>}
      {note && <span className="safety__tile-note muted">{note}</span>}
    </div>
  );
}

/** Policy and fact summary, side by side; deliberately no overall "safe" indicator. */
export function SafetySummaryPanel({ snapshot }: { snapshot: SafetySnapshot }) {
  const s = snapshot.summary;
  return (
    <Panel
      title="Policy & Status Summary"
      className="sf-summary"
      meta={<StatusBadge state="INFO" tone="neutral" label="OBSERVATION ONLY" size="sm" title={s.statement} />}
    >
      <p className="safety__statement">{s.statement}</p>
      <div className="safety__tiles">
        <Tile label="Movement commands" status={s.movement_commands} note="Stage 21 command policy" />
        <Tile label="Teleop STOP" status={s.stop_command} note="Stops teleop motion; not an emergency stop" />
        <Tile label="Physical execution" status={s.physical_execution} note="Stage 22 physical policy" />
        <Tile label="Hardware acceptance" status={s.hardware_acceptance === "ACCEPTED" ? "MET" : "NOT_MET"} value={s.hardware_acceptance} />
      </div>
      <ul className="safety__counts">
        <li>
          <strong className="mono">{s.unknown_facts}</strong> unknown facts
        </li>
        <li>
          <strong className="mono">{s.warnings}</strong> warnings
        </li>
        <li>
          <strong className="mono">{s.faults}</strong> faults
        </li>
      </ul>
    </Panel>
  );
}

const SEVERITY_TONE = { DEBUG: "neutral", INFO: "info", WARN: "warn", ERROR: "error", CRITICAL: "error" } as const;

/** Active warnings and faults from the robot's health (Stage 11) and its reported facts. */
export function SafetyIssuesPanel({ issues, facts }: { issues: SafetyIssue[]; facts: SafetyFact[] }) {
  const flagged = facts.filter((f) => f.status === "WARNING" || f.status === "FAULT");
  const shown = issues.filter((i) => i.severity !== "DEBUG");
  return (
    <Panel title="Active Warnings & Faults" className="sf-issues">
      {flagged.length === 0 && shown.length === 0 ? (
        <p className="muted safety__empty">No warning or fault reported. Unknown facts are listed above as Unknown, not as normal.</p>
      ) : (
        <ul className="safety__issues">
          {flagged.map((f) => (
            <li key={`f-${f.key}`}>
              <FactStatusBadge status={f.status} />
              <span>
                {f.label}: {f.value ?? EMPTY}
              </span>
              <span className="muted">{FACT_SOURCE_LABEL[f.source]}</span>
            </li>
          ))}
          {shown.map((i, n) => (
            <li key={`i-${i.code}-${n}`}>
              <StatusBadge state={i.severity} tone={SEVERITY_TONE[i.severity]} label={i.severity} size="sm" />
              <span>{i.message}</span>
              <span className="muted">
                {FACT_SOURCE_LABEL[i.source]} · {i.subsystem}
              </span>
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}

/** Hazardous and protected actions from the robot's motion catalog; protected ones are dry run only. */
export function HazardousActionsPanel({ actions, detail }: { actions: HazardousAction[]; detail: string }) {
  return (
    <Panel title="Hazardous Actions" className="sf-hazards">
      <p className="muted safety__note">{detail}</p>
      {actions.length > 0 && (
        <div className="table-wrap">
          <table className="data-table data-table--dense">
            <thead>
              <tr>
                <th>Action</th>
                <th>Protection</th>
                <th>Modes offered</th>
                <th>Hazard</th>
              </tr>
            </thead>
            <tbody>
              {actions.map((a) => (
                <tr key={a.action_id} data-action={a.action_id}>
                  <td>{a.label}</td>
                  <td>
                    {a.protected ? (
                      <StatusBadge state="PROTECTED" tone="warn" label="PROTECTED · DRY RUN ONLY" size="sm" title={a.detail} />
                    ) : (
                      <StatusBadge state="INFO" tone="neutral" label="Hazard noted" size="sm" />
                    )}
                  </td>
                  <td className="mono">{a.modes.join(", ")}</td>
                  <td className="muted">{a.hazard ?? EMPTY}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
