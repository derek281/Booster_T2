import { LogDetailPanel, LogFiltersPanel, LogTablePanel, NativeAuditPanel } from "@/components/logs/LogPanels";
import { PageHeader } from "@/components/PageHeader";
import { useLogs } from "@/hooks/useLogs";

/**
 * Dashboard log and audit (Stage 30): every robot's and the global entries,
 * each naming its own robot (or none), redacted server-side, bounded, newest
 * first. Kept in backend memory only: entries are lost on restart.
 */
export function LogsPage() {
  const logs = useLogs();
  const selected = logs.entries.find((e) => e.seq === logs.selectedSeq) ?? null;
  return (
    <div className="page logs">
      <PageHeader title="Logs" subtitle="Dashboard events, commands and audit of every robot (in memory, lost on backend restart)" />
      <div className="logs__grid">
        <LogFiltersPanel filters={logs.filters} paused={logs.paused} />
        <LogTablePanel entries={logs.entries} selectedSeq={logs.selectedSeq} error={logs.error} />
        <LogDetailPanel entry={selected} />
        <NativeAuditPanel audit={logs.audit} error={logs.auditError} robot={logs.filters.robot} />
      </div>
    </div>
  );
}
