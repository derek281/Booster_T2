import { EmptyState } from "@/components/EmptyState";
import { Panel } from "@/components/Panel";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { toneFor } from "@/utils/status";

const VISIBLE = 7;

/** Newest dashboard events (from /ws/telemetry log messages). */
export function RecentLogsPanel() {
  const logs = useTelemetryStore((s) => s.logs);
  const recent = logs.slice(-VISIBLE).reverse();
  return (
    <Panel title="Recent Logs" link={{ to: "/logs", label: "View All" }} className="ov-logs">
      {recent.length === 0 ? (
        <EmptyState title="No events yet" />
      ) : (
        <ul className="log-list">
          {recent.map((e) => (
            <li key={e.seq} className={`log-list__item tone-${toneFor(e.severity)}`}>
              <span className="log-list__dot" aria-hidden />
              <time className="log-list__time mono">
                {new Date(e.timestamp).toLocaleTimeString(undefined, { hour12: false })}
              </time>
              <span className="log-list__sev">{e.severity}</span>
              <span className="log-list__msg" title={`[${e.subsystem}] ${e.message}`}>
                {e.message}
              </span>
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}
