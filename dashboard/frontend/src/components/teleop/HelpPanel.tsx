import { Panel } from "@/components/Panel";

const SHORTCUTS: [string, string][] = [
  ["W / S", "Forward / Backward"],
  ["A / D", "Left / Right"],
  ["Q / E", "Rotate Left / Right"],
  ["Space", "Stop (All Motion)"],
  ["Shift", "Fast Mode (2×)"],
  ["C", "Slow Mode (0.5×)"],
  ["Z", "Deadman (hold)"],
  ["X", "Toggle Execute Request"],
  ["R", "Reset Velocities"],
  ["F1–F3", "Slow / Normal / Fast preset"],
  ["H", "Show/Hide Help"],
  ["Esc", "Emergency Stop"],
];

export function HelpPanel() {
  return (
    <Panel title="Help (Keyboard Shortcuts)" className="help">
      <dl className="help__list">
        {SHORTCUTS.map(([k, v]) => (
          <div key={k}>
            <dt className="mono">{k}</dt>
            <dd>{v}</dd>
          </div>
        ))}
      </dl>
    </Panel>
  );
}
