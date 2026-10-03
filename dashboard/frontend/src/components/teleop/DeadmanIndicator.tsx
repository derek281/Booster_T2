import { StatusBadge } from "@/components/StatusBadge";
import type { DeadmanView } from "@/utils/teleopAvailability";

/** Deadman (Z) state with text: active / inactive / required / disabled / unavailable. */
export function DeadmanIndicator({ deadman }: { deadman: DeadmanView }) {
  return (
    <div className="tavail__item" title={deadman.detail}>
      <span className="tavail__label">Deadman</span>
      <StatusBadge state={deadman.state} tone={deadman.tone} label={deadman.label.toUpperCase()} variant="solid" size="sm" />
      <span className="tavail__detail">{deadman.detail}</span>
    </div>
  );
}
