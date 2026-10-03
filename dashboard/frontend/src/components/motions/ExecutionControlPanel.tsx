import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { Motions } from "@/hooks/useMotions";
import type { MotionExecution } from "@/types/motions";
import { formatAge, formatTimestamp } from "@/utils/format";
import { motionStateView } from "@/utils/motionView";

/** Why Execute is not offered, from the path's separate execution facts. */
export function executeBlockReason(execution: MotionExecution | null): string {
  if (!execution) return "Execution facts not read yet";
  const reasons = [
    execution.software_execution ? null : "no software execution path",
    execution.physical_execution ? null : "physical execution disabled",
  ].filter(Boolean);
  return reasons.length ? `Not available: ${reasons.join(", ")}` : "Not offered by the dashboard";
}

function Fact({ label, ok, yes, no }: { label: string; ok: boolean | null; yes: string; no: string }) {
  return (
    <>
      <dt>{label}</dt>
      <dd>
        <StatusBadge state={ok === null ? "UNKNOWN" : ok ? "AVAILABLE" : "UNAVAILABLE"} label={(ok === null ? "Unknown" : ok ? yes : no).toUpperCase()} size="sm" />
      </dd>
    </>
  );
}

/**
 * Execution facts, the active motion and the last request (Stage 16), from the
 * robot's motion status: nothing here is inferred. Dry run is the only mode
 * the page requests; Execute is shown with the reasons it is not available.
 */
export function ExecutionControlPanel({ motions }: { motions: Motions }) {
  const { catalog, status, requestError } = motions;
  const execution = status?.execution ?? catalog?.execution ?? null;
  const last = status?.last ?? motions.last;
  const active = status?.active ?? null;
  const reported = status?.robot_reported ?? null;
  const notes = last?.checks.filter((c) => c.ok !== true) ?? [];
  const hazard = last?.checks.find((c) => c.name === "Hazard");
  const failed = last?.checks.filter((c) => c.ok === false).length ?? 0;
  const executeReason = executeBlockReason(execution);
  const state = last ? motionStateView(last.state) : null;

  return (
    <Panel title="Execution Control" className="ma-control" bodyClassName="exec">
      <div className="exec__col exec__col--mode">
        <span className="exec__label">Execution Mode</span>
        <div className="exec__modes">
          <div className="exec__mode exec__mode--on tone-dryrun" aria-pressed="true" role="button" aria-disabled="true">
            <Icon name="info" size={20} />
            <div>
              <strong>Dry Run</strong>
              <span>Validate only</span>
              <span>Nothing is sent to the robot</span>
            </div>
          </div>
          <div className="exec__mode exec__mode--off" aria-disabled="true" role="button" title={execution?.detail ?? executeReason}>
            <Icon name="execution" size={20} />
            <div>
              <strong>Execute Request</strong>
              <span>Send to robot</span>
              <span>{executeReason}</span>
            </div>
          </div>
        </div>
        <dl className="exec__kv exec__facts" aria-label="Execution facts">
          <Fact label="Dry run" ok={execution?.dry_run ?? null} yes="Available" no="Not available" />
          <Fact label="Software execution" ok={execution?.software_execution ?? null} yes="Path present" no="No path" />
          <Fact label="Physical execution" ok={execution?.physical_execution ?? null} yes="Enabled" no="Disabled" />
          <Fact label="Cancel" ok={execution?.cancel ?? null} yes="Supported" no="Not supported" />
        </dl>
      </div>

      <div className="exec__col exec__col--status" aria-label="Motion Status">
        <span className="exec__label">Active Motion</span>
        {active ? (
          <p className="exec__active">
            <strong>{active.label}</strong> <StatusBadge state={active.state} label={motionStateView(active.state).label} size="sm" />{" "}
            <span className="mono">{active.request_id}</span>
          </p>
        ) : (
          <p className="exec__active" title={execution?.detail}>
            {status ? "No active motion" : "Motion status not read yet"}
            {status && !status.execution.software_execution && <small className="muted"> · the dashboard cannot start motions on this robot</small>}
          </p>
        )}
        <p className="exec__reported" title={reported?.detail}>
          {reported
            ? reported.received
              ? `Robot reports: ${reported.actions.length ? reported.actions.join(", ") : "no action running"}${reported.stale ? " (stale)" : ""}`
              : "Robot reports: no activity data yet"
            : "Robot reports: not available"}
        </p>
        {requestError && (
          <p className="inline-error tone-error" role="alert">
            {`Request refused: ${requestError}`}
          </p>
        )}
        <span className="exec__label">Last Request</span>
        {last && state ? (
          <>
            <dl className="exec__kv">
              <dt>Action</dt>
              <dd>{last.label}</dd>
              <dt>State</dt>
              <dd>
                <StatusBadge state={last.state} tone={state.tone} label={state.label} size="sm" title={last.message} />
              </dd>
              <dt>Request</dt>
              <dd className="mono exec__id" title={last.request_id ?? undefined}>{`${last.request_id ?? "—"} · ${last.mode === "dry_run" ? "dry run" : last.mode}`}</dd>
              <dt>Requested</dt>
              <dd className="mono">{`${formatTimestamp(last.requested_at)} · ${formatAge(Date.now() - last.requested_at)} ago`}</dd>
              <dt>Checks</dt>
              <dd title={last.checks.map((c) => `${c.ok === true ? "✓" : c.ok === false ? "✗" : "•"} ${c.name}: ${c.detail}`).join("\n")}>
                {`${last.checks.length - notes.length} passed · ${failed} failed · ${notes.length - failed} notes`}
              </dd>
            </dl>
            <p className="exec__msg">{last.message}</p>
            {hazard && (
              <p className="exec__hazard tone-warn" title={hazard.detail}>
                ⚠ Hazard: {hazard.detail}
              </p>
            )}
          </>
        ) : (
          <p className="exec__msg muted">No motion request recorded for this robot yet.</p>
        )}
      </div>

      <button type="button" className="btn exec__stop" disabled title={execution?.cancel ? "Cancel the active motion" : "Cancel is not supported: no motion can be active"}>
        <Icon name="stop_square" size={26} />
        Stop Action
        <small className="exec__stop-note">{execution?.cancel ? "No active motion" : "Not supported"}</small>
      </button>
    </Panel>
  );
}
