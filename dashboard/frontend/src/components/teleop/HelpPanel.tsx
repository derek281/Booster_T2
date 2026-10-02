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

/** Always occupies its grid cell so the layout never shifts; H collapses the list. */
export function HelpPanel({ visible }: { visible: boolean }) {
  return (
    <Panel title="Help (Keyboard Shortcuts)" className="help ta-help" meta={<span className="muted">H to {visible ? "hide" : "show"}</span>}>
      {!visible ? (
        <p className="help__hidden muted">Help hidden. Press H to show the shortcuts.</p>
      ) : (
      <dl className="help__list">
        {SHORTCUTS.map(([k, v]) => (
          <div key={k}>
            <dt className="mono">{k}</dt>
            <dd>{v}</dd>
          </div>
        ))}
      </dl>
      )}
    </Panel>
  );
}
