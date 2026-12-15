import { useEffect, useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import { SimulationDrive } from "@/components/SimulationDrive";
import { api, type SimulationStatus } from "@/services/apiClient";
import "@/styles/simulation.css";
import { Panel } from "@/components/Panel";
import { CameraPanel, CameraThumbsPanel } from "@/components/teleop/CameraPanel";
import { CommandPresetsPanel } from "@/components/teleop/CommandPresetsPanel";
import { CurrentCommandCard } from "@/components/teleop/CurrentCommandCard";
import { HelpPanel } from "@/components/teleop/HelpPanel";
import { KeyboardActiveCard } from "@/components/teleop/KeyboardActiveCard";
import { KeyboardControlsPanel } from "@/components/teleop/KeyboardControlsPanel";
import { LimitsPanel } from "@/components/teleop/LimitsPanel";
import { PresetsPanel } from "@/components/teleop/PresetsPanel";
import { RobotStatusPanel } from "@/components/teleop/RobotStatusPanel";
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
 * Teleop (Stage 13; console layout 2026-10-07): keyboard teleoperation of the
 * active robot.
 *
 *   main camera          | keyboard controls | current command + command presets
 *   camera thumbnails    | robot status      | teleop path status
 *   velocity presets     | speed limits      | help
 *
 * The page title lives in the top bar (the h1 here is for assistive tech).
 * Availability, execution mode and the reason controls are blocked come from
 * the shared Stage 10/11 health; the keyboard sends the existing high-level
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
  const [simulation, setSimulation] = useState<SimulationStatus | null>(null);
  const boosterSelected = robot?.id === "booster_t2";
  const virtual = boosterSelected && simulation?.enabled === true && simulation.profile !== "legacy";

  useEffect(() => {
    if (!boosterSelected) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      try {
        const status = await api.simulationStatus();
        if (active) setSimulation(status);
      } catch {
        if (active) setSimulation(null);
      } finally {
        if (active) timer = setTimeout(poll, 1000);
      }
    }
    void poll();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [boosterSelected]);

  const teleop = useKeyboardTeleop({
    enabled: availability.hasPath && !virtual,
    commandBlock: virtual ? "Use Gazebo drive for the virtual robot." : availability.canDrive ? null : availability.reason,
  });
  const snap = view.snapshot;
  const slots = robot ? robotCameras(robot.id) : [];
  // The robot's cameras, discovered by the backend (head first, then waist, colour before
  // depth); the main view shows one stream, the thumbnails all of them.
  const cameraView = useRobotCameras();
  const cameraList = cameraView.snapshot;
  const streams = cameraGroups(cameraList?.available ? cameraList.cameras : []).flat();
  const noSource = cameraList ? cameraList.detail : (cameraView.missing ?? "Reading the camera status from the backend");
  const [camera, setCamera] = useState<string | null>(null);

  const heading = (
    <h1 className="visually-hidden">
      Teleoperation{robot ? ` of the active robot, ${robot.name}` : ""}
    </h1>
  );

  if (!robot) {
    return (
      <div className="page teleop">
        {heading}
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
      {heading}
      {virtual && (
        <Panel title="Gazebo drive">
          <SimulationDrive automatic={simulation?.robot?.automatic ?? null} />
        </Panel>
      )}
      {!health ? (
        error ? (
          <EmptyState tone="error" title="Teleop status unavailable" description={`The backend status could not be read: ${error}. Retrying.`} />
        ) : (
          <EmptyState title="Loading teleop status…" description="Waiting for the robot status from the backend." />
        )
      ) : !availability.hasPath && !boosterSelected ? (
        <Panel
          title="Teleop unavailable"
          icon="keyboard"
          className="teleop__unavailable"
          meta={executionBadges(health).map((b) => (
            <span key={b.key} className={`source-badge tone-${b.tone}`} title={b.title}>
              {b.label}
            </span>
          ))}
        >
          <EmptyState
            title={`Teleop is not available for ${robot.name}`}
            description={`${availability.reason} No drive controls are shown and keyboard input sends nothing.`}
          />
          <KeyboardActiveCard teleop={teleop} unavailable={availability.reason} />
        </Panel>
      ) : (
        <div className="teleop__grid">
          <CameraPanel
            title={slots[0] ?? "Camera"}
            className="ta-cam"
            streams={streams}
            selected={camera}
            onSelect={setCamera}
            noSource={noSource}
          />
          <KeyboardControlsPanel teleop={teleop} />
          <CurrentCommandCard teleop={teleop} status={snap?.teleop ?? null} view={view} executionMode={health.runtime.execution_mode} />
          <CommandPresetsPanel teleop={teleop} />

          <CameraThumbsPanel className="ta-thumbs" streams={streams} slots={slots} selected={camera} onSelect={setCamera} noSource={noSource} />
          <RobotStatusPanel health={health} snap={snap} view={view} />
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
