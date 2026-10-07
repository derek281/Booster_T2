import { Panel } from "@/components/Panel";
import type { LocomotionLimits } from "@/types/api";

const limit = (value: number, unit: string) => (value > 0 ? `±${value.toFixed(2)} ${unit}` : "Not supported");

/**
 * Speed limits of the active robot's teleop path (backend configuration).
 * Display only: keyboard requests are clamped to them in the browser and the
 * robot's teleop path re-validates; nothing here can widen them.
 */
export function LimitsPanel({ limits, watchdogMs }: { limits: LocomotionLimits; watchdogMs: number | null }) {
  const rows: [string, string][] = [
    ["Linear X (Forward / Backward)", limit(limits.vx_max, "m/s")],
    ["Linear Y (Left / Right)", limit(limits.vy_max, "m/s")],
    ["Angular Z (Yaw)", limit(limits.vyaw_max, "rad/s")],
    ["Command watchdog", watchdogMs === null ? "Not reported" : `${watchdogMs} ms`],
  ];
  return (
    <Panel title="Speed Limits" icon="speed" className="limits ta-limits">
      <dl className="limits__list" title="From the backend configuration; requests are clamped to these limits and re-validated by the robot">
        {rows.map(([k, v]) => (
          <div key={k}>
            <dt>{k}</dt>
            <dd className="mono">{v}</dd>
          </div>
        ))}
      </dl>
    </Panel>
  );
}
