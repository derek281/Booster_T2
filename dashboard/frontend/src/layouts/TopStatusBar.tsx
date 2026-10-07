import { useEffect, useRef } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";
import { PAGES, pageForPath, pageTitle } from "@/app/routes";
import { ConnectionIndicator } from "@/components/ConnectionIndicator";
import { Icon, type IconName } from "@/components/Icon";
import { StatePill } from "@/components/StatePill";
import { useRobotStop } from "@/hooks/useKeyboardTeleop";
import { useLiveView } from "@/hooks/useLiveView";
import { useNow } from "@/hooks/useNow";
import { healthStaleReason, robotHealth, useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { appStateTone, robotModeTone, teleopTone, titleLabel, toneFor } from "@/utils/status";
import { RobotIdentityArea } from "./RobotIdentityArea";

/** Icon per hop key reported by the robot's adapter; generic otherwise. */
const HOP_ICONS: Record<string, IconName> = { ros: "ros", robot: "robot", feed: "telemetry", runtime: "sdk", dds: "network" };

/**
 * Always-visible top bar (one row, 2026-10-07 console layout):
 *   page title | page tabs | robot status · active robot · status menu | STOP ROBOT
 *
 * Global status (Stage 11 rule): the backend plus the ACTIVE robot only,
 * from the shared health store. The pill is the active robot's one-word
 * status; the status menu (network icon) lists the hops its adapter reports
 * (Booster: ROS 2, Robot; Unitree: R1 runtime, DDS; mock: Mock feed), then
 * Browser<->Backend, measured here. Other registered robots never feed into
 * it. Health older than HEALTH_STALE_MS shows STALE instead of its last value.
 *
 * The pills (App State, Execution, Teleop, Mode) still come from the live
 * telemetry snapshot of the active robot (Booster-shaped until Stage 40).
 */
export function TopStatusBar() {
  useNow(1000);
  const { pathname } = useLocation();
  const page = pageForPath(pathname);
  const { snapshot, frozen } = useLiveView();
  const connection = useTelemetryStore((s) => s.connection);
  const config = useTelemetryStore((s) => s.config);
  const robotStop = useRobotStop();
  const menu = useRef<HTMLDetailsElement>(null);

  // The status menu closes on a click elsewhere, on Escape, and on navigation.
  useEffect(() => {
    const close = (e: Event) => {
      const el = menu.current;
      if (!el?.open) return;
      if (e instanceof KeyboardEvent ? e.key === "Escape" : !el.contains(e.target as Node)) el.open = false;
    };
    document.addEventListener("pointerdown", close);
    document.addEventListener("keydown", close);
    return () => {
      document.removeEventListener("pointerdown", close);
      document.removeEventListener("keydown", close);
    };
  }, []);
  useEffect(() => {
    if (menu.current) menu.current.open = false;
  }, [pathname]);

  const stale = frozen !== null || snapshot === null;
  const pick = (value: string | undefined | null, label: string) =>
    stale
      ? {
          state: snapshot ? "STALE" : "UNKNOWN",
          detail: snapshot ? `Last known ${label}: ${value ?? "n/a"}` : "No telemetry yet",
        }
      : { state: value ?? "UNAVAILABLE", detail: "" };

  const now = performance.now();
  const activeId = useRobotStore((s) => s.active?.id);
  const health = useHealthStore((s) => s.health);
  const healthAt = useHealthStore((s) => s.receivedAt);
  const healthError = useHealthStore((s) => s.error);
  const active = robotHealth(health, activeId);
  const healthStale = healthStaleReason(healthAt, now, healthError);
  const fromHealth = (state: string | undefined, detail: string) =>
    healthStale || !state
      ? { state: active ? "STALE" : "UNKNOWN", detail: healthStale ? `${healthStale}${active ? `. Last known: ${state}` : ""}` : "No status yet" }
      : { state, detail };
  const robot = fromHealth(active?.status, active ? `${active.name}: ${active.detail}` : "");

  const app = pick(snapshot?.robot.application_state, "application state");
  const exec = pick(snapshot?.robot.execution, "execution");
  const teleop = pick(snapshot?.teleop.state, "teleop state");
  const mode = pick(snapshot?.robot.robot_mode, "robot mode");

  // Warnings / errors: the active robot's structured issues (Stage 11).
  const issues = active?.issues ?? [];
  const warnings = issues.filter((a) => a.severity === "WARN");
  const errors = issues.filter((a) => a.severity === "ERROR" || a.severity === "CRITICAL");
  const alertTitle = (list: typeof issues) => list.map((a) => `• ${a.message}`).join("\n") || "None";

  const socketDetail =
    connection.socket === "CONNECTED"
      ? "WebSocket telemetry live"
      : `${connection.lastError ?? "Connecting"}${connection.attempt ? ` · attempt ${connection.attempt}` : ""}`;
  const socketTone = toneFor(connection.socket);
  const robotTone = toneFor(robot.state);

  const clock = new Date();

  return (
    <header className="topbar">
      <div className="topbar__brand" title="Humanoid robot Control Center">
        <span className="topbar__logo">
          <Icon name="robot" size={24} strokeWidth={1.6} />
        </span>
        <strong className="topbar__title">{page ? pageTitle(page) : "Control Center"}</strong>
      </div>

      <nav className="topnav" aria-label="Primary">
        <ul className="topnav__list">
          {PAGES.map((p) => (
            <li key={p.path}>
              <NavLink
                to={p.path}
                className={({ isActive }) => `topnav__link ${isActive ? "topnav__link--active" : ""}`}
                title={p.description}
              >
                {pageTitle(p)}
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>

      <div className="topbar__end">
        {active?.runtime.data_source === "MOCK" && (
          <span className="source-badge tone-mock" title="All robot data is simulated by the backend mock feed">
            MOCK
          </span>
        )}
        <span className={`topbar__pill tone-${robotTone}`} title={robot.detail ? `Robot: ${robot.detail}` : "Robot"}>
          <span className="topbar__pill-dot" aria-hidden />
          {titleLabel(robot.state)}
        </span>

        <RobotIdentityArea />

        <details ref={menu} className={`topbar__status tone-${socketTone}`}>
          <summary className="topbar__status-button" title={`Backend: ${socketDetail}`} aria-label="Connection status">
            <Icon name={connection.socket === "CONNECTED" ? "network" : "wifi_off"} size={21} />
            {warnings.length + errors.length > 0 && (
              <span className={`topbar__status-count ${errors.length ? "tone-error" : "tone-warn"}`}>{warnings.length + errors.length}</span>
            )}
          </summary>
          <div className="topbar__menu">
            <section className="topbar__items" aria-label="Global status">
              <div className="topbar__group">
                <ConnectionIndicator label="Robot" icon="robot" state={robot.state} detail={robot.detail} />
                {(active?.runtime.hops ?? []).map((hop) => {
                  const shown = fromHealth(hop.state, hop.detail);
                  return (
                    <ConnectionIndicator
                      key={hop.key}
                      label={hop.label}
                      icon={HOP_ICONS[hop.key] ?? "network"}
                      state={shown.state}
                      detail={shown.detail}
                    />
                  );
                })}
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
              <span className="topbar__version mono">{config ? `v${config.version} · ${config.mode}` : "backend —"}</span>
              <span className="topbar__date mono">{clock.toLocaleDateString("sv-SE")}</span>
              <time className="topbar__time mono">{clock.toLocaleTimeString(undefined, { hour12: false })}</time>
            </div>
          </div>
        </details>

        <button
          type="button"
          className="topbar__stop"
          disabled={!robotStop.available}
          onClick={robotStop.stop}
          title={robotStop.detail ?? "Send STOP to the active robot (same as the Space key on the Teleop page)"}
        >
          <Icon name="stop_robot" size={18} strokeWidth={2} />
          STOP ROBOT
        </button>
      </div>
    </header>
  );
}
