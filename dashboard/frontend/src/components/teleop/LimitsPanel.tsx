import { Panel } from "@/components/Panel";
import type { LocomotionLimits } from "@/types/api";

export function LimitsPanel({ limits, watchdogMs }: { limits: LocomotionLimits; watchdogMs: number | null }) {
  const rows: [string, string][] = [
    ["Linear X (vx)", `±${limits.vx_max.toFixed(2)} m/s`],
    ["Linear Y (vy)", `±${limits.vy_max.toFixed(2)} m/s`],
    ["Yaw (vyaw)", `±${limits.vyaw_max.toFixed(2)} rad/s`],
    ["Watchdog", watchdogMs === null ? "—" : `${watchdogMs} ms`],
  ];
  return (
    <Panel title="Motion Limits (Development)" className="limits ta-limits">
      <dl className="limits__list">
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
