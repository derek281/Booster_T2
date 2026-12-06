import type { SystemHealth } from "@/types/api";
import { Icon, type IconName } from "./Icon";
import { StatusDot } from "./StatusDot";

const ICON: Record<string, IconName> = {
  robot: "robot",
  ros: "ros",
  backend: "backend",
  network: "network",
  sensors: "camera",
  perception: "perception",
  navigation: "navigation",
  ai: "ai",
};

export function SubsystemCard({ health, frozen }: { health: SystemHealth; frozen?: boolean }) {
  const state = frozen && health.key !== "backend" ? "STALE" : health.state;
  return (
    <div className="tile" title={health.detail}>
      <span className="tile__icon">
        <Icon name={ICON[health.key] ?? "telemetry"} size={26} strokeWidth={1.6} />
      </span>
      <span className="tile__body">
        <span className="tile__label">{health.label}</span>
        <StatusDot state={state} strong />
      </span>
    </div>
  );
}
