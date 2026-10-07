import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { BatteryValues, SensorGroup } from "@/types/sensors";
import { EMPTY, fixed, formatBool } from "@/utils/format";
import { SensorGroupPanel } from "./SensorGroupPanel";

/** Charge below these shows as low (red) / warning (amber). */
const LOW_PERCENT = 15;
const WARN_PERCENT = 30;

/**
 * Power / battery. Values appear only when the robot reports them; otherwise
 * the group's state and reason (not reported, not available, ...) are shown,
 * never a made-up charge level.
 */
export function BatteryPanel({ group, sensors }: { group: SensorGroup<BatteryValues>; sensors: RobotSensorsView }) {
  return (
    <SensorGroupPanel group={group} sensors={sensors} title="Power / Battery" className="sa-battery" bodyClassName="battery">
      {(v) => (
        <>
          {v.percent !== null && (
            <div className={`battery__gauge battery__gauge--${v.percent < LOW_PERCENT ? "low" : v.percent < WARN_PERCENT ? "warn" : "ok"}`}>
              <span className="battery__gauge-fill" style={{ ["--pct" as string]: `${Math.min(100, Math.max(0, v.percent))}%` }} />
              <span className="battery__gauge-text">{`${fixed(v.percent, 0)} %`}</span>
            </div>
          )}
        <dl className="battery__kv">
          {[
            ["Charge", v.percent === null ? EMPTY : `${fixed(v.percent, 0)} %`],
            ["Voltage", v.voltage_v === null ? EMPTY : `${fixed(v.voltage_v, 1)} V`],
            ["Current", v.current_a === null ? EMPTY : `${fixed(v.current_a, 1)} A`],
            ["Temperature", v.temperature_c === null ? EMPTY : `${fixed(v.temperature_c, 0)} °C`],
            ["Charging", formatBool(v.charging)],
          ].map(([k, value]) => (
            <div key={k}>
              <dt>{k}</dt>
              <dd className="mono">{value}</dd>
            </div>
          ))}
        </dl>
        </>
      )}
    </SensorGroupPanel>
  );
}
