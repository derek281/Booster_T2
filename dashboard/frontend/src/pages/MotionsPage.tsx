import { useState } from "react";
import { AvailabilityItem, AvailabilitySummary } from "@/components/AvailabilitySummary";
import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { ActionLogPanel } from "@/components/motions/ActionLogPanel";
import { ActiveMotionPanel, ExecutionControlPanel } from "@/components/motions/ExecutionControlPanel";
import { MotionCatalogPanel } from "@/components/motions/MotionCatalogPanel";
import { RobotModelPanel } from "@/components/motions/RobotModelPanel";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { useActiveRobotHealth } from "@/hooks/useActiveRobotHealth";
import { useRobotStop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useMotions } from "@/hooks/useMotions";
import { useRobotStore } from "@/stores/robotStore";
import type { MotionCategoryKey } from "@/types/motions";
import { capabilityAvailability, executionBadges, type CapabilityWording } from "@/utils/capabilityAvailability";
import { robotModelViews } from "@/utils/robotMedia";
import { titleLabel } from "@/utils/status";

export const MOTIONS_WORDING: CapabilityWording = {
  key: "motions",
  // Dry runs and simulations: software-only (Stage 21); physical is refused separately.
  kind: "software",
  name: "motions",
  requests: "motion requests",
  accepted: () => "dry runs and simulations are accepted; physical execution is disabled",
};

/**
 * Motions (Stage 15): the active robot's own motion catalog and dry-run
 * requests.
 *
 * Availability, execution mode and why requests are blocked come from the
 * shared Stage 10/11 health; the catalog, its categories and each action's
 * availability come from the robot's motion path
 * (`/api/robots/{robot_id}/motions/...`). A robot without a motions path
 * shows why, and no request is made. Nothing here executes a motion.
 */
export function MotionsPage() {
  const { robot, health, stale, error, receivedAt, now } = useActiveRobotHealth();
  const registry = useRobotStore((s) => s.status);
  const registryError = useRobotStore((s) => s.error);
  const view = useLiveView();
  const availability = capabilityAvailability(health, stale, MOTIONS_WORDING);
  const motions = useMotions({ enabled: availability.hasPath });
  const [tab, setTab] = useState<MotionCategoryKey | null>(null);
  const [onlyAvailable, setOnlyAvailable] = useState(true);
  const [query, setQuery] = useState("");
  const commandBlock = availability.canCommand ? null : availability.reason;
  const views = robot ? robotModelViews(robot.id) : [];
  const execution = motions.status?.execution ?? motions.catalog?.execution ?? null;
  const robotStop = useRobotStop();
  // Current mode: the active robot's own report from its live telemetry (identity-gated).
  const live = view.snapshot && !view.frozen ? view.snapshot : null;
  const mode = live?.robot.robot_mode ?? live?.robot_state.mode ?? null;
  const physical = health?.runtime.physical_commands_enabled ?? false;

  const header = (
    <PageHeader
      title="Motions"
      subtitle={
        robot
          ? `High-level actions from the motion catalog of the active robot, ${robot.name}.${availability.hasPath ? " Dry runs validate, simulations run without the robot; physical execution is disabled." : ""}`
          : "High-level actions from the active robot's motion catalog."
      }
      className="motions__header"
      actionsClassName="motions__tools"
      badges={
        health
          ? executionBadges(health, "motions").map((b) => (
              <span key={b.key} className={`source-badge tone-${b.tone}`} title={b.title}>
                {b.label}
              </span>
            ))
          : undefined
      }
      actions={
        availability.hasPath && (
          <>
            <div className="info-card" title="No custom motion controller">
              <Icon name="info" size={18} />
              <div>
                <strong>{robot ? `Using ${robot.name} built-in controllers` : "Using the robot's built-in controllers"}</strong>
                <span>No custom motion controller</span>
              </div>
            </div>
            <label className="msearch">
              <Icon name="search" size={16} />
              <input
                type="search"
                className="msearch__input"
                placeholder="Search motions…"
                aria-label="Search motions"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyDown={(e) => e.key === "Escape" && setQuery("")}
              />
            </label>
            <button
              type="button"
              role="switch"
              aria-checked={onlyAvailable}
              className={`switch ${onlyAvailable ? "switch--on" : ""}`}
              onClick={() => setOnlyAvailable((v) => !v)}
              title="Hide actions the robot's catalog marks unavailable (only changes the view)"
            >
              <span className="switch__track" aria-hidden>
                <span className="switch__thumb" />
              </span>
              Show Only Available
            </button>
            <button type="button" className="btn btn--accent motions__refresh" onClick={() => void motions.refreshCatalog()} disabled={motions.loading}>
              <Icon name="refresh" size={16} /> {motions.loading ? "Refreshing…" : "Refresh Catalog"}
            </button>
            <button
              type="button"
              className="motions__stop"
              disabled={!robotStop.available}
              onClick={robotStop.stop}
              title={robotStop.detail ?? "Send STOP to the active robot (the teleop STOP, as in the top bar). Built-in actions have no cancel."}
            >
              <Icon name="stop_robot" size={17} strokeWidth={2} />
              STOP ROBOT
            </button>
          </>
        )
      }
    />
  );

  if (!robot) {
    return (
      <div className="page motions">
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
    <div className="page motions">
      {header}
      <AvailabilitySummary
        title="Motions"
        availability={availability}
        health={health}
        sinceReadMs={receivedAt === null ? 0 : now - receivedAt}
        builtIns={["connection"]}
      >
        <AvailabilityItem
          icon="posture"
          label="Current Mode"
          state={mode ? "AVAILABLE" : "UNKNOWN"}
          text={mode ? titleLabel(mode) : "Not reported"}
          detail={
            mode
              ? [live?.robot_state.body_control && `Body control ${titleLabel(live.robot_state.body_control)}`, live?.robot_state.fall_state && `Fall state ${titleLabel(live.robot_state.fall_state)}`]
                  .filter(Boolean)
                  .join(" · ") || "Reported by the robot"
              : (view.frozen ?? "The robot has not reported its mode")
          }
        />
        <AvailabilityItem
          icon="check"
          label="Execution Permission"
          state={availability.canCommand ? "AVAILABLE" : "UNAVAILABLE"}
          text={availability.canCommand ? "Accepted" : "Not accepted"}
          detail={availability.canCommand ? "Dry-run requests are accepted" : (health?.runtime.command_block_reason ?? availability.reason)}
        />
        <AvailabilityItem
          icon="safety"
          label="Safety"
          state={physical ? "WARN" : "DRY_RUN"}
          text={physical ? "Physical enabled" : execution?.software_execution ? "Software only" : "Dry run only"}
          detail={execution ? `${execution.detail}${execution.physical_execution ? "" : " Physical execution disabled."}` : "No motion catalog read"}
        />
      </AvailabilitySummary>

      {!health ? (
        error ? (
          <EmptyState tone="error" title="Motions status unavailable" description={`The backend status could not be read: ${error}. Retrying.`} />
        ) : (
          <EmptyState title="Loading motions status…" description="Waiting for the robot status from the backend." />
        )
      ) : !availability.hasPath ? (
        <Panel title="Motions unavailable" className="motions__unavailable">
          <EmptyState
            title={`Motions are not available for ${robot.name}`}
            description={`${availability.reason} No motion catalog or actions are shown and no request is made.`}
          />
        </Panel>
      ) : (
        <div className={`motions__grid ${views.length ? "" : "motions__grid--no-model"}`}>
          {views.length > 0 && <RobotModelPanel robotName={robot.name} model={`${robot.manufacturer} ${robot.model}`} views={views} snap={view.snapshot} view={view} />}
          <MotionCatalogPanel
            motions={motions}
            tab={tab}
            onTab={(key) => {
              setTab(key);
              setQuery("");
            }}
            onlyAvailable={onlyAvailable}
            commandBlock={commandBlock}
            query={query}
          />
          <div className="motions__bottom">
            <ExecutionControlPanel motions={motions} />
            <ActiveMotionPanel motions={motions} />
            <ActionLogPanel motions={motions} />
          </div>
        </div>
      )}
    </div>
  );
}
