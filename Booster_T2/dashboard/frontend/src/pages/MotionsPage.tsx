import { useState } from "react";
import { AvailabilityItem, AvailabilitySummary } from "@/components/AvailabilitySummary";
import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { CatalogSection, CatalogState, LocomotionSection, motionSections } from "@/components/motions/MotionSections";
import { RetargetLibrary } from "@/components/motions/RetargetLibrary";
import { RobotModelPanel } from "@/components/motions/RobotModelPanel";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { useActiveRobotHealth } from "@/hooks/useActiveRobotHealth";
import { useKeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useMotions } from "@/hooks/useMotions";
import { useRobotStore } from "@/stores/robotStore";
import { capabilityAvailability, executionBadges, type CapabilityWording } from "@/utils/capabilityAvailability";
import { robotModelViews } from "@/utils/robotMedia";
import { titleLabel } from "@/utils/status";
import { teleopAvailability } from "@/utils/teleopAvailability";

export const MOTIONS_WORDING: CapabilityWording = {
  key: "motions",
  // Dry runs and simulations: software-only (Stage 21); physical is refused separately.
  kind: "software",
  name: "motions",
  requests: "motion requests",
  accepted: () => "motion requests are accepted; each action reports its execution availability",
};

/** Sections drawn full width under the model column (the rest sit beside it). */
const WIDE = new Set(["trajectory"]);

/**
 * Motions (Stage 15; console layout 2026-10-07): every supported action of the
 * active robot on one page, as numbered sections.
 *
 *   1. Locomotion: hold-to-move through the robot's teleop path (when it has one)
 *   2+. the robot's own catalog categories, each one flat row of actions
 *
 * "Execute" sends a physical request; the backend's physical execution policy
 * decides and the card shows its answer. Availability and why requests are
 * blocked come from the shared Stage 10/11 health; the catalog from the
 * robot's motion path. A robot without a motions path shows why, and no
 * request is made.
 */
export function MotionsPage() {
  const { robot, health, stale, error, receivedAt, now } = useActiveRobotHealth();
  const registry = useRobotStore((s) => s.status);
  const registryError = useRobotStore((s) => s.error);
  const view = useLiveView();
  const availability = capabilityAvailability(health, stale, MOTIONS_WORDING);
  const motions = useMotions({ enabled: availability.hasPath });
  const drive = teleopAvailability(health, stale);
  const teleop = useKeyboardTeleop({ enabled: drive.hasPath, commandBlock: drive.canDrive ? null : drive.reason, keyboard: false });
  const [requestedId, setRequestedId] = useState<string | null>(null);
  const commandBlock = availability.canCommand ? null : availability.reason;
  const views = robot ? robotModelViews(robot.id) : [];
  const execution = motions.status?.execution ?? motions.catalog?.execution ?? null;
  // Current mode: the active robot's own report from its live telemetry (identity-gated).
  const live = view.snapshot && !view.frozen ? view.snapshot : null;
  const mode = live?.robot.robot_mode ?? live?.robot_state.mode ?? null;
  const physical = health?.runtime.physical_commands_enabled ?? false;

  const header = (
    <PageHeader
      title="Motions"
      icon={<Icon name="locomotion" size={26} strokeWidth={2} />}
      className="motions__header"
      actionsClassName="motions__tools"
      subtitle={
        robot
          ? `Control all supported motion-related actions of ${robot.name} from its motion catalog.`
          : "Control all supported motion-related actions of the active robot."
      }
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
            <button
              type="button"
              className="motions__stop"
              disabled={!teleop.enabled}
              onClick={teleop.stop}
              title={teleop.enabled ? "Send STOP to the robot (the teleop STOP: stops locomotion; built-in actions have no cancel)" : "No teleop path for this robot"}
            >
              <Icon name="stop_robot" size={17} strokeWidth={2} />
              STOP ROBOT
            </button>
            <button type="button" className="btn motions__refresh" onClick={() => void motions.refreshCatalog()} disabled={motions.loading}>
              <Icon name="refresh" size={16} /> {motions.loading ? "Refreshing…" : "Refresh Status"}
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

  const sections = motions.catalog ? motionSections(motions.catalog) : [];
  const first = drive.hasPath ? 2 : 1;
  const numbered = sections.map((s, i) => ({ section: s, n: first + i }));
  const wide = views.length ? numbered.filter(({ section }) => WIDE.has(section.key)) : [];
  const main = numbered.filter((s) => !wide.includes(s));
  const execute = (actionId: string) => {
    setRequestedId(actionId);
    void motions.execute(actionId);
  };
  const render = ({ section, n }: (typeof numbered)[number]) =>
    motions.catalog && (
      <CatalogSection
        key={section.key}
        n={n}
        section={section}
        catalog={motions.catalog}
        motions={motions}
        model={robot.model}
        commandBlock={commandBlock}
        requestedId={requestedId}
        onExecute={execute}
      />
    );

  return (
    <div className="page motions">
      {header}
      <AvailabilitySummary
        title="Robot Status"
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
          text={availability.canCommand ? "Ready" : "Blocked"}
          detail={availability.canCommand ? "No blocking condition" : (health?.runtime.command_block_reason ?? availability.reason)}
        />
        <AvailabilityItem
          icon="safety"
          label="Safety"
          state={physical ? "WARN" : "DRY_RUN"}
          text={physical ? "Physical enabled" : "Physical disabled"}
          detail={execution ? `${execution.detail}${execution.physical_execution ? "" : " Physical execution disabled."}` : "No motion catalog read"}
        />
      </AvailabilitySummary>
      {robot.id === "booster_t2" && <RetargetLibrary key={robot.id} robotId={robot.id} />}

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
        <div className={`motions__body ${views.length ? "" : "motions__body--no-model"}`}>
          {views.length > 0 && <RobotModelPanel robotName={robot.name} views={views} snap={view.snapshot} view={view} />}
          <div className="motions__main">
            {drive.hasPath && <LocomotionSection n={1} teleop={teleop} robotId={robot.id} />}
            {sections.length ? main.map(render) : <CatalogState motions={motions} />}
          </div>
          {wide.length > 0 && <div className="motions__wide">{wide.map(render)}</div>}
        </div>
      )}
    </div>
  );
}
