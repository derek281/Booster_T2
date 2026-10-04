import { useEffect } from "react";
import { loadAudit, refreshLogs } from "@/services/logsQuery";
import { useLogsStore } from "@/stores/logsStore";
import type { RobotId } from "@/types/robots";

/** Log poll interval while not paused. */
export const LOGS_POLL_MS = 2000;

/** The Logs page's filtered, bounded log view (Stage 30). */
export function useLogs() {
  const paused = useLogsStore((s) => s.paused);
  const robot = useLogsStore((s) => s.filters.robot);
  useEffect(() => {
    void refreshLogs();
    if (paused) return;
    const timer = setInterval(() => void refreshLogs(), LOGS_POLL_MS);
    return () => clearInterval(timer);
  }, [paused]);
  useEffect(() => {
    if (robot && robot !== "global") void loadAudit(robot as RobotId);
    else useLogsStore.setState({ audit: null, auditError: null });
  }, [robot]);
  return useLogsStore();
}
