import { EmptyState } from "@/components/EmptyState";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { RobotIssue } from "@/types/health";
import { toneFor } from "@/utils/status";

const ATTENTION = new Set(["ERROR", "CRITICAL", "WARN"]);

export function IssueList({ issues }: { issues: RobotIssue[] }) {
  return (
    <ul className="issue-list">
      {issues.map((issue) => (
        <li key={`${issue.code}-${issue.message}`} className={`issue-list__item tone-${toneFor(issue.severity)}`}>
          <StatusBadge state={issue.severity} size="sm" />
          <span className="issue-list__msg">{issue.message}</span>
          <span className="issue-list__meta mono" title={issue.retryable ? "May clear without operator action" : undefined}>
            {`${issue.subsystem} · ${issue.code}`}
          </span>
        </li>
      ))}
    </ul>
  );
}

/**
 * What needs operator attention: the active robot's Stage 11 structured
 * issues, errors and warnings first, then notes. Messages are the backend's
 * operator text; no raw exceptions reach the backend's issues.
 */
export function AttentionPanel({ issues, stale }: { issues: RobotIssue[]; stale: string | null }) {
  const attention = issues.filter((i) => ATTENTION.has(i.severity));
  const notes = issues.filter((i) => !ATTENTION.has(i.severity));
  return (
    <Panel
      title="Attention"
      className="ov-attention"
      frozen={stale}
      meta={<StatusBadge state={attention.length ? "WARN" : "OK"} label={`${attention.length} to check`} size="sm" />}
    >
      {attention.length === 0 ? (
        <EmptyState title="No warnings or errors" description="Nothing needs operator attention for this robot." />
      ) : (
        <IssueList issues={attention} />
      )}
      {notes.length > 0 && (
        <>
          <h3 className="ov-subhead">Notes</h3>
          <IssueList issues={notes} />
        </>
      )}
    </Panel>
  );
}
