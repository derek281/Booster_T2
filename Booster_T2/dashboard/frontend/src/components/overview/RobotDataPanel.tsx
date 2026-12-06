import { EmptyState } from "@/components/EmptyState";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { TelemetryValue } from "@/components/TelemetryValue";
import type { LiveView } from "@/hooks/useLiveView";
import type { RobotHealthSnapshot } from "@/types/health";
import { fixed, formatDegrees, formatDuration } from "@/utils/format";
import { appStateTone, fallTone, robotModeTone } from "@/utils/status";

/**
 * Key live values of the active robot, from its identity-gated telemetry
 * snapshot (common telemetry model). Shown only when the robot provides
 * telemetry; a missing value renders N/A, never a guess. Staleness follows
 * the Stage 11 telemetry freshness of the robot.
 */
export function RobotDataPanel({
  view,
  health,
  telemetryStale,
}: {
  view: LiveView;
  health: RobotHealthSnapshot;
  telemetryStale: boolean;
}) {
  const snap = view.snapshot;
  const telemetry = health.capabilities.find((c) => c.key === "telemetry");

  if (!snap) {
    const why =
      telemetry?.support === "integration_pending"
        ? `${health.name}: telemetry integration is pending. The dashboard has no live data path for this robot yet.`
        : telemetry?.support === "unsupported"
          ? `${health.name} provides no telemetry.`
          : (view.frozen ?? `No live telemetry for ${health.name}.`);
    return (
      <Panel title="Live robot data" className="ov-data">
        <EmptyState title="No live robot data" description={why} />
      </Panel>
    );
  }

  const frozen = view.frozen ?? (telemetryStale ? "Robot telemetry stale: showing last received values" : null);
  const live = (value: string | null) => (value === null ? null : frozen ? "STALE" : value);
  const { robot, robot_state: rs } = snap;
  const mode = live(robot.robot_mode);
  const app = live(robot.application_state === "UNKNOWN" ? null : robot.application_state);
  const fall = live(rs.fall_state);
  const motors = rs.motors;
  const imu = rs.imu;

  return (
    <Panel title="Live robot data" className="ov-data" frozen={frozen}>
      <div className="kv-list">
        <TelemetryValue icon="mode" label="Robot mode" value={mode && <StatusBadge state={mode} tone={robotModeTone(mode)} variant="solid" size="sm" />} />
        <TelemetryValue icon="state" label="Application state" value={app && <StatusBadge state={app} tone={appStateTone(app)} variant="solid" size="sm" />} />
        <TelemetryValue icon="execution" label="Execution state" value={<StatusBadge state={live(robot.execution) ?? "UNAVAILABLE"} variant="solid" size="sm" />} hint="Physical execution as reported by the robot's application" />
        <TelemetryValue icon="sdk" label="Robot SDK" value={<StatusDot state={live(robot.sdk) ?? "UNKNOWN"} strong />} hint={robot.sdk_detail} />
        <TelemetryValue icon="posture" label="Fall state" value={fall && <StatusDot state={fall} tone={fallTone(fall)} strong />} />
        <TelemetryValue
          icon="arms"
          label="Joints"
          mono
          stale={frozen !== null}
          value={motors && motors.count > 0 ? `${motors.count} · max ${motors.max_temp_c ?? "—"} °C · lost ${motors.lost_total ?? "—"}` : null}
        />
        <TelemetryValue
          icon="pose"
          label="IMU roll / pitch / yaw"
          mono
          stale={frozen !== null}
          value={imu ? `${formatDegrees(imu.roll)} ${formatDegrees(imu.pitch)} ${formatDegrees(imu.yaw)}` : null}
        />
        <TelemetryValue icon="battery" label="Battery / power" value={null} hint="Not reported by this robot's telemetry" />
        <TelemetryValue
          icon="uptime"
          label="Robot uptime"
          mono
          value={robot.uptime_s === null ? null : formatDuration(robot.uptime_s)}
          hint="Not reported by this robot's telemetry"
        />
        <TelemetryValue icon="backend" label="Backend uptime" mono value={formatDuration(snap.backend.uptime_s)} />
        {motors?.mean_temp_c != null && (
          <TelemetryValue icon="thermometer" label="Mean joint temp." mono stale={frozen !== null} value={`${fixed(motors.mean_temp_c, 1)} °C`} />
        )}
      </div>
    </Panel>
  );
}
