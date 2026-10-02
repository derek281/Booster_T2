import { useState, type ReactNode } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { AiView } from "@/hooks/useAiState";
import type { SubtitleEntry } from "@/types/ai";
import { EMPTY } from "@/utils/format";
import type { Tone } from "@/utils/status";

export const NO_LLM = "No dashboard LLM / VLM / task planner is integrated yet";
const NO_STREAM = "Camera stream not integrated yet";
/** A subtitle newer than this counts as a live conversation. */
const LIVE_S = 15;

export interface Health {
  tone: Tone;
  label: string;
  detail: string;
}

const clock = (ms: number) => new Date(ms).toLocaleTimeString(undefined, { hour12: false });

/** State of the robot's on-board AI service, as far as its subtitles show. */
export function subtitleHealth(ai: AiView, fromRobot: boolean | null): Health {
  const s = ai.state;
  if (ai.error) return { tone: "error", label: "Error", detail: ai.error };
  if (!s) return { tone: "neutral", label: "No data", detail: "Loading" };
  const list = fromRobot === null ? s.entries : s.entries.filter((e) => e.from_robot === fromRobot);
  const last = list[list.length - 1];
  if (!last) return { tone: "neutral", label: "No data", detail: `Nothing on ${s.subtitle_topic} yet (published only while the robot's AI chat runs)` };
  const age = ((ai.fetchedAt ?? Date.now()) - last.last_wall_ms) / 1000;
  return age < LIVE_S
    ? { tone: "ok", label: "Live", detail: `Last subtitle ${age.toFixed(0)} s ago on ${s.subtitle_topic}` }
    : { tone: "neutral", label: "Idle", detail: `Last subtitle at ${clock(last.last_wall_ms)} on ${s.subtitle_topic}` };
}

const lastOf = (entries: SubtitleEntry[], fromRobot: boolean) => [...entries].reverse().find((e) => e.from_robot === fromRobot) ?? null;

/* ---- Header chips -------------------------------------------------------- */

export function AiChips({ ai }: { ai: AiView }) {
  const chips: { name: string; health: Health }[] = [
    { name: "LLM", health: { tone: "neutral", label: "N/A", detail: NO_LLM } },
    { name: "VLM", health: { tone: "neutral", label: "N/A", detail: NO_LLM } },
    { name: "ASR", health: subtitleHealth(ai, false) },
    { name: "TTS", health: subtitleHealth(ai, true) },
  ];
  return (
    <div className="aichips">
      {chips.map((c) => (
        <div key={c.name} className="aichip" title={c.health.detail}>
          <span>{c.name}</span>
          <StatusDot state={null} tone={c.health.tone} label={c.health.label} />
        </div>
      ))}
    </div>
  );
}

/* ---- Row 1 ------------------------------------------------------------- */

const VISION_LAYERS = ["Detection", "Face Recognition", "Pose Estimation"];

export function MultimodalPanel() {
  return (
    <Panel title="Multimodal Perception (Head Camera)" className="ai-vision" bodyClassName="aivision">
      <div className="aivision__frame" role="img" aria-label="Head camera: no signal">
        <span className="cam__badge cam__badge--off">
          <span className="cam__dot" aria-hidden /> NO SIGNAL
        </span>
        <div className="scam__empty">
          <Icon name="camera_off" size={34} strokeWidth={1.4} />
          <span>{NO_STREAM}</span>
        </div>
      </div>
      <div className="aivision__side">
        {VISION_LAYERS.map((l) => (
          <label key={l} className="aivision__opt" title={NO_LLM}>
            <input type="checkbox" disabled /> {l}
          </label>
        ))}
        <ul className="aivision__legend">
          {["Person", "Face (Known)", "Joint / Pose", "Object (YOLO)"].map((l) => (
            <li key={l}>
              <span className="aivision__dot" aria-hidden />
              {l}
            </li>
          ))}
        </ul>
        <p className="muted aivision__note">No vision model integrated yet.</p>
      </div>
    </Panel>
  );
}

function Block({ title, time, children }: { title: string; time?: string; children: ReactNode }) {
  return (
    <div className="aiblock">
      <div className="aiblock__head">
        <strong>{title}</strong>
        {time && <span className="mono muted">{time}</span>}
      </div>
      {children}
    </div>
  );
}

/** Latest recognized speech and robot reply from the robot's AI subtitles. */
export function VoicePanel({ ai }: { ai: AiView }) {
  const entries = ai.state?.entries ?? [];
  const human = lastOf(entries, false);
  const robot = lastOf(entries, true);
  const asr = subtitleHealth(ai, false);
  const why = ai.state?.control_detail ?? "AI service control is not available from the dashboard";
  return (
    <Panel title="Voice Interaction" className="ai-voice" bodyClassName="aivoice">
      <div className="aivoice__mic">
        <button type="button" className="aivoice__micbtn" disabled title={why} aria-label="Start listening">
          <Icon name="voice" size={28} />
        </button>
        <div className="aivoice__state">
          <strong>{asr.label === "Live" ? "Robot AI chat active" : "Not listening"}</strong>
          <StatusDot state={null} tone={asr.tone} label={asr.label} title={asr.detail} />
        </div>
        <button type="button" className="btn aivoice__stop" disabled title={why}>
          <Icon name="stop_square" size={14} /> Stop Listening
        </button>
      </div>
      <Block title="Recognized Text (ASR)" time={human ? clock(human.last_wall_ms) : undefined}>
        <p className={`aiblock__text ${human ? "" : "muted"}`}>{human ? `“${human.text}”` : "No recognized speech yet."}</p>
      </Block>
      <Block title="AI Response (Robot)" time={robot ? clock(robot.last_wall_ms) : undefined}>
        <div className="aiblock__reply">
          <Icon name="robot" size={22} />
          <p className={`aiblock__text ${robot ? "" : "muted"}`}>{robot ? `“${robot.text}”` : "No robot reply yet."}</p>
        </div>
      </Block>
      <Block title="Text to Speech (TTS)">
        <div className="aivoice__tts" title={why}>
          <button type="button" className="mbtn" disabled aria-label="Speak">
            <Icon name="voice" size={16} />
          </button>
          <button type="button" className="mbtn" disabled>
            Play Response
          </button>
          <span className="muted">Voice:</span>
          <span className="mfield__box mfield__box--select">
            default <span aria-hidden>▾</span>
          </span>
          <input type="range" min={0} max={100} defaultValue={80} disabled aria-label="Volume" />
        </div>
      </Block>
    </Panel>
  );
}

/** Every subtitle from the robot's AI chat; Clear only hides rows here. */
export function ConversationPanel({ ai }: { ai: AiView }) {
  const [clearedAfter, setClearedAfter] = useState(0);
  const entries = (ai.state?.entries ?? []).filter((e) => e.seq > clearedAfter);
  return (
    <Panel
      title="Conversation History"
      className="ai-chat"
      meta={
        <button type="button" className="btn btn--sm" onClick={() => setClearedAfter(ai.state?.entries.at(-1)?.seq ?? clearedAfter)} title="Hide current entries in this view">
          Clear
        </button>
      }
    >
      {entries.length === 0 ? (
        <p className="muted aichat__empty">
          No conversation yet. Entries appear when the robot&apos;s AI chat publishes {ai.state?.subtitle_topic ?? "/ai_subtitle"}.
        </p>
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

/* ---- Row 2 ------------------------------------------------------------- */

function Tabs<T extends string>({ tabs, value, onChange }: { tabs: readonly T[]; value: T; onChange: (t: T) => void }) {
  return (
    <div className="aitabs" role="tablist">
      {tabs.map((t) => (
        <button key={t} type="button" role="tab" aria-selected={value === t} className={`aitabs__tab ${value === t ? "aitabs__tab--on" : ""}`} onClick={() => onChange(t)}>
          {t}
        </button>
      ))}
    </div>
  );
}

export function TaskPlanningPanel() {
  const [tab, setTab] = useState<"Task Plan" | "Subtasks" | "Execution Result">("Task Plan");
  return (
    <Panel title="Task Planning" className="ai-plan" bodyClassName="aiplan" meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" title={NO_LLM} />}>
      <div className="aiplan__input" title={NO_LLM}>
        <span className="mfield__box">Describe a task… (no task planner yet)</span>
        <button type="button" className="mbtn mbtn--primary" disabled aria-label="Plan task">
          <Icon name="arrow_right" size={16} />
        </button>
      </div>
      <Tabs tabs={["Task Plan", "Subtasks", "Execution Result"] as const} value={tab} onChange={setTab} />
      <p className="muted aiempty">No {tab.toLowerCase()}: {NO_LLM.toLowerCase()}. Robot actions are dry-run only in this dashboard.</p>
    </Panel>
  );
}

export function MemoryPanel({ ai }: { ai: AiView }) {
  const [tab, setTab] = useState<"Scene Memory" | "Object Memory" | "Interaction History">("Scene Memory");
  const entries = ai.state?.entries ?? [];
  const rounds = new Set(entries.map((e) => e.round_id)).size;
  return (
    <Panel title="Knowledge & Memory" className="ai-memory" bodyClassName="aiplan">
      <Tabs tabs={["Scene Memory", "Object Memory", "Interaction History"] as const} value={tab} onChange={setTab} />
      {tab === "Interaction History" ? (
        <dl className="mrows">
          {[
            ["Conversation rounds", rounds ? String(rounds) : EMPTY],
            ["User utterances", String(entries.filter((e) => !e.from_robot).length)],
            ["Robot replies", String(entries.filter((e) => e.from_robot).length)],
            ["Subtitle messages", String(ai.state?.messages ?? 0)],
            ["Source", ai.state ? `${ai.state.subtitle_topic} (${ai.state.source})` : EMPTY],
          ].map(([k, v]) => (
            <div key={k}>
              <dt>{k}</dt>
              <dd className="mono">{v}</dd>
            </div>
          ))}
        </dl>
      ) : (
        <>
          <div className="aimem__cards" title={NO_LLM}>
            {[0, 1, 2, 3].map((i) => (
              <div key={i} className="aimem__card" aria-hidden>
                <Icon name="detection" size={22} strokeWidth={1.3} />
              </div>
            ))}
          </div>
          <p className="muted aiempty">No {tab.toLowerCase()}: needs the camera stream and a vision model.</p>
        </>
      )}
    </Panel>
  );
}

/** AI components and their real state: only the robot's AI chat is observable. */
export function AiStatusPanel({ ai }: { ai: AiView }) {
  const rows: { name: string; health: Health }[] = [
    { name: "LLM (dashboard)", health: { tone: "neutral", label: "N/A", detail: NO_LLM } },
    { name: "Vision (YOLO + Face + Pose)", health: { tone: "neutral", label: "N/A", detail: NO_LLM } },
    { name: "ASR (robot microphone)", health: subtitleHealth(ai, false) },
    { name: "TTS / replies (robot speaker)", health: subtitleHealth(ai, true) },
  ];
  return (
    <Panel title="AI System Status" className="ai-status">
      <dl className="mrows">
        {rows.map((r) => (
          <div key={r.name} title={r.health.detail}>
            <dt>{r.name}</dt>
            <dd className="aistatus__val">
              <StatusDot state={null} tone={r.health.tone} label={r.health.label} />
              <span className="mono muted">{EMPTY}</span>
            </dd>
          </div>
        ))}
      </dl>
    </Panel>
  );
}

export function AiSettingsPanel() {
  return (
    <Panel title="Settings" className="ai-settings" bodyClassName="aisettings">
      <div className="aisettings__fields" title={NO_LLM}>
        <div className="mfield">
          <span>LLM Model</span>
          <span className="mfield__box mfield__box--select">
            Not configured <span aria-hidden>▾</span>
          </span>
        </div>
        <div className="mfield">
          <span>Temperature</span>
          <input type="range" min={0} max={1} step={0.1} defaultValue={0.2} disabled aria-label="Temperature" />
        </div>
        <div className="mfield">
          <span>Max Tokens</span>
          <span className="mfield__box mono">{EMPTY}</span>
        </div>
      </div>
      <div className="aisettings__opts" title={NO_LLM}>
        {["Use Vision Input", "Use Robot State", "Enable Task Planning"].map((o) => (
          <label key={o}>
            <input type="checkbox" disabled /> {o}
          </label>
        ))}
      </div>
    </Panel>
  );
}

