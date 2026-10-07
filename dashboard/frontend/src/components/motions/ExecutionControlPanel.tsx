import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { Motions } from "@/hooks/useMotions";
import type { MotionExecution } from "@/types/motions";
import { formatAge, formatTimestamp } from "@/utils/format";
import { backendText, motionStateView, PHYSICAL_REASON_TEXT } from "@/utils/motionView";

/** Why physical execution is not offered, from the path's separate execution facts. */
export function executeBlockReason(execution: MotionExecution | null): string {
  if (!execution) return "Execution facts not read yet";
  const reasons = [
    execution.real_adapter ? null : "no hardware adapter",
    execution.physical_execution ? null : "physical execution disabled",
  ].filter(Boolean);
  return reasons.length ? `Not available: ${reasons.join(", ")}` : "Not offered by the dashboard";
}

/** Simulation availability text. */
function simulationText(execution: MotionExecution | null): string {
  if (!execution) return "Not read yet";
  return execution.simulation ? "Use Simulate on an action" : "Not available";
}

function Fact({
  label,
  ok,
  yes,
  no,
  info,
  title,
  icon,
}: {
  label: string;
  ok: boolean | null;
  yes: string;
  no: string;
  info?: string;
  title?: string;
  icon?: IconName;
}) {
  return (
    <>
      <dt title={title}>
        {icon && <Icon name={icon} size={15} />}
        {label}
      </dt>
      <dd title={title}>
        {info !== undefined ? (
          <span className="exec__info">{info}</span>
        ) : (
          <StatusBadge state={ok === null ? "UNKNOWN" : ok ? "AVAILABLE" : "UNAVAILABLE"} label={(ok === null ? "Unknown" : ok ? yes : no).toUpperCase()} size="sm" />
        )}
      </dd>
    </>
  );
}

/**
 * Execution mode, the physical execution policy and the execution facts
 * (Stages 16-21), from the robot's motion status: nothing here is inferred.
 * The page requests dry runs and simulations; physical execution is shown with
 * the reasons it is not available and has no button.
 */
export function ExecutionControlPanel({ motions }: { motions: Motions }) {
  const { catalog, status } = motions;
  const execution = status?.execution ?? catalog?.execution ?? null;
  const executeReason = executeBlockReason(execution);

  return (
    <Panel title="Execution Control" icon="execution" className="ma-control" bodyClassName="exec">
      <span className="exec__label">Execution Mode</span>
      <div className="exec__modes" aria-label="Execution Mode">
        <div className="exec__mode exec__mode--on tone-dryrun" aria-pressed="true" role="button" aria-disabled="true">
          <Icon name="replay" size={18} />
          <div>
            <strong>Dry Run</strong>
            <span>Validate only.</span>
            <span>Nothing is sent to the robot</span>
          </div>
        </div>
        <div className={`exec__mode ${execution?.simulation ? "exec__mode--on tone-info" : "exec__mode--off"}`} aria-disabled="true" role="button" title={execution?.detail}>
          <Icon name="replay" size={18} />
          <div>
            <strong>Simulate</strong>
            <span>Action lifecycle without the robot</span>
            <span>{simulationText(execution)}</span>
          </div>
        </div>
        <div className="exec__mode exec__mode--off" aria-disabled="true" role="button" title={execution?.detail ?? executeReason}>
          <Icon name="lock" size={18} />
          <div>
            <strong>Physical</strong>
            <span>Real robot motion</span>
            <span>{executeReason}</span>
          </div>
        </div>
      </div>

      <div className="exec__cols">
        <div className="exec__policy">
          {status?.physical ? (
            <details className="exec__physical">
              <summary className="exec__physical-head" title="Show why">
                <Icon name="info" size={15} />
                <span className="exec__physical-title">Physical Execution</span>
                <StatusBadge
                  state={status.physical.physical_execution_allowed ? "AVAILABLE" : "DISABLED"}
                  label={status.physical.physical_execution_allowed ? "ALLOWED" : "DISABLED"}
                  size="sm"
                />
                <StatusBadge state="TEST_LATER" tone="info" label={`ACCEPTANCE ${status.physical.hardware_acceptance.replace("_", " ")}`} size="sm" />
              </summary>
              <section className="exec__physical-body" aria-label="Physical execution policy">
                <ul className="exec__reasons">
                  {status.physical.reasons.map((r) => (
                    <li key={r}>{r === "hardware_accepted" ? `${PHYSICAL_REASON_TEXT[r]} (${status.physical!.hardware_acceptance})` : (PHYSICAL_REASON_TEXT[r] ?? r)}</li>
                  ))}
                </ul>
                {status.physical.prerequisites.some((p) => !(p.key in PHYSICAL_REASON_TEXT)) && (
                  <dl className="exec__kv" aria-label="Robot physical prerequisites">
                    {status.physical.prerequisites
                      .filter((p) => !(p.key in PHYSICAL_REASON_TEXT))
                      .map((p) => (
                        <Fact key={p.key} label={p.name} ok={p.ok} yes="Met" no="Not met" title={p.detail || undefined} />
                      ))}
                  </dl>
                )}
              </section>
            </details>
          ) : (
            <p className="exec__msg muted">{status ? "No physical execution policy reported." : "Physical execution policy not read yet."}</p>
          )}
        </div>
        <dl className="exec__kv exec__facts" aria-label="Execution facts">
          <Fact icon="replay" label="Dry run" ok={execution?.dry_run ?? null} yes="Available" no="Not available" />
          <Fact icon="pipeline" label="Action interface" ok={execution?.software_execution ?? null} yes="Present" no="No path" />
          <Fact icon="cameras" label="Simulation" ok={execution ? !!execution.simulation : null} yes="Available" no="Not available" />
          <Fact icon="sdk" label="Hardware adapter" ok={execution ? !!execution.real_adapter : null} yes="Installed" no="None" />
          <Fact icon="execution" label="Physical execution" ok={execution?.physical_execution ?? null} yes="Enabled" no="Disabled" />
          <Fact icon="stop_square" label="Cancel" ok={execution?.cancel ?? null} yes="Supported" no="Not supported" />
        </dl>
      </div>
    </Panel>
  );
}

/**
 * The active motion and the last request (Stages 16-18) from the robot's
 * motion status, with the robot's own report and (where the robot has them)
 * its session prerequisites. Stop Action stays disabled: no motion path here
 * supports cancel.
 */
export function ActiveMotionPanel({ motions }: { motions: Motions }) {
  const { catalog, status, requestError, statusError } = motions;
  const execution = status?.execution ?? catalog?.execution ?? null;
  const last = status?.last ?? motions.last;
  const active = status?.active ?? null;
  const reported = status?.robot_reported ?? null;
  const notes = last?.checks.filter((c) => c.ok !== true) ?? [];
  const hazard = last?.checks.find((c) => c.name === "Hazard");
  const failed = last?.checks.filter((c) => c.ok === false).length ?? 0;
  const state = last ? motionStateView(last.state) : null;

  const stop = (
    <button type="button" className="btn exec__stop" disabled title={execution?.cancel ? "Cancel the active motion" : "Cancel is not supported: no motion can be active"}>
      <Icon name="stop_square" size={14} />
      Stop Action
      <small className="exec__stop-note">{execution?.cancel ? "No active motion" : "Not supported"}</small>
    </button>
  );

  return (
    <Panel title="Active Motion" icon="motions" className="ma-active" bodyClassName="amotion" meta={stop}>
      <div aria-label="Motion Status" className="amotion__status">
        {statusError && (
          <p className="exec__stale tone-warn" role="status">
            {status ? `Status not current (${statusError}): last known state shown` : `Motion status unavailable: ${statusError}`}
          </p>
        )}
        {active ? (
          <p className="exec__active">
            <strong>{active.label}</strong>{" "}
            <StatusBadge state={active.state} tone={motionStateView(active.state).tone} label={motionStateView(active.state).label} size="sm" />{" "}
            <span className="mono exec__id">{`${active.request_id ?? "—"} · ${backendText(active.backend)} · ${formatAge(Date.now() - (active.started_at ?? active.requested_at))}${statusError ? " · last known" : ""}`}</span>
          </p>
        ) : (
          <p className="exec__active" title={execution?.detail}>
            {status ? "No active motion" : "Motion status not read yet"}
            {status && !status.execution.software_execution && <small className="muted"> · the dashboard cannot start motions on this robot</small>}
            {status?.execution.software_execution && !status.execution.physical_execution && <small className="muted"> · physical execution disabled</small>}
          </p>
        )}
        <p className="exec__reported" title={reported?.detail}>
          {reported
            ? reported.received
              ? `Robot reports: ${reported.actions.length ? reported.actions.join(", ") : "no action running"}${reported.stale ? " (stale)" : ""}`
              : "Robot reports: no activity data yet"
            : "Robot reports: not available"}
        </p>
      </div>

      {!!status?.prerequisites?.length && (
        <>
          <span className="exec__label">Prerequisites</span>
          <dl className="exec__kv exec__prereq" aria-label="Execution prerequisites">
            {status.prerequisites.map((p) => (
              <Fact key={p.name} label={p.name} ok={p.ok} yes="Met" no="Not met" info={p.ok === null ? p.detail : undefined} title={p.detail} />
            ))}
          </dl>
        </>
      )}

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
            <dd className="mono exec__id" title={last.request_id ?? undefined}>{`${last.request_id ?? "—"} · ${last.mode === "dry_run" ? "dry run" : last.mode} · ${backendText(last.backend)}`}</dd>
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

      {!active && !last && (
        <div className="amotion__empty">
          <Icon name="inbox" size={26} strokeWidth={1.4} />
          <strong>No active action</strong>
          <span>Select a motion from the catalog and click Dry run or Simulate.</span>
        </div>
      )}
    </Panel>
  );
}
