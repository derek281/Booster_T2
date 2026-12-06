import type { ReactNode } from "react";
import { Bot, Check, Database, LockKeyhole, Monitor, ShieldCheck, SlidersHorizontal } from "lucide-react";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { applyDrafts, applyImport, discardDrafts, discardImport, exportConfig, previewImport, rollbackConfig, setDraft } from "@/services/configActions";
import type { ConfigChangeResult, ConfigField, ConfigImportPreview, ConfigSection, ConfigValue, PersistenceInfo, RejectedValue } from "@/types/config";
import { EMPTY } from "@/utils/format";
import type { Theme } from "@/utils/theme";

const SOURCE_LABEL = { default: "default", environment: "environment", persisted: "configured", runtime: "runtime", code: "code" } as const;

const show = (v: ConfigValue, f: ConfigField) =>
  v === null || v === undefined || v === "" ? EMPTY : typeof v === "boolean" ? (v ? "yes" : "no") : `${v}${f.units ? ` ${f.units}` : ""}`;

function Editor({ field, draft }: { field: ConfigField; draft: ConfigValue | undefined }) {
  const value = draft !== undefined ? draft : (field.configured_value ?? field.effective_value);
  const label = `${field.label} (${field.key})`;
  if (field.type === "bool") {
    return <input type="checkbox" checked={Boolean(value)} onChange={(e) => setDraft(field.key, e.target.checked)} aria-label={label} />;
  }
  if (field.type === "enum") {
    return (
      <select value={String(value ?? "")} onChange={(e) => setDraft(field.key, e.target.value)} aria-label={label}>
        {(field.enum_values ?? []).map((v) => (
          <option key={v} value={v}>
            {v}
          </option>
        ))}
      </select>
    );
  }
  const numeric = field.type === "int" || field.type === "float";
  return (
    <input
      type={numeric ? "number" : "text"}
      step={field.type === "int" ? 1 : "any"}
      min={field.minimum ?? undefined}
      max={field.maximum ?? undefined}
      value={value === null || value === undefined ? "" : String(value)}
      onChange={(e) => setDraft(field.key, numeric ? (e.target.value === "" ? null : Number(e.target.value)) : e.target.value)}
      aria-label={label}
    />
  );
}

function FieldRow({ field, draft, rejected }: { field: ConfigField; draft: ConfigValue | undefined; rejected: RejectedValue | undefined }) {
  return (
    <tr className={rejected ? "cfg__row--rejected" : draft !== undefined ? "cfg__row--edited" : undefined}>
      <td data-label="Setting">
        <span className="cfg__label">{field.label}</span>
        <span className="mono muted cfg__key">{field.key}</span>
      </td>
      <td className="mono" data-label="Effective value">
        {show(field.effective_value, field)}
        {field.configured_value !== null && field.configured_value !== undefined && (
          <span className="muted cfg__configured">
            configured {show(field.configured_value, field)}
            {field.pending_restart ? " (after restart)" : field.source === "environment" ? " (environment wins)" : ""}
          </span>
        )}
      </td>
      <td data-label="Source">
        <StatusBadge state={field.source} label={SOURCE_LABEL[field.source]} size="sm" title={field.env ? `Environment variable: ${field.env}` : undefined} />
        {field.pending_restart && <StatusBadge state="PENDING" tone="warn" label="RESTART PENDING" size="sm" />}
      </td>
      <td data-label="Change">
        {field.editable ? (
          <span className="cfg__edit">
            <Editor field={field} draft={draft} />
            {field.restart_required && <span className="muted cfg__note">restart required</span>}
            {field.read_only_reason && <span className="muted cfg__note">{field.read_only_reason}</span>}
          </span>
        ) : (
          <span className="muted cfg__note" title={field.read_only_reason}>
            <LockKeyhole size={12} aria-hidden="true" />
            {field.domain === "protected" ? "" : `read-only: ${field.read_only_reason || "not editable"}`}
          </span>
        )}
        {rejected && (
          <span className="tone-error cfg__note">
            {rejected.reason}: {rejected.detail}
          </span>
        )}
      </td>
    </tr>
  );
}

/** One configuration domain; robot sections show only that robot's own fields. */
export function ConfigSectionPanel({ section, drafts, rejected }: { section: ConfigSection; drafts: Record<string, ConfigValue>; rejected: RejectedValue[] }) {
  const protectedSection = section.domain === "protected";
  const SectionIcon = protectedSection ? ShieldCheck : section.robot_id ? Bot : section.domain === "dashboard" ? Monitor : SlidersHorizontal;
  const description = protectedSection
    ? "Runtime and safety facts. They are not settings and cannot be changed or saved here."
    : section.robot_id ? "Connection, telemetry and control preferences for this robot."
    : section.domain === "dashboard" ? "Tune your workspace, telemetry and dashboard behavior."
    : "Shared policies across your robot workspace.";
  const meta = protectedSection ? (
    <StatusBadge state="READ_ONLY" label="READ-ONLY FACTS" size="sm" />
  ) : section.robot_id ? (
    <StatusBadge state="ROBOT" label={section.robot_id} size="sm" />
  ) : <span className="cfg__section-count">{section.fields.length} settings</span>;
  return (
    <Panel title={section.label} className={`cfg-section cfg-${section.domain}`} meta={meta}>
      <div className="cfg__section-intro"><span className="cfg__section-icon"><SectionIcon size={20} aria-hidden="true" /></span><p className="muted cfg__intro">{description}</p></div>
      <div className="table-wrap">
        <table className="data-table data-table--dense cfg__table">
          <thead>
            <tr>
              <th>Setting</th>
              <th>Value</th>
              <th>Source</th>
              <th>{protectedSection ? "" : "Change"}</th>
            </tr>
          </thead>
          <tbody>
            {section.fields.map((f) => (
              <FieldRow key={f.key} field={f} draft={drafts[f.key]} rejected={rejected.find((r) => r.key === f.key)} />
            ))}
          </tbody>
        </table>
      </div>
    </Panel>
  );
}

function Line({ label, keys }: { label: string; keys: string[] }) {
  return keys.length ? (
    <li>
      {label}: <span className="mono">{keys.join(", ")}</span>
    </li>
  ) : null;
}

/** Unsaved edits, apply / discard, and the last result (applied, pending restart, environment override, refusals). */
export function ChangesPanel({
  revision,
  drafts,
  saving,
  result,
  error,
  children,
}: {
  revision: number;
  drafts: Record<string, ConfigValue>;
  saving: boolean;
  result: ConfigChangeResult | null;
  error: string | null;
  children?: ReactNode;
}) {
  const count = Object.keys(drafts).length;
  return (
    <Panel title="Changes" className="cfg-changes">
      <div className={`cfg__save-state ${count ? "cfg__save-state--pending" : ""}`} role="status">
        <span className="cfg__section-icon">{count ? <SlidersHorizontal size={20} aria-hidden="true" /> : <Check size={20} aria-hidden="true" />}</span>
        <div><strong>{count ? `${count} pending ${count === 1 ? "change" : "changes"}` : "All changes saved"}</strong><span className="muted">{count ? "Ready to apply when you are" : "Your configuration is up to date"}</span></div>
      </div>
      <p className="muted cfg__intro">
        Revision <span className="mono">{revision}</span>. {count ? `${count} unsaved change(s).` : "No unsaved changes."}
      </p>
      <div className="cfg__actions">
        <button type="button" className="mbtn mbtn--accent" disabled={!count || saving} onClick={() => void applyDrafts()}>
          Apply changes
        </button>
        <button type="button" className="mbtn" disabled={!count || saving} onClick={discardDrafts}>
          Discard
        </button>
      </div>
      {error && (
        <p className="inline-error tone-error" role="alert">
          {error}
        </p>
      )}
      {result && (
        <ul className="cfg__result">
          <Line label="Applied now" keys={result.applied} />
          <Line label="After restart" keys={result.pending_restart} />
          <Line label="Kept by the environment" keys={result.environment_overridden} />
        </ul>
      )}
      {children}
    </Panel>
  );
}

/** Browser-local preference (this browser only, not backend configuration). */
export function ThemePanel({ theme, onTheme }: { theme: Theme; onTheme: (t: Theme) => void }) {
  return (
    <Panel title="This Browser" className="cfg-browser">
      <div className="cfg__section-intro"><span className="cfg__section-icon"><Monitor size={20} aria-hidden="true" /></span><p className="muted cfg__intro">Make this workspace feel like yours.</p></div>
      <label className="cfg__edit">
        Theme
        <select className="select" value={theme} onChange={(e) => onTheme(e.target.value as Theme)} aria-label="UI theme">
          <option value="dark">Dark</option>
          <option value="light">Light</option>
        </select>
      </label>
      <p className="muted cfg__intro">Saved in this browser only (with the sidebar state); not part of the backend configuration.</p>
    </Panel>
  );
}

const fmt = (v: ConfigValue) => (v === null || v === undefined || v === "" ? EMPTY : String(v));

/**
 * Stage 32: export the safe persisted settings, import a file (preview first,
 * then an explicit apply), roll back to the previous persisted configuration.
 */
export function PersistencePanel({
  persistence,
  preview,
  importName,
  saving,
}: {
  persistence: PersistenceInfo;
  preview: ConfigImportPreview | null;
  importName: string | null;
  saving: boolean;
}) {
  const enabled = persistence.enabled;
  return (
    <Panel title="Saved Configuration" className="cfg-persist">
      <div className="cfg__section-intro"><span className="cfg__section-icon"><Database size={20} aria-hidden="true" /></span><p className="muted cfg__intro">Back up, restore or transfer your settings.</p></div>
      <p className="muted cfg__intro">
        {persistence.detail}
        {persistence.location && <span className="mono"> ({persistence.location})</span>}
      </p>
      <div className="cfg__actions">
        <button type="button" className="mbtn" onClick={() => void exportConfig()}>
          Export
        </button>
        <button type="button" className="mbtn" disabled={!enabled || saving} onClick={() => void rollbackConfig()} title="Restore the previous saved configuration">
          Roll back
        </button>
      </div>
      <label className="cfg__edit">
        Import (preview first; nothing is applied until you confirm)
        <input
          type="file"
          accept=".json,application/json"
          disabled={!enabled}
          aria-label="Configuration file"
          onChange={(e) => {
            const file = e.target.files?.[0];
            if (file) void file.text().then((text) => previewImport(file.name, text));
          }}
        />
      </label>
      {preview && (
        <div className="cfg__preview" role="region" aria-label="Import preview">
          <p className="cfg__intro">
            Preview of <span className="mono">{importName}</span>
            {preview.migrated_from !== null && ` (schema ${preview.migrated_from} migrated)`}: {preview.changes.length} change(s),{" "}
            {preview.unchanged.length} unchanged, {preview.rejected.length} refused.
          </p>
          {preview.changes.length > 0 && (
            <ul className="cfg__result">
              {preview.changes.map((c) => (
                <li key={c.key}>
                  <span className="mono">{c.key}</span>: {fmt(c.current)} → {fmt(c.new)}
                  {c.restart_required && " (after restart)"}
                  {c.environment_overridden && " (the environment keeps its value)"}
                </li>
              ))}
            </ul>
          )}
          {preview.rejected.length > 0 && (
            <ul className="cfg__result tone-error">
              {preview.rejected.map((r) => (
                <li key={r.key}>
                  <span className="mono">{r.key}</span>: {r.reason} ({r.detail})
                </li>
              ))}
            </ul>
          )}
          <div className="cfg__actions">
            <button type="button" className="mbtn mbtn--accent" disabled={!preview.can_apply || saving} onClick={() => void applyImport()}>
              Apply import
            </button>
            <button type="button" className="mbtn" onClick={discardImport}>
              Discard import
            </button>
          </div>
          {!preview.can_apply && <p className="muted cfg__intro">This file cannot be applied: it contains refused values (all or nothing).</p>}
        </div>
      )}
    </Panel>
  );
}
