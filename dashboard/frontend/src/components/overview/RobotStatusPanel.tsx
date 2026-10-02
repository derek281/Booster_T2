import { DataAgeIndicator } from "@/components/DataAgeIndicator";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { TelemetryValue } from "@/components/TelemetryValue";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatDuration } from "@/utils/format";
import { appStateTone } from "@/utils/status";

const EXECUTION_HINT: Record<string, string> = {
  DRY_RUN: "Commands are evaluated by the core but never reach the robot",
  EXEC_REQUESTED: "Operator requested execution; the core is still dry-run only",
  EXECUTING: "Core reports physical execution enabled",
  UNAVAILABLE: "No bridge status received",
  STALE: "Bridge status too old to trust",
  ERROR: "Bridge status could not be parsed",
};

export function RobotStatusPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  const bridgeAge = view.ageOf(snap.bridge.freshness);
  const { robot, connections, bridge } = snap;
  const f = view.frozen !== null;
  const live = (state: string) => (f ? "STALE" : state);
  const appState = f || bridgeAge.stale ? "STALE" : robot.application_state;

  return (
    <Panel
      title="Robot Status"
      frozen={view.frozen}
      meta={<StatusBadge state={live(connections.ros_robot.state)} title={connections.ros_robot.detail} />}
      className="ov-robot"
    >
      <div className="kv-list">
        <TelemetryValue icon="robot" label="Robot Connection" value={<StatusDot state={live(connections.ros_robot.state)} strong />} hint={connections.ros_robot.detail} />
        <TelemetryValue icon="sdk" label="SDK Status" value={<StatusDot state={live(robot.sdk)} strong />} hint={robot.sdk_detail} />
        <TelemetryValue icon="ros" label="ROS 2 Status" value={<StatusDot state={live(connections.backend_ros.state)} strong />} hint={connections.backend_ros.detail} />
        <TelemetryValue
          icon="state"
          label="Application State"
          value={<StatusBadge state={appState} tone={appStateTone(appState)} variant="solid" size="sm" />}
          hint="ApplicationStateMachine state reported by the bridge"
        />
        <TelemetryValue
          icon="mode"
          label="Robot Mode"
          value={robot.robot_mode === null ? null : <StatusBadge state={live(robot.robot_mode)} variant="solid" size="sm" />}
          hint="Robot mode is not published by the ROS bridge yet"
        />
        <TelemetryValue
          icon="execution"
          label="Execution State"
          value={<StatusBadge state={live(robot.execution)} variant="solid" size="sm" />}
          hint={EXECUTION_HINT[robot.execution]}
        />
        <TelemetryValue
          icon="uptime"
          label="Uptime"
          value={robot.uptime_s === null ? null : <span className="mono">{formatDuration(robot.uptime_s)}</span>}
          hint="Robot uptime is not published by the ROS bridge yet"
        />
        <TelemetryValue icon="telemetry" label="Bridge Data" value={<DataAgeIndicator age={bridgeAge} />} hint={bridge.backend_name ?? undefined} />
      </div>
      {bridge.error && (
        <p className="inline-error tone-error" role="alert">
          Bridge status: {bridge.error}
        </p>
      )}
    </Panel>
  );
}
