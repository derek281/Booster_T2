import { Icon } from "@/components/Icon";
import { StatusDot } from "@/components/StatusDot";
import type { CapabilityState } from "@/types/api";
import type { MotionAction } from "@/types/motions";
import type { Tone } from "@/utils/status";
import { poseFor } from "@/utils/motionPoses";
import { actionNotes } from "@/utils/motionView";

interface ActionCardProps {
  action: MotionAction;
  /** Robot whose catalog lists the action (catalog robot_id). */
  robotId: string;
  selected: boolean;
  pending: boolean;
  /** Why the backend does not accept motion requests now (Stage 10/11 health), or null. */
  commandBlock: string | null;
  /** The motion currently active on this robot, if any (one at a time). */
  busyWith?: string | null;
  onDryRun: () => void;
  onSimulate?: () => void;
}

const AVAILABILITY: Partial<Record<CapabilityState, { label: string; tone: Tone }>> = {
  DRY_RUN: { label: "Available", tone: "ok" },
  TEST_LATER: { label: "Test Later", tone: "neutral" },
  NOT_CONFIGURED: { label: "Needs Artifact", tone: "neutral" },
};

function availability(action: MotionAction): { label: string; tone: Tone } {
  return AVAILABILITY[action.availability] ?? { label: "Unavailable", tone: "neutral" };
}

/** Why this action cannot be requested now, or null when it can. */
export function actionBlockReason(action: MotionAction, commandBlock: string | null): string | null {
  // Actions with a parameter (custom grasp closure) are requested from the Manipulation page.
  if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page";
  if (action.availability !== "DRY_RUN") return action.availability_detail;
  return commandBlock;
}

/** Why "Simulate" is not offered now, or null when it is (Stage 18). */
export function simulateBlockReason(action: MotionAction, commandBlock: string | null, busyWith: string | null | undefined): string | null {
  if (!action.modes?.includes("simulate")) return action.mode_detail ?? "Simulation is not offered for this action";
  if (commandBlock) return commandBlock;
  if (busyWith) return `${busyWith} is running: one motion at a time`;
  return null;
}

/**
 * One action from the robot's own motion catalog. "Dry run" validates only;
 * "Simulate" (where the catalog offers it) runs the action through the
 * robot's action authority in simulation: nothing reaches the robot. There
 * is no physical button. A disabled button says why.
 */
export function ActionCard({ action, robotId, selected, pending, commandBlock, busyWith = null, onDryRun, onSimulate }: ActionCardProps) {
  const blocked = actionBlockReason(action, commandBlock);
  const offersSimulate = !!action.modes?.includes("simulate");
  const simBlocked = simulateBlockReason(action, commandBlock, busyWith);
  const supported = action.availability === "DRY_RUN" && !action.param;
  const avail = availability(action);
  const pose = poseFor(action, robotId);
  const notes = actionNotes(action);
  return (
    <article className={`acard ${selected ? "acard--selected" : ""} ${supported ? "" : "acard--off"}`} title={notes}>
      <StatusDot state={action.availability} tone={avail.tone} label={avail.label} />
      {selected && <span className="acard__last">Last request</span>}
      <div className="acard__thumb" aria-hidden>
        {pose && <img src={pose.src} alt="" className={pose.mirrored ? "acard__img--mirror" : undefined} loading="lazy" />}
      </div>
      <h4 className="acard__name">
        {action.label}
        {action.hazard && (
          <span className="acard__hazard tone-warn" role="img" aria-label={`Hazard: ${action.hazard}`} title={`Hazard: ${action.hazard}`}>
            {" "}
            ⚠
          </span>
        )}
      </h4>
      <p className="acard__desc">{action.description}</p>
      <div className="acard__btns">
        <button
          type="button"
          className={`btn acard__btn ${blocked ? "" : "acard__btn--on"}`}
          disabled={blocked !== null || pending}
          onClick={onDryRun}
          aria-label={`Dry run ${action.label}`}
          title={blocked ?? "Validates the request only; nothing is sent to the robot"}
        >
          <Icon name="check" size={15} />
          {pending ? "Validating…" : "Dry run"}
        </button>
        {offersSimulate && (
          <button
            type="button"
            className={`btn acard__btn acard__btn--sim ${simBlocked ? "" : "acard__btn--on"}`}
            disabled={simBlocked !== null || pending || !onSimulate}
            onClick={onSimulate}
            aria-label={`Simulate ${action.label}`}
            title={simBlocked ?? "Runs the action in simulation; nothing reaches the robot"}
          >
            <Icon name="replay" size={13} />
            Simulate
          </button>
        )}
      </div>
      {(blocked ?? (offersSimulate ? simBlocked : action.mode_detail)) && (
        <p className="acard__why">{blocked ?? (offersSimulate ? simBlocked : action.mode_detail)}</p>
      )}
    </article>
  );
}
