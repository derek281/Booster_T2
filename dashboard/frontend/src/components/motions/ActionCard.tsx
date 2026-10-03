import { StatusDot } from "@/components/StatusDot";
import type { CapabilityState } from "@/types/api";
import type { MotionAction } from "@/types/motions";
import type { Tone } from "@/utils/status";
import { poseFor } from "@/utils/motionPoses";

interface ActionCardProps {
  action: MotionAction;
  /** Robot whose catalog lists the action (catalog robot_id). */
  robotId: string;
  selected: boolean;
  pending: boolean;
  /** Why the backend does not accept motion requests now (Stage 10/11 health), or null. */
  commandBlock: string | null;
  onDryRun: () => void;
}

const AVAILABILITY: Partial<Record<CapabilityState, { label: string; tone: Tone }>> = {
  DRY_RUN: { label: "Available", tone: "ok" },
  TEST_LATER: { label: "Test Later", tone: "neutral" },
  NOT_CONFIGURED: { label: "Needs Artifact", tone: "neutral" },
};

function availability(action: MotionAction): { label: string; tone: Tone } {
  return (
    AVAILABILITY[action.availability] ?? {
      label: action.support === "EXCLUDED_BY_POLICY" ? "Excluded" : "Not supported",
      tone: "neutral",
    }
  );
}

/** Why this action cannot be requested now, or null when it can. */
export function actionBlockReason(action: MotionAction, commandBlock: string | null): string | null {
  // Actions with a parameter (custom grasp closure) are requested from the Manipulation page.
  if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page";
  if (action.availability !== "DRY_RUN") return action.availability_detail;
  return commandBlock;
}

/**
 * One action from the robot's own motion catalog. Only actions the catalog
 * marks available can be requested, and only as a dry run: the request is
 * validated, nothing is sent to the robot. A disabled button says why.
 */
export function ActionCard({ action, robotId, selected, pending, commandBlock, onDryRun }: ActionCardProps) {
  const blocked = actionBlockReason(action, commandBlock);
  const supported = action.availability === "DRY_RUN" && !action.param;
  const avail = availability(action);
  const pose = poseFor(action, robotId);
  const notes = [action.availability_detail, `SDK: ${action.sdk_call} (${action.section})`, action.requirement, action.hazard && `Hazard: ${action.hazard}`]
    .filter(Boolean)
    .join("\n");
  return (
    <article className={`acard ${selected ? "acard--selected" : ""} ${supported ? "" : "acard--off"}`} title={notes}>
      <StatusDot state={action.availability} tone={avail.tone} label={avail.label} />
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
      <button
        type="button"
        className={`btn acard__btn ${blocked ? "" : "acard__btn--on"}`}
        disabled={blocked !== null || pending}
        onClick={onDryRun}
        aria-label={`Dry run ${action.label}`}
        title={blocked ?? "Validates the request only; nothing is sent to the robot"}
      >
        {pending ? "Validating…" : "Dry run"}
      </button>
      {blocked && <p className="acard__why">{blocked}</p>}
    </article>
  );
}
