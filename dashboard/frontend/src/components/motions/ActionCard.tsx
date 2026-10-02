import { Icon, type IconName } from "@/components/Icon";
import { StatusDot } from "@/components/StatusDot";
import type { MotionAction, MotionCategoryKey } from "@/types/motions";
import { stateLabel } from "@/utils/status";

const ICON: Record<MotionCategoryKey, IconName> = {
  posture: "posture",
  builtin: "builtin_action",
  head: "head",
  arms: "arms",
  gripper: "gripper",
  dexterous_hand: "dexterous_hand",
  trajectory: "replay",
};

interface ActionCardProps {
  action: MotionAction;
  selected: boolean;
  pending: boolean;
  onDryRun: () => void;
}

/** One SDK action. Only T2-supported actions can be dry-run. */
export function ActionCard({ action, selected, pending, onDryRun }: ActionCardProps) {
  const runnable = action.availability === "DRY_RUN";
  return (
    <article className={`acard ${selected ? "acard--selected" : ""} ${runnable ? "" : "acard--off"}`} title={action.availability_detail}>
      <StatusDot state={action.availability} label={action.availability === "DRY_RUN" ? "Available (dry run)" : stateLabel(action.availability)} />
      <div className="acard__thumb" aria-hidden>
        <Icon name={ICON[action.category]} size={34} strokeWidth={1.4} />
      </div>
      <h4 className="acard__name">{action.label}</h4>
      <p className="acard__desc">{action.description}</p>
      <code className="acard__sdk" title={`${action.sdk_call} · ${action.section}`}>
        {action.sdk_call}
      </code>
      {(action.hazard || action.requirement) && (
        <p className={`acard__note ${action.hazard ? "tone-warn" : "tone-neutral"}`} title={action.hazard ?? action.requirement ?? ""}>
          {action.hazard ? `⚠ ${action.hazard}` : action.requirement}
        </p>
      )}
      <button
        type="button"
        className="btn acard__btn"
        disabled={!runnable || pending}
        onClick={onDryRun}
        title={runnable ? "Validate this request; nothing is sent to the robot" : action.availability_detail}
      >
        {pending ? "Validating…" : "Dry Run"}
      </button>
    </article>
  );
}
