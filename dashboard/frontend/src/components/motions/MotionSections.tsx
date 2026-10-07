import type { PointerEvent, ReactNode } from "react";
import { EmptyState } from "@/components/EmptyState";
import { Icon, type IconName } from "@/components/Icon";
import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { Motions } from "@/hooks/useMotions";
import type { MotionAction, MotionCatalog, MotionCategoryKey } from "@/types/motions";
import { MOTION_AXIS } from "@/utils/keyboardTeleop";
import { headPose, locomotionPose } from "@/utils/motionPoses";
import { motionStateView } from "@/utils/motionView";
import { ActionCard } from "./ActionCard";

/** Categories the Manipulation page serves (arms, grippers, hands): not repeated here. */
const MANIPULATION = new Set(["arms", "gripper", "dexterous_hand"]);
/** Actions shown: those the robot supports now, and trajectory steps waiting for their artifact. */
const SHOWN = new Set(["DRY_RUN", "NOT_CONFIGURED"]);

export interface MotionSection {
  key: MotionCategoryKey;
  label: string;
  actions: MotionAction[];
}

/**
 * The page's sections: the catalog's own categories in catalog order, each
 * with the actions it reports as supported (or awaiting an artifact), minus
 * the manipulation categories. Nothing is added.
 */
export function motionSections(catalog: MotionCatalog): MotionSection[] {
  return catalog.categories
    .filter((c) => !MANIPULATION.has(c.key))
    .map((c) => ({ key: c.key, label: c.label, actions: catalog.actions.filter((a) => a.category === c.key && SHOWN.has(a.availability)) }))
    .filter((s) => s.actions.length > 0);
}

/** Section titles for well-known category keys; any other category keeps the catalog's label. */
function sectionTitle(section: MotionSection, model: string): string {
  switch (section.key) {
    case "posture":
      return "Posture / Robot Mode";
    case "builtin":
      return `Built-in Actions (${model} Supported)`;
    case "head":
      return "Head Control";
    case "trajectory":
      return `Custom Trained Trajectory (${model} Supported)`;
    default:
      return section.label;
  }
}

const SECTION_ICON: Record<string, { icon: IconName; tone: string }> = {
  posture: { icon: "posture", tone: "mock" },
  builtin: { icon: "star", tone: "ok" },
  head: { icon: "snapshot", tone: "info" },
  trajectory: { icon: "database", tone: "warn" },
};

export function SectionFrame({
  n,
  title,
  icon,
  tone,
  meta,
  className = "",
  children,
}: {
  n: number;
  title: string;
  icon: IconName;
  tone: string;
  meta?: ReactNode;
  className?: string;
  children: ReactNode;
}) {
  return (
    <section className={`msec ${className}`} aria-label={title}>
      <header className="msec__head">
        <span className={`msec__icon tone-${tone}`}>
          <Icon name={icon} size={18} />
        </span>
        <h2 className="msec__title">{`${n}. ${title}`}</h2>
        {meta && <span className="msec__meta">{meta}</span>}
      </header>
      {children}
    </section>
  );
}

/** One locomotion tile: hold to move (deadman + direction through the teleop path), release to stop. */
const MOVES: { label: string; codes: HoldCode[]; icon: IconName }[] = [
  { label: "Forward", codes: ["KeyW"], icon: "arrow_up" },
  { label: "Backward", codes: ["KeyS"], icon: "arrow_down" },
  { label: "Strafe Left", codes: ["KeyA"], icon: "arrow_left" },
  { label: "Strafe Right", codes: ["KeyD"], icon: "arrow_right" },
  { label: "Turn Left", codes: ["KeyQ"], icon: "rotate_left" },
  { label: "Turn Right", codes: ["KeyE"], icon: "rotate_right" },
  { label: "Diagonal Forward Left", codes: ["KeyW", "KeyA"], icon: "arrow_up_left" },
  { label: "Diagonal Forward Right", codes: ["KeyW", "KeyD"], icon: "arrow_up_right" },
];

/** The motion each key holds, and the velocity axis its limit is read from. */
const HELD: Record<HoldCode, keyof KeyboardTeleop["state"]["motion"] | null> = {
  KeyW: "forward",
  KeyS: "backward",
  KeyA: "left",
  KeyD: "right",
  KeyQ: "rotateLeft",
  KeyE: "rotateRight",
  KeyZ: null,
};

/**
 * Locomotion through the robot's teleop path (the Teleop page's path, on
 * screen): a tile moves the robot only while it is held, at the selected
 * preset and within the limits; release sends a zero command, Stop sends
 * STOP. The robot's teleop path decides.
 */
export function LocomotionSection({ n, teleop, robotId }: { n: number; teleop: KeyboardTeleop; robotId: string }) {
  const { state, blockReason, enabled, limits, hold, stop, presets } = teleop;
  const off = !enabled || (blockReason !== null && !state.stopLatched);
  const preset = presets.find((p) => p.id === state.preset);
  const limitOf = { vx: limits.vx_max, vy: limits.vy_max, vyaw: limits.vyaw_max };
  const standing = locomotionPose(robotId, false);

  const press = (codes: HoldCode[]) => ({
    onPointerDown: (e: PointerEvent<HTMLButtonElement>) => {
      e.currentTarget.setPointerCapture?.(e.pointerId);
      hold("KeyZ", true);
      for (const c of codes) hold(c, true);
    },
    onPointerUp: () => release(codes),
    onPointerCancel: () => release(codes),
    onLostPointerCapture: () => release(codes),
  });
  const release = (codes: HoldCode[]) => {
    for (const c of codes) hold(c, false);
    hold("KeyZ", false);
  };

  return (
    <SectionFrame
      n={n}
      title="Locomotion (Walking / Moving)"
      icon="locomotion"
      tone="active"
      className="msec--loco"
      meta={
        <span className={blockReason && !state.stopLatched ? "msec__warn" : undefined}>
          {blockReason && !state.stopLatched
            ? blockReason
            : `Hold to move · ${preset?.label ?? "Normal"} preset${preset?.velocity ? ` ${preset.velocity.vx.toFixed(2)} m/s` : ""}`}
        </span>
      }
    >
      <div className="msec__cards msec__cards--loco">
        {MOVES.map((m) => {
          const supported = m.codes.every((c) => {
            const motion = HELD[c];
            return !motion || limitOf[MOTION_AXIS[motion]] > 0;
          });
          const active = m.codes.every((c) => HELD[c] && state.motion[HELD[c]!]) && state.deadman;
                    return (
            <article key={m.label} className={`acard acard--loco ${active ? "acard--active" : ""} ${!supported ? "acard--off" : ""}`}>
              <div className="acard__thumb" aria-hidden>
                {standing && <img src={standing} alt="" />}
                <span className="acard__arrow">
                  <Icon name={m.icon} size={22} strokeWidth={2.4} />
                </span>
              </div>
              <h4 className="acard__name">{m.label}</h4>
              <button
                type="button"
                className="acard__btn"
                disabled={off || !supported}
                aria-label={`Hold to move: ${m.label}`}
                title={!supported ? "Not supported by this robot's limits" : (blockReason ?? "Hold to move; release to stop")}
                {...press(m.codes)}
              >
                <Icon name="replay" size={12} />
                Hold to move
              </button>
            </article>
          );
        })}
        <article className={`acard acard--loco acard--stop ${state.stopLatched ? "acard--active" : ""}`}>
          <div className="acard__thumb" aria-hidden>
            {standing && <img src={standing} alt="" />}
            <span className="acard__arrow acard__arrow--stop">
              <Icon name="stop_square" size={18} strokeWidth={2.4} />
            </span>
          </div>
          <h4 className="acard__name">Stop</h4>
          <button type="button" className="acard__btn acard__btn--stop" disabled={!enabled} onClick={stop} title="STOP all motion (same as Space on the Teleop page)">
            <Icon name="stop_square" size={12} />
            Stop
          </button>
        </article>
      </div>
    </SectionFrame>
  );
}

/** What the backend answered to the last request, for the card it belongs to. */
function cardResult(motions: Motions, actionId: string, requestedId: string | null) {
  if (requestedId !== actionId || motions.pending === actionId) return null;
  if (motions.requestError) return { text: `Refused: ${motions.requestError}`, tone: "error" as const };
  const last = motions.last;
  if (last?.action_id !== actionId) return null;
  const view = motionStateView(last.state);
  return { text: `${view.label}: ${last.message}`, tone: view.tone === "error" ? ("error" as const) : view.tone === "ok" ? ("ok" as const) : ("warn" as const) };
}

/** Head angle entry: drawn for the layout, disabled until the robot's motion path takes angles. */
function HeadAngleBox({ robotId }: { robotId: string }) {
  const src = headPose(robotId);
  const why = "Not supported by the robot's motion path yet: use the head presets";
  return (
    <div className="mside" title={why}>
      <h3 className="mside__title">Head Angle (deg)</h3>
      <div className="mside__body">
        <div className="mside__fields">
          {["Pitch (Up/Down)", "Yaw (Left/Right)"].map((label) => (
            <label key={label} className="mside__field">
              <span>{label}</span>
              <input type="number" className="mside__input" value={0} disabled readOnly aria-label={label} />
              <button type="button" className="mside__step" disabled aria-label={`${label} down`}>
                −
              </button>
              <button type="button" className="mside__step" disabled aria-label={`${label} up`}>
                +
              </button>
            </label>
          ))}
        </div>
        <div className="mside__head">
          {src && <img src={src} alt="" />}
          <button type="button" className="acard__btn" disabled title={why}>
            <Icon name="replay" size={12} />
            Move
          </button>
        </div>
      </div>
      <p className="mside__note">{why}</p>
    </div>
  );
}

/** Trajectory management: drawn for the layout, disabled until the motion path takes a trajectory id. */
function TrajectoryBox() {
  const why = "Not supported by the robot's motion path yet";
  return (
    <div className="mside" title={why}>
      <h3 className="mside__title">Trajectory Management</h3>
      <div className="mside__body mside__body--traj">
        <label className="mside__field">
          <span>Trajectory ID</span>
          <input type="number" className="mside__input" value={0} disabled readOnly aria-label="Trajectory ID" />
          <button type="button" className="mside__step" disabled aria-label="Trajectory ID down">
            −
          </button>
          <button type="button" className="mside__step" disabled aria-label="Trajectory ID up">
            +
          </button>
        </label>
        <div className="mside__status">
          <span>Status</span>
          <output className="mside__input">Unknown</output>
        </div>
      </div>
      <p className="mside__note">{why}</p>
    </div>
  );
}

/**
 * One catalog section: its actions as cards in one flat row (the catalog's
 * groups are not sub-sections), with the head-angle or trajectory box beside
 * the head and trajectory categories.
 */
export function CatalogSection({
  n,
  section,
  catalog,
  motions,
  model,
  commandBlock,
  requestedId,
  onExecute,
}: {
  n: number;
  section: MotionSection;
  catalog: MotionCatalog;
  motions: Motions;
  /** "T2": the robot model for section titles. */
  model: string;
  commandBlock: string | null;
  /** The action whose request result the cards show. */
  requestedId: string | null;
  onExecute: (actionId: string) => void;
}) {
  const look = SECTION_ICON[section.key] ?? { icon: "motions" as IconName, tone: "info" };
  const busyWith = motions.status?.active ? motions.status.active.label : null;
  const side = section.key === "head" ? <HeadAngleBox robotId={catalog.robot_id} /> : section.key === "trajectory" ? <TrajectoryBox /> : null;
  return (
    <SectionFrame
      n={n}
      title={sectionTitle(section, model)}
      icon={look.icon}
      tone={look.tone}
      className={`msec--${section.key} ${side ? "msec--side" : ""}`}
    >
      <div className="msec__row">
        <div className="msec__cards" style={{ ["--cards" as string]: Math.max(section.actions.length, side ? section.actions.length : 6) }}>
          {section.actions.map((a) => (
            <ActionCard
              key={a.id}
              action={a}
              robotId={catalog.robot_id}
              pending={motions.pending === a.id}
              commandBlock={commandBlock}
              busyWith={busyWith}
              result={cardResult(motions, a.id, requestedId)}
              onExecute={() => onExecute(a.id)}
            />
          ))}
        </div>
        {side}
      </div>
    </SectionFrame>
  );
}

/** Catalog loading / error / empty states, in place of the sections. */
export function CatalogState({ motions }: { motions: Motions }) {
  const { catalog, catalogError } = motions;
  if (!catalog) {
    return (
      <EmptyState
        tone={catalogError ? "error" : "neutral"}
        title={catalogError ? "Motion catalog unavailable" : "Loading motion catalog…"}
        description={catalogError ?? undefined}
      />
    );
  }
  return <EmptyState title="No motions in the catalog" description="The robot's motion catalog lists no supported actions." />;
}
