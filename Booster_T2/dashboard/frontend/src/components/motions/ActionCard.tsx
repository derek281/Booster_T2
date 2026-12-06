import { Icon } from "@/components/Icon";
import type { MotionAction } from "@/types/motions";
import { poseFor } from "@/utils/motionPoses";
import { actionNotes } from "@/utils/motionView";

interface ActionCardProps {
  action: MotionAction;
  /** Robot whose catalog lists the action (catalog robot_id). */
  robotId: string;
  pending: boolean;
  /** Why the backend does not accept motion requests now (Stage 10/11 health), or null. */
  commandBlock: string | null;
  /** The motion currently active on this robot, if any (one at a time). */
  busyWith?: string | null;
  /** The backend's answer to this card's last request (state or refusal), shown on the card. */
  result?: { text: string; tone: "ok" | "warn" | "error" } | null;
  onExecute: () => void;
}

/**
 * Why "Execute" is not offered for this action, or null when it is. Execute
 * is a physical request: only actions the robot's catalog approves for
 * execution get it; unconfigured and unsupported actions say why. The backend's physical policy still decides.
 */
export function executeBlockReason(action: MotionAction, commandBlock: string | null, busyWith: string | null | undefined): string | null {
  // Actions with a parameter (custom grasp closure) are requested from the Manipulation page.
  if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page";
  if (action.availability !== "DRY_RUN") return action.availability_detail;
  if (!action.modes?.includes("physical") && !action.modes?.includes("simulate")) return action.mode_detail ?? "Execution is not offered for this action";
  if (commandBlock) return commandBlock;
  if (busyWith) return `${busyWith} is running: one motion at a time`;
  return null;
}

/**
 * One action from the robot's own motion catalog: its render, its name and
 * Execute. A disabled button says why; the backend's answer to the last
 * request of this action is shown under it.
 */
export function ActionCard({ action, robotId, pending, commandBlock, busyWith = null, result = null, onExecute }: ActionCardProps) {
  const blocked = executeBlockReason(action, commandBlock, busyWith);
  const pose = poseFor(action, robotId);
  const notes = actionNotes(action);
  return (
    <article className={`acard ${blocked ? "acard--off" : ""}`} title={[action.description, notes].filter(Boolean).join("\n")}>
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
      <button
        type="button"
        className="acard__btn"
        disabled={blocked !== null || pending}
        onClick={onExecute}
        aria-label={`Execute ${action.label}`}
        title={blocked ?? "Request execution on the robot; the backend's physical execution policy decides"}
      >
        <Icon name="replay" size={12} />
        {pending ? "Requesting…" : "Execute"}
      </button>
      {blocked ? (
        <p className="acard__why">{blocked}</p>
      ) : (
        result && <p className={`acard__result tone-${result.tone}`}>{result.text}</p>
      )}
    </article>
  );
}
