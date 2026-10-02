import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { Motions } from "@/hooks/useMotions";
import { formatTimestamp } from "@/utils/format";

/**
 * Execution mode, status and Stop in one panel. The mode is fixed to Dry Run:
 * there is no action execution path to the robot and physical execution is
 * disabled, so nothing can be executing (IDLE) and Stop Action is disabled.
 * The status column shows the last dry-run validation.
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
              <span>Simulate only</span>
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
        <span className="exec__label">Execution Status</span>
        <StatusDot state="IDLE" tone="neutral" label="IDLE" strong title="No action is executing (dry-run only)" />
        {requestError && (
          <p className="inline-error tone-error" role="alert">
            {requestError}
          </p>
        )}
        <dl className="exec__kv">
          <dt>Last Request</dt>
          <dd>{last?.label ?? "-"}</dd>
          <dt>Requested</dt>
          <dd className="mono">{last ? formatTimestamp(last.timestamp) : "-"}</dd>
          <dt>Result</dt>
          <dd>
            {last ? (
              <StatusBadge
                state={last.result}
                tone={last.result === "DRY_RUN_OK" ? "dryrun" : "error"}
                label={last.result === "DRY_RUN_OK" ? "DRY RUN OK" : "REJECTED"}
                size="sm"
                title={last.message}
              />
            ) : (
              "-"
            )}
          </dd>
          <dt>Checks</dt>
          <dd title={last?.checks.map((c) => `${c.ok === true ? "✓" : c.ok === false ? "✗" : "•"} ${c.name}: ${c.detail}`).join("\n")}>
            {last ? `${last.checks.length - notes.length} passed · ${failed} failed · ${notes.length - failed} notes` : "-"}
          </dd>
        </dl>
        {last && <p className="exec__msg">{last.message}</p>}
        {hazard && (
          <p className="exec__hazard tone-warn" title={hazard.detail}>
            ⚠ Hazard: {hazard.detail}
          </p>
        )}
      </div>

      <button type="button" className="btn exec__stop" disabled title="Nothing is executing: actions are dry-run only">
        <Icon name="stop_square" size={26} />
        Stop Action
      </button>
    </Panel>
  );
}
