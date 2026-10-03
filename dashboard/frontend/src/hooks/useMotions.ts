import { useCallback, useEffect, useState } from "react";
import { useActiveRobotId } from "@/hooks/useRobotIdentity";
import { api, ApiError } from "@/services/apiClient";
import type { MotionCatalog, MotionRequestRecord } from "@/types/motions";
import { scopedToActiveRobot, validateRobotIdentity } from "@/utils/robotIdentity";

const LOG_POLL_MS = 5000;

const describe = (err: unknown) => (err instanceof ApiError ? err.message : "Request failed");

/**
 * Motion catalog, dry-run requests and the request log (REST).
 * Everything is robot-scoped: data is shown only when its robot_id is the
 * active robot, and a robot switch clears it and refetches (Stage 05).
 */
export function useMotions() {
  const activeId = useActiveRobotId();
  const [rawCatalog, setCatalog] = useState<MotionCatalog | null>(null);
  const [catalogError, setCatalogError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [rawLog, setLog] = useState<MotionRequestRecord[]>([]);
  const [rawLast, setLast] = useState<MotionRequestRecord | null>(null);
  const [pending, setPending] = useState<string | null>(null);
  const [requestError, setRequestError] = useState<string | null>(null);

  const refreshCatalog = useCallback(async () => {
    setLoading(true);
    try {
      setCatalog(await api.motions.catalog());
      setCatalogError(null);
    } catch (err) {
      setCatalogError(describe(err));
    } finally {
      setLoading(false);
    }
  }, []);

  const refreshLog = useCallback(async () => {
    try {
      setLog(await api.motions.log());
    } catch {
      /* the log is secondary; catalog/request errors are surfaced */
    }
  }, []);

  useEffect(() => {
    // New active robot: forget the previous robot's catalog, log and result.
    setCatalog(null);
    setLog([]);
    setLast(null);
    setRequestError(null);
    void refreshCatalog();
    void refreshLog();
    const id = setInterval(() => void refreshLog(), LOG_POLL_MS);
    return () => clearInterval(id);
  }, [activeId, refreshCatalog, refreshLog]);

  const dryRun = useCallback(
    async (actionId: string, closure?: number) => {
      setPending(actionId);
      setRequestError(null);
      try {
        const record = await api.motions.request(actionId, "dry_run", closure);
        setLast(record);
        await refreshLog();
      } catch (err) {
        setRequestError(describe(err));
      } finally {
        setPending(null);
      }
    },
    [refreshLog],
  );

  const identity = validateRobotIdentity(activeId, rawCatalog ? rawCatalog.robot_id : undefined);
  const catalog = scopedToActiveRobot(activeId, rawCatalog);
  const log = rawLog.filter((r) => validateRobotIdentity(activeId, r.robot_id).state === "MATCH");
  const last = scopedToActiveRobot(activeId, rawLast);
  const shownCatalogError = catalogError ?? (rawCatalog && identity.reason ? identity.reason : null);

  return { catalog, catalogError: shownCatalogError, loading, refreshCatalog, log, last, pending, requestError, dryRun };
}

export type Motions = ReturnType<typeof useMotions>;
