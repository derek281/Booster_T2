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

/** Above this share the bar turns to a warning colour. */
const BUSY_PERCENT = 85;

const pct = (value: number | null) => (value === null ? EMPTY : `${fixed(value, 0)} %`);

/** One load bar: label, the share as a bar, and its detail ("42 % · 16 cores"). */
function LoadBar({ label, percent, text }: { label: string; percent: number | null; text: (string | false | null | 0 | undefined)[] }) {
  const width = percent === null ? 0 : Math.min(100, Math.max(0, percent));
  return (
    <div className={`netc__bar ${percent !== null && percent >= BUSY_PERCENT ? "netc__bar--busy" : ""}`}>
      <span className="netc__bar-label">{label}</span>
      <span className="netc__bar-track" aria-hidden>
        <span className="netc__bar-fill" style={{ ["--pct" as string]: `${width}%` }} />
      </span>
      <span className="netc__bar-text mono">{text.filter(Boolean).join(" · ")}</span>
    </div>
  );
}

/**
 * Whether robot data reaches this backend (network), and compute load: the robot's own where it reports it,
 * otherwise the dashboard computer's (origin DASHBOARD), labelled as such.
 */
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
          <>
            {compute.origin === "DASHBOARD" && (
              <p className="netc__whose" title={compute.reason}>
                {`${compute.source ?? "Dashboard computer"}: the robot does not report its own load`}
              </p>
            )}
            <div className="netc__bars">
              <LoadBar
                label="CPU"
                percent={v.cpu_percent}
                text={[pct(v.cpu_percent), v.cpu_cores && `${v.cpu_cores} cores`, v.load_1m !== null && `load ${fixed(v.load_1m, 1)}`]}
              />
              <LoadBar
                label="Memory"
                percent={v.memory_percent}
                text={[pct(v.memory_percent), v.memory_used_gb !== null && v.memory_total_gb !== null && `${fixed(v.memory_used_gb, 1)} / ${fixed(v.memory_total_gb, 1)} GB`]}
              />
              {v.gpu_name && <LoadBar label="GPU" percent={v.gpu_percent} text={[pct(v.gpu_percent), v.gpu_name]} />}
              {v.gpu_memory_percent !== null && <LoadBar label="GPU memory" percent={v.gpu_memory_percent} text={[pct(v.gpu_memory_percent)]} />}
            </div>
            <dl className="kv3">
              <dt>CPU temp.</dt>
              <dd className="mono">{v.cpu_temperature_c === null ? "Not reported" : `${fixed(v.cpu_temperature_c, 0)} °C`}</dd>
              {v.gpu_name && (
                <>
                  <dt>GPU temp.</dt>
                  <dd className="mono">{v.gpu_temperature_c === null ? EMPTY : `${fixed(v.gpu_temperature_c, 0)} °C`}</dd>
                </>
              )}
              {compute.origin === "DASHBOARD" && (
                <>
                  <dt>Perception</dt>
                  <dd className="mono" title="The perception worker's CPU, in cores × 100 (Perception page)">
                    {v.perception_cpu_percent === null ? "Not running" : `${fixed(v.perception_cpu_percent, 0)} % of a core`}
                  </dd>
                </>
              )}
            </dl>
          </>
        )}
      />
    </Panel>
  );
}
