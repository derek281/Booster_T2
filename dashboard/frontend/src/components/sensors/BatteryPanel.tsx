import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import { EMPTY } from "@/utils/format";

const ROWS = ["Voltage", "Current", "Power", "Temperature", "Est. Runtime"];

/**
 * Battery slot. The Booster SDK has battery types on DDS (BatteryState,
 * RobotStatusDdsMsg.battery_vec), but booster_interface for ROS 2 has no
 * battery message, so nothing reaches the dashboard yet. Shows N/A, never a
 * made-up charge level.
 */
export function BatteryPanel() {
  const why = "No battery topic in booster_interface (ROS 2). The SDK's DDS BatteryState is not bridged yet.";
  return (
    <Panel title="Battery" className="sa-battery" bodyClassName="battery" meta={<StatusDot state={null} tone="neutral" label="N/A" title={why} strong />}>
      <div className="battery__ring" role="img" aria-label="Battery state of charge unknown" title={why}>
        <svg viewBox="0 0 100 100" aria-hidden>
          <circle cx="50" cy="50" r="42" className="battery__track" />
        </svg>
        <div className="battery__soc">
          <strong>{EMPTY}</strong>
          <span>SOC</span>
        </div>
      </div>
      <dl className="battery__kv">
        {ROWS.map((r) => (
          <div key={r}>
            <dt>{r}</dt>
            <dd className="mono">{EMPTY}</dd>
          </div>
        ))}
      </dl>
      <p className="battery__note muted">Battery state is not bridged to ROS 2 yet.</p>
    </Panel>
  );
}
