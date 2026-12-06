import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { DeviceValues, SensorGroup } from "@/types/sensors";

const ICONS: Record<string, IconName> = { cameras: "camera", depth: "perception", lidar: "lidar", audio: "voice" };

/** One device as a line: "Head camera (color) · 1280×720 · 15 FPS", "Microphone · 16 kHz · 1 ch". */
function describe(d: Record<string, unknown>): string {
  const num = (k: string) => (typeof d[k] === "number" ? (d[k] as number) : null);
  const parts = [String(d.name ?? "device")];
  if (num("width") !== null && num("height") !== null) parts.push(`${num("width")}×${num("height")}`);
  if (num("fps") !== null) parts.push(`${Math.round(num("fps")!)} FPS`);
  if (num("sample_rate") !== null) parts.push(`${num("sample_rate")! / 1000} kHz`);
  if (num("channels") !== null) parts.push(`${num("channels")} ch`);
  if (typeof d.state === "string" && d.state !== "LIVE") parts.push(d.state.toLowerCase());
  return parts.join(" · ");
}

/**
 * Cameras, depth, LiDAR and audio: the streams the dashboard relays (resolution,
 * rate, state) or the hardware the robot's integration knows about. Images are
 * on Teleop / Perception and sound in the Microphone panel; none is shown here.
 */
export function SensorInventoryPanel({ groups, sensors }: { groups: SensorGroup<DeviceValues>[]; sensors: RobotSensorsView }) {
  return (
    <Panel title="Cameras, Depth, LiDAR & Audio" className="sa-inventory">
      <div className="table-wrap">
        <table className="data-table data-table--dense sensors__table">
          <thead>
            <tr>
              <th>Sensor</th>
              <th>Status</th>
              <th>Hardware</th>
              <th>Detail</th>
            </tr>
          </thead>
          <tbody>
            {groups.map((g) => {
              const h = sensors.health(g);
              const devices = g.values?.devices.length ? g.values.devices.map(describe) : g.devices;
              return (
                <tr key={g.key}>
                  <td>
                    <Icon name={ICONS[g.key] ?? "sensors"} size={14} /> {g.label}
                  </td>
                  <td>
                    <StatusDot state={null} tone={h.tone} label={h.label} />
                  </td>
                  <td>
                    {devices.length
                      ? devices.map((d) => (
                          <span key={d} className="sinv__device">
                            {d}
                          </span>
                        ))
                      : "—"}
                  </td>
                  <td className="muted">{h.detail}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </Panel>
  );
}
