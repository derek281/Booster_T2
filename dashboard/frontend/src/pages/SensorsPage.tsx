import { useState } from "react";
import { Icon } from "@/components/Icon";
import { BatteryPanel } from "@/components/sensors/BatteryPanel";
import { CamerasPanel } from "@/components/sensors/CamerasPanel";
import { ImuPanel } from "@/components/sensors/ImuPanel";
import { JointStatesPanel } from "@/components/sensors/JointStatesPanel";
import { OptionalSensorPanel } from "@/components/sensors/OptionalSensorPanel";
import { OtherSensorsPanel } from "@/components/sensors/OtherSensorsPanel";
import { RobotTopicsPanel } from "@/components/sensors/RobotTopicsPanel";
import { StereoCameraPanel } from "@/components/sensors/StereoCameraPanel";
import { TemperaturePanel } from "@/components/sensors/TemperaturePanel";
import { PageHeader } from "@/components/PageHeader";
import { useSensorView } from "@/hooks/useSensorView";
import { formatClock } from "@/utils/format";

type Layout = "grid" | "details";

/**
 * Read-only sensor data from the robot's own ROS 2 topics. Sensors without a
 * topic or stream are shown as N/A / not integrated, never with sample data.
 */
export function SensorsPage() {
  const [layout, setLayout] = useState<Layout>("grid");
  const [autoRefresh, setAutoRefresh] = useState(true);
  const sensors = useSensorView(autoRefresh);
  const details = layout === "details";

  return (
    <div className={`page sensors sensors--${layout}`}>
      <PageHeader
        title="Sensors"
        subtitle="View sensor data and status from Booster T2 (read-only)"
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

      <div className="sensors__grid">
        <StereoCameraPanel title="Head Stereo Camera" className="sa-head" />
        <StereoCameraPanel title="Abdominal / Waist Stereo Camera" className="sa-waist" />
        <ImuPanel sensors={sensors} />
        <JointStatesPanel sensors={sensors} expanded={details} />
        <BatteryPanel />
        <TemperaturePanel sensors={sensors} />
        <CamerasPanel />
        <OptionalSensorPanel title="LiDAR (If Equipped)" icon="lidar" sensor="LiDAR" className="sa-lidar" />
        <OptionalSensorPanel title="Microphone (If Equipped)" icon="voice" sensor="Microphone" className="sa-mic" />
        <OtherSensorsPanel sensors={sensors} />
        {details && <RobotTopicsPanel sensors={sensors} />}
      </div>
    </div>
  );
}
