import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { JointReading, JointValues, SensorGroup } from "@/types/sensors";
import { EMPTY, fixed } from "@/utils/format";
import { SensorGroupPanel } from "./SensorGroupPanel";

type Quantity = "position" | "velocity" | "effort";

function peak(joints: JointReading[], key: Quantity) {
  let best: JointReading | null = null;
  for (const j of joints) {
    const v = j[key];
    if (v !== null && Number.isFinite(v) && (best === null || Math.abs(v) > Math.abs(best[key]!))) best = j;
  }
  return best;
}

/** Robot-specific per-joint detail (e.g. lost packets, motor mode), shown as key=value. */
function extras(j: JointReading): string {
  const parts = Object.entries(j.extensions)
    .filter(([, v]) => v !== null && v !== undefined)
    .map(([k, v]) => `${k}=${Array.isArray(v) ? v.join("/") : String(v)}`);
  return parts.length ? parts.join(" · ") : EMPTY;
}

function JointTable({ values, expanded }: { values: JointValues; expanded: boolean }) {
  const { joints, units, expected_count: expected, layout } = values;
  const reported = joints.filter((j) => j.reported);
  const stats = (["position", "velocity", "effort"] as const).map((key) => ({ key, joint: peak(reported, key) }));
  const label = { position: "Max |Position|", velocity: "Max |Velocity|", effort: "Max |Effort|" };
  return (
    <>
      <dl className="joints__stats">
        <div className="joints__stat">
          <dt>Joints reported</dt>
          <dd className="mono" title={layout ? `Layout: ${layout}` : "Joint layout not recognised: names from indices"}>
            {expected !== null && expected !== reported.length ? `${reported.length} of ${expected}` : reported.length}
          </dd>
        </div>
        {stats.map((s) => (
          <div key={s.key} className="joints__stat">
            <dt>{label[s.key]}</dt>
            <dd className="mono" title={s.joint?.name}>
              {s.joint ? `${fixed(Math.abs(s.joint[s.key]!))} ${units[s.key] ?? ""}` : EMPTY}
            </dd>
          </div>
        ))}
      </dl>
      <div className={`table-wrap joints__table ${expanded ? "joints__table--full" : ""}`}>
        <table className="data-table data-table--dense">
          <thead>
            <tr>
              <th>Joint</th>
              {expanded && <th>Group</th>}
              <th>Pos ({units.position ?? "?"})</th>
              <th>Vel ({units.velocity ?? "?"})</th>
              <th>Effort ({units.effort ?? "?"})</th>
              <th>Temp ({units.temperature ?? "?"})</th>
              {expanded && <th>Detail</th>}
            </tr>
          </thead>
          <tbody>
            {joints.map((j, i) => (
              <tr key={`${j.index ?? i}-${j.name}`} className={j.reported ? "" : "joints__row--missing"}>
                <td className="joints__name">{j.name}</td>
                {expanded && <td>{j.group ?? EMPTY}</td>}
                {j.reported ? (
                  <>
                    <td className="mono">{fixed(j.position)}</td>
                    <td className="mono">{fixed(j.velocity)}</td>
                    <td className="mono">{fixed(j.effort)}</td>
                    <td className="mono">{fixed(j.temperature_c, 0)}</td>
                  </>
                ) : (
                  <td colSpan={4} className="muted">
                    Not reported
                  </td>
                )}
                {expanded && <td className="muted mono">{extras(j)}</td>}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

/** Per-joint state as the robot reports it (any joint count, any names). Read-only. */
export function JointStatesPanel({
  group,
  sensors,
  expanded = false,
}: {
  group: SensorGroup<JointValues>;
  sensors: RobotSensorsView;
  expanded?: boolean;
}) {
  return (
    <SensorGroupPanel group={group} sensors={sensors} title="Joint States" className="sa-joints" bodyClassName="joints">
      {(values) => <JointTable values={values} expanded={expanded} />}
    </SensorGroupPanel>
  );
}
