import { Link } from "react-router-dom";
import { ConnectionIndicator } from "@/components/ConnectionIndicator";
import { Icon } from "@/components/Icon";
import { StatePill } from "@/components/StatePill";
import { useLiveView } from "@/hooks/useLiveView";
import { useNow } from "@/hooks/useNow";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { appStateTone, robotModeTone, teleopTone } from "@/utils/status";
import { RobotIdentityArea } from "./RobotIdentityArea";

/**
 * Always-visible top bar, in four regions (Stage 03 shell):
 *   brand | active robot identity | global status | clock
 *
 * Global status shows each hop separately: Browser<->Backend (measured here),
 * Backend<->ROS 2 and ROS 2<->Robot (reported by the backend). When the
 * browser link is down, everything derived from the backend shows STALE
 * instead of its last value.
 */
export function TopStatusBar({ collapsed }: { collapsed: boolean }) {
  useNow(1000);
  const { snapshot, frozen } = useLiveView();
  const connection = useTelemetryStore((s) => s.connection);

  const stale = frozen !== null || snapshot === null;
  const pick = (value: string | undefined | null, label: string) =>
    stale
      ? {
          state: snapshot ? "STALE" : "UNKNOWN",
          detail: snapshot ? `Last known ${label}: ${value ?? "n/a"}` : "No telemetry yet",
        }
      : { state: value ?? "UNAVAILABLE", detail: "" };

  const robot = pick(snapshot?.connections.ros_robot.state, "robot link");
  const ros = pick(snapshot?.connections.backend_ros.state, "ROS link");
  const app = pick(snapshot?.robot.application_state, "application state");
  const exec = pick(snapshot?.robot.execution, "execution");
  const teleop = pick(snapshot?.teleop.state, "teleop state");
  const mode = pick(snapshot?.robot.robot_mode, "robot mode");

  const alerts = snapshot?.alerts ?? [];
  const warnings = alerts.filter((a) => a.severity === "WARN");
  const errors = alerts.filter((a) => a.severity === "ERROR" || a.severity === "CRITICAL");
  const alertTitle = (list: typeof alerts) => list.map((a) => `• ${a.message}`).join("\n") || "None";

  const socketDetail =
    connection.socket === "CONNECTED"
      ? "WebSocket telemetry live"
      : `${connection.lastError ?? "Connecting"}${connection.attempt ? ` · attempt ${connection.attempt}` : ""}`;

  const now = new Date();

  return (
    <header className={`topbar ${collapsed ? "topbar--collapsed" : ""}`}>
      <div className="topbar__brand">
        <span className="topbar__logo">
          <Icon name="robot" size={30} strokeWidth={1.5} />
        </span>
        <span className="topbar__brand-text">
          <strong>Control Center</strong>
          <span>Humanoid robots</span>
        </span>
      </div>

      <RobotIdentityArea />

      <section className="topbar__items" aria-label="Global status">
        <div className="topbar__group">
          {snapshot?.source === "MOCK" && (
            <span className="source-badge tone-mock" title="All robot data is simulated by the backend mock feed">
              MOCK
            </span>
          )}
          <ConnectionIndicator
            label="Robot"
            icon="robot"
            state={robot.state}
            detail={robot.detail || snapshot?.connections.ros_robot.detail}
          />
          <ConnectionIndicator
            label="ROS 2"
            icon="ros"
            state={ros.state}
            detail={ros.detail || snapshot?.connections.backend_ros.detail}
          />
          <ConnectionIndicator label="Backend" icon="backend" state={connection.socket} detail={socketDetail} />
        </div>

        <div className="topbar__group topbar__group--pills">
          <StatePill label="App State" state={app.state} tone={appStateTone(app.state)} detail={app.detail} />
          <StatePill label="Execution" state={exec.state} detail={exec.detail} />
          <StatePill label="Teleop" state={teleop.state} tone={teleopTone(teleop.state)} detail={teleop.detail} />
          <StatePill
            label="Mode"
            state={mode.state}
            tone={robotModeTone(mode.state)}
            detail={mode.detail || `Robot mode from ${snapshot?.robot_state.topics.find((t) => t.key === "robot_states")?.topic ?? "/robot_states"}`}
          />
        </div>

        <Link to="/logs" className="topbar__alerts" title={`Warnings:\n${alertTitle(warnings)}\n\nErrors:\n${alertTitle(errors)}`}>
          <span className={`topbar__alert ${warnings.length ? "tone-warn" : "tone-neutral"}`}>
            <Icon name="warning" size={16} /> <span className="mono">{warnings.length}</span> Warnings
          </span>
          <span className={`topbar__alert ${errors.length ? "tone-error" : "tone-neutral"}`}>
            <Icon name="error" size={16} /> <span className="mono">{errors.length}</span> Errors
          </span>
        </Link>
      </section>

      <div className="topbar__clock">
        <span className="topbar__date mono">{now.toLocaleDateString("sv-SE")}</span>
        <time className="topbar__time mono">{now.toLocaleTimeString(undefined, { hour12: false })}</time>
      </div>
    </header>
  );
}
