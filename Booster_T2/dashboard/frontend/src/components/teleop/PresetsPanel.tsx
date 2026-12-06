import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { PresetId } from "@/utils/keyboardTeleop";

const fmt = (v: number) => v.toFixed(2);
const ICON: Record<PresetId, IconName> = { slow: "slow", normal: "locomotion", fast: "fast", custom: "settings" };

/** Keyboard velocity presets (F1–F4): the base speeds the movement keys request. */
export function PresetsPanel({ teleop }: { teleop: KeyboardTeleop }) {
  return (
    <Panel title="Velocity Presets (Keyboard)" icon="speed" className="presets ta-presets">
      <div className="presets__grid">
        {teleop.presets.map((p) => {
          const active = teleop.state.preset === p.id;
          return (
            <button
              key={p.id}
              type="button"
              className={`preset ${active ? "preset--active" : ""}`}
              disabled={!p.velocity}
              onClick={() => teleop.setPreset(p.id)}
              aria-pressed={active}
              title={
                p.velocity
                  ? `${p.label} preset (${p.key}): vx ${fmt(p.velocity.vx)} m/s · vy ${fmt(p.velocity.vy)} m/s · vyaw ${fmt(p.velocity.vyaw)} rad/s`
                  : "Custom preset: editable in Settings later"
              }
            >
              <span className="preset__name">{p.label}</span>
              <Icon name={ICON[p.id]} size={22} />
              <span className="preset__speed mono">{p.velocity ? `${fmt(p.velocity.vx)} m/s` : "Editable later"}</span>
              <small>{p.key}</small>
            </button>
          );
        })}
      </div>
    </Panel>
  );
}
