import type { NavigationAction, SimulationNavigation, TargetPose, NavigationTelemetry } from "@/types/simulationNavigation";
/**
 * Typed REST client. All paths are relative (/api/...) and reach the backend
 * through the Vite proxy in development or the same origin in production.
 * Override with the VITE_BACKEND_URL build-time variable if needed.
 */
import type { AiState } from "@/types/ai";
import type { AudioStatus } from "@/types/audio";
import type { CameraList } from "@/types/cameras";
import type {
  CommandResult,
  DashboardConfig,
  DashboardSnapshot,
  HealthResponse,
  LogCategory,
  LogEntry,
  NativeAudit,
  Severity,
} from "@/types/api";
import type { ApiErrorBody, ErrorCode } from "@/types/common";
import type { MotionCatalog, MotionMode, MotionRequestRecord, MotionStatus } from "@/types/motions";
import type { AiContext, Task, TaskList } from "@/types/aiTasks";
import type { ConfigChangeResult, ConfigExport, ConfigImportPreview, ConfigValue, ConfigView } from "@/types/config";
import type { ManipulationSnapshot } from "@/types/manipulation";
import type { ReplayImportResult, ReplaySessionList, ReplayState } from "@/types/replay";
import type { MappingMode, MappingStatus } from "@/types/mapping";
import type { PerceptionSnapshot } from "@/types/perception";
import type { FaceSource, PerceptionFunctionKey, PerceptionRuntimeStatus } from "@/types/perceptionRuntime";
import type { KnownPeople, KnownPerson } from "@/types/faces";
import type { SafetySnapshot } from "@/types/safety";
import type { SensorSnapshot } from "@/types/sensors";
import type { ActiveRobotResponse, RobotDescriptor, RobotId } from "@/types/robots";

const BASE = (import.meta.env.VITE_BACKEND_URL as string | undefined)?.replace(/\/$/, "") ?? "";

export type SimulationMotion = "automatic" | "manual" | "forward" | "backward" | "left" | "right" | "forward_left" | "forward_right" | "backward_left" | "backward_right" | "stop";

export interface PhysicalDashboardNavigation extends NavigationTelemetry {
  pose: [number, number, number] | null;
  goal: [number, number] | null;
  path: [number, number][];
  detail: string;
  armed: boolean;
  route_ready: boolean;
  landmarks?: CartPerceptionSnapshot["landmarks"];
}

export interface CartPerceptionSnapshot {
  frame: "map";
  landmarks: { label: string; kind?: "object" | "face"; xyz_m: [number, number, number]; sim_seconds: number }[];
}

export type SimulationView = "gazebo" | "rviz" | "physical-rviz";
export interface ExplorationSnapshot {
  robot_id: RobotId;
  available: boolean;
  connected?: boolean;
  source?: "ros" | "simulation_ros";
  status?: string | null;
  coverage_m2?: number | null;
  path?: [number, number][] | null;
  scan?: string | null;
  joints?: { name: string; position_rad: number }[] | null;
}

export interface OcrSnapshot {
  robot_id: RobotId;
  available: boolean;
  connected?: boolean;
  detections?: { text: string; confidence: number }[] | null;
}

export interface RetargetLibrarySnapshot {
  available: boolean;
  detail: string;
  clips: { artifact: string; label: string; mode: string; duration_s: number; frames: number }[];
}

export type SimulationStatus = Record<SimulationView, boolean> & {
  profile: string;
  enabled: boolean;
  robot: {
    activity: string;
    position: [number, number, number] | null;
    heading_deg: number | null;
    speed_mps: number | null;
    sim_seconds: number;
    automatic: boolean | null;
  } | null;
};

export function simulationStreamUrl(view: SimulationView): string {
  return `${BASE}/api/simulation/${view}/stream.mjpg`;
}
const TIMEOUT_MS = 5000;

export class ApiError extends Error {
  readonly status: number | null;
  /** Common error code (Stage 06), null for network errors and non-API bodies. */
  readonly code: ErrorCode | null;
  readonly robotId: ApiErrorBody["robot_id"];
  readonly retryable: boolean;
  /** Structured details of the common error body (e.g. rejected configuration values), null when none. */
  readonly details: Record<string, unknown> | null;

  constructor(message: string, status: number | null, body?: ApiErrorBody) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.code = body?.code ?? null;
    this.robotId = body?.robot_id ?? null;
    this.details = (body?.details as Record<string, unknown> | undefined) ?? null;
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

/**
 * Robot-scoped clients name a real robot. Commands must (Stage 06: `active`
 * is accepted for reads only); the clients also never read through `active`,
 * so a response is always about the robot that was asked.
 */
const NOT_A_ROBOT_TARGET = new Set(["", "active"]);

/** Runs `send` for an explicitly named robot; refuses `active` without a request. */
function forRobot<T>(robotId: RobotId, send: () => Promise<T>): Promise<T> {
  if (NOT_A_ROBOT_TARGET.has(robotId)) {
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
  return send();
}

const robotUrl = (robotId: RobotId, path: string) => `/api/robots/${encodeURIComponent(robotId)}/${path}`;

/** The canonical robot-scoped route of a teleop command (Stage 14). */
export function teleopCommandUrl(robotId: RobotId, command: TeleopCommand): string {
  return robotUrl(robotId, `teleop/${command}`);
}

function teleopCommand(robotId: RobotId, command: TeleopCommand, body?: unknown): Promise<CommandResult> {
  return forRobot(robotId, () => post<CommandResult>(teleopCommandUrl(robotId, command), body));
}

/** Motion catalog, requests and log of one robot (`api.motions(robotId)`, Stage 15). */
export interface MotionsClient {
  readonly robotId: RobotId;
  catalog: () => Promise<MotionCatalog>;
  log: (limit?: number) => Promise<MotionRequestRecord[]>;
  status: () => Promise<MotionStatus>;
  request: (actionId: string, mode?: MotionMode, closure?: number, requestId?: string) => Promise<MotionRequestRecord>;
}

/** The canonical robot-scoped motion routes (Stage 15). */
export const motionUrls = {
  catalog: (robotId: RobotId) => robotUrl(robotId, "motions/catalog"),
  log: (robotId: RobotId, limit: number) => robotUrl(robotId, `motions/log?limit=${limit}`),
  status: (robotId: RobotId) => robotUrl(robotId, "motions/status"),
  request: (robotId: RobotId, actionId: string) => robotUrl(robotId, `motions/${encodeURIComponent(actionId)}/request`),
};

/** The canonical robot-scoped sensor route (Stage 23). */
export const sensorsUrl = (robotId: RobotId) => robotUrl(robotId, "sensors");
/** The canonical robot-scoped safety status route (Stage 24, read-only). */
export const safetyUrl = (robotId: RobotId) => robotUrl(robotId, "safety");
/** The canonical robot-scoped perception route (Stage 25, read-only). */
export const perceptionUrl = (robotId: RobotId) => robotUrl(robotId, "perception");
export const camerasUrl = (robotId: RobotId) => robotUrl(robotId, "cameras");
/** The robot's microphone; `monitor` holds a capture session on the robot while it is read. */
export const audioUrl = (robotId: RobotId, monitor: boolean) => `${robotUrl(robotId, "audio")}${monitor ? "?monitor=true" : ""}`;
/** The dashboard's own perception functions (status + switching): `GET` / `PUT`. */
export const perceptionRuntimeUrl = (robotId: RobotId) => robotUrl(robotId, "perception/runtime");

/** Perception functions of one robot (`api.perceptionRuntime(robotId)`): the id is fixed, never `active`. */
export interface PerceptionRuntimeClient {
  readonly robotId: RobotId;
  status: () => Promise<PerceptionRuntimeStatus>;
  /** Switch functions on (true) / off (false); keys left out keep their state. */
  configure: (functions: Partial<Record<PerceptionFunctionKey, boolean>>, faceSource?: FaceSource) => Promise<PerceptionRuntimeStatus>;
}

/**
 * The latest frame of a RAW camera stream (Teleop panels): the robot's pixel
 * bytes and the response headers that describe them (X-Frame-Seq, X-Image-*).
 * `url` is the stream's `frame_url` from `api.cameras`. Null when no frame is available.
 */
export async function fetchCameraFrame(url: string): Promise<{ headers: Headers; data: ArrayBuffer } | null> {
  const resp = await fetch(url, { cache: "no-store" });
  if (!resp.ok) return null;
  return { headers: resp.headers, data: await resp.arrayBuffer() };
}
/** RTAB-Map mapping run by the dashboard (Navigation page): status, start / stop, saved maps. */
export const mappingUrls = {
  status: (robotId: RobotId) => robotUrl(robotId, "navigation/mapping"),
  map: (robotId: RobotId, name: string) => robotUrl(robotId, `navigation/maps/${encodeURIComponent(name)}`),
};

/** Mapping of one robot (`api.mapping(robotId)`): the id is fixed, never `active`. Reads the robot's sensors only. */
export interface MappingClient {
  readonly robotId: RobotId;
  status: () => Promise<MappingStatus>;
  /** Start a new map, or continue the working map (or the saved map `map`). */
  start: (mode: MappingMode, map?: string) => Promise<MappingStatus>;
  /** Stop: RTAB-Map writes its database, then exits. */
  stop: () => Promise<MappingStatus>;
  /** Save the stopped working map under `name`. */
  save: (name: string) => Promise<MappingStatus>;
  remove: (name: string) => Promise<MappingStatus>;
}

/**
 * Occupancy grid cells (one byte per cell) at `url` (a status `grid.url` or a saved map's
 * `grid_url`), with the response headers that describe them (X-Robot-Id, X-Map-*). Null when absent.
 */
export async function fetchMapGrid(url: string): Promise<{ headers: Headers; data: ArrayBuffer } | null> {
  const resp = await fetch(`${BASE}${url}`, { cache: "no-store" });
  if (!resp.ok) return null;
  return { headers: resp.headers, data: await resp.arrayBuffer() };
}

/** The canonical robot-scoped manipulation routes (Stage 27). */
export const manipulationUrls = {
  state: (robotId: RobotId) => robotUrl(robotId, "manipulation"),
  request: (robotId: RobotId) => robotUrl(robotId, "manipulation/request"),
};

/** Manipulation of one robot (`api.manipulation(robotId)`, Stage 27): the id is fixed, never `active`. */
export interface ManipulationClient {
  readonly robotId: RobotId;
  state: () => Promise<ManipulationSnapshot>;
  /** One action of that robot's manipulation catalog, in an explicit mode. */
  request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) => Promise<MotionRequestRecord>;
}

/** The canonical robot-scoped AI routes (Stage 28). */
export const aiUrls = {
  context: (robotId: RobotId) => robotUrl(robotId, "ai/context"),
  conversation: (robotId: RobotId) => robotUrl(robotId, "ai/conversation"),
  tasks: (robotId: RobotId) => robotUrl(robotId, "ai/tasks"),
  run: (robotId: RobotId, taskId: string) => robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/run`),
  cancel: (robotId: RobotId, taskId: string) => robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/cancel`),
};

/** AI of one robot (`api.ai(robotId)`, Stage 28): the id is fixed, never `active`. */
export interface AiClient {
  readonly robotId: RobotId;
  context: () => Promise<AiContext>;
  conversation: () => Promise<AiState>;
  tasks: () => Promise<TaskList>;
  /** Plan a task for this robot; nothing runs. Modes the page offers: software only. */
  propose: (intent: string, mode: "dry_run" | "simulate") => Promise<Task>;
  run: (taskId: string) => Promise<Task>;
  cancel: (taskId: string) => Promise<Task>;
}

/** Recorded-session replay routes (Stage 29): reads plus a data-only import; never a command. */
export const replayUrls = {
  sessions: () => "/api/replay/sessions",
  state: (sessionId: string, offsetNs: number) =>
    `/api/replay/sessions/${encodeURIComponent(sessionId)}/state?offset_ns=${Math.max(0, Math.round(offsetNs))}`,
  import: () => "/api/replay/import",
};

/** Filters of the log query (Stage 30); empty values are left out. `robot_id` "global" = entries of no robot. */
export interface LogQuery {
  limit?: number;
  min_severity?: Severity;
  robot_id?: string;
  category?: LogCategory;
  subsystem?: string;
  search?: string;
  request_id?: string;
  task_id?: string;
  session_id?: string;
  before_seq?: number;
}

export function logQueryUrl(query: LogQuery): string {
  const params = new URLSearchParams();
  for (const [k, v] of Object.entries(query)) if (v !== undefined && v !== "" && v !== null) params.set(k, String(v));
  const qs = params.toString();
  return qs ? `/api/logs?${qs}` : "/api/logs";
}

export const api = {
  /** Recorded sessions (Stage 29). Sessions belong to the robot that recorded them, never the active one. */
  replay: {
    sessions: () => request<ReplaySessionList>(replayUrls.sessions()),
    state: (sessionId: string, offsetNs: number) => request<ReplayState>(replayUrls.state(sessionId, offsetNs)),
    import: (fileName: string, content: string, robotId?: RobotId) =>
      post<ReplayImportResult>(replayUrls.import(), { file_name: fileName, content, ...(robotId ? { robot_id: robotId } : {}) }),
  },
  /** AI context, conversation and tasks of one explicitly named robot (Stage 28). */
  ai: (robotId: RobotId): AiClient => ({
    robotId,
    context: () => forRobot(robotId, () => request<AiContext>(aiUrls.context(robotId))),
    conversation: () => forRobot(robotId, () => request<AiState>(aiUrls.conversation(robotId))),
    tasks: () => forRobot(robotId, () => request<TaskList>(aiUrls.tasks(robotId))),
    propose: (intent: string, mode: "dry_run" | "simulate") => forRobot(robotId, () => post<Task>(aiUrls.tasks(robotId), { intent, mode })),
    run: (taskId: string) => forRobot(robotId, () => post<Task>(aiUrls.run(robotId, taskId))),
    cancel: (taskId: string) => forRobot(robotId, () => post<Task>(aiUrls.cancel(robotId, taskId))),
  }),
  health: () => request<HealthResponse>("/api/health"),
  ocr: (robotId: RobotId) => request<OcrSnapshot>(robotUrl(robotId, "perception/ocr"), { cache: "no-store" }),
  physicalDashboardNavigation: (id: RobotId) =>
    request<PhysicalDashboardNavigation | null>(robotUrl(id, "navigation/dashboard"), { cache: "no-store" }),
  physicalMapGoal: (id: RobotId, x: number, y: number) =>
    post<{ accepted: boolean }>(robotUrl(id, "navigation/dashboard/goal"), { x, y }),
  physicalWalkPermit: (id: RobotId, held: boolean) =>
    post<{ accepted: boolean }>(robotUrl(id, "navigation/dashboard/permit"), { held }),
  exploration: (robotId: RobotId) => request<ExplorationSnapshot>(robotUrl(robotId, "navigation/exploration"), { cache: "no-store" }),
  retargetLibrary: (robotId: RobotId) => request<RetargetLibrarySnapshot>(robotUrl(robotId, "motions/retarget-library"), { cache: "no-store" }),
  simulationStatus: () => request<SimulationStatus>("/api/simulation/status", { cache: "no-store" }),
  cartPerception: () => request<CartPerceptionSnapshot | null>("/api/simulation/perception", { cache: "no-store" }),
  simulationNavigation: () => request<SimulationNavigation | null>("/api/simulation/navigation", { cache: "no-store" }),
  submitSimulationNavigation: (session: string, request_id: string, action: NavigationAction, target?: TargetPose) =>
    post<{ accepted: boolean }>("/api/simulation/navigation", { session, request_id, action, ...target }),
  simulationMotion: (command: SimulationMotion) => post<{ accepted: boolean }>("/api/simulation/motion", { command }),
  simulationTask: () => request<{ task: string; message: string; database: string; observations: string; landmarks: string; accepting_tasks: boolean } | null>("/api/simulation/task", { cache: "no-store" }),
  submitSimulationTask: (text: string) => post<{ accepted: boolean }>("/api/simulation/task", { text }),
  status: () => request<DashboardSnapshot>("/api/status"),
  config: () => request<DashboardConfig>("/api/config"),
  /** Robot-neutral configuration (Stage 31): schema with sources, mutability and protected facts. */
  configSchema: () => request<ConfigView>("/api/config/schema"),
  /** Change editable fields from a named revision (all or nothing; a stale revision is 409). */
  configChange: (expectedRevision: number, values: Record<string, ConfigValue>) =>
    request<ConfigChangeResult>("/api/config/values", { method: "PATCH", body: JSON.stringify({ expected_revision: expectedRevision, values }) }),
  /** Stage 32: safe persisted settings (no secrets, runtime facts or safety state). */
  configExport: () => request<ConfigExport>("/api/config/export"),
  /** What an import would change and refuse; changes nothing. */
  configImportPreview: (content: string) => post<ConfigImportPreview>("/api/config/import/preview", { content }),
  /** Apply a previewed import from a named revision: all or nothing. */
  configImportApply: (content: string, expectedRevision: number) =>
    post<ConfigChangeResult>("/api/config/import/apply", { content, expected_revision: expectedRevision }),
  /** Restore the previous persisted configuration from a named revision. */
  configRollback: (expectedRevision: number) => post<ConfigChangeResult>("/api/config/rollback", { expected_revision: expectedRevision }),
  logs: (afterSeq = 0) => request<LogEntry[]>(`/api/logs?after_seq=${afterSeq}`),
  /** Filtered, bounded log query (Stage 30): `seq` ascending, the newest `limit` matches. */
  logQuery: (query: LogQuery) => request<LogEntry[]>(logQueryUrl(query)),
  /** A robot project's own audit records, read-only (Stage 30). */
  audit: (robotId: RobotId, limit = 200) => forRobot(robotId, () => request<NativeAudit>(robotUrl(robotId, `audit?limit=${limit}`))),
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
  /**
   * Motions of one explicitly named robot (Stage 15): catalog, requests,
   * log and status (Stage 16) at `/api/robots/{robotId}/motions/...`. The id is fixed
   * when the client is created, so a request is never retargeted.
   */
  motions: (robotId: RobotId): MotionsClient => ({
    robotId,
    catalog: () => forRobot(robotId, () => request<MotionCatalog>(motionUrls.catalog(robotId))),
    log: (limit = 50) => forRobot(robotId, () => request<MotionRequestRecord[]>(motionUrls.log(robotId, limit))),
    status: () => forRobot(robotId, () => request<MotionStatus>(motionUrls.status(robotId))),
    request: (actionId: string, mode: MotionMode = "dry_run", closure?: number, requestId?: string) =>
      forRobot(robotId, () =>
        post<MotionRequestRecord>(motionUrls.request(robotId, actionId), {
          mode,
          ...(closure === undefined ? {} : { closure }),
          ...(requestId === undefined ? {} : { request_id: requestId }),
        }),
      ),
  }),
  /**
   * Sensors of one explicitly named robot in the common model (Stage 23). Never
   * read through `active`, so the response is about the robot that was asked.
   */
  sensors: (robotId: RobotId) => forRobot(robotId, () => request<SensorSnapshot>(sensorsUrl(robotId))),
  /** Safety status of one explicitly named robot (Stage 24): a read; nothing on it can be changed. */
  safety: (robotId: RobotId) => forRobot(robotId, () => request<SafetySnapshot>(safetyUrl(robotId))),
  /** Perception outputs of one explicitly named robot (Stage 25): display only. */
  perception: (robotId: RobotId) => forRobot(robotId, () => request<PerceptionSnapshot>(perceptionUrl(robotId))),
  /** Camera streams of one explicitly named robot (Teleop panels): state only; images come over MJPEG. */
  cameras: (robotId: RobotId) => forRobot(robotId, () => request<CameraList>(camerasUrl(robotId))),
  /** Microphone of one explicitly named robot: state and level; `monitor` keeps its capture session open. */
  audio: (robotId: RobotId, monitor = false) => forRobot(robotId, () => request<AudioStatus>(audioUrl(robotId, monitor))),
  /** The dashboard's own perception functions for one explicitly named robot: only those switched on run. */
  perceptionRuntime: (robotId: RobotId): PerceptionRuntimeClient => ({
    robotId,
    status: () => forRobot(robotId, () => request<PerceptionRuntimeStatus>(perceptionRuntimeUrl(robotId))),
    configure: (functions, faceSource) =>
      forRobot(robotId, () => request<PerceptionRuntimeStatus>(perceptionRuntimeUrl(robotId), { method: "PUT", body: JSON.stringify({ functions, face_source: faceSource }) })),
  }),
  /** RTAB-Map mapping for one explicitly named robot (Navigation page). */
  mapping: (robotId: RobotId): MappingClient => {
    const put = (body: unknown) => request<MappingStatus>(mappingUrls.status(robotId), { method: "PUT", body: JSON.stringify(body) });
    return {
      robotId,
      status: () => forRobot(robotId, () => request<MappingStatus>(mappingUrls.status(robotId))),
      start: (mode, map) => forRobot(robotId, () => put({ run: true, mode, ...(map ? { map } : {}) })),
      stop: () => forRobot(robotId, () => put({ run: false })),
      save: (name) => forRobot(robotId, () => request<MappingStatus>(mappingUrls.map(robotId, name), { method: "PUT" })),
      remove: (name) => forRobot(robotId, () => request<MappingStatus>(mappingUrls.map(robotId, name), { method: "DELETE" })),
    };
  },
  /** Manipulation state and high-level requests of one explicitly named robot (Stage 27). */
  manipulation: (robotId: RobotId): ManipulationClient => ({
    robotId,
    state: () => forRobot(robotId, () => request<ManipulationSnapshot>(manipulationUrls.state(robotId))),
    request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) =>
      forRobot(robotId, () =>
        post<MotionRequestRecord>(manipulationUrls.request(robotId), {
          action_id: actionId,
          mode,
          ...(closure === undefined ? {} : { closure }),
          ...(requestId === undefined ? {} : { request_id: requestId }),
        }),
      ),
  }),
  /** Known people of face recognition (dashboard data, not a robot command): rename, merge, delete. */
  faces: {
    list: () => request<KnownPeople>("/api/faces"),
    rename: (personId: number, name: string) =>
      request<KnownPerson>(`/api/faces/people/${personId}`, { method: "PATCH", body: JSON.stringify({ name }) }),
    merge: (personId: number, into: number) => post<KnownPerson>(`/api/faces/people/${personId}/merge`, { into }),
    deletePerson: (personId: number) => request<KnownPeople>(`/api/faces/people/${personId}`, { method: "DELETE" }),
    deleteSample: (sampleId: number) => request<KnownPeople>(`/api/faces/samples/${sampleId}`, { method: "DELETE" }),
    setAutoSave: (on: boolean) => request<KnownPeople>("/api/faces/settings", { method: "PUT", body: JSON.stringify({ auto_save: on }) }),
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
