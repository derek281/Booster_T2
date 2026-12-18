/**
 * Stage 13 Teleop page: robot-neutral operator UI from the shared Stage 10/11
 * health store plus the identity-gated snapshot. Health bodies derive from the
 * backend's real /api/health (health_mock.json); snapshots are real captures.
 */
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useCameraStore } from "@/stores/cameraStore";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { boosterRos, HEALTH, healthWith, refused, robotEntry } from "@/test/healthFixtures";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import registered from "@/test/fixtures/robots.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import type { DashboardSnapshot, HealthResponse, SocketState } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import { TeleopPage } from "./TeleopPage";

const ROBOTS = registered as RobotDescriptor[];
const booster = ROBOTS[0]!;
const unitree = ROBOTS[1]!;

interface Setup {
  active?: RobotDescriptor | null;
  health?: HealthResponse | null;
  healthError?: string | null;
  snapshot?: DashboardSnapshot | null;
  socket?: SocketState;
}

function load({ active = booster, health = HEALTH, healthError = null, snapshot = mockSnapshot as DashboardSnapshot, socket = "CONNECTED" }: Setup = {}) {
  useRobotStore.setState({ robots: ROBOTS, active, status: active ? "ready" : "loading", error: null, pending: null, selectError: null });
  useHealthStore.setState({ health, receivedAt: health ? performance.now() : null, error: healthError });
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() : null,
    connection: { socket, attempt: 0, nextRetryAt: null, lastError: null },
  });
  return renderToString(
    <MemoryRouter>
      <TeleopPage />
    </MemoryRouter>,
  );
}

/** The availability summary's headline badge text. */
// The header's keyboard card: tone, title, detail (the availability summary was removed 2026-10-04).
const card = (html: string) => {
  const m = /class="kbcard (tone-\w+)"[^>]*>.*?<strong>([^<]*)<\/strong><span>([^<]*)</.exec(html);
  return m ? { tone: m[1], title: m[2], detail: m[3] } : null;
};
const unescape = (text = "") => text.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&");

const ros = (runtime = {}, patch = {}) => healthWith("booster_t2", { booster_t2: boosterRos(runtime, patch) });
const CONNECTING_BLOCK = "command refused: booster_t2 is CONNECTING; only STOP is accepted";

describe("Teleop page (Stage 13)", () => {
  beforeEach(() => {
    useHealthStore.setState({ health: null, receivedAt: null, error: null });
    useCameraStore.setState({ snapshot: null, receivedAt: null, error: null });
  });

  it("is a robot-neutral Teleop page that names the active robot", () => {
    const html = load();
    // The visible title is the top bar's; the page keeps a heading for assistive tech.
    expect(html).toMatch(/<h1 class="visually-hidden">Teleoperation(<!-- -->)? of the active robot, Booster T2<\/h1>/);
    expect(html).not.toContain("Booster T2 Teleop");
    expect(html).not.toContain("ROS teleop core");
  });

  it("keeps the Booster control pad visible and waits for manual opt-in", () => {
    const html = load();
    expect(card(html)).toMatchObject({ tone: "tone-warn", title: "Keyboard control blocked" });
    expect(html).not.toContain("tavail");
    expect(html).not.toContain(">Attention<");
    expect(html).toContain("Keyboard control available");
    expect(html).toMatch(/<button[^>]*keycap--disabled[^>]*><kbd class="keycap__key">W</);
    for (const title of [
      "Current Command", "Command Presets", "Keyboard Controls", "Additional Cameras", "Robot Status",
      "Teleop Path Status", "Velocity Presets (Keyboard)", "Speed Limits", "Help (Keyboard Shortcuts)",
    ]) {
      expect(html).toContain(title);
    }
  });

  it("makes mock and dry-run execution obvious and never live", () => {
    const mock = load();
    expect(mock).toMatch(/source-badge tone-mock"[^>]*>MOCK</);
    expect(mock).toContain(">PHYSICAL DISABLED<");
    const dry = load({ health: ros(), snapshot: mockSnapshot as DashboardSnapshot });
    expect(dry).toMatch(/source-badge tone-dryrun"[^>]*>DRY RUN</);
    expect(dry).toContain(">PHYSICAL DISABLED<");
    expect(dry).not.toMatch(/source-badge tone-mock/);
  });

  it("shows commands disabled with the backend's reason and blocks the pad", () => {
    const html = load({ health: ros({ commands_enabled: false, command_block_reason: "Booster T2 is not the active robot; its commands are refused", command_permissions: refused(["movement", "stop", "software"], "commands_disabled", "Booster T2 is not the active robot; its commands are refused") }) });
    expect(card(html)).toMatchObject({ tone: "tone-warn", title: "Keyboard control blocked" });
    expect(unescape(card(html)?.detail)).toContain("Booster T2 is not the active robot; its commands are refused");
    expect(html).toContain("Keyboard control blocked");
    expect(html).toMatch(/aria-label="Keyboard Controls"[\s\S]*?>BLOCKED</);
    expect(html).toMatch(/<button type="button" class="cpreset "[^>]*disabled=""[^>]*>.*?Turn Left/);
    expect(html).toMatch(/keycap--disabled"[^>]*><kbd class="keycap__key">W</);
  });

  it("keeps the original Booster console visible with movement disabled when monitoring", () => {
    const capabilities = robotEntry("booster_t2").capabilities.map((capability) =>
      capability.key === "teleop" ? { ...capability, available: false, detail: "Monitoring profile" } : capability,
    );
    const html = load({ health: ros({ commands_enabled: false }, { capabilities }), snapshot: null });
    expect(html).toContain("Keyboard Controls");
    expect(html).toContain("Current Command");
    expect(html).toContain("Additional Cameras");
    expect(html).toMatch(/keycap--disabled"[^>]*><kbd class="keycap__key">W/);
    expect(html).toMatch(/keycap--stop[^"]*keycap--disabled/);
  });

  it("represents the Stage 10 connecting rule: STOP only, not worked around", () => {
    const html = load({ health: ros({ connection_state: "CONNECTING", commands_enabled: false, command_block_reason: CONNECTING_BLOCK, command_permissions: refused(["movement"], "connecting", CONNECTING_BLOCK) }) });
    expect(card(html)).toMatchObject({ tone: "tone-warn", title: "Keyboard control blocked" });
    expect(unescape(card(html)?.detail)).toContain(CONNECTING_BLOCK);
    expect(html).toMatch(/keycap--disabled"[^>]*><kbd class="keycap__key">W</);
    expect(html).not.toMatch(/keycap--stop[^"]*keycap--disabled/); // STOP stays available
  });

  it("shows stale and offline as their own states, offline not as error", () => {
    const stale = load({ health: ros({ connection_state: "STALE", commands_enabled: false, command_permissions: refused(["movement"], "telemetry_stale", "cmd_vel refused: booster_t2 is STALE") }, { status: "STALE", level: "DEGRADED" }) });
    expect(card(stale)).toMatchObject({ tone: "tone-warn", title: "Keyboard control blocked" });
    expect(card(stale)?.detail).toMatch(/STALE|stale/);
    const offline = load({ health: ros({ connection_state: "OFFLINE", commands_enabled: false, command_permissions: refused(["movement"], "robot_offline", "cmd_vel refused: booster_t2 is OFFLINE") }, { status: "OFFLINE", level: "UNKNOWN" }) });
    expect(card(offline)).toMatchObject({ tone: "tone-warn", title: "Keyboard control blocked" });
    expect(card(offline)?.detail).toMatch(/OFFLINE|offline/);
  });

  it("renders Unitree honestly: integration pending, no drive controls", () => {
    const html = load({ active: unitree, health: healthWith("unitree_r1"), snapshot: null });
    expect(card(html)).toMatchObject({ tone: "tone-neutral", title: "Keyboard control unavailable" });
    expect(html).toContain("Teleop is not available for Unitree R1");
    expect(html).toContain("No drive controls are shown and keyboard input sends nothing.");
    expect(html).toContain("Keyboard control unavailable");
    expect(html).toContain(">PHYSICAL DISABLED<");
  });

  it("never enables controls for Unitree, even with Booster data in the store", () => {
    const html = load({ active: unitree, health: healthWith("unitree_r1"), snapshot: mockSnapshot as DashboardSnapshot });
    expect(html).not.toContain("kb__pad");
    expect(html).not.toContain("Keyboard controls");
    expect(html).not.toContain("Current command");
    expect(html).not.toContain("SENDING");
    expect(html).not.toMatch(/<button/);
  });

  it("labels the control pad from the keyboard mapping", () => {
    const html = load();
    const pad = html.slice(html.indexOf('aria-label="Movement keys"'), html.indexOf('aria-label="Modifier keys"'));
    for (const [key, caption] of [["W", "Forward"], ["S", "Backward"], ["A", "Left"], ["D", "Right"]]) {
      expect(pad).toContain(`<kbd class="keycap__key">${key}</kbd><span class="keycap__caption">${caption}</span>`);
    }
    expect(pad).not.toMatch(/class="keycap__key">[QE]<\/kbd>/);
    expect(pad).toContain("STOP (all motion)");
  });

  it("marks an axis the robot's limits do not support", () => {
    const noLateral = { ...(mockSnapshot as DashboardSnapshot), limits: { vx_max: 1.5, vy_max: 0, vyaw_max: 1.0 } };
    const html = load({ snapshot: noLateral });
    expect(html).toContain("Linear Y (Left / Right)</dt><dd class=\"mono\">Not supported");
    expect(html).toMatch(/keycap--disabled"[^>]*><kbd class="keycap__key">A<\/kbd><span class="keycap__caption">Left<\/span><span class="keycap__sub">not supported/);
  });

  it("shows the deadman state (teleop path report and the Z key)", () => {
    const html = load();
    expect(html).toMatch(/Deadman<\/span>.*?OFF \(Z key\)/);
    expect(html).toMatch(/<kbd class="keycap__key">Z<\/kbd>/);
    expect(html).not.toMatch(/keycap--active"><kbd class="keycap__key">Z</);
  });

  it("calls STOP a stop, never an emergency stop", () => {
    const html = load();
    expect(html).not.toMatch(/E-STOP|Emergency/i);
    expect(html).toContain("STOP (all motion)");
  });

  it("shows the keyboard request and the reported command separately", () => {
    const html = load();
    expect(html).toContain("Requested by keyboard");
    expect(html.match(/0\.00(<!-- -->)? <small>/g)?.length).toBe(3);
    expect(html).toContain("vx 0.00 · vy 0.00 · vyaw 0.00"); // mock teleop path reported a command
    expect(html).toContain("Preset Normal · Mock · last sent never");
  });

  it("shows an explicit empty state when no command data exists", () => {
    const html = load({ health: ros(), snapshot: rosNoData as DashboardSnapshot });
    expect(html).toContain("No command data from the robot&#x27;s teleop path");
    expect(html).not.toContain("vx 0.00 · vy");
  });

  it("shows the speed limits from the backend configuration", () => {
    const html = load();
    expect(html).toContain("±2.00 m/s");
    expect(html).toContain("±0.50 m/s");
    expect(html).toContain("±1.00 rad/s");
  });

  it("draws no command fill while no key is held", () => {
    const fills = load().match(/cmd-axis__fill" style="[^"]*"/g) ?? [];
    expect(fills).toHaveLength(3);
    for (const f of fills) expect(f).toContain("left:50%;width:0%");
  });

  it("never shows a fake camera feed", () => {
    const html = load();
    expect(html).toContain("Head stereo camera (color)");
    expect(html).toContain("Abdominal / waist stereo camera (depth)");
    expect(html).toContain("NO SOURCE");
    expect(html).toContain("No camera stream in the dashboard yet");
    expect(html).not.toMatch(/cam__badge[^>]*>[^<]*<span[^>]*><\/span> LIVE/);
  });

  it("shows each discovered camera with a Color / Depth switch", () => {
    const base = "/api/robots/booster_t2/cameras";
    const stream = (camera: string, position: string, kind: string, media: "COMPRESSED" | "RAW") => ({
      key: `${camera}_${kind}`, label: `${camera} camera (${kind})`, kind, topic: `/camera/${camera}/${kind}`,
      camera, camera_label: `${camera[0]!.toUpperCase()}${camera.slice(1)} camera`, position,
      state: "LIVE" as const, detail: "live", fps: 30, age_ms: 10,
      width: 640, height: 480, encoding: media === "RAW" ? "16uc1" : "jpeg", media,
      frame_url: `${base}/${camera}_${kind}/frame`, stream_url: media === "COMPRESSED" ? `${base}/${camera}_${kind}/stream.mjpg` : null,
    });
    useCameraStore.setState({
      snapshot: {
        robot_id: "booster_t2", available: true, detail: "4 of 4 camera streams live",
        // Server order is not relied on: the page groups by camera (head first) and shows colour first.
        cameras: [
          stream("waist", "waist", "depth", "RAW"), stream("head", "head", "depth", "RAW"),
          stream("waist", "waist", "color", "COMPRESSED"), stream("head", "head", "color", "COMPRESSED"),
        ],
      },
      receivedAt: performance.now(),
      error: null,
    });
    const html = load();
    const head = html.indexOf("Head camera");
    const waist = html.indexOf("Waist camera");
    expect(head).toBeGreaterThan(-1);
    expect(waist).toBeGreaterThan(head);
    expect(html).toContain(`src="${base}/head_color/stream.mjpg"`);
    expect(html).toContain(`src="${base}/waist_color/stream.mjpg"`);
    // The main view shows the first stream (head colour) and lists every stream in its menu ...
    expect(html).toMatch(/<option value="head_color" title="\/camera\/head\/color" selected="">Head camera \(Color\)<\/option>/);
    expect(html.match(/<option value="\w+_(color|depth)"/g)).toHaveLength(4);
    expect(html).toContain(">640×480<");
    expect(html).toContain(">30 FPS<");
    // ... and every stream is a thumbnail, the shown one marked.
    const thumbs = html.match(/class="cam-thumb[^"]*"[^>]*>[\s\S]*?cam-thumb__label">[^<]*/g) ?? [];
    expect(thumbs.map((t) => t.split(">").pop())).toEqual(["Head Color", "Head Depth", "Waist Color", "Waist Depth"]);
    expect(html.match(/cam-thumb--active/g)).toHaveLength(1);
    expect(html).not.toContain("NO SOURCE");
  });

  it("explains a missing stream instead of showing an image", () => {
    useCameraStore.setState({
      snapshot: { robot_id: "booster_t2", available: false, detail: "Mock mode: no camera images", cameras: [] },
      receivedAt: performance.now(),
      error: null,
    });
    const html = load();
    expect(html).toContain("NO SOURCE");
    expect(html).toContain("Mock mode: no camera images");
    expect(html).not.toContain("<img class=\"cam__image");
  });

  it("shows loading and error states instead of a blank page", () => {
    expect(load({ active: null, health: null })).toContain("Loading robots…");
    expect(load({ health: null })).toContain("Loading teleop status…");
    const failed = load({ health: null, healthError: "Backend unreachable" });
    expect(failed).toContain("Teleop status unavailable");
    expect(failed).toContain("Backend unreachable");
    expect(failed).toContain("kb__pad");
    expect(failed).toMatch(/<button[^>]*keycap--disabled[^>]*><kbd class="keycap__key">W</);
  });

  it("explains a blocked keyboard when the backend link is down", () => {
    expect(load({ socket: "RECONNECTING" })).toContain("Backend link not live");
  });
});
