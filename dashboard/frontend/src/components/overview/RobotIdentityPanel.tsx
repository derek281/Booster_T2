import type { ReactNode } from "react";
import robotImage from "@/assets/booster_t2.png";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { LiveView } from "@/hooks/useLiveView";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot } from "@/types/api";
import { formatDuration } from "@/utils/format";

/**
 * Identity card. The picture is rendered from the official T2 URDF/meshes
 * (scripts/render_t2_image.py). Static rows come from /api/config; only the
 * data source and execution rows are live.
 */
export function RobotIdentityPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  const identity = useTelemetryStore((s) => s.config?.identity);
  const f = view.frozen !== null;
  const rows: [string, ReactNode][] = [
    ["Model", identity?.robot_variant],
    ["SDK", identity?.sdk],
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
    ["Workstation", identity?.workstation],
    ["Dashboard up", <span key="up" className="mono">{formatDuration(snap.backend.uptime_s)}</span>],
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
