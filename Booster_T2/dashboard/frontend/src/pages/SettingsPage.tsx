import { useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { ChangesPanel, ConfigSectionPanel, PersistencePanel, ThemePanel } from "@/components/settings/ConfigPanels";
import { useConfigSchema } from "@/hooks/useConfigSchema";
import { loadConfig } from "@/services/configActions";
import { applyTheme, loadTheme, type Theme } from "@/utils/theme";

/**
 * Robot-neutral configuration (Stage 31, `/api/config/schema`): dashboard,
 * common policy, each robot's own settings, and protected runtime / safety
 * facts (read-only). Each field shows its value, where it comes from, whether
 * it can be changed and whether a change needs a restart.
 */
export function SettingsPage() {
  const config = useConfigSchema();
  const [theme, setTheme] = useState<Theme>(loadTheme);
  const changeTheme = (t: Theme) => {
    applyTheme(t);
    setTheme(t);
  };
  const view = config.view;
  return (
    <div className="page settings">
      <PageHeader
        title="Settings"
        subtitle="Dashboard, common policy and each robot's own configuration; protected runtime facts are read-only"
        actions={
          <button type="button" className="btn" onClick={() => void loadConfig()}>
            Reload
          </button>
        }
      />
      {!view ? (
        <EmptyState title="Configuration not loaded" description={config.error ?? "Reading configuration…"} />
      ) : (
        <div className="cfg__grid">
          <div className="cfg__side">
            <ChangesPanel revision={view.revision} drafts={config.drafts} saving={config.saving} result={config.result} error={config.error}>
              {view.issues.map((i) => (
                <p key={i.code} className={`cfg__intro tone-${i.severity === "error" ? "error" : "neutral"}`}>
                  {i.message}
                </p>
              ))}
            </ChangesPanel>
            <PersistencePanel persistence={view.persistence} preview={config.preview} importName={config.importName} saving={config.saving} />
            <ThemePanel theme={theme} onTheme={changeTheme} />
          </div>
          <div className="cfg__main">
            {view.sections.map((s) => (
              <ConfigSectionPanel key={s.domain} section={s} drafts={config.drafts} rejected={config.rejected} />
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
