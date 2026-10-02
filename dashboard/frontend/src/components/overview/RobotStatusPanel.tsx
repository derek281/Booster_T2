import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { TelemetryValue } from "@/components/TelemetryValue";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge, formatDuration } from "@/utils/format";
import { appStateTone, fallTone, robotModeTone } from "@/utils/status";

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
  const { robot, connections, bridge, robot_state: rs } = snap;
  const f = view.frozen !== null;
  const live = (state: string) => (f ? "STALE" : state);
  const appState = f || bridgeAge.stale ? "STALE" : robot.application_state;

  const fallTopic = rs.topics.find((t) => t.key === "fall_down");
  const fall = fallTopic ? view.ageOf(fallTopic.freshness) : null;
  const fallState = rs.fall_state === null ? null : f ? "STALE" : rs.fall_state;
  const mode = robot.robot_mode === null ? null : live(robot.robot_mode);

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
        <TelemetryValue
          icon="ros"
          label="ROS 2 Status"
          value={<StatusDot state={live(connections.backend_ros.state)} strong />}
          hint={`${connections.backend_ros.detail} · bridge status ${bridgeAge.received ? formatAge(bridgeAge.ageMs) + " old" : "not received"}`}
        />
        <TelemetryValue
          icon="state"
          label="Application State"
          value={<StatusBadge state={appState} tone={appStateTone(appState)} variant="solid" size="sm" />}
          hint="ApplicationStateMachine state reported by the bridge"
        />
        <TelemetryValue
          icon="mode"
          label="Robot Mode"
          value={mode === null ? null : <StatusBadge state={mode} tone={robotModeTone(mode)} variant="solid" size="sm" />}
          hint={rs.body_control ? `Body control: ${rs.body_control.replace(/_/g, " ")}` : "Robot mode from /robot_states"}
        />
        <TelemetryValue
          icon="posture"
          label="Fall State"
          value={fallState === null ? null : <StatusDot state={fallState} tone={fallTone(fallState)} strong />}
          hint={
            fall?.received
              ? `Last fall_down event ${formatAge(fall.ageMs)} ago${rs.recovery_available ? " · recovery available" : ""}`
              : "No /fall_down message received"
          }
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
          hint="Robot uptime is not published by the robot topics"
        />
      </div>
      {bridge.error && (
        <p className="inline-error tone-error" role="alert">
          Bridge status: {bridge.error}
        </p>
      )}
    </Panel>
  );
}
