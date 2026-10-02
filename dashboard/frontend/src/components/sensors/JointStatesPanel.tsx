import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { SensorView } from "@/hooks/useSensorView";
import type { JointState } from "@/types/api";
import { EMPTY, fixed } from "@/utils/format";

const num = fixed;

export const jointName = (j: JointState) => j.name ?? `joint ${j.index}`;

function peak(joints: JointState[], key: "q" | "dq" | "tau") {
  let best: JointState | null = null;
  for (const j of joints) {
    const v = j[key];
    if (v !== null && Number.isFinite(v) && (best === null || Math.abs(v) > Math.abs(best[key]!))) best = j;
  }
  return best;
}

/** Per-joint position, velocity and estimated torque from /low_state (read-only). */
export function JointStatesPanel({ sensors, expanded = false }: { sensors: SensorView; expanded?: boolean }) {
  const health = sensors.topic("low_state");
  const rs = sensors.snap?.robot_state;
  const joints = rs?.joints ?? [];
  const stats = [
    { label: "Max |Position|", key: "q" as const, unit: "rad" },
    { label: "Max |Velocity|", key: "dq" as const, unit: "rad/s" },
    { label: "Max |Effort|", key: "tau" as const, unit: "Nm" },
  ].map((s) => ({ ...s, joint: peak(joints, s.key) }));

  return (
    <Panel
      title="Joint States"
      className="sa-joints"
      bodyClassName="joints"
      meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}
    >
      <dl className="joints__stats">
        <div className="joints__stat">
          <dt>Total Joints</dt>
          <dd className="mono" title={rs?.joint_layout ? `Layout: ${rs.joint_layout}` : "Joint layout not recognised: shown by index"}>
            {joints.length || EMPTY}
          </dd>
        </div>
        {stats.map((s) => (
          <div key={s.key} className="joints__stat">
            <dt>{s.label}</dt>
            <dd className="mono" title={s.joint ? jointName(s.joint) : undefined}>
              {s.joint ? `${num(Math.abs(s.joint[s.key]!))} ${s.unit}` : EMPTY}
            </dd>
          </div>
        ))}
      </dl>
      {joints.length === 0 ? (
        <p className="muted joints__empty">No joint data from /low_state.</p>
      ) : (
        <div className={`table-wrap joints__table ${expanded ? "joints__table--full" : ""}`}>
          <table className="data-table data-table--dense">
            <thead>
              <tr>
                <th>Joint</th>
                <th>Pos (rad)</th>
                <th>Vel (rad/s)</th>
                <th>Effort (Nm)</th>
                <th>Temp (°C)</th>
                {expanded && <th>Lost</th>}
              </tr>
            </thead>
            <tbody>
              {joints.map((j) => (
                <tr key={j.index}>
                  <td className="joints__name">{jointName(j)}</td>
                  <td className="mono">{num(j.q)}</td>
                  <td className="mono">{num(j.dq)}</td>
                  <td className="mono">{num(j.tau)}</td>
                  <td className="mono">{num(j.temp_c, 0)}</td>
                  {expanded && <td className="mono">{j.lost ?? EMPTY}</td>}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
