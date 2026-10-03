import { useCallback, useEffect, useState } from "react";
import { useActiveRobotId } from "@/hooks/useRobotIdentity";
import { api, ApiError } from "@/services/apiClient";
import type { AiState } from "@/types/ai";
import { validateRobotIdentity } from "@/utils/robotIdentity";

const POLL_MS = 1000;

/**
 * Robot AI conversation (read-only), polled from /api/ai/state. Shown only
 * when it belongs to the active robot; a robot switch clears it (Stage 05).
 */
export function useAiState() {
  const activeId = useActiveRobotId();
  const [raw, setState] = useState<AiState | null>(null);
  const [error, setError] = useState<string | null>(null);
  /** Browser time of the last successful poll. */
  const [fetchedAt, setFetchedAt] = useState<number | null>(null);

  const refresh = useCallback(async () => {
    try {
      setState(await api.ai.state());
      setFetchedAt(Date.now());
      setError(null);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Request failed");
    }
  }, []);

  useEffect(() => {
    setState(null);
    setFetchedAt(null);
    void refresh();
    const id = setInterval(() => void refresh(), POLL_MS);
    return () => clearInterval(id);
  }, [activeId, refresh]);

  const identity = validateRobotIdentity(activeId, raw ? raw.robot_id : undefined);
  const state = identity.state === "MATCH" ? raw : null;
  return { state, error: error ?? (raw ? identity.reason : null), fetchedAt: state ? fetchedAt : null };
}

export type AiView = ReturnType<typeof useAiState>;
