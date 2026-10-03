/**
 * Typed REST client. All paths are relative (/api/...) and reach the backend
 * through the Vite proxy in development or the same origin in production.
 * Override with the VITE_BACKEND_URL build-time variable if needed.
 */
import type { AiState } from "@/types/ai";
import type {
  CommandResult,
  DashboardConfig,
  DashboardSnapshot,
  HealthResponse,
  LogEntry,
} from "@/types/api";
import type { ApiErrorBody, ErrorCode } from "@/types/common";
import type { MotionCatalog, MotionMode, MotionRequestRecord } from "@/types/motions";
import type { ActiveRobotResponse, RobotDescriptor, RobotId } from "@/types/robots";

const BASE = (import.meta.env.VITE_BACKEND_URL as string | undefined)?.replace(/\/$/, "") ?? "";
const TIMEOUT_MS = 5000;

export class ApiError extends Error {
  readonly status: number | null;
  /** Common error code (Stage 06), null for network errors and non-API bodies. */
  readonly code: ErrorCode | null;
  readonly robotId: ApiErrorBody["robot_id"];
  readonly retryable: boolean;

  constructor(message: string, status: number | null, body?: ApiErrorBody) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.code = body?.code ?? null;
    this.robotId = body?.robot_id ?? null;
    // Network errors and timeouts may succeed on retry.
    this.retryable = body ? body.retryable : status === null;
  }
}

/** The common error body `{code, message, ...}` (Stage 06), if `detail` is one. */
function errorBody(detail: unknown): ApiErrorBody | undefined {
  if (detail && typeof detail === "object" && !Array.isArray(detail) && "code" in detail && "message" in detail) {
    const body = detail as ApiErrorBody;
    if (typeof body.code === "string" && typeof body.message === "string") return body;
  }
  return undefined;
}

function describeDetail(detail: unknown): string {
  if (typeof detail === "string") return detail;
  // Common error body: {code, message, robot_id, retryable, details}.
  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
    return detail.message;
  }
  if (Array.isArray(detail)) {
    return detail
      .map((d) => (typeof d === "object" && d && "msg" in d ? String((d as { msg: unknown }).msg) : String(d)))
      .join("; ");
  }
  return "Request failed";
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  let response: Response;
  try {
    response = await fetch(`${BASE}${path}`, {
      ...init,
      signal: controller.signal,
      headers: { "Content-Type": "application/json", ...init?.headers },
    });
  } catch (err) {
    const aborted = err instanceof DOMException && err.name === "AbortError";
    throw new ApiError(aborted ? `Timed out after ${TIMEOUT_MS} ms` : "Backend unreachable", null);
  } finally {
    clearTimeout(timer);
  }
  if (!response.ok) {
    let message = `HTTP ${response.status}`;
    let common: ApiErrorBody | undefined;
    try {
      const body: unknown = await response.json();
      if (body && typeof body === "object" && "detail" in body) {
        const detail = (body as { detail: unknown }).detail;
        message = describeDetail(detail);
        common = errorBody(detail);
      }
    } catch {
      /* non-JSON error body */
    }
    throw new ApiError(message, response.status, common);
  }
  return (await response.json()) as T;
}

const post = <T>(path: string, body?: unknown) =>
  request<T>(path, { method: "POST", body: body === undefined ? undefined : JSON.stringify(body) });

export type TeleopCommand = "deadman" | "execute-request" | "cmd-vel" | "stop";

/** Teleop commands bound to one robot (`api.teleop(robotId)`). */
export interface TeleopClient {
  readonly robotId: RobotId;
  deadman: (held: boolean) => Promise<CommandResult>;
  executeRequest: (requested: boolean) => Promise<CommandResult>;
  cmdVel: (vx: number, vy: number, vyaw: number) => Promise<CommandResult>;
  stop: () => Promise<CommandResult>;
}

/** Commands name their robot; `active` is accepted for reads only (Stage 06). */
const NOT_A_COMMAND_TARGET = new Set(["", "active"]);

/** The canonical robot-scoped route of a teleop command (Stage 14). */
export function teleopCommandUrl(robotId: RobotId, command: TeleopCommand): string {
  return `/api/robots/${encodeURIComponent(robotId)}/teleop/${command}`;
}

function teleopCommand(robotId: RobotId, command: TeleopCommand, body?: unknown): Promise<CommandResult> {
  if (NOT_A_COMMAND_TARGET.has(robotId)) {
    // Refused here too, so no request ever relies on the server's active robot.
    const message = "Commands must name their target robot; 'active' is accepted for reads only";
    return Promise.reject(
      new ApiError(message, null, {
        code: "EXPLICIT_ROBOT_REQUIRED",
        message,
        robot_id: null,
        retryable: false,
        details: { robot_id: robotId },
      }),
    );
  }
  return post<CommandResult>(teleopCommandUrl(robotId, command), body);
}

export const api = {
  ai: { state: () => request<AiState>("/api/ai/state") },
  health: () => request<HealthResponse>("/api/health"),
  status: () => request<DashboardSnapshot>("/api/status"),
  config: () => request<DashboardConfig>("/api/config"),
  logs: (afterSeq = 0) => request<LogEntry[]>(`/api/logs?after_seq=${afterSeq}`),
  /**
   * Teleop commands for one explicitly named robot (Stage 14): every request
   * goes to `/api/robots/{robotId}/teleop/...`. The id is fixed when the
   * client is created, so a request built for one robot is never retargeted.
   */
  teleop: (robotId: RobotId): TeleopClient => ({
    robotId,
    deadman: (held: boolean) => teleopCommand(robotId, "deadman", { held }),
    executeRequest: (requested: boolean) => teleopCommand(robotId, "execute-request", { requested }),
    cmdVel: (vx: number, vy: number, vyaw: number) => teleopCommand(robotId, "cmd-vel", { vx, vy, vyaw }),
    stop: () => teleopCommand(robotId, "stop"),
  }),
  motions: {
    catalog: () => request<MotionCatalog>("/api/motions/catalog"),
    request: (id: string, mode: MotionMode = "dry_run", closure?: number) =>
      post<MotionRequestRecord>(`/api/motions/${encodeURIComponent(id)}/request`, closure === undefined ? { mode } : { mode, closure }),
    log: (limit = 50) => request<MotionRequestRecord[]>(`/api/motions/log?limit=${limit}`),
  },
  /** Multi-robot registry (metadata only: never starts a robot runtime). */
  robots: {
    list: () => request<RobotDescriptor[]>("/api/robots"),
    active: () => request<ActiveRobotResponse>("/api/robots/active"),
    select: (id: RobotId) => post<ActiveRobotResponse>(`/api/robots/active/${encodeURIComponent(id)}`),
  },
};

export function telemetrySocketUrl(): string {
  const override = import.meta.env.VITE_WS_URL as string | undefined;
  if (override) return override;
  if (BASE) return `${BASE.replace(/^http/, "ws")}/ws/telemetry`;
  const scheme = window.location.protocol === "https:" ? "wss:" : "ws:";
  return `${scheme}//${window.location.host}/ws/telemetry`;
}
