import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { IssueList } from "@/components/overview/AttentionPanel";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { CurrentCommandCard } from "@/components/teleop/CurrentCommandCard";
import { HelpPanel } from "@/components/teleop/HelpPanel";
import { KeyboardActiveCard } from "@/components/teleop/KeyboardActiveCard";
import { KeyboardControlsPanel } from "@/components/teleop/KeyboardControlsPanel";
import { LimitsPanel } from "@/components/teleop/LimitsPanel";
import { PresetsPanel } from "@/components/teleop/PresetsPanel";
import { TeleopAvailability } from "@/components/teleop/TeleopAvailability";
import { TeleopStatusPanel } from "@/components/teleop/TeleopStatusPanel";
import { useActiveRobotHealth } from "@/hooks/useActiveRobotHealth";
import { useKeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useRobotConfig } from "@/hooks/useRobotIdentity";
import { useRobotStore } from "@/stores/robotStore";
import type { RobotIssue } from "@/types/health";
import { robotCameras } from "@/utils/robotMedia";
import { deadmanView, executionBadges, teleopAvailability } from "@/utils/teleopAvailability";

// Issues an operator needs here: problems, plus notes about commands and the runtime.
const TELEOP_NOTE_SUBSYSTEMS = new Set(["commands", "runtime", "dashboard"]);
const teleopIssues = (issues: RobotIssue[]) =>
  issues.filter((i) => (i.severity === "INFO" || i.severity === "DEBUG" ? TELEOP_NOTE_SUBSYSTEMS.has(i.subsystem) : true));

/**
 * Teleop (Stage 13): keyboard teleoperation of the active robot.
 *
 * Availability, execution mode and the reason controls are blocked come from
 * the shared Stage 10/11 health; the keyboard sends the existing high-level
 * teleop requests only while the active robot has a teleop path and the
 * backend accepts commands (STOP excepted). The robot's own teleop path
 * decides; nothing here enables physical motion.
 */
export function TeleopPage() {
  const { robot, health, stale, error, receivedAt, now } = useActiveRobotHealth();
  const registry = useRobotStore((s) => s.status);
  const registryError = useRobotStore((s) => s.error);
  const view = useLiveView();
  const config = useRobotConfig();
  const availability = teleopAvailability(health, stale);
  const teleop = useKeyboardTeleop({
    enabled: availability.hasPath,
    commandBlock: availability.canDrive ? null : availability.reason,
  });
  const snap = view.snapshot;
  const deadman = deadmanView({
    hasPath: availability.hasPath,
    held: teleop.state.deadman,
    stopLatched: teleop.state.stopLatched,
    blockReason: teleop.blockReason,
    reported: snap?.teleop.deadman ?? null,
  });
  const issues = health ? teleopIssues(health.issues) : [];
  const cameras = robot ? robotCameras(robot.id) : [];

  const header = (
    <PageHeader
      title="Teleoperation"
      stacked
      className="teleop__header"
      subtitle={
        robot
          ? `Keyboard teleoperation of the active robot, ${robot.name}. Requests go to the robot's teleop path, which decides.`
          : "Keyboard teleoperation of the active robot."
      }
      badges={
        <>
          {executionBadges(health).map((b) => (
            <span key={b.key} className={`source-badge tone-${b.tone}`} title={b.title}>
              {b.label}
            </span>
          ))}
          <span
            className={`mode-badge ${availability.hasPath && !teleop.blockReason ? "tone-ok" : "tone-neutral"}`}
            title="Teleop input is the keyboard only"
          >
            <Icon name="keyboard" size={16} /> KEYBOARD MODE
          </span>
        </>
      }
      actions={<KeyboardActiveCard teleop={teleop} unavailable={availability.hasPath ? null : availability.reason} />}
    />
  );

  if (!robot) {
    return (
      <div className="page teleop">
        {header}
        {registry === "error" ? (
          <EmptyState tone="error" title="Active robot unknown" description={registryError ?? "The robot registry could not be loaded."} />
        ) : (
          <EmptyState title="Loading robots…" description="Reading the robot registry from the backend." />
        )}
      </div>
    );
  }

  return (
    <div className="page teleop">
      {header}
      <TeleopAvailability
        availability={availability}
        health={health}
        deadman={deadman}
        sinceReadMs={receivedAt === null ? 0 : now - receivedAt}
      />
      {issues.length > 0 && (
        <Panel title="Attention" className="teleop__issues" frozen={stale}>
          <IssueList issues={issues} />
        </Panel>
      )}

      {!health ? (
        error ? (
          <EmptyState tone="error" title="Teleop status unavailable" description={`The backend status could not be read: ${error}. Retrying.`} />
        ) : (
          <EmptyState title="Loading teleop status…" description="Waiting for the robot status from the backend." />
        )
      ) : !availability.hasPath ? (
        <Panel title="Teleop unavailable" className="teleop__unavailable">
          <EmptyState
            title={`Teleop is not available for ${robot.name}`}
            description={`${availability.reason} No drive controls are shown and keyboard input sends nothing.`}
          />
        </Panel>
      ) : (
        <div className="teleop__grid">
          {cameras.length >= 2 ? (
            <>
              <CameraPanel title={cameras[0]!} className="ta-head" />
              <CameraPanel title={cameras[1]!} className="ta-waist" />
            </>
          ) : (
            <CameraPanel title={cameras[0] ?? "Camera"} className="ta-cam-wide" />
          )}
          <CurrentCommandCard teleop={teleop} status={snap?.teleop ?? null} view={view} executionMode={health.runtime.execution_mode} />
          <KeyboardControlsPanel teleop={teleop} />
          {snap ? (
            <TeleopStatusPanel snap={snap} view={view} lastSentAt={teleop.lastSentAt} />
          ) : (
            <div className="ta-status">
              <EmptyState title="No teleop path status" description={view.frozen ?? "No telemetry from the robot's teleop path yet."} />
            </div>
          )}
          <PresetsPanel teleop={teleop} />
          <LimitsPanel limits={teleop.limits} watchdogMs={config?.teleop_watchdog_ms ?? null} />
          <HelpPanel visible={teleop.state.helpVisible} />
        </div>
      )}
    </div>
  );
}
