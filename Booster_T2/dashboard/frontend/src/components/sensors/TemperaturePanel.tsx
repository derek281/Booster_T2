import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { SensorGroup, TemperatureReading, TemperatureValues } from "@/types/sensors";
import { EMPTY } from "@/utils/format";
import { SensorGroupPanel } from "./SensorGroupPanel";

// Bar scale only: no temperature limits are defined here, so the panel
// reports values and does not judge them.
const BAR_MIN = 20;
const BAR_MAX = 80;

interface Row {
  label: string;
  max: number;
  hottest: TemperatureReading;
  mean: number;
}

function summarise(label: string, readings: TemperatureReading[]): Row {
  const hottest = readings.reduce((a, b) => (b.celsius > a.celsius ? b : a));
  return { label, max: hottest.celsius, hottest, mean: readings.reduce((s, r) => s + r.celsius, 0) / readings.length };
}

/** Rows by the robot's own grouping (body part), else one row per kind ("All motor"). */
function rows(readings: TemperatureReading[]): Row[] {
  const grouped = readings.some((r) => r.group !== null);
  const order: string[] = [];
  const buckets = new Map<string, TemperatureReading[]>();
  for (const r of readings) {
    const key = grouped && r.group ? r.group : `All ${r.kind}s`;
    if (!buckets.has(key)) {
      buckets.set(key, []);
      order.push(key);
    }
    buckets.get(key)!.push(r);
  }
  return order.map((key) => summarise(key, buckets.get(key)!));
}

function TemperatureList({ values }: { values: TemperatureValues }) {
  return (
    <>
      <ul className="temps__list">
        {rows(values.readings).map((r) => {
          const pct = Math.max(0, Math.min(1, (r.max - BAR_MIN) / (BAR_MAX - BAR_MIN)));
          return (
            <li key={r.label} title={`Hottest: ${r.hottest.name} ${r.max} °C · mean ${r.mean.toFixed(1)} °C`}>
              <span className="temps__label">{r.label}</span>
              <span className="bar" aria-hidden>
                <span className="bar__fill" style={{ width: `${pct * 100}%` }} />
              </span>
              <span className="temps__value mono">{`${r.max.toFixed(0)} °C`}</span>
            </li>
          );
        })}
      </ul>
      <p className="temps__note muted">
        Max per group · {values.readings.length} sensors{values.mean_c !== null ? ` · mean ${values.mean_c} °C` : ""}
        {values.hottest ? ` · hottest ${values.hottest}` : ""}
        {values.max_c === null ? EMPTY : ""}
      </p>
    </>
  );
}

/** Temperatures the robot reports (e.g. motors), grouped as the robot groups them. */
export function TemperaturePanel({ group, sensors }: { group: SensorGroup<TemperatureValues>; sensors: RobotSensorsView }) {
  return (
    <SensorGroupPanel group={group} sensors={sensors} title="Temperatures" className="sa-temp" bodyClassName="temps">
      {(values) => <TemperatureList values={values} />}
    </SensorGroupPanel>
  );
}
