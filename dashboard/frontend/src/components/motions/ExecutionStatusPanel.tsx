import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { Motions } from "@/hooks/useMotions";
import { formatTimestamp } from "@/utils/format";

/** Nothing executes, so the state is always IDLE; shows the last dry run's checks. */
export function ExecutionStatusPanel({ motions }: { motions: Motions }) {
  const { last, requestError } = motions;
  return (
    <Panel
      title="Execution Status"
      className="ma-status"
      meta={<StatusBadge state="IDLE" variant="solid" size="sm" tone="neutral" title="No action is executing (dry-run only)" />}
    >
      {requestError && (
        <p className="inline-error tone-error" role="alert">
          {requestError}
        </p>
      )}
      {!last ? (
        <p className="muted exec-status__empty">No dry run yet. Choose an action and press Dry Run.</p>
      ) : (
        <>
          <div className="exec-status__head">
            <strong>{last.label}</strong>
            <StatusBadge
              state={last.result}
              tone={last.result === "DRY_RUN_OK" ? "dryrun" : "error"}
              label={last.result === "DRY_RUN_OK" ? "DRY RUN OK" : "REJECTED"}
              variant="solid"
              size="sm"
            />
            <span className="mono muted">{formatTimestamp(last.timestamp)}</span>
          </div>
          <p className="exec-status__msg">{last.message}</p>
          <ul className="checks">
            {last.checks.map((c) => (
              <li key={c.name}>
                <StatusDot state={null} tone={c.ok === null ? "info" : c.ok ? "ok" : c.blocking ? "error" : "warn"} label={c.name} strong />
                <span className="checks__detail" title={c.detail}>
                  {c.detail}
                </span>
              </li>
            ))}
          </ul>
        </>
      )}
    </Panel>
  );
}
