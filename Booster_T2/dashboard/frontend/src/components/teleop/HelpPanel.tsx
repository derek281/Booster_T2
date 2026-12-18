import { Panel } from "@/components/Panel";
import { KEY_LEGEND, keyLabel, MOTION_KEY_CODES, MOTION_LABELS, type MotionKey } from "@/utils/keyboardTeleop";

const pair = (a: MotionKey, b: MotionKey) => ({
  keys: `${keyLabel(MOTION_KEY_CODES[a])} / ${keyLabel(MOTION_KEY_CODES[b])}`,
  action: `${MOTION_LABELS[a].caption} / ${MOTION_LABELS[b].caption.toLowerCase()}`,
});

/** All shortcuts, from the keyboard mapping. Always occupies its grid cell; H collapses the list. */
export function HelpPanel({ visible, turnWithAD = false }: { visible: boolean; turnWithAD?: boolean }) {
  const directions = turnWithAD
    ? [{ ...pair("left", "right"), action: "Turn left / turn right" }]
    : [pair("left", "right"), pair("rotateLeft", "rotateRight")];
  const shortcuts = [pair("forward", "backward"), ...directions, ...KEY_LEGEND];
  return (
    <Panel title="Help (Keyboard Shortcuts)" icon="help" className="help ta-help" meta={<span className="muted">H to {visible ? "hide" : "show"}</span>}>
      {!visible ? (
        <p className="help__hidden muted">Help hidden. Press H to show the shortcuts.</p>
      ) : (
        <dl className="help__list">
          {shortcuts.map(({ keys, action }) => (
            <div key={keys}>
              <dt className="mono">{keys}</dt>
              <dd>{action}</dd>
            </div>
          ))}
        </dl>
      )}
    </Panel>
  );
}
