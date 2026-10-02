import { useState, type ReactNode } from "react";
import armLeft from "@/assets/t2_arm_left.png";
import armRight from "@/assets/t2_arm_right.png";
import robotFront from "@/assets/booster_t2.png";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { TopicHealth } from "@/hooks/useSensorView";
import type { Motions } from "@/hooks/useMotions";
import type { DashboardSnapshot, JointState } from "@/types/api";
import type { MotionAction, MotionCategoryKey, MotionRequestRecord } from "@/types/motions";
import { EMPTY, fixed } from "@/utils/format";

export type Side = "left" | "right";
export type EndEffector = "dexterous_hand" | "gripper";

export const NO_PIPELINE = "Perception and grasp planning not integrated yet";
export const MANIP_CATEGORIES: MotionCategoryKey[] = ["gripper", "dexterous_hand", "arms"];

const action = (motions: Motions, id: string): MotionAction | undefined => motions.catalog?.actions.find((a) => a.id === id);

function SideTabs({ side, onSide }: { side: Side; onSide: (s: Side) => void }) {
  return (
    <div className="mtoggle" role="group" aria-label="Arm">
      {(["left", "right"] as const).map((s) => (
        <button key={s} type="button" className={`mtoggle__btn ${side === s ? "mtoggle__btn--on" : ""}`} aria-pressed={side === s} onClick={() => onSide(s)}>
          {s === "left" ? "Left Arm" : "Right Arm"}
        </button>
      ))}
    </div>
  );
}

/** Read-only value styled like the mockup's selects; disabled with a reason. */
function SelectBox({ value, title }: { value: string; title: string }) {
  return (
    <span className="mfield__box mfield__box--select" title={title} aria-disabled="true">
      {value}
      <span aria-hidden>▾</span>
    </span>
  );
}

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

const dryRunBadge = <StatusBadge state="DRY_RUN" tone="dryrun" label="DRY RUN" size="sm" title="Requests are validated only; nothing is sent to the robot" />;

/* ---- Row 1 ------------------------------------------------------------ */

export function DetectionsPanel() {
  return (
    <Panel title="Detections (Head Camera)" className="mp-det" meta={<StatusDot state={null} tone="neutral" label="N/A" title={NO_PIPELINE} />}>
      <div className="table-wrap">
        <table className="data-table data-table--dense">
          <thead>
            <tr>
              <th>ID</th>
              <th>Class</th>
              <th>Confidence</th>
              <th>Position (m)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td colSpan={4} className="mempty muted">
                No detections: {NO_PIPELINE.toLowerCase()}.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </Panel>
  );
}

export function SelectedTargetPanel() {
  return (
    <Panel title="Selected Target" className="mp-target-sel" bodyClassName="mtarget">
      <div className="mtarget__thumb" aria-hidden>
        <Icon name="detection" size={28} strokeWidth={1.4} />
      </div>
      <div className="mtarget__info">
        <strong>No target selected</strong>
        <span className="muted">Needs object detection on the head camera.</span>
      </div>
      <button type="button" className="btn" disabled title={NO_PIPELINE}>
        Set as Grasp Target
      </button>
    </Panel>
  );
}

const VIEW_LAYERS = ["Target Object", "Grasp Pose", "Workspace", "Collision Objects", "Coordinate Axes"];

/** Robot render from the URDF. Target, grasp and workspace layers need a planner. */
export function RobotViewPanel() {
  const [model, setModel] = useState(true);
  const [zoomed, setZoomed] = useState(false);
  return (
    <Panel title="3D View (Robot + Target)" className="mp-view" bodyClassName="mview">
      <figure className="mview__figure">
        {model ? <img src={robotFront} alt="Booster T2 rendered from URDF" /> : <span className="muted">Robot model hidden</span>}
        <button type="button" className="model__zoom-btn mview__zoom" onClick={() => setZoomed(true)} aria-label="Enlarge view" title="Enlarge">
          <Icon name="maximize" size={16} />
        </button>
      </figure>
      {zoomed && (
        <div className="model__zoom" role="dialog" aria-label="Robot model" onClick={() => setZoomed(false)}>
          <img src={robotFront} alt="Booster T2" />
        </div>
      )}
      <ul className="mview__layers">
        <li>
          <label>
            <input type="checkbox" checked={model} onChange={(e) => setModel(e.target.checked)} /> Robot Model
          </label>
        </li>
        {VIEW_LAYERS.map((l) => (
          <li key={l} title={NO_PIPELINE}>
            <label className="mview__layer--na">
              <input type="checkbox" disabled /> {l}
            </label>
          </li>
        ))}
      </ul>
    </Panel>
  );
}

/* ---- Row 2 ------------------------------------------------------------ */

// Arm joints in the SDK T2 layout (JointIndexWith7DofArm).
const ARM_RANGE: Record<Side, [number, number]> = { left: [2, 8], right: [9, 15] };
const SHORT: Record<string, string> = {
  shoulder_pitch: "Shoulder P",
  shoulder_roll: "Shoulder R",
  elbow_pitch: "Elbow P",
  elbow_yaw: "Elbow Y",
  wrist_pitch: "Wrist P",
  wrist_yaw: "Wrist Y",
  hand_roll: "Hand Roll",
};

function ArmColumn({ side, joints, health }: { side: Side; joints: JointState[] | null; health: TopicHealth }) {
  const label = side === "left" ? "Left Arm" : "Right Arm";
  return (
    <div className="marm">
      <div className="marm__head">
        <h3>{label}</h3>
        <StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} />
      </div>
      <div className="marm__body">
        <img src={side === "left" ? armLeft : armRight} alt={`${label} rendered from URDF`} className="marm__img" />
        <div className="marm__joints">
          <span className="marm__caption">Joints (7 DOF)</span>
          {joints ? (
            <dl className="mrows mrows--tight">
              {joints.map((j) => {
                const key = (j.name ?? "").replace(/^(left|right)_/, "");
                return (
                  <div key={j.index} title={j.name ?? undefined}>
                    <dt>{SHORT[key] ?? key}</dt>
                    <dd className="mono">{health.live ? `${fixed(j.q)} rad` : EMPTY}</dd>
                  </div>
                );
              })}
              <div title="Hand / gripper state is not bridged to ROS 2 (rt/booster_hand_data)">
                <dt>Hand State</dt>
                <dd className="muted">N/A</dd>
              </div>
            </dl>
          ) : (
            <p className="muted mempty">No arm joint data (needs /low_state in the SDK T2 layout).</p>
          )}
        </div>
      </div>
    </div>
  );
}

/** Arm joint positions from /low_state; hand state is not available. */
export function ArmStatePanel({ snap, health }: { snap: DashboardSnapshot | null; health: TopicHealth }) {
  const rs = snap?.robot_state;
  const named = !!rs?.joint_layout && (rs.joints?.length ?? 0) > 15;
  const arm = (side: Side) => (named ? rs!.joints!.filter((j) => j.index >= ARM_RANGE[side][0] && j.index <= ARM_RANGE[side][1]) : null);
  return (
    <Panel title="Arm & Hand State" className="mp-arms" bodyClassName="marms">
      <ArmColumn side="left" joints={arm("left")} health={health} />
      <ArmColumn side="right" joints={arm("right")} health={health} />
    </Panel>
  );
}

const GRASP_PRESETS = ["Power Grasp", "Pinch", "Tripod", "Lateral", "Hook", "Point"];

/**
 * Open / Close dry-run the real SDK catalog actions for the selected end
 * effector (gripper_* or hand_*); Custom Grasp dry-runs ControlDexterousHand
 * with one closure for every finger. The SDK has no hand stop or named grasp
 * presets, so those stay disabled.
 */
export function EndEffectorPanel({ motions, effector }: { motions: Motions; effector: EndEffector }) {
  const [side, setSide] = useState<Side>("left");
  const [closure, setClosure] = useState(0);
  const prefix = effector === "gripper" ? "gripper" : "hand";
  const grasp = effector === "dexterous_hand" ? action(motions, `hand_grasp_${side}`) : undefined;
  const graspOk = grasp?.availability === "DRY_RUN";
  const buttons = (["open", "close"] as const).map((verb) => ({ verb, a: action(motions, `${prefix}_${verb}_${side}`) }));
  return (
    <Panel title="End Effector Control" className="mp-ee" bodyClassName="mform" meta={dryRunBadge}>
      <SideTabs side={side} onSide={setSide} />
      <span className="mform__label">{effector === "gripper" ? "Gripper Control" : "Hand Control"}</span>
      <div className="mbtns mbtns--3">
        {buttons.map(({ verb, a }) => {
          const ok = a?.availability === "DRY_RUN";
          return (
            <button
              key={verb}
              type="button"
              className={`mbtn ${ok ? "mbtn--accent" : ""}`}
              disabled={!ok || motions.pending !== null}
              onClick={() => a && void motions.dryRun(a.id)}
              title={a ? `${a.sdk_call} · ${a.availability_detail}${a.requirement ? ` · ${a.requirement}` : ""}` : "Catalog not loaded"}
            >
              {motions.pending === a?.id ? "…" : verb === "open" ? "Open" : "Close"}
            </button>
          );
        })}
        <button type="button" className="mbtn" disabled title="No hand / gripper stop in the T2 SDK catalog">
          Stop
        </button>
      </div>
      <span className="mform__label">Grasp Presets</span>
      <div className="mbtns mbtns--3">
        {GRASP_PRESETS.map((p) => (
          <button key={p} type="button" className="mbtn" disabled title="Not in the T2 SDK: grasp presets would need project-defined finger angles">
            {p}
          </button>
        ))}
      </div>
      <span className="mform__label">Custom Grasp</span>
      <div className="mslider" title={grasp ? `${grasp.sdk_call}: every finger at this closure` : "Partial close is only available for the dexterous hand"}>
        <input
          type="range"
          min={0}
          max={1}
          step={0.05}
          value={closure}
          onChange={(e) => setClosure(Number(e.target.value))}
          disabled={!graspOk}
          aria-label="Custom grasp closure"
        />
        <span className="mslider__value mono">{closure.toFixed(2)}</span>
      </div>
      <div className="mslider__ends">
        <span className="muted">0.0 (Open)</span>
        <span className="muted">1.0 (Close)</span>
        <button
          type="button"
          className={`mbtn ${graspOk ? "mbtn--accent" : ""}`}
          disabled={!graspOk || motions.pending !== null}
          onClick={() => grasp && void motions.dryRun(grasp.id, closure)}
          title={graspOk ? "Dry run: validates the closure request, nothing is sent to the robot" : "Partial close is only available for the dexterous hand"}
        >
          {motions.pending === grasp?.id ? "…" : "Execute"}
        </button>
      </div>
    </Panel>
  );
}

/** Arm motion: T2 has no Cartesian or preset arm control in SDK 1.7.3 (from the catalog). */
export function ArmMotionPanel({ motions }: { motions: Motions }) {
  const [side, setSide] = useState<Side>("left");
  const move = action(motions, "hand_ee_move");
  const custom = action(motions, "upper_body_custom");
  const why = move?.availability_detail ?? "Catalog not loaded";
  return (
    <Panel title="Arm Motion Control" className="mp-armctl" bodyClassName="mform">
      <SideTabs side={side} onSide={setSide} />
      <div className="mfield">
        <span>Control Mode</span>
        <SelectBox value="Not available" title={custom?.availability_detail ?? why} />
      </div>
      <span className="mform__label">Preset Poses</span>
      <div className="mbtns mbtns--3">
        {["Home", "Ready", "Pick", "Place", "Extend", "Retract"].map((p) => (
          <button key={p} type="button" className="mbtn" disabled title="No arm pose presets in the T2 SDK catalog">
            {p}
          </button>
        ))}
      </div>
      <span className="mform__label">Cartesian Control (Δ Position)</span>
      <div className="mcart">
        <div className="mcart__fields">
          {["X Δ (m)", "Y Δ (m)", "Z Δ (m)"].map((f) => (
            <div key={f} className="mfield" title={why}>
              <span>{f}</span>
              <span className="mfield__box mono">0.00</span>
            </div>
          ))}
        </div>
        <button type="button" className="mbtn mcart__move" disabled title={`${move?.sdk_call ?? "MoveHandEndEffector"}: ${why}`}>
          Move
        </button>
      </div>
    </Panel>
  );
}

export function TargetGraspPanel() {
  return (
    <Panel title="Target & Grasp" className="mp-grasp" bodyClassName="mform">
      {["Target Source", "Grasp Type"].map((f) => (
        <div key={f} className="mfield">
          <span>{f}</span>
          <SelectBox value="Not available" title={NO_PIPELINE} />
        </div>
      ))}
      {["Approach Offset (m)", "Grasp Height (m)"].map((f) => (
        <div key={f} className="mfield" title={NO_PIPELINE}>
          <span>{f}</span>
          <span className="mfield__box mono">{EMPTY}</span>
        </div>
      ))}
      <button type="button" className="mbtn mbtn--primary" disabled title={NO_PIPELINE}>
        Plan Grasp &amp; Execute
      </button>
      <button type="button" className="mbtn" disabled title="Nothing is executing">
        Stop Execution
      </button>
    </Panel>
  );
}

/* ---- Row 3 ------------------------------------------------------------ */

const STEPS = ["Select Object", "Plan Grasp", "Move to Pre-Grasp", "Execute Grasp", "Lift", "Place"];

export function SequencePanel() {
  return (
    <Panel title="Manipulation Sequence" className="mp-seq" meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" title={NO_PIPELINE} />}>
      <ol className="mseq" title={NO_PIPELINE}>
        {STEPS.map((s, i) => (
          <li key={s}>
            <span className="mseq__dot">{i + 1}</span>
            <span className="mseq__label">{s}</span>
          </li>
        ))}
      </ol>
    </Panel>
  );
}

const isManip = (r: MotionRequestRecord) => MANIP_CATEGORIES.includes(r.category);

/** Nothing executes (dry-run only); shows the last manipulation dry run. */
export function ManipExecutionPanel({ motions }: { motions: Motions }) {
  const last = motions.last && isManip(motions.last) ? motions.last : null;
  return (
    <Panel title="Execution Status" className="mp-exec">
      <Rows
        rows={[
          ["Current Step", "Idle"],
          ["Last Request", last?.label ?? EMPTY],
          ["Progress", <span key="p" className="mono" title="Nothing executes: requests are dry-run only">0 %</span>],
          [
            "Result",
            last ? (
              <StatusBadge
                state={last.result}
                tone={last.result === "DRY_RUN_OK" ? "dryrun" : "error"}
                label={last.result === "DRY_RUN_OK" ? "DRY RUN OK" : "REJECTED"}
                size="sm"
                title={last.message}
              />
            ) : (
              EMPTY
            ),
          ],
        ]}
      />
      {motions.requestError && (
        <p className="inline-error tone-error" role="alert">
          {motions.requestError}
        </p>
      )}
      <div className="mprogress" title="No manipulation is executing">
        <span className="bar" aria-hidden>
          <span className="bar__fill" style={{ width: 0 }} />
        </span>
        <span className="mono">0 %</span>
      </div>
    </Panel>
  );
}

/** Dry-run history for gripper, hand and arm actions. Clear only hides rows here. */
export function RecentActionsPanel({ motions }: { motions: Motions }) {
  const [clearedAfter, setClearedAfter] = useState(0);
  const rows = motions.log.filter((r) => isManip(r) && r.seq > clearedAfter);
  return (
    <Panel
      title="Recent Actions"
      className="mp-recent"
      meta={
        <button type="button" className="btn btn--sm" onClick={() => setClearedAfter(motions.log[0]?.seq ?? clearedAfter)} title="Hide current rows in this view">
          Clear
        </button>
      }
    >
      {rows.length === 0 ? (
        <p className="muted mempty">No manipulation requests yet.</p>
      ) : (
        <div className="table-wrap mrecent">
          <table className="data-table data-table--dense">
            <thead>
              <tr>
                <th>Time</th>
                <th>Action</th>
                <th>Target / Value</th>
                <th>Result</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.seq}>
                  <td className="mono">{new Date(r.timestamp).toLocaleTimeString(undefined, { hour12: false })}</td>
                  <td>{r.label}</td>
                  <td>{r.closure != null ? `closure ${r.closure.toFixed(2)}` : EMPTY}</td>
                  <td className={r.result === "DRY_RUN_OK" ? "tone-dryrun mrecent__res" : "tone-error mrecent__res"} title={r.message}>
                    {r.result === "DRY_RUN_OK" ? "Dry run OK" : "Rejected"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Panel>
  );
}
