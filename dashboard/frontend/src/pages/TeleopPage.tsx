import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { CurrentCommandCard } from "@/components/teleop/CurrentCommandCard";
import { HelpPanel } from "@/components/teleop/HelpPanel";
import { KeyboardActiveCard } from "@/components/teleop/KeyboardActiveCard";
import { KeyboardControlsPanel } from "@/components/teleop/KeyboardControlsPanel";
import { LimitsPanel } from "@/components/teleop/LimitsPanel";
import { PresetsPanel } from "@/components/teleop/PresetsPanel";
import { TeleopStatusPanel } from "@/components/teleop/TeleopStatusPanel";
import { useActiveRobotHealth } from "@/hooks/useActiveRobotHealth";
import { useKeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import { useRobotConfig } from "@/hooks/useRobotIdentity";
import { useRobotStore } from "@/stores/robotStore";
import { cameraGroups } from "@/utils/cameraGroups";
import { robotCameras } from "@/utils/robotMedia";
import { executionBadges, teleopAvailability } from "@/utils/teleopAvailability";

/**
 * Teleop (Stage 13): keyboard teleoperation of the active robot.
 *
 * Availability, execution mode and the reason controls are blocked come from
 * the shared Stage 10/11 health (shown in the header's keyboard card; the
 * availability summary and attention list were removed 2026-10-04); the keyboard sends the existing high-level
 * teleop requests only while the active robot has a teleop path and the
 * backend accepts commands (STOP excepted). The robot's own teleop path
 * decides; nothing here enables physical motion.
 */
export function TeleopPage() {
  const { robot, health, stale, error } = useActiveRobotHealth();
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
  const cameras = robot ? robotCameras(robot.id) : [];
  // The robot's cameras, discovered by the backend (head first, then waist); each slot shows
  // one camera with its colour / depth streams, or says why there is none (NO SOURCE).
  const cameraView = useRobotCameras();
  const cameraList = cameraView.snapshot;
  const groups = cameraGroups(cameraList?.available ? cameraList.cameras : []);
  const streamsFor = (slot: number) => groups[slot] ?? [];
  const noSource = cameraList ? cameraList.detail : (cameraView.missing ?? "Reading the camera status from the backend");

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
              <CameraPanel title={cameras[0]!} className="ta-head" streams={streamsFor(0)} noSource={noSource} />
              <CameraPanel title={cameras[1]!} className="ta-waist" streams={streamsFor(1)} noSource={noSource} />
            </>
          ) : (
            <CameraPanel title={cameras[0] ?? "Camera"} className="ta-cam-wide" streams={streamsFor(0)} noSource={noSource} />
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
