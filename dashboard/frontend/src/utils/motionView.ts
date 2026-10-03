/**
 * Display of the robot-neutral motion model (Stage 16). Robot-specific facts
 * (`action.extensions`) are shown generically when a robot reports them; no
 * common UI needs them.
 */
import type { MotionAction, MotionState } from "@/types/motions";
import type { Tone } from "./status";

const STATES: Record<MotionState, { label: string; tone: Tone; text: string }> = {
  VALIDATED: { label: "VALIDATED", tone: "dryrun", text: "Validated (dry run)" },
  REJECTED: { label: "REJECTED", tone: "error", text: "Rejected" },
};

/** Badge label, tone and plain text of a request's lifecycle state. */
export function motionStateView(state: MotionState): { label: string; tone: Tone; text: string } {
  return STATES[state] ?? { label: String(state).toUpperCase(), tone: "neutral", text: String(state) };
}

const humanize = (key: string) => (key.charAt(0).toUpperCase() + key.slice(1)).replace(/_/g, " ");

/** The action's robot-specific facts as "Key: value" lines; [] when it has none. */
export function extensionLines(action: Pick<MotionAction, "extensions">): string[] {
  return Object.entries(action.extensions ?? {})
    .filter(([, v]) => v !== null && v !== undefined && v !== "")
    .map(([k, v]) => `${humanize(k)}: ${typeof v === "string" ? v : JSON.stringify(v)}`);
}

/** Tooltip text: availability, requirement, hazard, then any robot-specific facts. */
export function actionNotes(action: MotionAction): string {
  return [action.availability_detail, action.requirement, action.hazard && `Hazard: ${action.hazard}`, ...extensionLines(action)]
    .filter(Boolean)
    .join("\n");
}
