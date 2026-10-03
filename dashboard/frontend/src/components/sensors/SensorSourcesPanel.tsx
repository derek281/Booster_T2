import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { SensorSnapshot } from "@/types/sensors";
import { EMPTY, formatAge } from "@/utils/format";

/** Sensor freshness: every source behind the groups (topics, streams) with its own age and rate. */
export function SensorSourcesPanel({ snapshot, sensors }: { snapshot: SensorSnapshot; sensors: RobotSensorsView }) {
  return (
    <Panel title="Sensor Freshness" className="sa-sources">
      {snapshot.sources.length === 0 ? (
        <p className="muted sources__empty">No sensor source in this backend for this robot: nothing to age.</p>
      ) : (
        <div className="table-wrap">
          <table className="data-table data-table--dense sensors__table">
            <thead>
              <tr>
                <th>Source</th>
                <th>Status</th>
                <th>Age</th>
                <th>Stale after</th>
                <th>Rate</th>
              </tr>
            </thead>
            <tbody>
              {snapshot.sources.map((s) => {
                const h = sensors.health(s);
                const age = sensors.ageOf(s.freshness);
                const after = s.freshness?.stale_after_ms;
                return (
                  <tr key={s.key} title={h.detail}>
                    <td className="mono">{s.name}</td>
                    <td>
                      <StatusDot state={null} tone={h.tone} label={h.label} />
                    </td>
                    <td className="mono">{age?.received ? formatAge(age.ageMs) : EMPTY}</td>
                    <td className="mono">{after === undefined ? EMPTY : after === 0 ? "event" : formatAge(after)}</td>
                    <td className="mono">{s.rate_hz !== null && h.live ? `${s.rate_hz.toFixed(1)} Hz` : EMPTY}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
