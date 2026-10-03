import { Icon, type IconName } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import type { DeviceValues, SensorGroup } from "@/types/sensors";

const ICONS: Record<string, IconName> = { cameras: "camera", depth: "perception", lidar: "lidar", audio: "voice" };

/**
 * Cameras, depth, LiDAR and audio: whether the robot reports them, with the
 * hardware its integration knows about. Streams belong to Perception; no
 * frame or sample data is shown here.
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
              const devices = g.values?.devices.length ? g.values.devices.map((d) => String(d.name ?? "device")) : g.devices;
              return (
                <tr key={g.key}>
                  <td>
                    <Icon name={ICONS[g.key] ?? "sensors"} size={14} /> {g.label}
                  </td>
                  <td>
                    <StatusDot state={null} tone={h.tone} label={h.label} />
                  </td>
                  <td>{devices.length ? devices.join(", ") : "—"}</td>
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
