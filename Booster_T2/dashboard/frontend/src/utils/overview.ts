/**
 * Display mappings for the Overview (Stage 12). They only translate the
 * backend's Stage 10/11 state into Stage 01 UI states and short text; they
 * never decide health, connection or command authority themselves.
 */
import type { CapabilityHealth, RobotHealthSnapshot, RobotRuntimeSnapshot } from "@/types/health";
import type { CapabilityUiState } from "@/types/uiStates";
import { formatAge } from "./format";
import { titleLabel } from "./status";

const COMMAND_PATHS = new Set(["teleop", "motions"]);

/** Stage 01 section 9 UI state of one capability area for the active robot. */
export function capabilityUiState(cap: CapabilityHealth, runtime: RobotRuntimeSnapshot): CapabilityUiState {
  if (cap.support === "unsupported") return "UNSUPPORTED";
  if (cap.support === "integration_pending") return "INTEGRATION_PENDING";
  if (cap.support === "test_later") return "TEST_LATER";
  if (runtime.connection_state === "OFFLINE" || runtime.connection_state === "ERROR") return "OFFLINE";
  if (cap.available === false || runtime.connection_state === "STALE") return "UNAVAILABLE";
  // Command areas: accepted requests are validated only (mock or dry run).
  if (COMMAND_PATHS.has(cap.key) && runtime.execution_mode !== null) return "DRY_RUN";
  return "AVAILABLE";
}

export interface TelemetrySummary {
  state: "FRESH" | "STALE" | "NO_DATA" | "UNAVAILABLE";
  /** Age now, extrapolated from the health read; null without data. */
  ageMs: number | null;
  detail: string;
}

/** Freshness of the robot's primary state stream (Stage 11 policy: `Freshness.stale`). */
export function telemetrySummary(runtime: RobotRuntimeSnapshot, sinceReadMs: number): TelemetrySummary {
  const t = runtime.telemetry;
  if (!t) {
    return {
      state: "UNAVAILABLE",
      ageMs: null,
      detail:
        runtime.runtime_state === "RUNNING" ? "This robot reports no state stream" : "No state stream: the runtime is not running",
    };
  }
  if (!t.received || t.age_ms === null) return { state: "NO_DATA", ageMs: null, detail: "Waiting for the first robot state" };
  const ageMs = t.age_ms + Math.max(0, sinceReadMs);
  const stale = t.stale || ageMs > t.stale_after_ms;
  return {
    state: stale ? "STALE" : "FRESH",
    ageMs,
    detail: `${formatAge(ageMs)} old · stale after ${formatAge(t.stale_after_ms)}`,
  };
}

export interface CommandSummary {
  state: string;
  label: string;
  detail: string;
}

/** Whether the backend would accept a command for the robot now, and in which mode. */
export function commandSummary(health: RobotHealthSnapshot): CommandSummary {
  const r = health.runtime;
  if (health.integration_state === "integration_pending") {
    return { state: "INTEGRATION_PENDING", label: "Integration pending", detail: "No dashboard command path for this robot yet" };
  }
  if (r.commands_enabled && r.execution_mode === "MOCK") {
    return { state: "MOCK", label: "Mock", detail: "Accepted by the mock feed; no robot involved" };
  }
  if (r.commands_enabled) {
    return { state: "DRY_RUN", label: "Dry run", detail: "Accepted and validated; nothing reaches the robot" };
  }
  return { state: "UNAVAILABLE", label: "Unavailable", detail: r.command_block_reason ?? "Commands are not accepted now" };
}

const yesNo = (value: boolean | null, yes: string, no: string, none: string) => (value === null ? none : value ? yes : no);

/** Short runtime facts: loaded, transport, ownership. */
export function runtimeFacts(r: RobotRuntimeSnapshot): string[] {
  return [
    r.runtime_loaded ? "Runtime loaded" : "Runtime not loaded",
    yesNo(r.transport_initialized, "transport initialized", "transport not initialized", "no transport (simulated)"),
    r.runtime_owner ? "owned by this backend" : "metadata only in this backend",
  ];
}

/** "ROS 2: Connected · Robot: Offline" from the adapter's hops. */
export function hopsSummary(r: RobotRuntimeSnapshot): string {
  if (r.hops.length === 0) return "No connection hops reported";
  return r.hops.map((h) => `${h.label}: ${titleLabel(h.state)}`).join(" · ");
}

export function issueCounts(health: RobotHealthSnapshot): { errors: number; warnings: number; notes: number } {
  const errors = health.issues.filter((i) => i.severity === "ERROR" || i.severity === "CRITICAL").length;
  const warnings = health.issues.filter((i) => i.severity === "WARN").length;
  return { errors, warnings, notes: health.issues.length - errors - warnings };
}
