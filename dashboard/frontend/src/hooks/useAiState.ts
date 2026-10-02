import { useCallback, useEffect, useState } from "react";
import { api, ApiError } from "@/services/apiClient";
import type { AiState } from "@/types/ai";

const POLL_MS = 1000;

/** Robot AI conversation (read-only), polled from /api/ai/state. */
export function useAiState() {
  const [state, setState] = useState<AiState | null>(null);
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
    void refresh();
    const id = setInterval(() => void refresh(), POLL_MS);
    return () => clearInterval(id);
  }, [refresh]);

  return { state, error, fetchedAt };
}

export type AiView = ReturnType<typeof useAiState>;
