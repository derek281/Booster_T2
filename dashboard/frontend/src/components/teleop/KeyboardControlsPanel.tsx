import { Panel } from "@/components/Panel";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { KeyCap } from "./KeyCap";

export function KeyboardControlsPanel({ teleop }: { teleop: KeyboardTeleop }) {
  const { state, blockReason } = teleop;
  const m = state.motion;
  const off = blockReason !== null && !state.stopLatched;
  return (
    <Panel title="Keyboard Controls" className="kb ta-kb" bodyClassName="kb__body">
      <div className="kb__pad">
        <div className="kb__cell kb__w">
          <KeyCap label="W" caption="Forward (+X)" active={m.forward} disabled={off} />
        </div>
        <div className="kb__cell kb__a">
          <KeyCap label="A" caption="Left (+Y)" active={m.left} disabled={off} />
        </div>
        <div className="kb__cell kb__s">
          <KeyCap label="S" caption="Backward (−X)" active={m.backward} disabled={off} />
        </div>
        <div className="kb__cell kb__d">
          <KeyCap label="D" caption="Right (−Y)" active={m.right} disabled={off} />
        </div>
        <div className="kb__cell kb__q">
          <KeyCap label="Q" caption="Rotate Left" sub="(Yaw +)" active={m.rotateLeft} disabled={off} />
        </div>
        <div className="kb__cell kb__space">
          <KeyCap label="Space" caption="STOP (All Motion)" variant="stop" active={state.stopLatched} />
        </div>
        <div className="kb__cell kb__e">
          <KeyCap label="E" caption="Rotate Right" sub="(Yaw −)" active={m.rotateRight} disabled={off} />
        </div>
      </div>

      <ul className="kb__mods">
        <li>
          <KeyCap label="Shift" variant="small" active={state.fast} />
          <span>
            Fast Mode (2× speed)<small>Hold while moving · clamped to limits</small>
          </span>
        </li>
        <li>
          <KeyCap label="C" variant="small" active={state.slow} />
          <span>
            Slow Mode (0.5× speed)<small>Hold while moving · Ctrl is reserved by the browser</small>
          </span>
        </li>
        <li>
          <KeyCap label="Z" variant="small" active={state.deadman} />
          <span>
            Deadman<small>Hold to enable · release stops</small>
          </span>
        </li>
        <li>
          <KeyCap label="X" variant="small" active={state.executeRequested} />
          <span>
            Toggle Execute Request<small>Software only (dry run)</small>
          </span>
        </li>
        <li>
          <KeyCap label="R" variant="small" />
          <span>Reset Velocities<small>Back to Normal preset</small></span>
        </li>
        <li>
          <KeyCap label="H" variant="small" active={state.helpVisible} />
          <span>Show/Hide Help</span>
        </li>
        <li>
          <KeyCap label="Esc" variant="small" />
          <span>
            Emergency Stop<small>Same as Space</small>
          </span>
        </li>
      </ul>
    </Panel>
  );
}
