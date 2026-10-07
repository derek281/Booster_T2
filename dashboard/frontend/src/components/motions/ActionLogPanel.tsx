import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { Motions } from "@/hooks/useMotions";
import { EMPTY } from "@/utils/format";
import { motionStateView } from "@/utils/motionView";

/** The active robot's dry-run request history from the backend. Clear View only hides rows locally. */
export function ActionLogPanel({ motions }: { motions: Motions }) {
  const [clearedAfter, setClearedAfter] = useState(0);
  const labels = new Map(motions.catalog?.categories.map((c) => [c.key, c.label]));
  const rows = motions.log.filter((r) => r.seq > clearedAfter);
  return (
    <Panel
      title="Action Log"
      icon="list"
      className="ma-log"
      meta={
        <button
          type="button"
          className="btn btn--sm"
          onClick={() => setClearedAfter(motions.log[0]?.seq ?? clearedAfter)}
          title="Hide current rows in this view (backend history is kept)"
        >
          <Icon name="eraser" size={13} />
          Clear View
        </button>
      }
    >
      {motions.log.length === 0 ? (
        <div className="action-log__empty">
          <Icon name="list" size={26} strokeWidth={1.4} />
          <p className="muted">No motion requests recorded for this robot yet.</p>
          <small>Actions you run will appear here with timestamps, status and results.</small>
        </div>
      ) : rows.length === 0 ? (
        <div className="action-log__empty">
          <Icon name="list" size={26} strokeWidth={1.4} />
          <p className="muted">No requests in view (cleared; the backend history is kept).</p>
        </div>
      ) : (
        <div className="table-wrap action-log">
          <table className="data-table">
            <thead>
              <tr>
                <th>Time</th>
                <th>Action</th>
                <th>Category</th>
                <th>State</th>
                <th>Request</th>
                <th>Message</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.seq}>
                  <td className="mono">{new Date(r.requested_at).toLocaleTimeString(undefined, { hour12: false })}</td>
                  <td>{r.label}</td>
                  <td>{labels.get(r.category) ?? r.category}</td>
                  <td>
                    <StatusBadge state={r.state} tone={motionStateView(r.state).tone} label={motionStateView(r.state).label} size="sm" />
                  </td>
                  <td className="mono action-log__id" title={r.request_id ?? undefined}>
                    {r.request_id ?? EMPTY}
                  </td>
                  <td className="action-log__msg" title={r.message}>
                    {r.message}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
