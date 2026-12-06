import type { RobotHealthSnapshot } from "@/types/health";
import { formatAge } from "@/utils/format";
import { commandSummary, hopsSummary, issueCounts, runtimeFacts, telemetrySummary } from "@/utils/overview";
import { OverviewStatusCard } from "./OverviewStatusCard";

const ago = (epochMs: number | null) => (epochMs === null ? "No transition yet" : `Changed ${formatAge(Date.now() - epochMs)} ago`);

/**
 * The six high-level cards (Stage 12): connection, runtime, telemetry,
 * commands, health, execution. Every value is the active robot's Stage 10/11
 * state; none is computed here beyond display text.
 */
export function StatusCards({
  health,
  stale,
  sinceReadMs,
}: {
  health: RobotHealthSnapshot;
  stale: string | null;
  sinceReadMs: number;
}) {
  const r = health.runtime;
  const telemetry = telemetrySummary(r, sinceReadMs);
  const commands = commandSummary(health);
  const counts = issueCounts(health);
  const physical = r.physical_commands_enabled;

  return (
    <div className="ov-cards" role="group" aria-label="Status summary">
      <OverviewStatusCard
        title="Connection"
        icon="network"
        state={r.connection_state}
        detail={hopsSummary(r)}
        meta={r.data_source ? `Data source: ${r.data_source === "MOCK" ? "mock feed" : r.data_source}` : "No data source in this backend"}
        stale={stale}
      />
      <OverviewStatusCard
        title="Runtime"
        icon="sdk"
        state={r.runtime_state}
        detail={runtimeFacts(r).join(" · ")}
        meta={r.releasable ? ago(r.last_transition) : `${ago(r.last_transition)} · cannot be released in-process`}
        stale={stale}
      />
      <OverviewStatusCard
        title="Telemetry"
        icon="telemetry"
        state={telemetry.state}
        detail={telemetry.detail}
        meta={telemetry.ageMs !== null ? `Age ${formatAge(telemetry.ageMs)}` : undefined}
        stale={stale}
      />
      <OverviewStatusCard
        title="Commands"
        icon="teleop"
        state={commands.state}
        label={commands.label}
        detail={commands.detail}
        meta="Overview is read-only: commands live on Teleop and Motions"
        stale={stale}
      />
      <OverviewStatusCard
        title="Health"
        icon="safety"
        state={health.level}
        detail={`${counts.errors} errors · ${counts.warnings} warnings · ${counts.notes} notes`}
        meta={health.issues[0]?.message}
        stale={stale}
      />
      <OverviewStatusCard
        title="Physical execution"
        icon="execution"
        state={physical ? "EXECUTING" : "DISABLED"}
        label={physical ? "Enabled" : "Disabled"}
        detail={
          physical
            ? "Commands can move the robot"
            : r.execution_mode
              ? `Commands run as ${r.execution_mode === "MOCK" ? "mock" : "dry run"}; no physical motion`
              : "No physical motion from this backend"
        }
        meta="Physical execution stays disabled until Stage 43"
        stale={stale}
      />
    </div>
  );
}
