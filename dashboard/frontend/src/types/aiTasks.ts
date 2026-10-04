/**
 * Robot-neutral AI context and task orchestration (Stage 28). Mirror of
 * dashboard/backend/app/models/ai_tasks.py. The AI layer proposes; every
 * command step runs through the robot's common services and their guards.
 */
import type { MotionMode } from "./motions";
import type { Pose } from "./navigation";
import type { CapabilitySupport, RobotId } from "./robots";

export type ActionDomain = "motion" | "manipulation" | "navigation";

export interface ContextAction {
  domain: ActionDomain;
  action_id: string;
  label: string;
  modes: MotionMode[];
  protected: boolean;
  hazard: string | null;
}

export interface ContextSection {
  key: string;
  state: string;
  available: boolean;
  detail: string;
}

export interface AiContext {
  robot_id: RobotId;
  server_time: number;
  name: string;
  selected: boolean;
  capabilities: Record<string, CapabilitySupport>;
  health: ContextSection;
  software_commands_allowed: boolean;
  software_commands_reason: string | null;
  software_commands_code: string | null;
  movement_commands_allowed: boolean;
  simulation_available: boolean;
  simulation_detail: string;
  sections: ContextSection[];
  actions: ContextAction[];
  physical_execution_allowed: boolean;
  physical_reasons: string[];
  issues: string[];
  current_task: string | null;
}

export type TaskStatus = "PROPOSED" | "VALIDATED" | "READY" | "RUNNING" | "WAITING" | "COMPLETED" | "FAILED" | "REJECTED" | "CANCELLED";
export const TERMINAL_TASK_STATES: readonly TaskStatus[] = ["COMPLETED", "FAILED", "REJECTED", "CANCELLED"];
export type StepKind = "inspect_state" | "motion" | "manipulation" | "navigate" | "wait" | "report";
export const COMMAND_STEP_KINDS: readonly StepKind[] = ["motion", "manipulation", "navigate"];
export type StepStatus = "PENDING" | "VALID" | "BLOCKED" | "RUNNING" | "DONE" | "FAILED" | "SKIPPED" | "CANCELLED";
export type AiReason =
  | "unsupported_capability"
  | "stale_context"
  | "runtime_unavailable"
  | "action_protected"
  | "physical_execution_disabled"
  | "invalid_plan"
  | "robot_switched"
  | "task_conflict"
  | "mode_not_offered"
  | "request_failed";

export interface PlanStep {
  index: number;
  kind: StepKind;
  description: string;
  action_id: string | null;
  target: string | null;
  pose: Pose | null;
  closure: number | null;
  condition: string | null;
  status: StepStatus;
  reason: AiReason | null;
  detail: string;
  request_id: string | null;
  request_state: string | null;
}

export interface Task {
  task_id: string;
  /** The robot that owns the task; never changed by a selection switch. */
  robot_id: RobotId;
  intent: string;
  mode: MotionMode;
  status: TaskStatus;
  reason: AiReason | null;
  detail: string;
  planner: string;
  summary: string;
  steps: PlanStep[];
  current_step: number | null;
  created_at: number;
  updated_at: number;
  context_time: number;
}

export interface TaskList {
  robot_id: RobotId;
  server_time: number;
  planner: string;
  planner_detail: string;
  tasks: Task[];
}
