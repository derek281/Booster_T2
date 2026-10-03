import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { Motions } from "@/hooks/useMotions";
import { formatTimestamp } from "@/utils/format";

const NO_EXECUTION = "Nothing executes: the dashboard has no motion execution path, requests are dry runs";

/**
 * Execution mode, the active motion and the last request. The mode is fixed
 * to Dry Run: the robot's catalog reports no execution path and physical
 * execution is disabled, so no motion can be active and Stop Action is
 * disabled. The last request is this page's latest dry run, as the backend
 * recorded it; nothing here is inferred.
 */
export function ExecutionControlPanel({ motions }: { motions: Motions }) {
  const { catalog, last, requestError } = motions;
  const reason = catalog?.execution_path_detail ?? "Execution path unknown";
  const notes = last?.checks.filter((c) => c.ok !== true) ?? [];
  const hazard = last?.checks.find((c) => c.name === "Hazard");
  const failed = last?.checks.filter((c) => c.ok === false).length ?? 0;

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
              <span>No physical execution</span>
            </div>
          </div>
          <div className="exec__mode exec__mode--off" aria-disabled="true" role="button" title={reason}>
            <Icon name="execution" size={20} />
            <div>
              <strong>Execute Request</strong>
              <span>Send to robot</span>
              <span>Not available: no execution path</span>
            </div>
          </div>
        </div>
      </div>

      <div className="exec__col exec__col--status" aria-label="Execution Status">
        <span className="exec__label">Active Motion</span>
        <StatusDot state="IDLE" tone="neutral" label="NONE" strong title={NO_EXECUTION} />
        {requestError && (
          <p className="inline-error tone-error" role="alert">
            {`Request refused: ${requestError}`}
          </p>
        )}
        {last ? (
          <>
            <dl className="exec__kv">
              <dt>Last Request</dt>
              <dd>{last.label}</dd>
              <dt>Requested</dt>
              <dd className="mono">{formatTimestamp(last.timestamp)}</dd>
              <dt>Result</dt>
              <dd>
                <StatusBadge
                  state={last.result}
                  tone={last.result === "DRY_RUN_OK" ? "dryrun" : "error"}
                  label={last.result === "DRY_RUN_OK" ? "DRY RUN OK" : "REJECTED"}
                  size="sm"
                  title={last.message}
                />
              </dd>
              <dt>Request</dt>
              <dd className="mono">{`#${last.seq}${last.request_id ? ` · ${last.request_id}` : ""} · ${last.mode === "dry_run" ? "dry run" : last.mode}`}</dd>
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
          <p className="exec__msg muted">No dry run requested from this page yet. The Action Log lists the robot&apos;s recorded requests.</p>
        )}
      </div>

      <button type="button" className="btn exec__stop" disabled title={NO_EXECUTION}>
        <Icon name="stop_square" size={26} />
        Stop Action
        <small className="exec__stop-note">Nothing is executing</small>
      </button>
    </Panel>
  );
}
