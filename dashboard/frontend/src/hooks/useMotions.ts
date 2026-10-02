import { useCallback, useEffect, useState } from "react";
import { api, ApiError } from "@/services/apiClient";
import type { MotionCatalog, MotionRequestRecord } from "@/types/motions";

const LOG_POLL_MS = 5000;

const describe = (err: unknown) => (err instanceof ApiError ? err.message : "Request failed");

/** Motion catalog, dry-run requests and the request log (REST). */
export function useMotions() {
  const [catalog, setCatalog] = useState<MotionCatalog | null>(null);
  const [catalogError, setCatalogError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [log, setLog] = useState<MotionRequestRecord[]>([]);
  const [last, setLast] = useState<MotionRequestRecord | null>(null);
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
    void refreshCatalog();
    void refreshLog();
    const id = setInterval(() => void refreshLog(), LOG_POLL_MS);
    return () => clearInterval(id);
  }, [refreshCatalog, refreshLog]);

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

  return { catalog, catalogError, loading, refreshCatalog, log, last, pending, requestError, dryRun };
}

export type Motions = ReturnType<typeof useMotions>;
