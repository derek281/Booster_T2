import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates";
import { StatusBadge } from "./StatusBadge";

interface CapabilityStateBadgeProps {
  state: CapabilityUiState;
  size?: "sm" | "md";
  /** Extra context appended to the standard description in the tooltip. */
  detail?: string;
}

/** The one way to show a Stage 01 capability state (available, unsupported, ...). */
export function CapabilityStateBadge({ state, size = "sm", detail }: CapabilityStateBadgeProps) {
  const { label, description } = CAPABILITY_UI_STATES[state];
  return (
    <StatusBadge
      state={state}
      label={label.toUpperCase()}
      size={size}
      title={detail ? `${description}. ${detail}` : description}
    />
  );
}
