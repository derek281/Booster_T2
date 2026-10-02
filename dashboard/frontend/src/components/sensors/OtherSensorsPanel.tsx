import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { SensorView, TopicHealth } from "@/hooks/useSensorView";
import { formatDegrees, formatNumber } from "@/utils/format";
import { stateLabel } from "@/utils/status";

const NA: TopicHealth = { tone: "neutral", label: "N/A", live: false, detail: "No topic for this sensor" };

/** Remaining robot data sources: real topics where they exist, N/A otherwise. */
export function OtherSensorsPanel({ sensors }: { sensors: SensorView }) {
  const rs = sensors.snap?.robot_state;
  const odo = sensors.topic("odometer");
  const fall = sensors.topic("fall_down");
  const o = rs?.odometry;
  const rows: { icon: IconName; label: string; health: TopicHealth; value?: string }[] = [
    {
      icon: "locomotion",
      label: "Odometry",
      health: odo,
      value: o ? `x ${formatNumber(o.x, 2)} · y ${formatNumber(o.y, 2)} · θ ${formatDegrees(o.theta, 0)}` : undefined,
    },
    { icon: "safety", label: "Fall Detection", health: fall, value: rs?.fall_state ? stateLabel(rs.fall_state) : undefined },
    { icon: "posture", label: "Foot Contact", health: NA },
    { icon: "force", label: "Force / Torque", health: NA },
    { icon: "gps", label: "GPS", health: NA },
    { icon: "uwb", label: "UWB", health: NA },
  ];
  return (
    <Panel title="Other Sensors" className="sa-other" bodyClassName="others">
      <ul className="others__list">
        {rows.map((r) => (
          <li key={r.label} title={r.health.detail}>
            <Icon name={r.icon} size={16} />
            <span className="others__label">{r.label}</span>
            {r.value && r.health.live && <span className="others__value mono">{r.value}</span>}
            <StatusDot state={null} tone={r.health.tone} label={r.health.label} />
          </li>
        ))}
      </ul>
    </Panel>
  );
}
