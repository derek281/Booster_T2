/**
 * Mirror of dashboard/backend/app/models/common.py (Stage 06 common API contract).
 *
 * Errors: every failed /api request returns `{ detail: ApiErrorBody }`.
 * Time: wall-clock timestamps are Unix epoch milliseconds.
 */
import type { RobotId } from "./robots";

export type ErrorCode =
  | "INVALID_REQUEST"
  | "EXPLICIT_ROBOT_REQUIRED"
  | "NOT_FOUND"
  | "METHOD_NOT_ALLOWED"
  | "HTTP_ERROR"
  | "LOCAL_ONLY"
  | "ROBOT_NOT_FOUND"
  | "ROBOT_INTEGRATION_PENDING"
  | "ROBOT_UNAVAILABLE"
  | "CAPABILITY_UNSUPPORTED"
  | "CAPABILITY_UNAVAILABLE"
  | "COMMAND_DISABLED"
  | "COMMAND_REJECTED"
  | "ROBOT_COMMAND_TARGET_MISMATCH"
  | "RUNTIME_UNAVAILABLE"
  | "MOTION_CONFLICT"
  | "REQUEST_ID_CONFLICT"
  | "REVISION_CONFLICT";

export interface ApiErrorBody {
  code: ErrorCode;
  /** Human-readable reason, shown to the operator. */
  message: string;
  /** Robot the error is about, when there is one. */
  robot_id: RobotId | null;
  retryable: boolean;
  details: Record<string, unknown> | null;
}

/** What happens to an accepted command (MOCK: mock feed; DRY_RUN: validated, never executed). */
export type ExecutionMode = "MOCK" | "DRY_RUN" | "PHYSICAL";

/** Common result of a robot command that passed the backend checks. */
export interface CommandOutcome {
  /** Robot that owns the command path that handled the request. */
  robot_id: RobotId;
  command: string;
  accepted: boolean;
  execution_mode: ExecutionMode;
  /** Client correlation id, echoed from the request. */
  request_id: string | null;
  message: string;
}
