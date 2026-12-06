import type { PointerEvent } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { FAST_FACTOR, SLOW_FACTOR } from "@/utils/keyboardTeleop";

const FACTORS: { label: string; factor: number; icon: IconName; hint: string }[] = [
  { label: "Slow", factor: SLOW_FACTOR, icon: "slow", hint: "Hold C while moving" },
  { label: "Normal", factor: 1, icon: "locomotion", hint: "No modifier held" },
  { label: "Fast", factor: FAST_FACTOR, icon: "fast", hint: "Hold Shift while moving" },
];

/**
 * Quick commands under the current command (2026-10-07 console layout).
 * Top row: the speed factor in use (Slow / Normal / Fast, from the held
 * modifier; shown, not set, here). Bottom row: hold-to-turn buttons that
 * press Q / E through the same keyboard rules (the deadman Z must be held as
 * well), and STOP, the same request as the Space key.
 */
export function CommandPresetsPanel({ teleop }: { teleop: KeyboardTeleop }) {
  const { command, enabled, blockReason, state, hold, stop } = teleop;
  const off = !enabled || (blockReason !== null && !state.stopLatched);
  const turnable = teleop.limits.vyaw_max > 0;

  const holdProps = (code: HoldCode) => ({
    onPointerDown: (e: PointerEvent<HTMLButtonElement>) => {
      e.currentTarget.setPointerCapture?.(e.pointerId);
      hold(code, true);
    },
    onPointerUp: () => hold(code, false),
    onPointerCancel: () => hold(code, false),
    onLostPointerCapture: () => hold(code, false),
  });

  return (
    <Panel title="Command Presets" icon="mode" className="cpresets ta-cpresets">
      <div className="cpresets__grid">
        {FACTORS.map((f) => {
          const on = command.factor === f.factor;
          return (
            <span key={f.label} className={`cpreset cpreset--factor ${on ? "cpreset--on" : ""}`} title={`${f.label} ×${f.factor}: ${f.hint}`}>
              <Icon name={f.icon} size={17} />
              {f.label}
            </span>
          );
        })}
        <button
          type="button"
          className={`cpreset ${state.motion.rotateLeft ? "cpreset--on" : ""}`}
          disabled={off || !turnable}
          title={turnable ? "Hold to turn left (same as Q; the deadman Z must be held)" : "Rotation not supported"}
          {...holdProps("KeyQ")}
        >
          <Icon name="rotate_left" size={17} />
          Turn Left
        </button>
        <button
          type="button"
          className={`cpreset ${state.motion.rotateRight ? "cpreset--on" : ""}`}
          disabled={off || !turnable}
          title={turnable ? "Hold to turn right (same as E; the deadman Z must be held)" : "Rotation not supported"}
          {...holdProps("KeyE")}
        >
          <Icon name="rotate_right" size={17} />
          Turn Right
        </button>
        <button
          type="button"
          className={`cpreset cpreset--stop ${state.stopLatched ? "cpreset--on" : ""}`}
          disabled={!enabled}
          onClick={stop}
          title="STOP all motion (same as Space)"
        >
          <Icon name="stop_square" size={15} />
          Stop
        </button>
      </div>
    </Panel>
  );
}
