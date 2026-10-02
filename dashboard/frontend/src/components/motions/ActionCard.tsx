import { StatusDot } from "@/components/StatusDot";
import type { CapabilityState } from "@/types/api";
import type { MotionAction } from "@/types/motions";
import type { Tone } from "@/utils/status";
import { poseFor } from "@/utils/motionPoses";

interface ActionCardProps {
  action: MotionAction;
  selected: boolean;
  pending: boolean;
  onExecute: () => void;
}

const AVAILABILITY: Partial<Record<CapabilityState, { label: string; tone: Tone }>> = {
  DRY_RUN: { label: "Available", tone: "ok" },
  TEST_LATER: { label: "Test Later", tone: "neutral" },
  NOT_CONFIGURED: { label: "Needs Artifact", tone: "neutral" },
};

function availability(action: MotionAction): { label: string; tone: Tone } {
  return (
    AVAILABILITY[action.availability] ?? {
      label: action.support === "EXCLUDED_BY_POLICY" ? "Excluded" : "Not on T2",
      tone: "neutral",
    }
  );
}

/**
 * One SDK action. Only T2-supported actions can be requested, and in Dry Run
 * mode Execute only validates the request: nothing is sent to the robot.
 */
export function ActionCard({ action, selected, pending, onExecute }: ActionCardProps) {
  // Actions with a parameter (custom grasp closure) are requested from the Manipulation page.
  const runnable = action.availability === "DRY_RUN" && !action.param;
  const avail = availability(action);
  const pose = poseFor(action);
  const notes = [action.availability_detail, `SDK: ${action.sdk_call} (${action.section})`, action.requirement, action.hazard && `Hazard: ${action.hazard}`]
    .filter(Boolean)
    .join("\n");
  return (
    <article className={`acard ${selected ? "acard--selected" : ""} ${runnable ? "" : "acard--off"}`} title={notes}>
      <StatusDot state={action.availability} tone={avail.tone} label={avail.label} />
      <div className="acard__thumb" aria-hidden>
        {pose && <img src={pose.src} alt="" className={pose.mirrored ? "acard__img--mirror" : undefined} loading="lazy" />}
      </div>
      <h4 className="acard__name">
        {action.label}
        {action.hazard && (
          <span className="acard__hazard tone-warn" title={`Hazard: ${action.hazard}`}>
            {" "}
            ⚠
          </span>
        )}
      </h4>
      <p className="acard__desc">{action.description}</p>
      <button
        type="button"
        className={`btn acard__btn ${runnable ? "acard__btn--on" : ""}`}
        disabled={!runnable || pending}
        onClick={onExecute}
        title={
          runnable
            ? "Dry Run mode: validates the request only, nothing is sent to the robot"
            : action.param
              ? "Needs a closure value: use Custom Grasp on the Manipulation page"
              : action.availability_detail
        }
      >
        {pending ? "Validating…" : "Execute"}
      </button>
    </article>
  );
}
