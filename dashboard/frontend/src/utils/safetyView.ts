/**
 * How safety facts are shown (Stage 24). Each fact keeps its own status and
 * source; nothing is merged into one green / red value, and UNKNOWN is never
 * shown in a healthy colour. Policy permissions use a neutral information
 * tone: "allowed" is a policy decision, not a statement that anything is safe.
 */
import type { FactSource, FactStatus } from "@/types/safety";
import type { Tone } from "./status";

export const FACT_STATUS_LABEL: Record<FactStatus, string> = {
  ALLOWED: "Allowed",
  DENIED: "Denied",
  MET: "Met",
  NOT_MET: "Not met",
  OK: "Normal",
  WARNING: "Warning",
  FAULT: "Fault",
  INFO: "Info",
  UNKNOWN: "Unknown",
};

export const FACT_STATUS_TONE: Record<FactStatus, Tone> = {
  ALLOWED: "info",
  DENIED: "neutral",
  MET: "ok",
  NOT_MET: "warn",
  OK: "ok",
  WARNING: "warn",
  FAULT: "error",
  INFO: "neutral",
  UNKNOWN: "neutral",
};

export const FACT_SOURCE_LABEL: Record<FactSource, string> = {
  POLICY: "Dashboard policy",
  RUNTIME: "Backend / runtime",
  ROBOT: "Robot-reported",
  UNAVAILABLE: "Not reported",
};
