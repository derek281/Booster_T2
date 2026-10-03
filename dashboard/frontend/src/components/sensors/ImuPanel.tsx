import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { ImuValues, SensorGroup } from "@/types/sensors";
import { fixed, formatDegrees } from "@/utils/format";
import { SensorGroupPanel } from "./SensorGroupPanel";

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

function ImuValuesView({ values }: { values: ImuValues }) {
  const o = values.orientation;
  const w = values.angular_velocity;
  const a = values.linear_acceleration;
  const q = values.quaternion;
  const tilt = o && o.roll !== null && o.pitch !== null ? { roll: o.roll, pitch: o.pitch } : null;
  return (
    <>
      {tilt ? (
        <AttitudeView roll={tilt.roll} pitch={tilt.pitch} />
      ) : (
        <p className="imu__noview muted">Roll / pitch not reported: no attitude view</p>
      )}
      <div className="imu__values">
        <dl className="kv3">
          <dt>Roll</dt>
          <dd className="mono">{formatDegrees(o?.roll, 1)}</dd>
          <dt>Pitch</dt>
          <dd className="mono">{formatDegrees(o?.pitch, 1)}</dd>
          <dt>Yaw</dt>
          <dd className="mono">{formatDegrees(o?.yaw, 1)}</dd>
          {q && (
            <>
              <dt>Quaternion</dt>
              <dd className="mono" title="w, x, y, z">
                {[q.w, q.x, q.y, q.z].map((v) => num(v, 3)).join(" ")}
              </dd>
            </>
          )}
        </dl>
        <table className="imu__table">
          <thead>
            <tr>
              <th colSpan={2}>Angular Vel ({w?.unit ?? "not reported"})</th>
              <th colSpan={2}>Linear Acc ({a?.unit ?? "not reported"})</th>
            </tr>
          </thead>
          <tbody>
            {(["x", "y", "z"] as const).map((axis) => (
              <tr key={axis}>
                <td>W{axis}</td>
                <td className="mono">{num(w?.[axis])}</td>
                <td>A{axis}</td>
                <td className="mono">{num(a?.[axis])}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {values.frame && <span className="imu__frame muted">Frame: {values.frame}</span>}
      </div>
    </>
  );
}

/** IMU of the active robot: orientation, angular velocity and linear acceleration, with their units. */
export function ImuPanel({ group, sensors }: { group: SensorGroup<ImuValues>; sensors: RobotSensorsView }) {
  return (
    <SensorGroupPanel group={group} sensors={sensors} title="IMU" className="sa-imu" bodyClassName="imu">
      {(values) => <ImuValuesView values={values} />}
    </SensorGroupPanel>
  );
}
