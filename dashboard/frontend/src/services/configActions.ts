/**
 * Settings actions (Stage 31), free of React. Edits are sent as one change from
 * the revision they were made on: all applied, or none (rejections are shown).
 * Only editable fields can be edited; protected runtime facts have no input.
 */
import { api, ApiError } from "@/services/apiClient";
import { useConfigStore } from "@/stores/configStore";
import type { ConfigValue, RejectedValue } from "@/types/config";

const message = (err: unknown) => (err instanceof ApiError ? err.message : "Configuration request failed");

export async function loadConfig(): Promise<void> {
  try {
    useConfigStore.setState({ view: await api.configSchema(), error: null });
  } catch (err) {
    useConfigStore.setState({ error: message(err) });
  }
}

export function setDraft(key: string, value: ConfigValue): void {
  useConfigStore.setState((s) => ({ drafts: { ...s.drafts, [key]: value } }));
}

export function discardDrafts(): void {
  useConfigStore.setState({ drafts: {}, rejected: [] });
}

export async function applyDrafts(): Promise<void> {
  const { view, drafts } = useConfigStore.getState();
  if (!view || Object.keys(drafts).length === 0) return;
  useConfigStore.setState({ saving: true });
  try {
    const result = await api.configChange(view.revision, drafts);
    useConfigStore.setState({ view: result.view, result, drafts: {}, rejected: [], error: null });
  } catch (err) {
    const rejected = (err instanceof ApiError ? (err.details?.rejected as RejectedValue[] | undefined) : undefined) ?? [];
    useConfigStore.setState({ error: message(err), rejected, result: null });
    if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig(); // show the newer revision; edits stay
  } finally {
    useConfigStore.setState({ saving: false });
  }
}
