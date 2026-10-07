import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useActiveRobotId } from "@/hooks/useRobotIdentity";
import { api } from "@/services/apiClient";
import {
  loadCatalog,
  loadLog,
  loadStatus,
  motionsRobot,
  requestDryRun,
  requestSimulation,
  requestExecution,
  type MotionsTarget,
  type MotionsView,
} from "@/services/robotMotions";
import type { MotionCatalog, MotionRequestRecord, MotionStatus } from "@/types/motions";
import { scopedToActiveRobot, validateRobotIdentity } from "@/utils/robotIdentity";

const LOG_POLL_MS = 5000;
// While a motion is active its status is read every second (same requests, shorter interval).
const ACTIVE_POLL_MS = 1000;

export interface MotionsOptions {
  /** The active robot has a motions path; false = no request at all (default true). */
  enabled?: boolean;
}

/**
 * Motion catalog, dry-run requests, the request log and the motion status of the active robot
 * (REST, Stage 15: `/api/robots/{robot_id}/motions/...`).
 *
 * The robot comes from the one shared robot store. Every request names it;
 * a robot switch clears the previous robot's data and refetches, and a late
 * response for the previous robot is dropped (`services/robotMotions`). Data
 * is also shown only when its robot_id is the active robot (Stage 05).
 */
export function useMotions({ enabled = true }: MotionsOptions = {}) {
  const activeId = useActiveRobotId();
  const robotId = motionsRobot(activeId, enabled);
  // Robot the page shows now; responses for any other robot are dropped.
  const current = useRef(robotId);
  current.current = robotId;

  const [rawCatalog, setCatalog] = useState<MotionCatalog | null>(null);
  const [catalogError, setCatalogError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [rawLog, setLog] = useState<MotionRequestRecord[]>([]);
  const [rawLast, setLast] = useState<MotionRequestRecord | null>(null);
  const [pending, setPending] = useState<string | null>(null);
  const [requestError, setRequestError] = useState<string | null>(null);
  const [rawStatus, setStatus] = useState<MotionStatus | null>(null);
  const [statusError, setStatusError] = useState<string | null>(null);

  const view = useMemo<MotionsView>(
    () => ({
      catalog: setCatalog,
      catalogError: setCatalogError,
      loading: setLoading,
      log: setLog,
      last: setLast,
      pending: setPending,
      requestError: setRequestError,
      status: setStatus,
      statusError: setStatusError,
    }),
    [],
  );
  /** A client for the current robot, bound to it, or null (no robot / disabled). */
  const target = useCallback((): MotionsTarget | null => {
    const id = current.current;
    return id ? { client: api.motions(id), isCurrent: () => current.current === id } : null;
  }, []);

  const refreshCatalog = useCallback(async () => {
    const t = target();
    if (t) await loadCatalog(t, view);
  }, [target, view]);

  // The log and the motion status share the existing log refresh (no new poller).
  const refreshLog = useCallback(async () => {
    const t = target();
    if (t) await Promise.all([loadLog(t, view), loadStatus(t, view)]);
  }, [target, view]);

  const hasActive = !!rawStatus?.active;
  useEffect(() => {
    if (!robotId || !hasActive) return;
    const id = setInterval(() => void refreshLog(), ACTIVE_POLL_MS);
    return () => clearInterval(id);
  }, [robotId, hasActive, refreshLog]);

  useEffect(() => {
    // New robot (or motions disabled): forget the previous robot's catalog, log and result.
    setCatalog(null);
    setCatalogError(null);
    setLoading(false);
    setLog([]);
    setLast(null);
    setPending(null);
    setRequestError(null);
    setStatus(null);
    setStatusError(null);
    if (!robotId) return;
    void refreshCatalog();
    void refreshLog();
    const id = setInterval(() => void refreshLog(), LOG_POLL_MS);
    return () => clearInterval(id);
  }, [robotId, refreshCatalog, refreshLog]);

  const dryRun = useCallback(
    async (actionId: string, closure?: number) => {
      const t = target();
      if (t) await requestDryRun(t, view, actionId, closure);
    },
    [target, view],
  );

  const simulate = useCallback(
    async (actionId: string) => {
      const t = target();
      if (t) await requestSimulation(t, view, actionId);
    },
    [target, view],
  );

  const execute = useCallback(
    async (actionId: string) => {
      const t = target();
      if (t) await requestExecution(t, view, actionId);
    },
    [target, view],
  );

  const identity = validateRobotIdentity(activeId, rawCatalog ? rawCatalog.robot_id : undefined);
  const catalog = scopedToActiveRobot(activeId, rawCatalog);
  const log = rawLog.filter((r) => validateRobotIdentity(activeId, r.robot_id).state === "MATCH");
  const last = scopedToActiveRobot(activeId, rawLast);
  const status = scopedToActiveRobot(activeId, rawStatus);
  const shownCatalogError = catalogError ?? (rawCatalog && identity.reason ? identity.reason : null);

  return { catalog, catalogError: shownCatalogError, loading, refreshCatalog, log, last, status, statusError, pending, requestError, dryRun, simulate, execute };
}

export type Motions = ReturnType<typeof useMotions>;
