/**
 * Settings page state (Stage 31): the configuration schema, unsaved edits and
 * the last result. Global (not robot-scoped): robot sections are labelled with
 * their robot; the active selection changes nothing here.
 */
import { create } from "zustand";
import type { ConfigChangeResult, ConfigImportPreview, ConfigValue, ConfigView, RejectedValue } from "@/types/config";

export interface ConfigState {
  view: ConfigView | null;
  error: string | null;
  drafts: Record<string, ConfigValue>;
  result: ConfigChangeResult | null;
  rejected: RejectedValue[];
  saving: boolean;
  /** Stage 32: the import being previewed (its text is kept until applied or discarded). */
  importText: string | null;
  importName: string | null;
  preview: ConfigImportPreview | null;
}

export const useConfigStore = create<ConfigState>()(() => ({
  view: null,
  error: null,
  drafts: {},
  result: null,
  rejected: [],
  saving: false,
  importText: null,
  importName: null,
  preview: null,
}));
