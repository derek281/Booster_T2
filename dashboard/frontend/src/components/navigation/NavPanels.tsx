import { useState, type ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { TopicHealth } from "@/hooks/useSensorView";
import { ApiError, api } from "@/services/apiClient";
import { odomSpeed, trailLength } from "@/stores/odometryTrail";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot } from "@/types/api";
import { EMPTY, fixed } from "@/utils/format";

export const NO_NAV = "Navigation stack not integrated yet (no SLAM, planner or controller)";
const NO_STREAM = "Camera stream not integrated yet";

/** Camera slot sized for the navigation row. Never shows a fake feed. */
export function NavCameraPanel({ title, className }: { title: string; className?: string }) {
  return (
    <Panel title={title} className={`navcam ${className ?? ""}`} meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" />}>
      <div className="navcam__frame" role="img" aria-label={`${title}: no signal`}>
        <span className="cam__badge cam__badge--off">
          <span className="cam__dot" aria-hidden /> NO SIGNAL
        </span>
        <span className="cam__meta mono">
          {EMPTY} × {EMPTY} · {EMPTY} FPS
        </span>
        <div className="scam__empty">
          <Icon name="camera_off" size={32} strokeWidth={1.4} />
          <span>{NO_STREAM}</span>
        </div>
      </div>
    </Panel>
  );
}

export function PointCloudPanel() {
  return (
    <Panel title="3D Map (Point Cloud)" className="na-cloud" meta={<StatusDot state={null} tone="neutral" label="N/A" title="No point cloud source" strong />}>
      <div className="navcloud">
        <Icon name="lidar" size={34} strokeWidth={1.3} />
        <strong>No point cloud source</strong>
        <span>Needs a depth stream or LiDAR plus a mapping node.</span>
      </div>
    </Panel>
  );
}

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="navrows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

const na = (title = NO_NAV) => <StatusDot state={null} tone="neutral" label="N/A" title={title} />;
const deg = (rad: number | null | undefined) => (rad === null || rad === undefined ? "" : ` (${fixed((rad * 180) / Math.PI, 0)}°)`);

/** Navigation stack status (none yet) and the real odometry pose. */
export function NavStatusPanel({ snap, odom }: { snap: DashboardSnapshot | null; odom: TopicHealth }) {
  const o = odom.live ? snap?.robot_state.odometry : null;
  return (
    <Panel title="Navigation Status" className="na-status" bodyClassName="navstatus" meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" title={NO_NAV} />}>
      <Rows
        rows={[
          ["Odometry", <StatusDot key="o" state={null} tone={odom.tone} label={odom.label} title={odom.detail} />],
          ["Localization", na()],
          ["Map", na()],
          ["Planner", na()],
          ["Controller", na()],
        ]}
      />
      <div className="navstatus__poses">
        <div>
          <h3 title="From /odometer_state (odometry frame)">Current Pose</h3>
          <Rows
            rows={[
              ["x", <span key="x" className="mono">{o ? `${fixed(o.x)} m` : EMPTY}</span>],
              ["y", <span key="y" className="mono">{o ? `${fixed(o.y)} m` : EMPTY}</span>],
              ["yaw", <span key="t" className="mono">{o ? `${fixed(o.theta)} rad${deg(o.theta)}` : EMPTY}</span>],
            ]}
          />
        </div>
        <div>
          <h3 title={NO_NAV}>Goal Pose</h3>
          <Rows
            rows={[
              ["x", EMPTY],
              ["y", EMPTY],
              ["yaw", EMPTY],
            ]}
          />
        </div>
      </div>
    </Panel>
  );
}

const CONTROLS: { label: string; icon: IconName }[] = [
  { label: "Set Goal", icon: "map_pin" },
  { label: "Cancel Goal", icon: "error" },
  { label: "Clear Map", icon: "refresh" },
  { label: "Pause", icon: "uptime" },
  { label: "Resume", icon: "replay" },
];

/**
 * Goal and map controls need a navigation stack, so they are disabled.
 * Stop is real: it is the teleop STOP (zero velocity, deadman and execute
 * released through the ROS teleop core), which only ever restricts motion.
 * It goes to the active robot by its explicit id (Stage 14); a robot without
 * a teleop path refuses it with the backend's reason.
 */
export function NavControlsPanel() {
  const robotId = useRobotStore((s) => s.active?.id ?? null);
  const [result, setResult] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const stop = async () => {
    if (!robotId) return;
    setBusy(true);
    try {
      await api.teleop(robotId).stop();
      setResult({ ok: true, text: "STOP sent to the teleop core" });
    } catch (err) {
      setResult({ ok: false, text: err instanceof ApiError ? err.message : "STOP request failed" });
    } finally {
      setBusy(false);
    }
  };
  return (
    <Panel title="Navigation Controls" className="na-controls" bodyClassName="navctl">
      <div className="navctl__grid">
        {CONTROLS.map((c) => (
          <button key={c.label} type="button" className="navctl__btn" disabled title={NO_NAV}>
            <Icon name={c.icon} size={20} />
            {c.label}
          </button>
        ))}
        <button
          type="button"
          className="navctl__btn navctl__btn--stop"
          onClick={() => void stop()}
          disabled={busy || !robotId}
          title="Teleop STOP: zero velocity, deadman and execute released"
        >
          <Icon name="stop_square" size={20} />
          Stop
        </button>
      </div>
      {result && (
        <p className={`navctl__result ${result.ok ? "tone-ok" : "tone-error"}`} role="status">
          {result.text}
        </p>
      )}
    </Panel>
  );
}

function Field({ label, value, title }: { label: string; value: string; title?: string }) {
  return (
    <div className="navfield" title={title}>
      <span>{label}</span>
      <span className="navfield__box mono">{value}</span>
    </div>
  );
}

/** Planner settings: none exist yet; Max Speed shows the real teleop limit. */
export function PathPlanningPanel({ snap }: { snap: DashboardSnapshot | null }) {
  const vx = snap?.limits.vx_max;
  return (
    <Panel title="Path Planning" className="na-plan" bodyClassName="navform">
      <Field label="Planner" value="Not configured" title={NO_NAV} />
      <Field label="Goal Tolerance" value={EMPTY} title={NO_NAV} />
      <Field label="Replan Timeout" value={EMPTY} title={NO_NAV} />
      <Field label="Max Speed" value={vx != null ? `${vx.toFixed(2)} m/s` : EMPTY} title="Forward speed limit of the teleop core (vx_max); no planner limit yet" />
    </Panel>
  );
}

export function ObstacleSettingsPanel() {
  return (
    <Panel title="Obstacle Detection (Waist Depth)" className="na-obst" bodyClassName="navform">
      <Field label="Min Distance" value={EMPTY} title={NO_STREAM} />
      <Field label="Inflation Radius" value={EMPTY} title={NO_NAV} />
      <Field label="Obstacle Filter" value="Not configured" title={NO_NAV} />
      <button type="button" role="switch" aria-checked="false" className="switch navform__switch" disabled title={NO_STREAM}>
        <span className="switch__track" aria-hidden>
          <span className="switch__thumb" />
        </span>
        Show Obstacles in Camera
      </button>
    </Panel>
  );
}

/** Metrics: odometry-derived values are real; planner metrics are N/A. */
export function NavMetricsPanel({ odom }: { odom: TopicHealth }) {
  const trail = useTelemetryStore((s) => s.odomTrail);
  const speed = odom.live ? odomSpeed(trail) : null;
  return (
    <Panel title="Navigation Metrics" className="na-metrics">
      <Rows
        rows={[
          ["Path Length", EMPTY],
          ["Estimated Time", EMPTY],
          ["Current Speed", <span key="s" className="mono" title="From odometry over the last second">{speed !== null ? `${fixed(speed)} m/s` : EMPTY}</span>],
          ["Distance Travelled", <span key="d" className="mono" title="Along the odometry trail since the page was opened">{trail.points.length ? `${fixed(trailLength(trail.points))} m` : EMPTY}</span>],
          ["Local Cost", EMPTY],
          ["Global Cost", EMPTY],
        ]}
      />
    </Panel>
  );
}
