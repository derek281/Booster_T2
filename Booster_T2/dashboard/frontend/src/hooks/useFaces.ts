import { useCallback, useEffect, useState } from "react";
import { api } from "@/services/apiClient";
import { useFacesStore } from "@/stores/facesStore";
import type { KnownPeople } from "@/types/faces";

/** New people appear while Face Names runs; the list is re-read this often. */
export const FACES_POLL_MS = 2000;

export interface FacesView {
  data: KnownPeople | null;
  error: string | null;
  /** The action in flight ("rename:3", "merge:3", ...), null when idle. */
  busy: string | null;
  /** Why the last action failed, null otherwise. */
  actionError: string | null;
  rename: (personId: number, name: string) => Promise<boolean>;
  merge: (personId: number, into: number) => Promise<boolean>;
  deletePerson: (personId: number) => Promise<boolean>;
  deleteSample: (sampleId: number) => Promise<boolean>;
  setAutoSave: (on: boolean) => Promise<boolean>;
}

async function load(): Promise<void> {
  try {
    useFacesStore.setState({ data: await api.faces.list(), error: null });
  } catch (err) {
    useFacesStore.setState({ error: err instanceof Error ? err.message : String(err) });
  }
}

/** The known people, re-read every FACES_POLL_MS, and the actions of the Face Recognition tab. */
export function useFaces(): FacesView {
  const data = useFacesStore((s) => s.data);
  const error = useFacesStore((s) => s.error);
  const [busy, setBusy] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  useEffect(() => {
    void load();
    const timer = setInterval(() => void load(), FACES_POLL_MS);
    return () => clearInterval(timer);
  }, []);

  /** Runs one action, then re-reads the list; true when it succeeded. */
  const run = useCallback(async (key: string, action: () => Promise<unknown>) => {
    setBusy(key);
    setActionError(null);
    try {
      await action();
      await load();
      return true;
    } catch (err) {
      setActionError(err instanceof Error ? err.message : String(err));
      return false;
    } finally {
      setBusy(null);
    }
  }, []);

  return {
    data,
    error,
    busy,
    actionError,
    rename: (id, name) => run(`rename:${id}`, () => api.faces.rename(id, name)),
    merge: (id, into) => run(`merge:${id}`, () => api.faces.merge(id, into)),
    deletePerson: (id) => run(`delete:${id}`, () => api.faces.deletePerson(id)),
    deleteSample: (id) => run(`sample:${id}`, () => api.faces.deleteSample(id)),
    setAutoSave: (on) => run("auto_save", () => api.faces.setAutoSave(on)),
  };
}
