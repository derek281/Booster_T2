/**
 * Display of the robot-neutral motion model (Stage 16). Robot-specific facts
 * (`action.extensions`) are shown generically when a robot reports them; no
 * common UI needs them.
 */
import { ACTIVE_STATES, type MotionAction, type MotionState } from "@/types/motions";
import type { Tone } from "./status";

const STATES: Record<MotionState, { label: string; tone: Tone; text: string }> = {
  VALIDATED: { label: "VALIDATED", tone: "dryrun", text: "Validated (dry run)" },
  REJECTED: { label: "REJECTED", tone: "error", text: "Rejected" },
  ACCEPTED: { label: "ACCEPTED", tone: "info", text: "Accepted" },
  RUNNING: { label: "RUNNING", tone: "info", text: "Running" },
  COMPLETED: { label: "COMPLETED", tone: "ok", text: "Completed" },
  ACKNOWLEDGED: { label: "ACKNOWLEDGED", tone: "info", text: "Acknowledged (completion not reported)" },
  FAILED: { label: "FAILED", tone: "error", text: "Failed" },
  TIMED_OUT: { label: "TIMED OUT", tone: "warn", text: "Timed out" },
  UNCONFIRMED: { label: "UNCONFIRMED", tone: "warn", text: "Outcome unknown" },
};

/** Operator wording of an unmet physical-execution prerequisite (Stage 22). */
export const PHYSICAL_REASON_TEXT: Record<string, string> = {
  supports_physical: "No hardware adapter for this robot",
  backend_configured: "Hardware backend not configured",
  policy_enabled: "Physical execution disabled by project policy",
  target_active: "Robot is not the active robot",
  not_switching: "A robot switch is in progress",
  runtime_ready: "Robot runtime not running",
  link_connected: "Command path not connected",
  telemetry_fresh: "Robot telemetry stale",
  capability_available: "Motions capability unavailable",
  robot_prerequisites_met: "Robot-specific prerequisites not met",
  hardware_accepted: "Hardware acceptance pending",
};

/** The request is still in progress (ACCEPTED / RUNNING). */
export const isActiveState = (state: MotionState) => (ACTIVE_STATES as readonly string[]).includes(state);

/** How the request was handled: what decided its state. */
export function backendText(backend: string | undefined): string {
  return backend === "simulation" ? "Simulation" : backend === "hardware" ? "Robot" : "Validation";
}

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
