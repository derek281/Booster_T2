import { useRef, useState, type ReactNode } from "react";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotManipulationView } from "@/hooks/useRobotManipulation";
import { api } from "@/services/apiClient";
import { isManipulationMode, sendManipulation, type ManipulationMode, type ManipulationTarget } from "@/services/robotManipulation";
import { newRequestId } from "@/services/robotMotions";
import { useRobotStore } from "@/stores/robotStore";
import type { ArmValues, Effector, HandValues, ManipulationAction, ManipulationSection, ManipulationSnapshot } from "@/types/manipulation";
import type { MotionMode, MotionRequestRecord } from "@/types/motions";
import { EMPTY, fixed } from "@/utils/format";
import { motionStateView } from "@/utils/motionView";

const CAPABILITY_TONE = { available: "ok", test_later: "info", integration_pending: "neutral", unavailable: "neutral", unsupported: "neutral" } as const;
const CAPABILITY_LABEL = {
  available: "AVAILABLE",
  test_later: "TEST LATER",
  integration_pending: "INTEGRATION PENDING",
  unavailable: "UNAVAILABLE",
  unsupported: "UNSUPPORTED",
} as const;
const MODE_LABEL: Record<MotionMode, string> = { dry_run: "Dry run", simulate: "Simulate", physical: "Physical" };
const MODE_NOTE: Record<MotionMode, string> = {
  dry_run: "Validated by the robot's path only: nothing is sent to the robot",
  simulate: "Run by the robot's action authority in simulation: nothing reaches the robot",
  physical: "Physical execution is disabled by policy",
};
const EFFECTOR_LABEL: Record<Effector, string> = { arm: "Arm", gripper: "Gripper", dexterous_hand: "Dexterous hand", hand: "Hand" };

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

function SectionDot({ view, section }: { view: RobotManipulationView; section: ManipulationSection<unknown> }) {
  const h = view.health(section);
  return <StatusDot state={null} tone={h.tone} label={h.label} title={h.detail} />;
}

/** Whether the dashboard can request this robot's manipulation, and why (never inferred from it having arms). */
export function ManipulationAvailabilityPanel({ snapshot }: { snapshot: ManipulationSnapshot }) {
  return (
    <Panel
      title="Manipulation Availability"
      className="mp-avail"
      meta={
        <>
          <StatusBadge state={snapshot.capability} tone={CAPABILITY_TONE[snapshot.capability]} label={CAPABILITY_LABEL[snapshot.capability]} size="sm" />
          {snapshot.origin === "MOCK" && <StatusBadge state="MOCK" label="MOCK DATA" size="sm" />}
        </>
      }
    >
      <p className="muted mavail__reason">{snapshot.reason}</p>
      <Rows
        rows={[
          ["Requests", snapshot.commands.supported ? `offered: ${snapshot.commands.modes.map((m) => MODE_LABEL[m]).join(", ")}` : "not offered"],
          ["Actions", snapshot.actions.length ? `${snapshot.actions.filter((a) => a.modes.length).length} of ${snapshot.actions.length} requestable` : "none"],
        ]}
      />
    </Panel>
  );
}

/** The request mode: only modes the robot's actions offer; physical stays with the Stage 22 policy. */
export function ExecutionModePanel({ snapshot, mode, onMode }: { snapshot: ManipulationSnapshot; mode: ManipulationMode | null; onMode: (m: ManipulationMode) => void }) {
  const offered = snapshot.commands.supported ? snapshot.commands.modes.filter(isManipulationMode) : [];
  return (
    <Panel title="Execution Mode" className="mp-mode">
      {offered.length ? (
        <div className="segs" role="group" aria-label="Request mode">
          {offered.map((m) => (
            <button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() => onMode(m)} title={MODE_NOTE[m]}>
              {MODE_LABEL[m]}
            </button>
          ))}
        </div>
      ) : (
        <p className="muted">No manipulation requests for this robot: {snapshot.commands.detail}</p>
      )}
      <p className="muted mmode__note">{mode ? MODE_NOTE[mode] : EMPTY}</p>
      <p className="muted mmode__note">Physical: not offered. {snapshot.execution?.physical_execution ? "" : MODE_NOTE.physical}.</p>
    </Panel>
  );
}

function ArmBlock({ section, view }: { section: ManipulationSection<ArmValues>; view: RobotManipulationView }) {
  const live = view.health(section);
  return (
    <div className="marm">
      <div className="marm__head">
        <h3>{section.label}</h3>
        <SectionDot view={view} section={section} />
      </div>
      {section.values ? (
        <dl className="mrows mrows--tight">
          {section.values.joints.map((j) => (
            <div key={j.name} title={j.name}>
              <dt>{j.name}</dt>
              <dd className="mono">{j.position !== null && live.state !== "NO_DATA" ? `${fixed(j.position)} rad` : EMPTY}</dd>
            </div>
          ))}
          {section.values.joints.length === 0 && <p className="muted mempty">No joints reported.</p>}
        </dl>
      ) : (
        <p className="muted mempty">{live.detail}</p>
      )}
    </div>
  );
}

function HandRow({ section, view }: { section: ManipulationSection<HandValues>; view: RobotManipulationView }) {
  const v = section.values;
  return (
    <li>
      <SectionDot view={view} section={section} />
      <span>
        {section.label}: {v ? `${EFFECTOR_LABEL[v.kind]}, closure ${v.closure === null ? EMPTY : fixed(v.closure)}${v.holding ? ", holding" : ""}` : view.health(section).detail}
      </span>
    </li>
  );
}

/** Arm and hand / gripper state as the robot reports it; any number of arms and joints, no values invented. */
export function ArmHandPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  return (
    <Panel title="Arm & Hand State" className="mp-arms" bodyClassName="marms">
      {snapshot.arms.length ? (
        snapshot.arms.map((a) => <ArmBlock key={a.key} section={a} view={view} />)
      ) : (
        <p className="muted mempty">No arm state: {snapshot.arms_reason}</p>
      )}
      <ul className="safety__issues mhands">
        {snapshot.hands.length ? (
          snapshot.hands.map((h) => <HandRow key={h.key} section={h} view={view} />)
        ) : (
          <li className="muted">No hand / gripper state: {snapshot.hands_reason}</li>
        )}
        <li>
          <SectionDot view={view} section={snapshot.activity} />
          <span>
            {snapshot.activity.label}: {snapshot.activity.values ? snapshot.activity.values.action ?? "idle" : view.health(snapshot.activity).detail}
          </span>
        </li>
      </ul>
    </Panel>
  );
}

/**
 * The robot's own high-level manipulation actions (from its adapter). A
 * control exists only for an action the robot offers in the selected mode;
 * requests name the robot explicitly and a result for a robot that is no
 * longer shown is dropped.
 */
export function ActionsPanel({
  snapshot,
  mode,
  onResult,
}: {
  snapshot: ManipulationSnapshot;
  mode: ManipulationMode | null;
  onResult: (r: MotionRequestRecord | null, error: string | null) => void;
}) {
  const robotId = useRobotStore((s) => s.active?.id ?? null);
  const current = useRef(robotId);
  current.current = robotId;
  const [pending, setPending] = useState<string | null>(null);
  const [closure, setClosure] = useState(0.5);
  const commandRobot = snapshot.robot_id;

  const target = (): ManipulationTarget | null =>
    robotId && robotId === commandRobot ? { client: api.manipulation(commandRobot), isCurrent: () => current.current === commandRobot } : null;
  const send = (a: ManipulationAction) => {
    const t = target();
    if (!t || !mode) return;
    void sendManipulation(
      t,
      { result: (r) => onResult(r, null), error: (e) => e && onResult(null, e), pending: setPending },
      a.id,
      mode,
      a.param === "closure" ? closure : undefined,
      newRequestId(),
    );
  };
  const groups = (["gripper", "dexterous_hand", "hand", "arm"] as const)
    .map((e) => ({ effector: e, actions: snapshot.actions.filter((a) => a.effector === e) }))
    .filter((g) => g.actions.length);
  const canRequest = (a: ManipulationAction) => snapshot.commands.supported && mode !== null && a.modes.includes(mode);

  return (
    <Panel title="High-Level Actions" className="mp-actions" bodyClassName="mactions">
      {groups.length === 0 && <p className="muted mempty">No manipulation actions: {snapshot.actions_reason}</p>}
      {groups.map((g) => (
        <section key={g.effector} className="mactions__group">
          <h3 className="mform__label">{EFFECTOR_LABEL[g.effector]}</h3>
          <ul className="mactions__list">
            {g.actions.map((a) => (
              <li key={a.id} className="mactions__item">
                <span className="mactions__label" title={a.description}>
                  {a.label}
                </span>
                {canRequest(a) ? (
                  <button type="button" className="mbtn mbtn--accent" disabled={pending !== null} onClick={() => send(a)} title={MODE_NOTE[mode!]}>
                    {pending === a.id ? "…" : MODE_LABEL[mode!]}
                  </button>
                ) : (
                  <span className="muted mactions__why">{a.modes.length ? `not offered as ${mode ? MODE_LABEL[mode].toLowerCase() : EMPTY}` : a.mode_detail ?? a.availability_detail}</span>
                )}
              </li>
            ))}
          </ul>
        </section>
      ))}
      {snapshot.actions.some((a) => a.param === "closure" && canRequest(a)) && (
        <label className="mslider">
          <span className="mform__label">Grasp closure (0 open, 1 closed)</span>
          <input type="range" min={0} max={1} step={0.05} value={closure} onChange={(e) => setClosure(Number(e.target.value))} aria-label="Grasp closure" />
          <span className="mslider__value mono">{closure.toFixed(2)}</span>
        </label>
      )}
    </Panel>
  );
}

/** Object targets from the robot's perception outputs (common model), or why there are none. */
export function TargetPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  const t = snapshot.targets;
  return (
    <Panel title="Object Targets" className="mp-target" meta={<SectionDot view={view} section={t} />}>
      <p className="muted mtarget__dep">
        Perception: {snapshot.perception.available ? `${snapshot.perception.source ?? "perception"} (${snapshot.perception.state})` : snapshot.perception.reason || snapshot.perception.state}
      </p>
      {t.values ? (
        t.values.targets.length ? (
          <div className="table-wrap">
            <table className="data-table data-table--dense">
              <thead>
                <tr>
                  <th>Target</th>
                  <th>Label</th>
                  <th>Confidence</th>
                  <th>Pose</th>
                </tr>
              </thead>
              <tbody>
                {t.values.targets.map((o) => (
                  <tr key={o.id}>
                    <td className="mono">{o.id}</td>
                    <td>{o.label}</td>
                    <td className="mono">{o.confidence === null ? EMPTY : `${Math.round(o.confidence * 100)} %`}</td>
                    <td className="mono">{o.pose ? `${fixed(o.pose.x)}, ${fixed(o.pose.y)} m (${o.pose.frame})` : EMPTY}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="muted mempty">No objects detected.</p>
        )
      ) : (
        <p className="muted mempty">{view.health(t).detail}</p>
      )}
    </Panel>
  );
}

/** The robot's current / last manipulation request (its own record, never another robot's). */
export function RequestPanel({ snapshot, local, error }: { snapshot: ManipulationSnapshot; local: MotionRequestRecord | null; error: string | null }) {
  const mine = local && local.robot_id === snapshot.robot_id ? local : null;
  const record = mine ?? snapshot.last_request;
  const v = record ? motionStateView(record.state) : null;
  return (
    <Panel title="Current / Last Request" className="mp-request">
      {record && v ? (
        <Rows
          rows={[
            ["Action", record.label],
            ["Result", <StatusBadge key="r" state={record.state} tone={v.tone} label={v.label} size="sm" title={record.message} />],
            ["Mode", <span key="m" className="mono">{record.mode}</span>],
            ["Handled by", record.backend],
            ["Reached hardware", record.physical ? "yes" : "no"],
            ["Request id", <span key="i" className="mono">{record.request_id ?? EMPTY}</span>],
          ]}
        />
      ) : (
        <p className="muted mempty">No manipulation request for this robot.</p>
      )}
      {error && (
        <p className="inline-error tone-error" role="alert">
          {error}
        </p>
      )}
    </Panel>
  );
}

/** What limits this robot's manipulation now, with the backend's reasons. */
export function ManipulationIssuesPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  const sections = [...snapshot.arms, snapshot.targets].filter((s) => s.state === "STALE" || s.state === "ERROR" || s.state === "NO_DATA");
  return (
    <Panel title="Issues" className="mp-issues">
      <ul className="safety__issues">
        {snapshot.issues.map((i) => (
          <li key={i.code}>
            <StatusDot state={null} tone={i.severity === "error" ? "error" : i.severity === "warning" ? "warn" : "neutral"} label={i.severity.toUpperCase()} />
            <span>{i.message}</span>
          </li>
        ))}
        {sections.map((s) => (
          <li key={s.key}>
            <SectionDot view={view} section={s} />
            <span>
              {s.label}: {view.health(s).detail}
            </span>
          </li>
        ))}
        {snapshot.issues.length + sections.length === 0 && <li className="muted">No issues reported.</li>}
      </ul>
    </Panel>
  );
}
