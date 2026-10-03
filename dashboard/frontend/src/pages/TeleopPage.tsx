import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { PageHeader } from "@/components/PageHeader";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { CommandPanel } from "@/components/teleop/CommandPanel";
import { HelpPanel } from "@/components/teleop/HelpPanel";
import { KeyboardActiveCard } from "@/components/teleop/KeyboardActiveCard";
import { KeyboardControlsPanel } from "@/components/teleop/KeyboardControlsPanel";
import { LimitsPanel } from "@/components/teleop/LimitsPanel";
import { PresetsPanel } from "@/components/teleop/PresetsPanel";
import { TeleopStatusPanel } from "@/components/teleop/TeleopStatusPanel";
import { useKeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useTelemetryStore } from "@/stores/telemetryStore";

/**
 * Keyboard-only teleoperation. The page sends high-level velocity requests to
 * the existing ROS teleop topics through the backend; the ROS teleop core
 * validates them and stays dry-run. No joint-level or actuator commands.
 */
export function TeleopPage() {
  const view = useLiveView();
  const teleop = useKeyboardTeleop();
  const config = useTelemetryStore((s) => s.config);
  const snap = view.snapshot;

  return (
    <div className="page teleop">
      <PageHeader
        title="Teleoperation (Keyboard Only)"
        stacked
        className="teleop__header"
        badges={
          <>
            <span className="mode-badge tone-ok">
              <Icon name="keyboard" size={16} /> KEYBOARD MODE
            </span>
            {snap?.source === "MOCK" && (
              <span className="source-badge tone-mock" title="Teleop core is simulated by the backend mock feed">
                MOCK
              </span>
            )}
          </>
        }
        subtitle={
          <>
            Control robot movement using keyboard keys (no mouse required). Requests are dry-run; the ROS teleop
            core decides.
          </>
        }
        actions={<KeyboardActiveCard teleop={teleop} />}
      />

      {/* One grid: every row shares a height and every column shares its edges. */}
      <div className="teleop__grid">
        <CameraPanel title="Head Stereo Camera (Color)" className="ta-head" />
        <CameraPanel title="Abdominal / Waist Stereo Camera (Color)" className="ta-waist" />
        <CommandPanel teleop={teleop} status={snap?.teleop ?? null} />
        <KeyboardControlsPanel teleop={teleop} />
        {snap ? (
          <TeleopStatusPanel snap={snap} view={view} lastSentAt={teleop.lastSentAt} />
        ) : (
          <div className="ta-status">
            <EmptyState tone="error" title="No teleop status" description="Waiting for telemetry from the backend." />
          </div>
        )}
        <PresetsPanel teleop={teleop} />
        <LimitsPanel limits={teleop.limits} watchdogMs={config?.teleop_watchdog_ms ?? null} />
        <HelpPanel visible={teleop.state.helpVisible} />
      </div>
    </div>
  );
}
