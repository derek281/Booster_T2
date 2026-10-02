import { Icon } from "@/components/Icon";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";

/** Header card: is the keyboard currently driving teleop, and if not, why. */
export function KeyboardActiveCard({ teleop }: { teleop: KeyboardTeleop }) {
  const { blockReason, state, lastError } = teleop;
  const tone = lastError ? "tone-error" : blockReason ? (state.stopLatched ? "tone-error" : "tone-warn") : "tone-ok";
  const title = lastError
    ? "Command error"
    : blockReason
      ? state.stopLatched
        ? "STOP latched"
        : "Keyboard control blocked"
      : "Keyboard Control Active";
  const detail = lastError ?? blockReason ?? "Use keys shown below. Press H for help.";
  return (
    <div className={`kbcard ${tone}`} role="status" aria-live="polite">
      <Icon name="keyboard" size={30} strokeWidth={1.5} />
      <div>
        <strong>{title}</strong>
        <span>{detail}</span>
      </div>
    </div>
  );
}
