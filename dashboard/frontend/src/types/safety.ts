/**
 * Robot-neutral safety status (Stage 24): `GET /api/robots/{robot_id}/safety`.
 * Mirror of dashboard/backend/app/models/safety.py. Observation and policy
 * presentation only: there is deliberately no combined "safe" value.
 */
import type { Freshness, Severity } from "./api";
import type { RobotId } from "./robots";

/** Where a fact comes from. */
export type FactSource = "POLICY" | "RUNTIME" | "ROBOT" | "UNAVAILABLE";

/** What a fact says. UNKNOWN is never read as safe, ready or met. */
export type FactStatus = "ALLOWED" | "DENIED" | "MET" | "NOT_MET" | "OK" | "WARNING" | "FAULT" | "INFO" | "UNKNOWN";

export interface SafetyFact {
  key: string;
  label: string;
  source: FactSource;
  status: FactStatus;
  /** null when unknown. */
  value: string | null;
  detail: string;
  freshness: Freshness | null;
  /** Reported by a simulation (mock feed), not a robot. */
  simulated: boolean;
}

export interface HazardousAction {
  action_id: string;
  label: string;
  hazard: string | null;
  /** Dry run only until operator protection exists; never enabled from the dashboard. */
  protected: boolean;
  modes: string[];
  detail: string;
}

export interface SafetyIssue {
  severity: Severity;
  code: string;
  message: string;
  subsystem: string;
  source: FactSource;
}

export interface SafetySummary {
  movement_commands: FactStatus;
  stop_command: FactStatus;
  physical_execution: FactStatus;
  hardware_acceptance: string;
  unknown_facts: number;
  warnings: number;
  faults: number;
  statement: string;
}

export interface SafetySnapshot {
  robot_id: RobotId;
  server_time: number;
  name: string;
  observation_only: true;
  summary: SafetySummary;
  command_permissions: SafetyFact[];
  stop: SafetyFact;
  connection: SafetyFact[];
  physical_execution: SafetyFact;
  physical_prerequisites: SafetyFact[];
  hardware_acceptance: SafetyFact;
  robot_prerequisites: SafetyFact[];
  robot_reported: SafetyFact[];
  hazardous_actions: HazardousAction[];
  hazardous_actions_detail: string;
  issues: SafetyIssue[];
}
