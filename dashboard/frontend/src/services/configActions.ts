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

/** Stage 32: download the safe persisted settings as a JSON file. */
export async function exportConfig(): Promise<void> {
  try {
    const exported = await api.configExport();
    const url = URL.createObjectURL(new Blob([JSON.stringify(exported, null, 2)], { type: "application/json" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = `dashboard-config-r${exported.revision}.json`;
    a.click();
    URL.revokeObjectURL(url);
  } catch (err) {
    useConfigStore.setState({ error: message(err) });
  }
}

/** Read an import file and preview it. Nothing is applied. */
export async function previewImport(name: string, text: string): Promise<void> {
  try {
    const preview = await api.configImportPreview(text);
    useConfigStore.setState({ importText: text, importName: name, preview, error: null });
  } catch (err) {
    useConfigStore.setState({ importText: null, importName: name, preview: null, error: message(err) });
  }
}

export function discardImport(): void {
  useConfigStore.setState({ importText: null, importName: null, preview: null });
}

/** Apply the previewed import (explicit operator action) from the revision on screen. */
export async function applyImport(): Promise<void> {
  const { view, importText, preview } = useConfigStore.getState();
  if (!view || !importText || !preview?.can_apply) return;
  useConfigStore.setState({ saving: true });
  try {
    const result = await api.configImportApply(importText, view.revision);
    useConfigStore.setState({ view: result.view, result, importText: null, importName: null, preview: null, error: null });
  } catch (err) {
    useConfigStore.setState({ error: message(err) });
    if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig();
  } finally {
    useConfigStore.setState({ saving: false });
  }
}

export async function rollbackConfig(): Promise<void> {
  const { view } = useConfigStore.getState();
  if (!view) return;
  try {
    const result = await api.configRollback(view.revision);
    useConfigStore.setState({ view: result.view, result, error: null });
  } catch (err) {
    useConfigStore.setState({ error: message(err) });
  }
}

