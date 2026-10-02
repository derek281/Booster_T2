import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { SensorView } from "@/hooks/useSensorView";
import { EMPTY } from "@/utils/format";

/** Details layout: every robot topic the dashboard reads, with its health. */
export function RobotTopicsPanel({ sensors }: { sensors: SensorView }) {
  const topics = sensors.live.snapshot?.robot_state.topics ?? [];
  return (
    <Panel title="Robot Topics" className="sa-topics">
      <div className="table-wrap">
        <table className="data-table data-table--dense sensors__table">
          <thead>
            <tr>
              <th>Topic</th>
              <th>Status</th>
              <th>Rate</th>
              <th>Detail</th>
            </tr>
          </thead>
          <tbody>
            {topics.map((t) => {
              const h = sensors.topic(t.key);
              return (
                <tr key={t.key}>
                  <td className="mono">{t.topic}</td>
                  <td>
                    <StatusDot state={null} tone={h.tone} label={h.label} />
                  </td>
                  <td className="mono">{t.rate_hz && h.live ? `${t.rate_hz.toFixed(1)} Hz` : EMPTY}</td>
                  <td className="muted">{h.detail}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </Panel>
  );
}
