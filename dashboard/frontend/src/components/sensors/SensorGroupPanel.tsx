import type { ReactNode } from "react";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { SensorGroup } from "@/types/sensors";
import type { SensorHealth } from "@/utils/sensorView";

/** Why a group shows no values: its state in words, the backend's reason and known hardware. */
export function GroupNotice({ group, health }: { group: SensorGroup; health: SensorHealth }) {
  return (
    <div className="snotice" role="status">
      <strong className={`snotice__state tone-${health.tone}`}>{health.label}</strong>
      <span className="snotice__reason">{health.detail}</span>
      {group.devices.length > 0 && <span className="snotice__devices muted">Hardware: {group.devices.join(", ")}</span>}
    </div>
  );
}

export function GroupStatus({ health }: { health: SensorHealth }) {
  return <StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />;
}

interface SensorGroupPanelProps<V> {
  group: SensorGroup<V>;
  sensors: RobotSensorsView;
  title?: string;
  className?: string;
  bodyClassName?: string;
  /** Rendered only with values (LIVE / STALE); otherwise the group says why it has none. */
  children: (values: V) => ReactNode;
}

/**
 * One sensor group of the common model. Values are rendered only when the
 * backend sent them; stale values carry the panel's "not live" banner.
 */
export function SensorGroupPanel<V>({ group, sensors, title, className = "", bodyClassName = "", children }: SensorGroupPanelProps<V>) {
  const health = sensors.health(group);
  const values = group.available ? group.values : null;
  return (
    <Panel
      title={title ?? group.label}
      className={className}
      bodyClassName={bodyClassName}
      meta={<GroupStatus health={health} />}
      frozen={values !== null && health.state === "STALE" ? `Stale: ${health.detail}` : null}
    >
      {values !== null ? children(values) : <GroupNotice group={group} health={health} />}
    </Panel>
  );
}
