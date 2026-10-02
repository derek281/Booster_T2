import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { SensorView } from "@/hooks/useSensorView";
import { fixed, formatDegrees } from "@/utils/format";

type Vec = [number, number, number];

// Camera behind and above the robot: +X (forward) points into the page and
// to the right, +Y (left) to the left, +Z up.
const AZ = (-140 * Math.PI) / 180;
const EL = (22 * Math.PI) / 180;
const RIGHT: Vec = [-Math.sin(AZ), Math.cos(AZ), 0];
const UP: Vec = [-Math.sin(EL) * Math.cos(AZ), -Math.sin(EL) * Math.sin(AZ), Math.cos(EL)];
const SCALE = 66;
const CX = 90;
const CY = 96;

const dot = (a: Vec, b: Vec) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];

/** Body-to-world rotation for roll (x) then pitch (y); yaw is left out so the view stays readable. */
function tilt(roll: number, pitch: number) {
  const [cr, sr, cp, sp] = [Math.cos(roll), Math.sin(roll), Math.cos(pitch), Math.sin(pitch)];
  return ([x, y, z]: Vec): Vec => {
    const y1 = cr * y - sr * z;
    const z1 = sr * y + cr * z;
    return [cp * x + sp * z1, y1, -sp * x + cp * z1];
  };
}

function project(p: Vec): [number, number] {
  return [CX + SCALE * dot(p, RIGHT), CY - SCALE * dot(p, UP)];
}

const HALF: Vec = [0.28, 0.36, 0.62];
const CORNERS: Vec[] = [-1, 1].flatMap((sx) => [-1, 1].flatMap((sy) => [-1, 1].map((sz) => [sx * HALF[0], sy * HALF[1], sz * HALF[2]] as Vec)));
const FACES = [
  [0, 1, 3, 2],
  [4, 5, 7, 6],
  [0, 1, 5, 4],
  [2, 3, 7, 6],
  [0, 2, 6, 4],
  [1, 3, 7, 5],
];
const AXES: { v: Vec; label: string; color: string }[] = [
  { v: [1, 0, 0], label: "X (Forward)", color: "var(--series-vyaw)" },
  { v: [0, 1, 0], label: "Y (Left)", color: "var(--series-vx)" },
  { v: [0, 0, 1], label: "Z (Up)", color: "var(--series-vy)" },
];

function AttitudeView({ roll, pitch }: { roll: number; pitch: number }) {
  const rot = tilt(roll, pitch);
  const pts = CORNERS.map((c) => project(rot(c)));
  const origin = project([0, 0, 0]);
  return (
    <svg className="imu__view" viewBox="0 0 180 180" role="img" aria-label="Body attitude from IMU roll and pitch">
      {FACES.map((f, i) => (
        <polygon key={i} points={f.map((k) => pts[k]!.join(",")).join(" ")} className="imu__face" />
      ))}
      {AXES.map((a) => {
        const [x, y] = project(rot([a.v[0] * 1.0, a.v[1] * 1.0, a.v[2] * 1.0]));
        const [lx, ly] = project(rot([a.v[0] * 1.25, a.v[1] * 1.25, a.v[2] * 1.25]));
        return (
          <g key={a.label}>
            <line x1={origin[0]} y1={origin[1]} x2={x} y2={y} stroke={a.color} strokeWidth={2} />
            <circle cx={x} cy={y} r={2.5} fill={a.color} />
            <text x={lx} y={ly} fill={a.color} className="imu__axis" textAnchor="middle" dominantBaseline="middle">
              {a.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

const num = (v: number | null | undefined, digits = 2) => fixed(v, digits);

/** IMU from /low_state: attitude, angular velocity and linear acceleration. */
export function ImuPanel({ sensors }: { sensors: SensorView }) {
  const health = sensors.topic("low_state");
  const imu = sensors.snap?.robot_state.imu ?? null;
  const g = imu?.gyro ?? [];
  const a = imu?.acc ?? [];
  return (
    <Panel
      title="IMU (Body)"
      className="sa-imu"
      bodyClassName="imu"
      meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}
    >
      <AttitudeView roll={imu?.roll ?? 0} pitch={imu?.pitch ?? 0} />
      <div className="imu__values">
        <dl className="kv3">
          <dt>Roll</dt>
          <dd className="mono">{formatDegrees(imu?.roll, 1)}</dd>
          <dt>Pitch</dt>
          <dd className="mono">{formatDegrees(imu?.pitch, 1)}</dd>
          <dt>Yaw</dt>
          <dd className="mono">{formatDegrees(imu?.yaw, 1)}</dd>
        </dl>
        <table className="imu__table">
          <thead>
            <tr>
              <th colSpan={2}>Angular Vel (rad/s)</th>
              <th colSpan={2}>Linear Acc (m/s²)</th>
            </tr>
          </thead>
          <tbody>
            {(["x", "y", "z"] as const).map((axis, i) => (
              <tr key={axis}>
                <td>W{axis}</td>
                <td className="mono">{num(g[i])}</td>
                <td>A{axis}</td>
                <td className="mono">{num(a[i])}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </Panel>
  );
}
