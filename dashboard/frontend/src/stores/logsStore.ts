/**
 * Logs page state (Stage 30): the filters and the last query result. Global,
 * not robot-scoped: the page shows every robot's and the global entries, each
 * naming its own robot; a robot switch changes nothing here.
 */
import { create } from "zustand";
import type { LogCategory, LogEntry, NativeAudit, Severity } from "@/types/api";

export interface LogFilters {
  /** "" = all, "global" = entries of no robot, else a robot id. */
  robot: string;
  minSeverity: Severity;
  category: "" | LogCategory;
  subsystem: string;
  search: string;
  requestId: string;
  taskId: string;
  sessionId: string;
}

export const NO_FILTERS: LogFilters = {
  robot: "",
  minSeverity: "DEBUG",
  category: "",
  subsystem: "",
  search: "",
  requestId: "",
  taskId: "",
  sessionId: "",
};

export interface LogsState {
  filters: LogFilters;
  entries: LogEntry[];
  error: string | null;
  selectedSeq: number | null;
  /** Polling paused (the list holds still). */
  paused: boolean;
  audit: NativeAudit | null;
  auditError: string | null;
}

export const useLogsStore = create<LogsState>()(() => ({
  filters: NO_FILTERS,
  entries: [],
  error: null,
  selectedSeq: null,
  paused: false,
  audit: null,
  auditError: null,
}));
