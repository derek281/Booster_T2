import { useState, type ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { StatusDot } from "@/components/StatusDot";
import { ApiError, api } from "@/services/apiClient";
import type { DashboardConfig } from "@/types/api";
import { EMPTY } from "@/utils/format";
import { toneFor } from "@/utils/status";
import type { Theme } from "@/utils/theme";
import { useActiveRobotId } from "@/hooks/useRobotIdentity";
import { validateRobotIdentity } from "@/utils/robotIdentity";

const NO_STREAM = "Camera stream not integrated yet";
const NO_PIPELINE = "No perception / navigation / grasp pipeline integrated yet";
const NO_LLM = "No dashboard LLM / VLM integrated yet";
const ENV = "Set by an environment variable when the backend starts; read-only here";

/* ---- Field primitives ---------------------------------------------------- */

/** A real configured value (read-only). */
function Val({ children, title, mono = false }: { children: ReactNode; title?: string; mono?: boolean }) {
  return (
    <span className={`sval ${mono ? "mono" : ""}`} title={title}>
      {children}
    </span>
  );
}

/** Not configured / not integrated: muted, with the reason on hover. */
function Na({ title, text = "Not configured" }: { title: string; text?: string }) {
  return (
    <span className="sval sval--na" title={title}>
      {text}
    </span>
  );
}

/** Select-looking read-only value. */
function Sel({ value, title, na = false }: { value: string; title: string; na?: boolean }) {
  return (
    <span className={`sval sval--select ${na ? "sval--na" : ""}`} title={title} aria-disabled="true">
      <span>{value}</span>
      <span aria-hidden>▾</span>
    </span>
  );
}

/** Read-only switch showing a fact (on/off); never clickable. */
function Toggle({ on, title, label }: { on: boolean; title: string; label?: string }) {
  return (
    <span className={`stoggle ${on ? "stoggle--on" : ""}`} title={title} role="switch" aria-checked={on} aria-disabled="true">
      <span className="switch__track" aria-hidden>
        <span className="switch__thumb" />
      </span>
      {label ?? (on ? "ON" : "OFF")}
    </span>
  );
}

function Row({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="srow">
      <span className="srow__label">{label}</span>
      {children}
    </div>
  );
}

function Card({ title, icon, className = "", children }: { title: string; icon: IconName; className?: string; children: ReactNode }) {
  return (
    <section className={`panel scard ${className}`} aria-label={title}>
      <header className="scard__header">
        <Icon name={icon} size={22} />
        <h2 className="scard__title">{title}</h2>
      </header>
      <div className="scard__body">{children}</div>
    </section>
  );
}

const Sub = ({ children }: { children: ReactNode }) => <h3 className="scard__sub">{children}</h3>;

type Cfg = DashboardConfig | null;
const ms = (v: number | undefined) => (v == null ? EMPTY : `${v} ms`);

/* ---- Cards ----------------------------------------------------------------- */

/** Robot identity and the real execution / ROS facts, plus a live link check. */
export function RobotConfigCard({ cfg }: { cfg: Cfg }) {
  const [result, setResult] = useState<{ tone: string; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const activeId = useActiveRobotId();
  const test = async () => {
    setBusy(true);
    try {
      const s = await api.status();
      const identity = validateRobotIdentity(activeId, s.robot_id);
      if (identity.state !== "MATCH") {
        setResult({ tone: "warn", text: identity.reason ?? "Robot identity mismatch" });
        return;
      }
      const ros = s.connections.backend_ros;
      const robot = s.robot_state.link;
      setResult({
        tone: toneFor(robot.state),
        text: `Backend ↔ ROS: ${ros.state} (${ros.detail}) · ROS ↔ Robot: ${robot.state} (${robot.detail})`,
      });
    } catch (err) {
      setResult({ tone: "error", text: err instanceof ApiError ? err.message : "Backend unreachable" });
    } finally {
      setBusy(false);
    }
  };
  return (
    <Card title="Robot Configuration" icon="robot" className="sa-robot">
      <Row label="Robot Model">
        <Sel value={cfg ? `${cfg.identity.robot_model} (${cfg.identity.robot_variant})` : EMPTY} title="From the backend configuration" />
      </Row>
      <Row label="Control Mode">
        <Sel value="SDK (Built-in)" title="Booster built-in controllers only; the dashboard never uses LowCmd or joint control" />
      </Row>
      <Row label="Data Source">
        <Sel value={cfg ? (cfg.mode === "MOCK" ? `Mock (${cfg.mock_scenario ?? "demo"})` : "ROS 2") : EMPTY} title={`${ENV} (DASHBOARD_MOCK_MODE)`} />
      </Row>
      <Row label="Execution Mode">
        <Sel value="Dry Run" title={cfg?.execution.detail ?? "Physical execution is disabled"} />
      </Row>
      <Row label="ROS 2 Domain ID">
        <Val mono title={`${ENV} (ROS_DOMAIN_ID)`}>
          {cfg?.ros_domain_id ?? EMPTY}
        </Val>
      </Row>
      <Row label="Robot IP Address">
        <Na text="DDS discovery" title="The robot is found by ROS 2 / DDS discovery on the network; there is no fixed IP setting" />
      </Row>
      <Row label="Robot Time Sync">
        <Toggle on={false} label="N/A" title="Time sync is not managed by the dashboard" />
      </Row>
      <button type="button" className="mbtn scard__action" onClick={() => void test()} disabled={busy} title="Read the current backend ↔ ROS and ROS ↔ robot links">
        <Icon name="network" size={16} /> {busy ? "Testing…" : "Test Connection"}
      </button>
      {result && (
        <p className={`scard__result tone-${result.tone}`} role="status">
          {result.text}
        </p>
      )}
    </Card>
  );
}

function CameraBlock({ name, depth = false }: { name: string; depth?: boolean }) {
  return (
    <>
      <Sub>{name}</Sub>
      <Row label="Resolution">
        <Sel value={EMPTY} title={NO_STREAM} na />
      </Row>
      <Row label="Frame Rate (FPS)">
        <Sel value={EMPTY} title={NO_STREAM} na />
      </Row>
      {depth ? (
        <>
          <Row label="Depth Mode">
            <Sel value={EMPTY} title={NO_STREAM} na />
          </Row>
          <Row label="Depth Filter">
            <Sel value={EMPTY} title={NO_STREAM} na />
          </Row>
        </>
      ) : (
        <>
          <Row label="Exposure">
            <Sel value={EMPTY} title={NO_STREAM} na />
          </Row>
          <Row label="Color Format">
            <Sel value={EMPTY} title={NO_STREAM} na />
          </Row>
        </>
      )}
      <Toggle on={false} label="Enable Stream" title={NO_STREAM} />
    </>
  );
}

export function CameraCard() {
  return (
    <Card title="Camera Settings" icon="camera" className="sa-camera">
      <CameraBlock name="Head Camera (Perception)" />
      <CameraBlock name="Waist Camera (Depth)" depth />
    </Card>
  );
}

function ModelBlock({ label, threshold = true }: { label: string; threshold?: boolean }) {
  return (
    <>
      <Row label={label}>
        <Sel value="Not configured" title={NO_PIPELINE} na />
      </Row>
      {threshold && (
        <Row label="Confidence Threshold">
          <input type="range" className="range" min={0} max={1} step={0.05} defaultValue={0} disabled aria-label={`${label} confidence threshold`} title={NO_PIPELINE} />
        </Row>
      )}
    </>
  );
}

export function PerceptionCard() {
  return (
    <Card title="Perception Settings" icon="perception" className="sa-perception">
      <Sub>Detection Models</Sub>
      <ModelBlock label="Object Detection (YOLO)" />
      <Row label="Face Recognition">
        <Toggle on={false} label="Disabled" title={NO_PIPELINE} />
      </Row>
      <ModelBlock label="Face Model" />
      <Row label="Pose Estimation">
        <Toggle on={false} label="Disabled" title={NO_PIPELINE} />
      </Row>
      <ModelBlock label="Pose Model" />
      <Sub>Merged Stream Output</Sub>
      <Row label="Show Detections">
        <Toggle on={false} title={NO_PIPELINE} />
      </Row>
      <Row label="Draw Skeleton">
        <Toggle on={false} title={NO_PIPELINE} />
      </Row>
    </Card>
  );
}

export function NavigationCard({ cfg }: { cfg: Cfg }) {
  const l = cfg?.limits;
  const limitTitle = "Teleop core limit (kept in sync with the C++ validators); not editable from the browser";
  return (
    <Card title="Navigation Settings" icon="navigation" className="sa-nav">
      <Row label="Navigation Mode">
        <Sel value="Not available" title={NO_PIPELINE} na />
      </Row>
      <Row label="Planner">
        <Sel value="Not configured" title="Nav2 is installed with ROS 2 but not configured or launched by this project" na />
      </Row>
      <Row label="Localization">
        <Sel value="Odometry only" title={`From ${cfg?.robot_topics.odometer ?? "/odometer_state"}; no SLAM`} />
      </Row>
      <Row label="Max Linear Speed">
        <Val mono title={limitTitle}>
          {l ? `${l.vx_max.toFixed(2)} m/s` : EMPTY}
        </Val>
      </Row>
      <Row label="Max Lateral Speed">
        <Val mono title={limitTitle}>
          {l ? `${l.vy_max.toFixed(2)} m/s` : EMPTY}
        </Val>
      </Row>
      <Row label="Max Angular Speed">
        <Val mono title={limitTitle}>
          {l ? `${l.vyaw_max.toFixed(2)} rad/s` : EMPTY}
        </Val>
      </Row>
      <Row label="Goal Tolerance">
        <Na title={NO_PIPELINE} />
      </Row>
      <Sub>Teleop Core</Sub>
      <Row label="Watchdog">
        <Val mono title="Owned by the ROS teleop node (display only)">
          {ms(cfg?.teleop_watchdog_ms)}
        </Val>
      </Row>
      <Row label="Deadman Lease">
        <Val mono title="Backend releases a held deadman if the page stops refreshing it">
          {ms(cfg?.deadman_lease_ms)}
        </Val>
      </Row>
      <Sub>Obstacle Detection (Waist Depth)</Sub>
      <Row label="Min Distance">
        <Na title={NO_STREAM} />
      </Row>
      <Row label="Show Obstacles">
        <Toggle on={false} title={NO_STREAM} />
      </Row>
    </Card>
  );
}

export function ManipulationCard() {
  return (
    <Card title="Manipulation Settings" icon="manipulation" className="sa-manip">
      <Row label="Control Source">
        <Sel value="SDK (Built-in)" title="Booster SDK end-effector actions, dry-run only" />
      </Row>
      <Row label="End Effector">
        <Sel value="Not detected" title="Gripper / dexterous hand variant is configuration dependent and not reported to the dashboard" na />
      </Row>
      <Row label="Grasp Actions">
        <Val title="From the motion catalog (ControlDexterousHand / gripper actions)">Open · Close · Closure</Val>
      </Row>
      <Row label="Arm Control Mode">
        <Sel value="Not available" title="Arm Cartesian control is not supported on T2 (SDK 1.7.3); upper-body control excluded by policy" na />
      </Row>
      <Row label="Approach Offset">
        <Na title={NO_PIPELINE} />
      </Row>
      <button type="button" className="mbtn scard__action" disabled title="No arm calibration interface in the dashboard">
        <Icon name="manipulation" size={16} /> Calibrate Arms
      </button>
    </Card>
  );
}

export function AiCard({ cfg }: { cfg: Cfg }) {
  return (
    <Card title="AI Settings" icon="ai" className="sa-ai">
      <Row label="LLM Model">
        <Sel value="Not configured" title={NO_LLM} na />
      </Row>
      <Row label="VLM Model">
        <Sel value="Not configured" title={NO_LLM} na />
      </Row>
      <Row label="ASR / TTS">
        <Sel value="Robot on-board AI" title="Booster AI service on the robot; started on the robot, not from the dashboard" />
      </Row>
      <Row label="Subtitle Topic">
        <Val mono title={`${ENV} (DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC)`}>
          {cfg?.robot_topics.ai_subtitle ?? EMPTY}
        </Val>
      </Row>
      <Row label="Max Tokens">
        <Na title={NO_LLM} />
      </Row>
      <Row label="Enable Voice Interaction">
        <Toggle on={false} title="Starting the robot's AI chat needs an SDK interface the ROS bridge does not expose" />
      </Row>
      <Row label="Enable Vision Input">
        <Toggle on={false} title={NO_LLM} />
      </Row>
      <Row label="Enable Task Planning">
        <Toggle on={false} title={NO_LLM} />
      </Row>
    </Card>
  );
}

export function SystemCard({ cfg, theme, onTheme }: { cfg: Cfg; theme: Theme; onTheme: (t: Theme) => void }) {
  return (
    <Card title="System Settings" icon="settings" className="sa-system">
      <Row label="Dashboard Version">
        <Val mono>{cfg?.version ?? EMPTY}</Val>
      </Row>
      <Row label="Telemetry Rate">
        <Val mono title={`${ENV} (DASHBOARD_TELEMETRY_HZ)`}>
          {cfg ? `${cfg.telemetry_hz} Hz` : EMPTY}
        </Val>
      </Row>
      <Row label="Log Buffer">
        <Val mono title={`${ENV} (DASHBOARD_LOG_BUFFER)`}>
          {cfg ? `${cfg.log_buffer_size} entries` : EMPTY}
        </Val>
      </Row>
      <Row label="Robot Stale After">
        <Val mono title={`${ENV} (DASHBOARD_ROBOT_STALE_MS / DASHBOARD_ROBOT_STATES_STALE_MS)`}>
          {cfg ? `${cfg.stale_thresholds_ms.robot_state} / ${cfg.stale_thresholds_ms.robot_states} ms` : EMPTY}
        </Val>
      </Row>
      <Row label="Data Recording">
        <Toggle on={false} title="Recording / replay is not integrated yet" />
      </Row>
      <Row label="Language">
        <Sel value="English" title="Only English is available" />
      </Row>
      <Row label="UI Theme">
        <select className="select" value={theme} onChange={(e) => onTheme(e.target.value as Theme)} aria-label="UI theme" title="Saved in this browser">
          <option value="dark">Dark (Default)</option>
          <option value="light">Light</option>
        </select>
      </Row>
    </Card>
  );
}

export function NetworkCard({ cfg }: { cfg: Cfg }) {
  const n = cfg?.network;
  return (
    <Card title="Network & Device" icon="network" className="sa-network">
      <Row label="ROS 2 Middleware">
        <Sel value={n ? (n.rmw_implementation ?? "Default (Fast DDS)") : EMPTY} title="RMW_IMPLEMENTATION in the backend environment; unset = the Humble default" />
      </Row>
      <Row label="ROS 2 Domain ID">
        <Val mono title={`${ENV} (ROS_DOMAIN_ID)`}>
          {cfg?.ros_domain_id ?? EMPTY}
        </Val>
      </Row>
      <Row label="Backend Host">
        <Val mono title="The backend binds loopback only: reachable from this computer only, no CORS">
          {n?.host ?? EMPTY}
        </Val>
      </Row>
      <Row label="Backend / Web Port">
        <Val mono title={`The backend serves the UI and API on one port. ${ENV} (DASHBOARD_PORT)`}>
          {n?.port ?? EMPTY}
        </Val>
      </Row>
      <Row label="Access">
        {n ? (
          <StatusDot state={null} tone={n.local_only ? "ok" : "warn"} label={n.local_only ? "This computer only" : "Not loopback"} />
        ) : (
          <Val>{EMPTY}</Val>
        )}
      </Row>
      <Row label="LiDAR (If Equipped)">
        <Na title="No LiDAR configured" />
      </Row>
      <Row label="Microphone (If Equipped)">
        <Toggle on={false} label="N/A" title="Robot microphone is used by the on-board AI service only" />
      </Row>
      <Row label="Speaker (If Equipped)">
        <Toggle on={false} label="N/A" title="Robot speaker is used by the on-board AI service only" />
      </Row>
    </Card>
  );
}
