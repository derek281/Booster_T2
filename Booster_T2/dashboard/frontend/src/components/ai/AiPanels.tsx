import { useRef, useState, type ReactNode } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotAiView } from "@/hooks/useRobotAi";
import { api } from "@/services/apiClient";
import { cancelTask, proposeTask, runTask, type TaskMode, type TaskResultView, type TaskTarget } from "@/services/robotTasks";
import { useRobotStore } from "@/stores/robotStore";
import type { AiState } from "@/types/ai";
import { COMMAND_STEP_KINDS, TERMINAL_TASK_STATES, type AiContext, type PlanStep, type StepKind, type Task, type TaskList, type TaskStatus } from "@/types/aiTasks";
import { EMPTY } from "@/utils/format";
import type { Tone } from "@/utils/status";

const STATUS_TONE: Record<TaskStatus, Tone> = {
  PROPOSED: "neutral",
  VALIDATED: "info",
  READY: "ok",
  RUNNING: "info",
  WAITING: "warn",
  COMPLETED: "ok",
  FAILED: "error",
  REJECTED: "error",
  CANCELLED: "neutral",
};
const STEP_TONE: Record<PlanStep["status"], Tone> = {
  PENDING: "neutral",
  VALID: "info",
  BLOCKED: "error",
  RUNNING: "info",
  DONE: "ok",
  FAILED: "error",
  SKIPPED: "neutral",
  CANCELLED: "neutral",
};
const KIND_LABEL: Record<StepKind, string> = {
  inspect_state: "Inspect",
  motion: "Motion",
  manipulation: "Manipulation",
  navigate: "Navigate",
  wait: "Wait",
  report: "Report",
};
const MODE_LABEL: Record<TaskMode, string> = { dry_run: "Dry run", simulate: "Simulate" };
const clock = (ms: number) => new Date(ms).toLocaleTimeString(undefined, { hour12: false });
const isCommand = (k: StepKind) => COMMAND_STEP_KINDS.includes(k);

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="mrows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

/** What the AI layer may read about the active robot: common state and catalog actions only. */
export function AiContextPanel({ context }: { context: AiContext }) {
  const count = (d: string) => context.actions.filter((a) => a.domain === d && a.modes.length && !a.protected).length;
  const caps = Object.entries(context.capabilities).filter(([, s]) => s !== "unsupported");
  return (
    <Panel title="Robot Context" className="ai-context" meta={<StatusBadge state={context.health.state} label={context.health.state} size="sm" />}>
      <Rows
        rows={[
          ["Robot", context.name],
          ["Capabilities", caps.map(([k, s]) => (s === "supported" ? k : `${k} (${s.replace("_", " ")})`)).join(", ") || EMPTY],
          ["Requestable actions", `motion ${count("motion")} · manipulation ${count("manipulation")} · navigation ${count("navigation")}`],
          ["Protected actions", String(context.actions.filter((a) => a.protected).length)],
          ["Software commands", context.software_commands_allowed ? "allowed" : `refused: ${context.software_commands_reason ?? EMPTY}`],
          ["Simulation", context.simulation_available ? "available" : "unavailable"],
          ["Physical execution", context.physical_execution_allowed ? "allowed" : "disabled by policy (the AI cannot enable it)"],
        ]}
      />
      <ul className="safety__issues aictx__sections">
        {context.sections.map((s) => (
          <li key={s.key}>
            <StatusDot state={null} tone={s.available ? "ok" : "neutral"} label={s.state} title={s.detail} />
            <span>
              {s.key}: {s.detail || s.state}
            </span>
          </li>
        ))}
      </ul>
    </Panel>
  );
}

/** Which planner exists (no LLM) and what the robot's own AI service shows. */
export function AiAvailabilityPanel({ tasks, conversation }: { tasks: TaskList | null; conversation: RobotAiView["conversation"] }) {
  const robotAi = conversation.snapshot ? `${conversation.snapshot.subtitle_topic}: ${conversation.snapshot.messages} message(s), read-only` : (conversation.missing ?? "Reading…");
  return (
    <Panel title="AI Availability" className="ai-avail">
      <Rows
        rows={[
          ["Task planner", tasks ? tasks.planner : EMPTY],
          ["Language / vision model", "none integrated"],
          ["Robot AI service", robotAi],
          ["Authority", "proposes only; commands run through the robot's own guarded paths"],
        ]}
      />
      {tasks && <p className="muted aiavail__note">{tasks.planner_detail}</p>}
    </Panel>
  );
}

/** One robot's task commands; results for a robot no longer shown are dropped (see robotTasks). */
function useTaskTarget(robotId: string) {
  const active = useRobotStore((s) => s.active?.id ?? null);
  const current = useRef(active);
  current.current = active;
  return (): TaskTarget | null =>
    active && active === robotId ? { client: api.ai(robotId as Parameters<typeof api.ai>[0]), isCurrent: () => current.current === robotId } : null;
}

/** Operator intent → a proposed plan for this robot (nothing runs until Run). */
export function TaskInputPanel({ context, onTask }: { context: AiContext; onTask: (t: Task | null, error: string | null) => void }) {
  const target = useTaskTarget(context.robot_id);
  const [intent, setIntent] = useState("");
  const [mode, setMode] = useState<TaskMode>("dry_run");
  const [pending, setPending] = useState(false);
  const view: TaskResultView = { result: (t) => onTask(t, null), error: (e) => e && onTask(null, e), pending: setPending };
  const submit = () => {
    const t = target();
    if (t && intent.trim()) void proposeTask(t, view, intent.trim(), mode);
  };
  return (
    <Panel title="Task Intent" className="ai-input" bodyClassName="aiplan">
      <form
        className="aiplan__input"
        onSubmit={(e) => {
          e.preventDefault();
          submit();
        }}
      >
        <input className="aiplan__text" value={intent} onChange={(e) => setIntent(e.target.value)} placeholder="e.g. check status and wave" aria-label="Task intent" maxLength={300} />
        <button type="submit" className="mbtn mbtn--accent" disabled={pending || !intent.trim()}>
          Propose plan
        </button>
      </form>
      <div className="segs" role="group" aria-label="Task mode">
        {(["dry_run", "simulate"] as const).map((m) => (
          <button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() => setMode(m)}>
            {MODE_LABEL[m]}
          </button>
        ))}
      </div>
      <p className="muted aiempty">Physical: unavailable (disabled by policy; the AI layer cannot enable it).</p>
    </Panel>
  );
}

function StepRow({ step, mode }: { step: PlanStep; mode: Task["mode"] }) {
  const command = isCommand(step.kind);
  return (
    <li className={`aistep ${command ? "aistep--command" : "aistep--info"}`}>
      <span className="aistep__n mono">{step.index + 1}</span>
      <div className="aistep__body">
        <div className="aistep__head">
          <span className={`aistep__kind ${command ? "aistep__kind--command" : ""}`}>{command ? `${KIND_LABEL[step.kind]} · ${mode === "simulate" ? "software simulation" : "dry run"}` : `${KIND_LABEL[step.kind]} · informational`}</span>
          <StatusDot state={null} tone={STEP_TONE[step.status]} label={step.status} title={step.reason ?? undefined} />
        </div>
        <span>
          {step.description || step.action_id || step.target || EMPTY}
          {step.action_id && <span className="mono muted"> ({step.action_id})</span>}
        </span>
        {(step.detail || step.reason) && (
          <span className="muted aistep__detail">
            {step.reason ? `${step.reason}: ` : ""}
            {step.detail}
          </span>
        )}
        {step.request_id && <span className="mono muted aistep__detail">request {step.request_id}</span>}
      </div>
    </li>
  );
}

/** The plan and its validation: each step resolved against the robot's own catalogs and policies. */
export function PlanPanel({ task }: { task: Task | null }) {
  return (
    <Panel title="Generated Plan" className="ai-plan">
      {!task ? (
        <p className="muted aiempty">No task selected. Propose a plan or pick one from the history.</p>
      ) : task.steps.length === 0 ? (
        <p className="muted aiempty">No steps: {task.detail}</p>
      ) : (
        <ol className="aisteps">
          {task.steps.map((s) => (
            <StepRow key={s.index} step={s} mode={task.mode} />
          ))}
        </ol>
      )}
    </Panel>
  );
}

/** Status of the selected task and the only controls: run / continue and cancel, for its own robot. */
export function TaskStatusPanel({ task, onTask, error }: { task: Task | null; onTask: (t: Task | null, error: string | null) => void; error: string | null }) {
  const target = useTaskTarget(task?.robot_id ?? "");
  const [pending, setPending] = useState(false);
  const view: TaskResultView = { result: (t) => onTask(t, null), error: (e) => e && onTask(null, e), pending: setPending };
  const runnable = task !== null && (["READY", "VALIDATED", "WAITING", "RUNNING"] as TaskStatus[]).includes(task.status);
  const cancellable = task !== null && !TERMINAL_TASK_STATES.includes(task.status);
  return (
    <Panel title="Task Status" className="ai-status" meta={task && <StatusBadge state={task.status} tone={STATUS_TONE[task.status]} label={task.status} size="sm" />}>
      {task ? (
        <>
          <Rows
            rows={[
              ["Intent", task.intent],
              ["Mode", MODE_LABEL[task.mode as TaskMode] ?? task.mode],
              ["Current step", task.current_step === null ? EMPTY : String(task.current_step + 1)],
              ["Reason", task.reason ?? EMPTY],
              ["Task id", <span key="i" className="mono">{task.task_id}</span>],
            ]}
          />
          {task.detail && <p className="muted aiempty">{task.detail}</p>}
          <div className="aitask__actions">
            {runnable && (
              <button type="button" className="mbtn mbtn--accent" disabled={pending} onClick={() => { const t = target(); if (t) void runTask(t, view, task.task_id); }}>
                {task.status === "WAITING" || task.status === "RUNNING" ? "Continue" : "Run"}
              </button>
            )}
            {cancellable && (
              <button type="button" className="mbtn" disabled={pending} onClick={() => { const t = target(); if (t) void cancelTask(t, view, task.task_id); }}>
                Cancel task
              </button>
            )}
          </div>
        </>
      ) : (
        <p className="muted aiempty">No task selected.</p>
      )}
      {error && (
        <p className="inline-error tone-error" role="alert">
          {error}
        </p>
      )}
    </Panel>
  );
}

/** Reasons from the context and the selected task (normalized). */
export function AiIssuesPanel({ context, task }: { context: AiContext; task: Task | null }) {
  const items = [
    ...context.issues,
    ...(context.software_commands_allowed ? [] : [`Software commands refused: ${context.software_commands_reason ?? EMPTY}`]),
    ...(task?.steps.filter((s) => s.reason).map((s) => `Step ${s.index + 1}: ${s.reason} (${s.detail})`) ?? []),
  ];
  return (
    <Panel title="Issues" className="ai-issues">
      <ul className="safety__issues">
        {items.length ? items.map((m, i) => <li key={i}>{m}</li>) : <li className="muted">No issues reported.</li>}
      </ul>
    </Panel>
  );
}

/** This robot's recent tasks (newest first); select one to see its plan. */
export function TaskHistoryPanel({ tasks, selected, onSelect }: { tasks: TaskList | null; selected: string | null; onSelect: (id: string) => void }) {
  const list = tasks?.tasks ?? [];
  return (
    <Panel title="Recent Tasks" className="ai-history">
      {list.length === 0 ? (
        <p className="muted aiempty">No tasks for this robot yet.</p>
      ) : (
        <ul className="aihistory">
          {list.map((t) => (
            <li key={t.task_id}>
              <button type="button" className={`aihistory__item ${selected === t.task_id ? "aihistory__item--on" : ""}`} onClick={() => onSelect(t.task_id)}>
                <span className="mono muted">{clock(t.created_at)}</span>
                <span className="aihistory__intent">{t.intent}</span>
                <StatusDot state={null} tone={STATUS_TONE[t.status]} label={t.status} />
              </button>
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}

/** The robot's own AI conversation (read-only), when its integration publishes one. */
export function ConversationPanel({ conversation }: { conversation: RobotAiView["conversation"] }) {
  const state: AiState | null = conversation.snapshot;
  const entries = state?.entries ?? [];
  return (
    <Panel title="Robot AI Conversation" className="ai-chat">
      {!state ? (
        <p className="muted aichat__empty">{conversation.missing ?? "Reading…"}</p>
      ) : entries.length === 0 ? (
        <p className="muted aichat__empty">No conversation yet. Entries appear when the robot&apos;s AI chat publishes {state.subtitle_topic}.</p>
      ) : (
        <ol className="aichat">
          {[...entries].reverse().map((e) => (
            <li key={e.seq} className={e.from_robot ? "aichat__robot" : "aichat__user"}>
              <Icon name={e.from_robot ? "robot" : "posture"} size={18} />
              <div>
                <div className="aichat__head">
                  <strong>{e.from_robot ? "Robot" : "User"}</strong>
                  <span className="mono muted">{clock(e.last_wall_ms)}</span>
                </div>
                <p>
                  “{e.text}”{!e.definite && <span className="muted"> …</span>}
                </p>
              </div>
            </li>
          ))}
        </ol>
      )}
    </Panel>
  );
}
