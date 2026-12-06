/**
 * Logs page reads (Stage 30), free of React. Filters become a bounded query;
 * a reply for filters that changed meanwhile is dropped.
 */
import { api, ApiError, type LogQuery } from "@/services/apiClient";
import { useLogsStore, type LogFilters } from "@/stores/logsStore";
import type { RobotId } from "@/types/robots";

export const PAGE_LIMIT = 500;

export function toQuery(f: LogFilters): LogQuery {
  return {
    limit: PAGE_LIMIT,
    min_severity: f.minSeverity,
    robot_id: f.robot || undefined,
    category: f.category || undefined,
    subsystem: f.subsystem.trim() || undefined,
    search: f.search.trim() || undefined,
    request_id: f.requestId.trim() || undefined,
    task_id: f.taskId.trim() || undefined,
    session_id: f.sessionId.trim() || undefined,
  };
}

let token = 0;

export async function refreshLogs(): Promise<void> {
  const mine = ++token;
  const filters = useLogsStore.getState().filters;
  try {
    const entries = await api.logQuery(toQuery(filters));
    if (mine !== token || useLogsStore.getState().filters !== filters) return;
    useLogsStore.setState({ entries, error: null });
  } catch (err) {
    if (mine === token) useLogsStore.setState({ error: err instanceof ApiError ? err.message : "Log read failed" });
  }
}

export function setFilters(change: Partial<LogFilters>): void {
  useLogsStore.setState((s) => ({ filters: { ...s.filters, ...change }, selectedSeq: null }));
  void refreshLogs();
}

/** Show every entry that shares this correlation id. */
export function correlate(kind: "requestId" | "taskId" | "sessionId", id: string): void {
  setFilters({ ...{ requestId: "", taskId: "", sessionId: "" }, [kind]: id });
}

export async function loadAudit(robotId: RobotId): Promise<void> {
  try {
    useLogsStore.setState({ audit: await api.audit(robotId), auditError: null });
  } catch (err) {
    useLogsStore.setState({ audit: null, auditError: err instanceof ApiError ? err.message : "Audit read failed" });
  }
}
