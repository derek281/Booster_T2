import { useState } from "react";
import { Icon } from "@/components/Icon";
import { PageHeader } from "@/components/PageHeader";
import {
  AiCard,
  CameraCard,
  ManipulationCard,
  NavigationCard,
  NetworkCard,
  PerceptionCard,
  RobotConfigCard,
  SystemCard,
} from "@/components/settings/SettingsPanels";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { applyTheme, DEFAULT_THEME, loadTheme, type Theme } from "@/utils/theme";
import { useRobotConfig } from "@/hooks/useRobotIdentity";

const READ_ONLY =
  "Backend settings are read-only here: they come from DASHBOARD_* environment variables when the backend starts. " +
  "Speed limits and execution gates cannot be changed from the browser. Only the UI theme is saved (in this browser).";
const NO_PROFILES = "Settings profiles are not supported: backend settings come from environment variables";

/**
 * Effective dashboard configuration from /api/config (read-only by design),
 * laid out like the settings mockup. Unintegrated subsystems show their
 * settings as not configured instead of sample values.
 */
export function SettingsPage() {
  const cfg = useTelemetryStore((s) => s.config);
  // Robot-specific config cards only show the active robot's feed config (Stage 05).
  const robotCfg = useRobotConfig();
  const cfgError = useTelemetryStore((s) => s.configError);
  const [theme, setTheme] = useState<Theme>(loadTheme);

  const changeTheme = (t: Theme) => {
    applyTheme(t);
    setTheme(t);
  };

  const exportConfig = () => {
    const body = JSON.stringify({ exported_at: new Date().toISOString(), config: cfg, ui: { theme } }, null, 2);
    const url = URL.createObjectURL(new Blob([body], { type: "application/json" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = `booster-t2-dashboard-config-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="page settings">
      <PageHeader
        title="Settings"
        subtitle="Configure robot, sensors, AI models and system parameters"
        className="settings__header"
        actionsClassName="settings__tools"
        actions={
          <>
            <button type="button" className="btn btn--accent" disabled title={NO_PROFILES}>
              Load Profile ▾
            </button>
            <button type="button" className="btn" disabled title={NO_PROFILES}>
              Save Profile
            </button>
            <button type="button" className="btn" disabled title={NO_PROFILES}>
              <Icon name="arrow_right" size={14} /> Import
            </button>
            <button type="button" className="btn" onClick={exportConfig} disabled={!cfg} title="Download the current configuration as JSON">
              <Icon name="external" size={14} /> Export
            </button>
            <button type="button" className="btn settings__restore" onClick={() => changeTheme(DEFAULT_THEME)} title="Reset this browser's UI preferences (theme)">
              Restore Defaults
            </button>
          </>
        }
      />

      <p className="settings__note" role="note">
        <Icon name="info" size={16} /> {READ_ONLY}
      </p>
      {cfgError && (
        <p className="inline-error tone-error" role="alert">
          Configuration unavailable: {cfgError}
        </p>
      )}

      <div className="settings__grid">
        <RobotConfigCard cfg={robotCfg} />
        <CameraCard />
        <PerceptionCard />
        <NavigationCard cfg={robotCfg} />
        <ManipulationCard />
        <AiCard cfg={robotCfg} />
        <SystemCard cfg={cfg} theme={theme} onTheme={changeTheme} />
        <NetworkCard cfg={cfg} />
      </div>
    </div>
  );
}
