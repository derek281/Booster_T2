import { Panel } from "@/components/Panel";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";

const fmt = (v: number) => v.toFixed(2);

export function PresetsPanel({ teleop }: { teleop: KeyboardTeleop }) {
  return (
    <Panel title="Velocity Presets (Keyboard)" className="presets ta-presets">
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
              title={p.velocity ? `${p.label} preset (${p.key})` : "Custom preset: editable in Settings later"}
            >
              <strong>{p.label}</strong>
              <span className="mono">
                {p.velocity ? `${fmt(p.velocity.vx)} / ${fmt(p.velocity.vy)} / ${fmt(p.velocity.vyaw)}` : "Editable later"}
              </span>
              <small>({p.key})</small>
            </button>
          );
        })}
      </div>
      <p className="presets__note muted">Values: vx / vy / vyaw (m/s, m/s, rad/s) · Shift ×2, C ×0.5, always clamped to limits</p>
    </Panel>
  );
}
