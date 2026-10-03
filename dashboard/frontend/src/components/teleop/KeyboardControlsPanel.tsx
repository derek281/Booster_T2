import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { KEY_LEGEND, keyLabel, MOTION_AXIS, MOTION_KEY_CODES, MOTION_LABELS, type MotionKey } from "@/utils/keyboardTeleop";
import { KeyCap } from "./KeyCap";

const PAD: { motion: MotionKey; area: string }[] = [
  { motion: "forward", area: "kb__w" },
  { motion: "left", area: "kb__a" },
  { motion: "backward", area: "kb__s" },
  { motion: "right", area: "kb__d" },
  { motion: "rotateLeft", area: "kb__q" },
  { motion: "rotateRight", area: "kb__e" },
];

/**
 * Keyboard control pad and legend (Stage 13). Keys, captions and axes come
 * from the keyboard mapping (utils/keyboardTeleop); an axis whose limit is
 * zero is shown as not supported. Key caps are a legend, not buttons.
 */
export function KeyboardControlsPanel({ teleop }: { teleop: KeyboardTeleop }) {
  const { state, blockReason, limits, enabled } = teleop;
  const off = !enabled || (blockReason !== null && !state.stopLatched);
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
      title="Keyboard controls"
      className="kb ta-kb"
      bodyClassName="kb__body"
      meta={
        <StatusBadge
          state={off ? "UNAVAILABLE" : "AVAILABLE"}
          label={!enabled ? "UNAVAILABLE" : off ? "BLOCKED" : "ACTIVE"}
          size="sm"
          title={blockReason ?? "Keys are read while this page has focus; not while typing in a field"}
        />
      }
    >
      <div className="kb__pad" role="group" aria-label="Movement keys">
        {PAD.map(({ motion, area }) => {
          const supported = limitOf[MOTION_AXIS[motion]] > 0;
          const { caption, sub } = MOTION_LABELS[motion];
          return (
            <div key={motion} className={`kb__cell ${area}`}>
              <KeyCap
                label={keyLabel(MOTION_KEY_CODES[motion])}
                caption={caption}
                sub={supported ? sub : "not supported"}
                active={state.motion[motion]}
                disabled={off || !supported}
              />
            </div>
          );
        })}
        <div className="kb__cell kb__space">
          <KeyCap label="Space" caption="STOP (all motion)" sub="Esc does the same" variant="stop" active={state.stopLatched} disabled={!enabled} />
        </div>
      </div>

      <ul className="kb__mods" aria-label="Modifier keys">
        {modifiers.map((k) => (
          <li key={k.keys}>
            <KeyCap label={k.keys} variant="small" active={active[k.keys] ?? false} disabled={!enabled} />
            <span>
              {k.action}
              {k.note && <small>{k.note}</small>}
            </span>
          </li>
        ))}
      </ul>
    </Panel>
  );
}
