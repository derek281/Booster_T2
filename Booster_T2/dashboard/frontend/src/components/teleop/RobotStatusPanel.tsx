import type { ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { LiveView } from "@/hooks/useLiveView";
import { useRobotSensors } from "@/hooks/useRobotSensors";
import type { DashboardSnapshot } from "@/types/api";
import type { RobotHealthSnapshot } from "@/types/health";
import { fixed } from "@/utils/format";
import { titleLabel, toneFor } from "@/utils/status";
import { executionBadges } from "@/utils/teleopAvailability";

/** Battery and network change slowly; the Sensors page reads the full set faster. */
const STATUS_POLL_MS = 2000;
const NOT_REPORTED = "Not reported";

function Row({ icon, label, children, title }: { icon: IconName; label: string; children: ReactNode; title?: string }) {
  return (
    <div className="rstat__row" title={title}>
      <span className="rstat__label">
        <Icon name={icon} size={16} />
        {label}
      </span>
      <span className="rstat__value">{children}</span>
    </div>
  );
}

/**
 * The active robot at a glance while driving (2026-10-07 console layout):
 * execution mode, robot mode and state from the live telemetry, the hottest
 * motor, the robot link from the shared health, and battery from the robot's
 * sensors. A value the robot does not report says so; nothing is made up.
 */
export function RobotStatusPanel({
  health,
  error,
  snap,
  view,
}: {
  health: RobotHealthSnapshot | null;
  error?: string | null;
  snap: DashboardSnapshot | null;
  view: LiveView;
}) {
  const sensors = useRobotSensors(true, STATUS_POLL_MS);
  const battery = sensors.snapshot?.battery ?? null;
  const percent = battery?.values?.percent ?? null;
  const live = snap && !view.frozen ? snap : null;
  const motors = live?.robot_state.motors ?? null;
  const mode = live?.robot.robot_mode ?? live?.robot_state.mode ?? null;
  const control = live?.robot_state.body_control ?? null;
  const fall = live?.robot_state.fall_state ?? null;
  const link = health?.runtime.connection_state ?? "OFFLINE";

  return (
    <Panel
      title="Robot Status"
      icon="robot"
      className="rstat ta-robot"
      meta={<StatusBadge state={health?.status ?? "OFFLINE"} label={titleLabel(health?.status ?? "OFFLINE").toUpperCase()} size="sm" title={health?.detail} />}
    >
      <Row icon="execution" label="Execution">
        <span className="rstat__badges">
          {(health ? executionBadges(health) : []).map((b) => (
            <span key={b.key} className={`source-badge tone-${b.tone}`} title={b.title}>
              {b.label}
            </span>
          ))}
        </span>
      </Row>
      <Row icon="mode" label="Control Mode" title="Body control reported by the robot">
        {control ? titleLabel(control) : NOT_REPORTED}
      </Row>
      <Row icon="battery" label="Battery" title={battery && percent === null ? battery.reason : undefined}>
        {percent === null ? (
          <span className="muted">{NOT_REPORTED}</span>
        ) : (
          <>
            <span className="rstat__bar" aria-hidden>
              <span style={{ width: `${Math.max(0, Math.min(100, percent))}%` }} />
            </span>
            <span className="mono">{fixed(percent, 0)}%</span>
          </>
        )}
      </Row>
      <Row icon="thermometer" label="Temperature" title="Hottest motor">
        {motors?.max_temp_c != null ? <span className="mono">{fixed(motors.max_temp_c, 1)} °C</span> : <span className="muted">{NOT_REPORTED}</span>}
      </Row>
      <Row icon="state" label="Robot State" title={fall ? `Fall state: ${fall}` : undefined}>
        {mode ? titleLabel(mode) : NOT_REPORTED}
      </Row>
      <Row icon="network" label="Network" title={health?.runtime.detail}>
        <span className={`rstat__link tone-${toneFor(link)}`}>
          {health ? titleLabel(link) : error ? `Teleop status unavailable. ${error}` : "Loading teleop status…"}
        </span>
      </Row>
    </Panel>
  );
}
