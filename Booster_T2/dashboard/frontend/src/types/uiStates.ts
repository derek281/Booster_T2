/**
 * UI state vocabularies locked in Stage 01 (docs/stage01_dashboard_architecture.md).
 * Colours come from toneFor() in utils/status.ts and the --state-* tokens.
 */

/** Connection state of a link or a robot (Stage 01 section 11). */
export type ConnectionState =
  | "OFFLINE"
  | "CONNECTING"
  | "CONNECTED"
  | "RECONNECTING"
  | "DEGRADED"
  | "STALE"
  | "ERROR";

/** What a capability-dependent panel shows (Stage 01 section 9). */
export type CapabilityUiState =
  | "AVAILABLE"
  | "DRY_RUN"
  | "UNAVAILABLE"
  | "OFFLINE"
  | "UNSUPPORTED"
  | "INTEGRATION_PENDING"
  | "TEST_LATER";

export const CAPABILITY_UI_STATES: Record<CapabilityUiState, { label: string; description: string }> = {
  AVAILABLE: { label: "Available", description: "Supported and usable now" },
  DRY_RUN: { label: "Dry run", description: "Supported; requests are validated only, nothing is sent to the robot" },
  UNAVAILABLE: { label: "Unavailable", description: "Supported, but not usable now (stale, not configured)" },
  OFFLINE: { label: "Offline", description: "Robot or link is down" },
  UNSUPPORTED: { label: "Unsupported", description: "This robot does not have this function" },
  INTEGRATION_PENDING: { label: "Integration pending", description: "The robot has it; the dashboard does not integrate it yet" },
  TEST_LATER: { label: "Test later", description: "Implemented, not yet tested on hardware" },
};
