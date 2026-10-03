import type { ReactNode } from "react";
import robotImage from "@/assets/booster_t2.png";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { LiveView } from "@/hooks/useLiveView";
import { useRobotConfig } from "@/hooks/useRobotIdentity";
import type { DashboardSnapshot, RobotTopicKey } from "@/types/api";
import { formatDegrees } from "@/utils/format";

/**
 * Identity card. The picture is rendered from the official T2 URDF/meshes
 * (scripts/render_t2_image.py). Model/platform come from /api/config; the
 * lower rows are live robot data and show N/A or STALE when their topic is
 * missing or old.
 */
export function RobotIdentityPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  // Robot-specific config: only when the config's feed robot is the active robot.
  const identity = useRobotConfig()?.identity;
  const f = view.frozen !== null;
  const rs = snap.robot_state;

  const liveOf = (key: RobotTopicKey) => {
    const topic = rs.topics.find((t) => t.key === key);
    if (!topic || !topic.freshness.received) return "missing" as const;
    return view.ageOf(topic.freshness).stale ? ("stale" as const) : ("live" as const);
  };
  const liveRow = (key: RobotTopicKey, render: () => ReactNode): ReactNode => {
    const state = liveOf(key);
    if (state === "missing") return null;
    return <span className={state === "stale" ? "identity__stale" : undefined} title={state === "stale" ? "Stale: last received value" : undefined}>{render()}</span>;
  };

  const imu = rs.imu;
  const motors = rs.motors;
  const odo = rs.odometry;

  const rows: [string, ReactNode][] = [
    ["Model", identity?.robot_variant],
    ["Platform", identity?.ros_distro],
    [
      "Data",
      <StatusBadge
        key="src"
        state={snap.source}
        tone={snap.source === "MOCK" ? "mock" : "info"}
        label={snap.source === "MOCK" ? "MOCK" : "ROS 2 LIVE"}
        size="sm"
      />,
    ],
    ["Execution", <StatusBadge key="exec" state={f ? "STALE" : snap.robot.execution} variant="solid" size="sm" />],
    ["Body ctrl", rs.body_control && liveRow("robot_states", () => rs.body_control!.replace(/_/g, " "))],
    [
      "IMU r/p/y",
      imu && liveRow("low_state", () => (
        <span className="mono">{`${formatDegrees(imu.roll)} ${formatDegrees(imu.pitch)} ${formatDegrees(imu.yaw)}`}</span>
      )),
    ],
    [
      "Joints",
      motors &&
        liveRow("low_state", () => (
          <span className="mono">{`${motors.count} · max ${motors.max_temp_c ?? "—"} °C`}</span>
        )),
    ],
    [
      "Odometry",
      odo &&
        liveRow("odometer", () => (
          <span className="mono">{`${odo.x?.toFixed(2) ?? "—"}, ${odo.y?.toFixed(2) ?? "—"} m · ${formatDegrees(odo.theta, 0)}`}</span>
        )),
    ],
  ];

  return (
    <Panel title="Robot" className="ov-identity" bodyClassName="identity">
      <figure className="identity__figure">
        <img src={robotImage} alt="Booster T2 humanoid robot rendered from its URDF model" />
      </figure>
      <div className="identity__info">
        <h3 className="identity__name">{identity?.robot_model ?? "Booster T2"}</h3>
        <p className="identity__kind">Humanoid Robot</p>
        <dl className="identity__table">
          {rows.map(([k, v]) => (
            <div key={k} className="identity__row">
              <dt>{k}</dt>
              <dd>{v ?? <span className="muted">N/A</span>}</dd>
            </div>
          ))}
        </dl>
      </div>
    </Panel>
  );
}
