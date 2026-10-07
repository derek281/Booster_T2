import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotSensorsView } from "@/hooks/useRobotSensors";
import { SENSOR_GROUP_KEYS, type SensorOrigin, type SensorSnapshot, type SensorState } from "@/types/sensors";
import { SENSOR_STATE_LABEL } from "@/utils/sensorView";

const ORIGIN: Record<SensorOrigin, { label: string; tone: "ok" | "mock" | "info" | "neutral"; text: string }> = {
  ROBOT: { label: "ROBOT DATA", tone: "ok" as const, text: "Read from the robot's own interface" },
  DASHBOARD: { label: "DASHBOARD COMPUTER", tone: "info" as const, text: "Measured on the computer the dashboard runs on, not the robot" },
  MOCK: { label: "MOCK DATA", tone: "mock" as const, text: "Simulated by the dashboard's mock feed: not a robot" },
  NONE: { label: "NO SENSOR SOURCE", tone: "neutral" as const, text: "No sensor data reaches this backend for this robot" },
};

/** Robot / sensor availability: where the data comes from and every group's state at a glance. */
export function SensorSummaryPanel({ snapshot, sensors }: { snapshot: SensorSnapshot; sensors: RobotSensorsView }) {
  const origin = ORIGIN[snapshot.origin];
  const groups = SENSOR_GROUP_KEYS.map((key) => ({ group: snapshot[key], health: sensors.health(snapshot[key]) }));
  const counts = new Map<SensorState, number>();
  for (const { health } of groups) counts.set(health.state, (counts.get(health.state) ?? 0) + 1);
  return (
    <Panel
      title="Sensor Availability"
      className="sa-summary"
      bodyClassName="ssum"
      meta={
        <>
          <StatusBadge state={snapshot.origin} tone={origin.tone} label={origin.label} size="sm" title={origin.text} />
          {snapshot.capability === "test_later" && (
            <StatusBadge state="TEST_LATER" label="HARDWARE TEST LATER" size="sm" title="Implemented and tested without hardware; real robot observation pending" />
          )}
        </>
      }
    >
      <p className="ssum__detail muted">{snapshot.detail || origin.text}</p>
      <ul className="ssum__counts" aria-label="Sensor groups by state">
        {[...counts.entries()].map(([state, n]) => (
          <li key={state}>
            <strong className="mono">{n}</strong> {SENSOR_STATE_LABEL[state]}
          </li>
        ))}
      </ul>
      <ul className="ssum__groups">
        {groups.map(({ group, health }) => (
          <li key={group.key} title={health.detail}>
            <span className="ssum__name">{group.label}</span>
            <StatusDot state={null} tone={health.tone} label={health.label} />
          </li>
        ))}
      </ul>
    </Panel>
  );
}
