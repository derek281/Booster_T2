import type { ReactNode } from "react";
import { Panel } from "@/components/Panel";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { ComputeValues, NetworkValues, SensorGroup } from "@/types/sensors";
import { EMPTY, fixed } from "@/utils/format";
import { GroupNotice, GroupStatus } from "./SensorGroupPanel";

function Section<V>({ group, sensors, render }: { group: SensorGroup<V>; sensors: RobotSensorsView; render: (v: V) => ReactNode }) {
  const health = sensors.health(group);
  return (
    <div className="netc__section" aria-label={group.label}>
      <div className="netc__head">
        <span className="netc__title">{group.label}</span>
        <GroupStatus health={health} />
      </div>
      {group.available && group.values !== null ? render(group.values) : <GroupNotice group={group} health={health} />}
    </div>
  );
}

/** Whether robot data reaches this backend (network) and the robot's compute load, where reported. */
export function NetworkComputePanel({
  network,
  compute,
  sensors,
}: {
  network: SensorGroup<NetworkValues>;
  compute: SensorGroup<ComputeValues>;
  sensors: RobotSensorsView;
}) {
  return (
    <Panel title="Network & Compute" className="sa-net" bodyClassName="netc">
      <Section
        group={network}
        sensors={sensors}
        render={(v) => (
          <dl className="kv3">
            <dt>Transport</dt>
            <dd>{v.transport}</dd>
            <dt>Link</dt>
            <dd className="mono">{v.link}</dd>
            <dt>Detail</dt>
            <dd className="muted">{v.detail || EMPTY}</dd>
          </dl>
        )}
      />
      <Section
        group={compute}
        sensors={sensors}
        render={(v) => (
          <dl className="kv3">
            <dt>CPU</dt>
            <dd className="mono">{v.cpu_percent === null ? EMPTY : `${fixed(v.cpu_percent, 0)} %`}</dd>
            <dt>Memory</dt>
            <dd className="mono">{v.memory_percent === null ? EMPTY : `${fixed(v.memory_percent, 0)} %`}</dd>
            <dt>CPU temp.</dt>
            <dd className="mono">{v.cpu_temperature_c === null ? EMPTY : `${fixed(v.cpu_temperature_c, 0)} °C`}</dd>
          </dl>
        )}
      />
    </Panel>
  );
}
