import { useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import { Icon } from "@/components/Icon";
import { PageHeader } from "@/components/PageHeader";
import { BatteryPanel } from "@/components/sensors/BatteryPanel";
import { ImuPanel } from "@/components/sensors/ImuPanel";
import { JointStatesPanel } from "@/components/sensors/JointStatesPanel";
import { MicrophonePanel } from "@/components/sensors/MicrophonePanel";
import { NetworkComputePanel } from "@/components/sensors/NetworkComputePanel";
import { OtherSensorsPanel } from "@/components/sensors/OtherSensorsPanel";
import { SensorInventoryPanel } from "@/components/sensors/SensorInventoryPanel";
import { SensorSourcesPanel } from "@/components/sensors/SensorSourcesPanel";
import { SensorSummaryPanel } from "@/components/sensors/SensorSummaryPanel";
import { TemperaturePanel } from "@/components/sensors/TemperaturePanel";
import { useRobotSensors } from "@/hooks/useRobotSensors";
import { useRobotStore } from "@/stores/robotStore";
import { formatClock } from "@/utils/format";

type Layout = "grid" | "details";

/**
 * Read-only sensor data of the active robot in the common sensor model
 * (Stage 23, `/api/robots/{robot_id}/sensors`). Every group shows its own
 * state and freshness; groups without data say why (not reported, not
 * available, integration pending), never with sample values.
 */
export function SensorsPage() {
  const [layout, setLayout] = useState<Layout>("grid");
  const [autoRefresh, setAutoRefresh] = useState(true);
  const robot = useRobotStore((s) => s.active);
  const sensors = useRobotSensors(autoRefresh);
  const snap = sensors.snapshot;
  const details = layout === "details";

  return (
    <div className={`page sensors sensors--${layout}`}>
      <PageHeader
        title="Sensors"
        subtitle={`View sensor data and status from ${robot?.name ?? "the active robot"} (read-only)`}
        className="sensors__header"
        actionsClassName="sensors__tools"
        actions={
          <>
            <span className="sensors__tool-label">Layout:</span>
            <div className="segs" role="group" aria-label="Layout">
              {(["grid", "details"] as const).map((l) => (
                <button key={l} type="button" className={`seg ${layout === l ? "seg--on" : ""}`} aria-pressed={layout === l} onClick={() => setLayout(l)}>
                  {l === "grid" ? "Grid" : "Details"}
                </button>
              ))}
            </div>
            <button
              type="button"
              role="switch"
              aria-checked={autoRefresh}
              className={`switch ${autoRefresh ? "switch--on" : ""}`}
              onClick={() => setAutoRefresh((v) => !v)}
              title="Off: hold the values on screen (statuses show Paused)"
            >
              Auto Refresh:
              <span className="switch__track" aria-hidden>
                <span className="switch__thumb" />
              </span>
            </button>
            <button
              type="button"
              className="btn btn--accent"
              onClick={() => window.open(window.location.href, "_blank", "noopener")}
              title="Open this page in a new browser window"
            >
              <Icon name="external" size={16} /> Open in New Window
            </button>
          </>
        }
      />

      {sensors.paused && (
        <div className="sensors__paused" role="status">
          Auto refresh is off: values are held from {sensors.heldAt ? formatClock(new Date(sensors.heldAt)) : "—"} and are not live.
        </div>
      )}
      {sensors.frozen && (
        <div className="sensors__paused" role="status">
          {sensors.frozen}
        </div>
      )}

      {!snap ? (
        <EmptyState
          title={robot ? `No sensor data for ${robot.name}` : "No active robot"}
          description={sensors.missing ?? (sensors.paused ? "Auto refresh is off and nothing is held for this robot." : "Reading the robot's sensors…")}
        />
      ) : (
        <div className="sensors__grid">
          <SensorSummaryPanel snapshot={snap} sensors={sensors} />
          <SensorSourcesPanel snapshot={snap} sensors={sensors} />
          <JointStatesPanel group={snap.joints} sensors={sensors} expanded={details} />
          <ImuPanel group={snap.imu} sensors={sensors} />
          <BatteryPanel group={snap.battery} sensors={sensors} />
          <TemperaturePanel group={snap.temperatures} sensors={sensors} />
          <NetworkComputePanel network={snap.network} compute={snap.compute} sensors={sensors} />
          <OtherSensorsPanel snapshot={snap} sensors={sensors} />
          <MicrophonePanel />
          <SensorInventoryPanel groups={[snap.cameras, snap.depth, snap.lidar, snap.audio]} sensors={sensors} />
        </div>
      )}
    </div>
  );
}
