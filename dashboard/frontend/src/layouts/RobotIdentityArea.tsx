import { useTelemetryStore } from "@/stores/telemetryStore";

/**
 * Top-bar location for the active robot's identity, visible on every page.
 *
 * Stage 03: shows the robot the backend reports in /api/config (identity).
 * Stage 04 replaces the contents with the robot registry and RobotSelector;
 * the shell keeps this location and size.
 */
export function RobotIdentityArea() {
  const config = useTelemetryStore((s) => s.config);
  const name = config?.identity.robot_model;
  const variant = config?.identity.robot_variant;
  return (
    <div className="topbar__robot" aria-label="Active robot" title={name ? `Active robot: ${name}` : "Active robot unknown: backend configuration not loaded"}>
      <span className="topbar__robot-text">
        <span className="topbar__robot-label">Active robot</span>
        <strong className={`topbar__robot-name ${name ? "" : "topbar__robot-name--unknown"}`}>{name ?? "Unknown"}</strong>
        {variant && <span className="topbar__robot-variant">{variant}</span>}
      </span>
    </div>
  );
}
