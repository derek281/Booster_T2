import { Icon } from "@/components/Icon";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";

/** Header card: is the keyboard currently driving teleop, and if not, why. */
export function KeyboardActiveCard({ teleop, unavailable }: { teleop: KeyboardTeleop; unavailable: string | null }) {
  const { blockReason, state, lastError, enabled } = teleop;
  const tone = !enabled
    ? "tone-neutral"
    : lastError
      ? "tone-error"
      : blockReason
        ? state.stopLatched
          ? "tone-error"
          : "tone-warn"
        : "tone-ok";
  const title = !enabled
    ? "Keyboard control unavailable"
    : lastError
      ? "Command error"
      : blockReason
        ? state.stopLatched
          ? "STOP latched"
          : "Keyboard control blocked"
        : "Keyboard control active";
  const detail = !enabled ? (unavailable ?? "No teleop path for the active robot") : (lastError ?? blockReason ?? "Use the keys shown below. Press H for help.");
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
