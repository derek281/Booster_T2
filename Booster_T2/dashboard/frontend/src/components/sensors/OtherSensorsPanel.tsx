import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { SensorSnapshot } from "@/types/sensors";
import { fixed, formatDegrees } from "@/utils/format";
import type { SensorHealth } from "@/utils/sensorView";

interface Row {
  key: string;
  icon: IconName;
  label: string;
  health: SensorHealth;
  value?: string;
}

/** Odometry, contact and the robot's own extra sensors (e.g. a fall detector); values only while live. */
export function OtherSensorsPanel({ snapshot, sensors }: { snapshot: SensorSnapshot; sensors: RobotSensorsView }) {
  const odo = snapshot.odometry.values;
  const contact = snapshot.contact.values;
  const rows: Row[] = [
    {
      key: "odometry",
      icon: "locomotion",
      label: "Odometry",
      health: sensors.health(snapshot.odometry),
      value: odo
        ? `x ${fixed(odo.x)} ${odo.units.position ?? ""} · y ${fixed(odo.y)} · yaw ${formatDegrees(odo.yaw, 0)}${odo.frame ? ` (${odo.frame})` : ""}`
        : undefined,
    },
    {
      key: "contact",
      icon: "posture",
      label: "Contact",
      health: sensors.health(snapshot.contact),
      value: contact
        ? Object.entries(contact.contacts)
            .map(([k, v]) => `${k} ${v === null ? "?" : v ? "on" : "off"}`)
            .join(" · ")
        : undefined,
    },
    ...snapshot.robot_specific.map(
      (s): Row => ({ key: s.key, icon: "safety", label: s.label, health: sensors.health(s), value: s.value ?? undefined }),
    ),
  ];
  return (
    <Panel title="Other Sensors" className="sa-other" bodyClassName="others">
      <ul className="others__list">
        {rows.map((r) => (
          <li key={r.key} title={r.health.detail}>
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
