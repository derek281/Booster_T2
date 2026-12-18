import type { SimulationMotion } from "@/services/apiClient";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { KEY_LEGEND, keyLabel, MOTION_AXIS, MOTION_KEY_CODES, MOTION_LABELS, type MotionKey } from "@/utils/keyboardTeleop";
import { KeyboardActiveCard } from "./KeyboardActiveCard";
import { KeyCap } from "./KeyCap";

const PAD: { motion: MotionKey; area: string }[] = [
  { motion: "forward", area: "kb__w" },
  { motion: "left", area: "kb__a" },
  { motion: "backward", area: "kb__s" },
  { motion: "right", area: "kb__d" },
];

/** Short captions for the modifier column; the full action and note are the key's tooltip. */
const MOD_CAPTION: Record<string, string> = {
  Z: "Deadman",
  Shift: "Fast ×2",
  C: "Slow ×0.5",
  X: "Execute",
  R: "Reset",
  H: "Help",
};

const SIM_MOTION: Record<MotionKey, SimulationMotion> = {
  forward: "forward", backward: "backward", left: "left", right: "right",
  rotateLeft: "left", rotateRight: "right",
};

export function KeyboardControlsPanel({ teleop, manual, simulation, physical, turnWithAD = false }: {
  teleop: KeyboardTeleop;
  manual: { checked: boolean; available: boolean; change: (checked: boolean) => void };
  physical: boolean;
  turnWithAD?: boolean;
  simulation?: { active: boolean; direction: SimulationMotion; move: (motion: SimulationMotion) => void; stop: () => Promise<void>; error: string };
}) {
  const { state, blockReason, limits, enabled } = teleop;
  const off = simulation ? !simulation.active : !enabled || !manual.checked || teleop.externalBlock !== null;
  const limitOf = { vx: limits.vx_max, vy: limits.vy_max, vyaw: limits.vyaw_max };
  const modifiers = KEY_LEGEND.filter((k) => !["Space", "Esc", "F1–F3"].includes(k.keys));
  const active: Record<string, boolean> = {
    Z: state.deadman,
    Shift: state.fast,
    C: state.slow,
    X: state.executeRequested,
    H: state.helpVisible,
  };

  return (
    <Panel
      title="Keyboard Controls"
      icon="keyboard"
      className="kb ta-kb"
      bodyClassName="kb__body"
      meta={
        <StatusBadge
          state={off ? "UNAVAILABLE" : "AVAILABLE"}
          label={!(simulation ? manual.available : enabled) ? "UNAVAILABLE" : off ? "BLOCKED" : "ACTIVE"}
          size="sm"
          title={simulation ? "Gazebo manual controls" : blockReason ?? "Keyboard teleoperation"}
        />
      }
    >
      <div className="kb__main">
        <div className="kb__pad" role="group" aria-label="Movement keys">
          {PAD.map(({ motion, area }) => {
            const turn = (simulation || turnWithAD) && (motion === "left" || motion === "right");
            const axis = turn ? "vyaw" : MOTION_AXIS[motion];
            const supported = !!simulation || limitOf[axis] > 0;
            const { caption, sub } = MOTION_LABELS[turn ? (motion === "left" ? "rotateLeft" : "rotateRight") : motion];
            const code = MOTION_KEY_CODES[motion] as HoldCode;
            const hold = (pressed: boolean) => {
              if (simulation) {
                simulation.move(pressed ? SIM_MOTION[motion] : "stop");
              } else {
                teleop.hold("KeyZ", pressed);
                teleop.hold(code, pressed);
              }
            };
            return (
              <div key={motion} className={`kb__cell ${area}`} title={`${caption} (${sub})`}>
                <KeyCap label={keyLabel(code)} caption={turn ? (motion === "left" ? "Turn left" : "Turn right") : caption}
                  sub={supported ? undefined : "not supported"}
                  active={simulation ? simulation.direction.split("_").includes(SIM_MOTION[motion]) : state.motion[motion]}
                  disabled={off || !supported || (physical && !state.executeRequested)}
                  button={{
                    onPointerDown: (event) => {
                      if (event.button !== 0) return;
                      event.currentTarget.setPointerCapture(event.pointerId);
                      hold(true);
                    },
                    onPointerUp: () => hold(false),
                    onPointerCancel: () => hold(false),
                    onLostPointerCapture: () => hold(false),
                    onBlur: () => hold(false),
                    onKeyDown: (event) => {
                      if (event.key !== "Enter") return;
                      event.preventDefault();
                      if (!event.repeat) hold(true);
                    },
                    onKeyUp: (event) => {
                      if (event.key === "Enter") hold(false);
                    },
                  }} />
              </div>
            );
          })}
          <div className="kb__cell kb__space" title="Esc does the same">
            <KeyCap label="Space" caption="STOP (all motion)" sub="Esc does the same" variant="stop"
              active={state.stopLatched} disabled={simulation ? !manual.available : !enabled}
              button={{ onClick: () => simulation ? void simulation.stop() : teleop.stop() }} />
          </div>
        </div>

        <ul className="kb__mods" aria-label="Modifier keys">
          {modifiers.map((k) => (
            <li key={k.keys} title={k.note ? `${k.action}: ${k.note}` : k.action}>
              <KeyCap label={k.keys} caption={MOD_CAPTION[k.keys] ?? k.action} variant="small" active={active[k.keys] ?? false} disabled={!enabled || !!simulation} />
            </li>
          ))}
        </ul>
      </div>

      <div className="kb__control">
        <label><input type="checkbox" checked={manual.checked} disabled={!manual.available}
          onChange={(event) => manual.change(event.target.checked)} /> Keyboard control available</label>
        {physical && <button type="button" className="btn btn--sm" disabled={off}
          aria-pressed={state.executeRequested} onClick={() => teleop.hold("KeyX", true)}>
          {state.executeRequested ? "Disarm manual drive" : "Arm manual drive"}
        </button>}
      </div>
      {simulation ? <div className={`kbcard ${simulation.active ? "tone-ok" : "tone-neutral"}`} role="status">
        {simulation.error || (simulation.active ? "Hold W or S with A or D to turn while moving. Release to stop." :
          manual.available ? "Check the box to take manual control." : "Waiting for the Gazebo drive.")}
      </div> : <KeyboardActiveCard teleop={teleop} unavailable={null} />}
    </Panel>
  );
}
