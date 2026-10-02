import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { SensorView } from "@/hooks/useSensorView";
import type { JointState } from "@/types/api";
import { EMPTY } from "@/utils/format";
import { jointName } from "./JointStatesPanel";

// Index ranges in the SDK T2 layout (JointIndexWith7DofArm).
const GROUPS: { label: string; from: number; to: number }[] = [
  { label: "Head", from: 0, to: 1 },
  { label: "Left Arm", from: 2, to: 8 },
  { label: "Right Arm", from: 9, to: 15 },
  { label: "Waist", from: 16, to: 16 },
  { label: "Left Leg", from: 17, to: 22 },
  { label: "Right Leg", from: 23, to: 28 },
];
// Bar scale only: no temperature limits are defined for the T2 here, so the
// panel reports values and does not judge them.
const BAR_MIN = 20;
const BAR_MAX = 80;

interface Row {
  label: string;
  max: number | null;
  hottest: JointState | null;
  mean: number | null;
}

function summarise(label: string, joints: JointState[]): Row {
  const valid = joints.filter((j) => j.temp_c !== null && Number.isFinite(j.temp_c));
  if (valid.length === 0) return { label, max: null, hottest: null, mean: null };
  const hottest = valid.reduce((a, b) => (b.temp_c! > a.temp_c! ? b : a));
  return { label, max: hottest.temp_c, hottest, mean: valid.reduce((s, j) => s + j.temp_c!, 0) / valid.length };
}

/** Motor temperatures from /low_state, grouped by body part (max per group). */
export function TemperaturePanel({ sensors }: { sensors: SensorView }) {
  const health = sensors.topic("low_state");
  const rs = sensors.snap?.robot_state;
  const joints = rs?.joints ?? [];
  const named = !!rs?.joint_layout;
  const rows: Row[] = named
    ? GROUPS.map((g) => summarise(g.label, joints.filter((j) => j.index >= g.from && j.index <= g.to)))
    : [summarise("All Motors", joints)];

  return (
    <Panel
      title="Temperature"
      className="sa-temp"
      bodyClassName="temps"
      meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}
    >
      <ul className="temps__list">
        {rows.map((r) => {
          const pct = r.max === null ? 0 : Math.max(0, Math.min(1, (r.max - BAR_MIN) / (BAR_MAX - BAR_MIN)));
          return (
            <li
              key={r.label}
              title={r.hottest ? `Hottest: ${jointName(r.hottest)} ${r.max} °C · mean ${r.mean!.toFixed(1)} °C` : "No data"}
            >
              <span className="temps__label">{r.label}</span>
              <span className="bar" aria-hidden>
                <span className="bar__fill" style={{ width: `${pct * 100}%` }} />
              </span>
              <span className="temps__value mono">{r.max === null ? EMPTY : `${r.max.toFixed(0)} °C`}</span>
            </li>
          );
        })}
      </ul>
      <p className="temps__note muted">
        Motor max per group{rs?.motors?.mean_temp_c != null ? ` · mean ${rs.motors.mean_temp_c} °C` : ""}. CPU, GPU and battery
        temperatures are not published.
      </p>
    </Panel>
  );
}
