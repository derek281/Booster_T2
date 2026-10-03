import { useRef, useState, type ReactNode } from "react";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotNavigationView } from "@/hooks/useRobotNavigation";
import { api } from "@/services/apiClient";
import { newRequestId } from "@/services/robotMotions";
import { sendGoal, sendNavigationStop, type NavigationTarget } from "@/services/robotNavigation";
import { useNavigationTrailStore } from "@/stores/navigationStore";
import { odomSpeed, trailLength } from "@/stores/odometryTrail";
import { useRobotStore } from "@/stores/robotStore";
import type { MotionMode } from "@/types/motions";
import type { NavigationGoalRecord, NavigationSection, NavigationSnapshot } from "@/types/navigation";
import { EMPTY, fixed } from "@/utils/format";

/** A planar pose, with its frame and units. */
const yawText = (yaw: number | null | undefined) => (yaw === null || yaw === undefined ? EMPTY : `${fixed(yaw)} rad (${fixed((yaw * 180) / Math.PI, 0)}°)`);

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="navrows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

function SectionDot({ view, section }: { view: RobotNavigationView; section: NavigationSection<unknown> }) {
  const h = view.health(section);
  return <StatusDot state={null} tone={h.tone} label={h.label} title={h.detail} />;
}

const STATE_TONE = { UNSUPPORTED: "neutral", UNAVAILABLE: "neutral", IDLE: "neutral", ACTIVE: "info", SUCCEEDED: "ok", CANCELED: "neutral", FAILED: "error", UNKNOWN: "neutral" } as const;

/** Whether the robot has a navigation interface, and which navigation commands it offers. */
export function NavigationAvailabilityPanel({ snapshot }: { snapshot: NavigationSnapshot }) {
  const { goal, cancel } = snapshot.commands;
  return (
    <Panel
      title="Navigation Availability"
      className="na-avail"
      meta={
        <>
          <StatusBadge state={snapshot.state} tone={STATE_TONE[snapshot.state]} label={snapshot.state} size="sm" />
          {snapshot.origin === "MOCK" && <StatusBadge state="MOCK" label="MOCK DATA" size="sm" />}
        </>
      }
    >
      <p className="muted navavail__reason">{snapshot.supported ? "The robot's own navigation interface" : snapshot.reason}</p>
      <Rows
        rows={[
          ["Goals", goal.supported ? `offered: ${goal.modes.join(", ")}` : "not supported"],
          ["Navigation stop", cancel.supported ? "offered (cancel the robot's goal)" : "not supported"],
        ]}
      />
      {!cancel.supported && <p className="muted navavail__note">{cancel.detail}</p>}
    </Panel>
  );
}

/** Pose and localization as the robot reports them; trail-derived speed and distance. */
export function PosePanel({ snapshot, view }: { snapshot: NavigationSnapshot; view: RobotNavigationView }) {
  const trail = useNavigationTrailStore((s) => s.trail);
  const pose = snapshot.pose;
  const health = view.health(pose);
  const p = pose.available ? pose.values : null;
  const speed = health.live ? odomSpeed(trail) : null;
  return (
    <Panel title="Localization & Pose" className="na-pose" meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}>
      <Rows
        rows={[
          ["Localization", <SectionDot key="l" view={view} section={snapshot.localization} />],
          ["Pose source", <span key="s" className="muted">{pose.source ?? EMPTY}</span>],
          ["Frame", <span key="f" className="mono">{p?.frame ?? EMPTY}</span>],
          ["x", <span key="x" className="mono">{p ? `${fixed(p.x)} m` : EMPTY}</span>],
          ["y", <span key="y" className="mono">{p ? `${fixed(p.y)} m` : EMPTY}</span>],
          ["yaw", <span key="t" className="mono">{p ? yawText(p.yaw) : EMPTY}</span>],
          ["Speed", <span key="v" className="mono" title="From the pose trail over the last second">{speed !== null ? `${fixed(speed)} m/s` : EMPTY}</span>],
          ["Distance moved", <span key="d" className="mono" title="Along the pose trail since the page was opened">{trail.points.length ? `${fixed(trailLength(trail.points))} m` : EMPTY}</span>],
        ]}
      />
      {/* What this pose is (e.g. odometry, not localization) while live; otherwise why it is not live. */}
      <p className="muted navpose__note">{health.live && pose.reason ? pose.reason : health.detail}</p>
    </Panel>
  );
}

function GoalRecord({ goal }: { goal: NavigationGoalRecord }) {
  return (
    <Rows
      rows={[
        ["State", <StatusBadge key="s" state={goal.state} label={goal.state} size="sm" />],
        ["Target", <span key="t" className="mono">{`${fixed(goal.pose.x)}, ${fixed(goal.pose.y)} m · ${yawText(goal.pose.yaw)} (${goal.pose.frame})`}</span>],
        ["Mode", <span key="m" className="mono">{goal.mode}</span>],
        ["Handled by", goal.backend],
        ["Goal id", <span key="g" className="mono">{goal.goal_id}</span>],
      ]}
    />
  );
}

/**
 * The robot's current goal and, only when its navigation offers them, goal and
 * navigation-stop controls. Commands name the robot explicitly; a result for a
 * robot that is no longer shown is dropped. No teleop fallback exists here.
 */
export function GoalPanel({ snapshot }: { snapshot: NavigationSnapshot }) {
  const robotId = useRobotStore((s) => s.active?.id ?? null);
  const current = useRef(robotId);
  current.current = robotId;
  const { goal: offered, cancel } = snapshot.commands;
  const frame = snapshot.map.values?.frame ?? snapshot.pose.values?.frame ?? "map";
  const [form, setForm] = useState({ x: "0", y: "0", yaw: "0" });
  const [mode, setMode] = useState<MotionMode>(offered.modes[0] ?? "dry_run");
  const [last, setLast] = useState<NavigationGoalRecord | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);
  const commandRobot = snapshot.robot_id;

  const target = (): NavigationTarget | null => {
    if (!robotId || robotId !== commandRobot) return null;
    return { client: api.navigation(commandRobot), isCurrent: () => current.current === commandRobot };
  };
  const view = { result: setLast, error: setError, pending: setPending };
  const submit = () => {
    const t = target();
    const [x, y, yaw] = [Number(form.x), Number(form.y), Number(form.yaw)];
    if (!t || ![x, y, yaw].every(Number.isFinite)) return setError("Enter finite numbers for x, y and yaw");
    void sendGoal(t, view, { frame, x, y, yaw }, mode, newRequestId());
  };
  const stop = () => {
    const t = target();
    if (t) void sendNavigationStop(t, view, snapshot.goal?.goal_id);
  };
  const shown = last && last.robot_id === commandRobot ? last : null;

  return (
    <Panel title="Goal" className="na-goal" bodyClassName="navgoal">
      {snapshot.goal ? <GoalRecord goal={snapshot.goal} /> : <p className="muted">No navigation goal for this robot.</p>}
      {offered.supported ? (
        <form
          className="navgoal__form"
          onSubmit={(e) => {
            e.preventDefault();
            submit();
          }}
        >
          {(["x", "y", "yaw"] as const).map((k) => (
            <label key={k}>
              {k} {k === "yaw" ? "(rad)" : "(m)"}
              <input type="number" step="any" value={form[k]} onChange={(e) => setForm((f) => ({ ...f, [k]: e.target.value }))} />
            </label>
          ))}
          <label>
            Mode
            <select value={mode} onChange={(e) => setMode(e.target.value as MotionMode)}>
              {offered.modes.map((m) => (
                <option key={m} value={m}>
                  {m}
                </option>
              ))}
            </select>
          </label>
          <button type="submit" className="btn" disabled={pending}>
            Send goal ({frame})
          </button>
        </form>
      ) : (
        <p className="muted">Goals: not supported. {offered.detail}</p>
      )}
      {cancel.supported ? (
        <button type="button" className="btn navgoal__stop" onClick={stop} disabled={pending} title="Cancel this robot's navigation goal (its navigation stop)">
          Navigation stop
        </button>
      ) : (
        <p className="muted navgoal__nostop">Navigation stop: not supported for this robot. The teleop STOP (Teleop page) is not a navigation stop and is not sent from here.</p>
      )}
      {shown && <p className="navgoal__result">Last result: {shown.state} ({shown.goal_id})</p>}
      {error && (
        <p className="navgoal__error tone-error" role="status">
          {error}
        </p>
      )}
    </Panel>
  );
}

/** Navigation state and the published path summary. */
export function StatePathPanel({ snapshot, view }: { snapshot: NavigationSnapshot; view: RobotNavigationView }) {
  const path = snapshot.path.available ? snapshot.path.values : null;
  return (
    <Panel title="Navigation State & Path" className="na-state">
      <Rows
        rows={[
          ["Navigation", <StatusBadge key="n" state={snapshot.state} tone={STATE_TONE[snapshot.state]} label={snapshot.state} size="sm" />],
          ["Map", <SectionDot key="m" view={view} section={snapshot.map} />],
          ["Path", <SectionDot key="p" view={view} section={snapshot.path} />],
          ["Waypoints", <span key="w" className="mono">{path ? path.waypoints : EMPTY}</span>],
          ["Path length", <span key="l" className="mono">{path?.length_m != null ? `${fixed(path.length_m)} m` : EMPTY}</span>],
        ]}
      />
    </Panel>
  );
}

/** Sections that are stale, failing or not available, with the backend's reasons. */
export function NavigationWarningsPanel({ snapshot, view }: { snapshot: NavigationSnapshot; view: RobotNavigationView }) {
  const items = (["pose", "localization", "map", "path"] as const)
    .map((k) => ({ s: snapshot[k], h: view.health(snapshot[k]) }))
    .filter(({ h }) => h.state !== "LIVE");
  return (
    <Panel title="Warnings" className="na-warn">
      <ul className="safety__issues">
        {items.map(({ s, h }) => (
          <li key={s.key}>
            <StatusDot state={null} tone={h.tone} label={h.label} />
            <span>
              {s.label}: {h.detail}
            </span>
          </li>
        ))}
        <li>
          <StatusDot state={null} tone="neutral" label="Note" />
          <span>Navigation stop is the robot's navigation cancel; it is never replaced by the teleop STOP.</span>
        </li>
      </ul>
    </Panel>
  );
}
