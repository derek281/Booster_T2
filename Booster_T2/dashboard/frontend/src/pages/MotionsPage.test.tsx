/**
 * Motions page (Stage 15; console layout 2026-10-07): robot-neutral,
 * availability from the shared Stage 10/11 health store, sections from the
 * robot's own motion catalog, locomotion through the robot's teleop path.
 * Health bodies derive from the backend's real /api/health
 * (health_mock.json); the catalog and records are real backend captures.
 */
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { executeBlockReason } from "@/components/motions/ActionCard";
import { CatalogSection, LocomotionSection, motionSections } from "@/components/motions/MotionSections";
import type { KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
import type { Motions } from "@/hooks/useMotions";
import type { MotionsClient } from "@/services/apiClient";
import { requestExecution, type MotionsView } from "@/services/robotMotions";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { boosterRos, HEALTH, healthWith, refused, robotEntry } from "@/test/healthFixtures";
import catalogFixture from "@/test/fixtures/motion_catalog.json";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import unitreeCatalogFixture from "@/test/fixtures/motion_catalog_unitree.json";
import registered from "@/test/fixtures/robots.json";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import type { DashboardSnapshot, HealthResponse } from "@/types/api";
import type { MotionCatalog, MotionCategoryKey, MotionRequestRecord } from "@/types/motions";
import type { RobotDescriptor } from "@/types/robots";
import { buildPresets, initialTeleopState } from "@/utils/keyboardTeleop";
import { MotionsPage } from "./MotionsPage";

const catalog = catalogFixture as MotionCatalog;
const ROBOTS = registered as RobotDescriptor[];
const [booster, unitree] = [ROBOTS[0]!, ROBOTS[1]!];

function motions(overrides: Partial<Motions> = {}): Motions {
  return {
    catalog,
    catalogError: null,
    loading: false,
    refreshCatalog: async () => undefined,
    log: [],
    last: null,
    status: null,
    statusError: null,
    pending: null,
    requestError: null,
    dryRun: async () => undefined,
    simulate: async () => undefined,
    execute: async () => undefined,
    ...overrides,
  };
}

function page({ active = booster as RobotDescriptor | null, health = HEALTH as HealthResponse | null, healthError = null as string | null } = {}) {
  useRobotStore.setState({ robots: ROBOTS, active, status: active ? "ready" : "loading", error: null, pending: null, selectError: null });
  useHealthStore.setState({ health, receivedAt: health ? performance.now() : null, error: healthError });
  useTelemetryStore.setState({
    snapshot: mockSnapshot as DashboardSnapshot,
    snapshotReceivedAt: performance.now(),
    connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
  });
  return renderToString(
    <MemoryRouter>
      <MotionsPage />
    </MemoryRouter>,
  );
}

/** One catalog section rendered on its own (as the page draws it). */
function section(key: MotionCategoryKey, m = motions(), commandBlock: string | null = null, requestedId: string | null = null) {
  const s = motionSections(m.catalog!).find((x) => x.key === key)!;
  return renderToString(
    <CatalogSection n={2} section={s} catalog={m.catalog!} motions={m} model="T2" commandBlock={commandBlock} requestedId={requestedId} onExecute={() => undefined} />,
  );
}

function teleop(overrides: Partial<KeyboardTeleop> = {}): KeyboardTeleop {
  return {
    state: initialTeleopState,
    command: { command: { vx: 0, vy: 0, vyaw: 0 }, clamped: false, moving: false, factor: 1 },
    presets: buildPresets({ vx: 0.8, vy: 0.3, vyaw: 0.5 }),
    limits: { vx_max: 2, vy_max: 0.5, vyaw_max: 1 },
    blockReason: null,
    externalBlock: null,
    enabled: true,
    lastSentAt: null,
    lastError: null,
    stop: () => undefined,
    setPreset: () => undefined,
    toggleHelp: () => undefined,
    hold: () => undefined,
    ...overrides,
  };
}

/** The status tiles: the headline badge and one item's badge. */
const headline = (html: string) => /class="tavail__title">Robot Status<\/span><span class="badge[^"]*"[^>]*>([^<]*)</.exec(html)?.[1];
const item = (html: string, label: string) => new RegExp(`tavail__label">${label}</span><span class="badge[^"]*"[^>]*>([^<]*)<`).exec(html)?.[1];
const executeButtons = (html: string) => html.match(/<button[^>]*aria-label="Execute [^"]*"[^>]*>/g) ?? [];
const enabled = (buttons: string[]) => buttons.filter((b) => !b.includes("disabled"));
const ros = (runtime = {}) => healthWith("booster_t2", { booster_t2: boosterRos(runtime) });

describe("Motions page", () => {
  beforeEach(() => useHealthStore.setState({ health: null, receivedAt: null, error: null }));

  it("is a robot-neutral Motions page that names the active robot", () => {
    const html = page();
    expect(html).toMatch(/<h1 class="page-header__title page-header__title--icon">.*Motions<\/h1>/);
    expect(html).toContain("Control all supported motion-related actions of Booster T2 from its motion catalog.");
    expect(html).not.toContain("Booster T2 official SDK");
  });

  it("draws the console as numbered sections, with no tabs and no sub-sections", () => {
    const html = page();
    expect(headline(html)).toBe("AVAILABLE");
    expect(item(html, "Execution Permission")).toBe("READY");
    for (const text of ["STOP ROBOT", "Refresh Status", "Robot Model", "Robot Information", "1. Locomotion (Walking / Moving)", "Loading motion catalog…"]) {
      expect(html).toContain(text);
    }
    expect(html).not.toContain('role="tablist"');
  });

  it("leaves out what the console does not show", () => {
    const html = page();
    for (const removed of ["Show Only Available", "Search motions", "Execution Control", "Active Motion", "Action Log", "Front View", "Using Booster T2"]) {
      expect(html).not.toContain(removed);
    }
  });

  it("makes mock / dry-run and physical-disabled execution obvious", () => {
    const mock = page();
    expect(mock).toMatch(/source-badge tone-mock"[^>]*>MOCK</);
    expect(mock).toContain(">PHYSICAL DISABLED<");
    const dry = page({ health: ros() });
    expect(dry).toMatch(/source-badge tone-dryrun"[^>]*>DRY RUN</);
    expect(dry).toContain(">PHYSICAL DISABLED<");
  });

  it("shows commands disabled with the backend's reason", () => {
    const why = "Booster T2 is not the active robot; its commands are refused";
    const html = page({ health: ros({ commands_enabled: false, command_block_reason: why, command_permissions: refused(["movement", "stop", "software"], "commands_disabled", why) }) });
    expect(headline(html)).toBe("COMMANDS DISABLED");
    expect(item(html, "Execution Permission")).toBe("BLOCKED");
    expect(html).toContain(why);
  });

  it("follows the backend when it refuses software requests too (e.g. switching)", () => {
    const why = "motion request refused: the active robot is switching";
    const html = page({ health: ros({ commands_enabled: false, command_permissions: refused(["movement", "stop", "software"], "switching", why) }) });
    expect(headline(html)).toBe("COMMANDS DISABLED");
    expect(item(html, "Execution Permission")).toBe("BLOCKED");
    expect(html).toContain(why);
  });

  it("renders a robot whose motions are integration pending honestly: no catalog, no actions", () => {
    const pendingCaps = robotEntry("unitree_r1").capabilities.map((c) => (c.key === "motions" ? { ...c, support: "integration_pending" as const, available: false } : c));
    const html = page({ active: unitree, health: healthWith("unitree_r1", { unitree_r1: { capabilities: pendingCaps } }) });
    expect(headline(html)).toBe("INTEGRATION PENDING");
    expect(html).toContain("Motions are not available for Unitree R1");
    expect(html).toContain("No motion catalog or actions are shown and no request is made.");
    for (const absent of ["Robot Model", "Execute", "Locomotion", "Loading motion catalog"]) expect(html).not.toContain(absent);
    expect(html).not.toMatch(/<button/);
    expect(html).toContain(">PHYSICAL DISABLED<");
  });

  it("shows loading and error states instead of a blank page", () => {
    expect(page({ active: null, health: null })).toContain("Loading robots…");
    expect(page({ health: null })).toContain("Loading motions status…");
    const failed = page({ health: null, healthError: "Backend unreachable" });
    expect(failed).toContain("Motions status unavailable");
    expect(failed).not.toContain("Locomotion");
  });
});

describe("catalog sections", () => {
  it("are the robot's own categories in catalog order, minus manipulation, nothing invented", () => {
    expect(motionSections(catalog).map((s) => s.key)).toEqual(["posture", "builtin", "head", "trajectory"]);
    const html = ["posture", "builtin", "head", "trajectory"].map((k) => section(k as MotionCategoryKey)).join("");
    for (const title of ["Posture / Robot Mode", "Built-in Actions (T2 Supported)", "Head Control", "Custom Trained Trajectory (T2 Supported)"]) {
      expect(html).toContain(title);
    }
    for (const invented of ["Stand Narrow", "Relax Stand", "Crouch", "Balance Adjust", "Look Up"]) expect(html).not.toContain(invented);
  });

  it("are one flat row per category: the catalog's groups are not sub-sections", () => {
    const html = section("posture");
    for (const label of ["Prepare (Stand)", "Walking Mode", "Damping", "Get Up", "Get Up → Walking", "Lie Down"]) expect(html).toContain(label);
    for (const group of ["Robot Modes", "Transitions"]) expect(html).not.toContain(group);
  });

  it("show only supported actions (and trajectory steps awaiting an artifact)", () => {
    expect(section("posture")).not.toContain("Get Up → Soccer"); // unavailable
    const builtin = section("builtin");
    for (const hidden of ["Shoot", "Visual Kick", "Lion Dance"]) expect(builtin).not.toContain(hidden); // test later / unavailable
    const traj = section("trajectory");
    for (const shown of ["Load Trajectory", "Activate Trajectory", "Unload Trajectory", "Trajectory Status"]) expect(traj).toContain(shown);
    expect(traj).not.toContain("Record Trajectory");
  });

  it("follow another robot's catalog, with no Booster renders", () => {
    const other = motions({ catalog: unitreeCatalogFixture as MotionCatalog });
    expect(motionSections(other.catalog!).map((s) => s.label)).toEqual(["Posture", "Gestures"]);
    const html = section("gesture" as MotionCategoryKey, other);
    expect(html).toContain("Gestures");
    expect(html).not.toMatch(/acard__thumb"[^>]*><img/);
    for (const booster of ["Prepare (Stand)", "Charleston"]) expect(html).not.toContain(booster);
  });

  it("give every Booster card its pose render", () => {
    const html = section("builtin");
    expect(html.match(/<div class="acard__thumb"[^>]*><img/g)?.length).toBe(html.match(/<article/g)?.length);
  });

  it("put the disabled head-angle and trajectory boxes beside their sections", () => {
    const head = section("head");
    expect(head).toContain("Head Angle (deg)");
    const traj = section("trajectory");
    expect(traj).toContain("Trajectory Management");
    for (const html of [head, traj]) {
      expect(html).toContain("Not supported by the robot&#x27;s motion path yet");
      expect(html.match(/<(input|button)(?![^>]*aria-label="Execute)[^>]*>/g)?.every((el) => el.includes("disabled"))).toBe(true);
    }
  });
});

describe("Execute", () => {
  it("is offered exactly for actions the catalog approves for execution", () => {
    const html = section("posture");
    const offered = enabled(executeButtons(html)).map((b) => /aria-label="Execute ([^"]*)"/.exec(b)?.[1]);
    expect(offered).toEqual(["Prepare (Stand)", "Walking Mode", "Get Up", "Get Up → Walking"]);
  });

  it("explains a protected action instead of offering it", () => {
    const damping = catalog.actions.find((a) => a.id === "mode_damping")!;
    const html = section("posture");
    expect(html).toMatch(/aria-label="Execute Damping"[^>]*disabled|disabled[^>]*aria-label="Execute Damping"/);
    expect(html).toContain(`<p class="acard__why">${damping.mode_detail}</p>`);
  });

  it("is refused for parameter, unavailable and unapproved actions with the reason", () => {
    const grasp = catalog.actions.find((a) => a.param)!;
    expect(executeBlockReason(grasp, null, null)).toBe("Needs a closure value: use Custom Grasp on the Manipulation page");
    const gripper = catalog.actions.find((a) => a.id === "gripper_open_left")!;
    expect(executeBlockReason(gripper, null, null)).toBe(gripper.mode_detail);
    const load = catalog.actions.find((a) => a.id === "traj_load")!;
    expect(executeBlockReason(load, null, null)).toBe(load.availability_detail);
  });

  it("is disabled everywhere while the backend refuses motion requests, with its reason", () => {
    const html = section("posture", motions(), "command refused: booster_t2 is CONNECTING");
    expect(enabled(executeButtons(html))).toEqual([]);
    expect(html).toContain('<p class="acard__why">command refused: booster_t2 is CONNECTING</p>');
  });

  it("allows one motion at a time", () => {
    const wave = catalog.actions.find((a) => a.id === "wave_hand")!;
    expect(executeBlockReason(wave, null, "Handshake")).toBe("Handshake is running: one motion at a time");
  });

  it("labels hazards in text, not by colour only", () => {
    expect(section("posture")).toMatch(/role="img" aria-label="Hazard: Motors go limp/);
  });

  it("shows the backend's answer on the card that asked", () => {
    const refusedHtml = section("posture", motions({ requestError: "Physical execution disabled: hardware backend not configured" }), null, "mode_prepare");
    expect(refusedHtml).toContain('acard__result tone-error">Refused: Physical execution disabled: hardware backend not configured<');
    const record = { ...(dampingRecord as MotionRequestRecord), action_id: "mode_prepare" };
    const answered = section("posture", motions({ last: record }), null, "mode_prepare");
    expect(answered).toContain(`acard__result tone-warn">VALIDATED: ${record.message.replace(/'/g, "&#x27;")}<`);
    expect(section("posture", motions({ last: record }), null, null)).not.toContain("acard__result");
  });

  it("sends a physical request, which the backend's policy decides", async () => {
    const request = vi.fn(async () => dampingRecord as MotionRequestRecord);
    const client = { robotId: "booster_t2", request, log: async () => [], status: async () => null } as unknown as MotionsClient;
    const noop = () => undefined;
    const view: MotionsView = { catalog: noop, catalogError: noop, loading: noop, log: noop, last: noop, pending: noop, requestError: noop, status: noop, statusError: noop };
    await requestExecution({ client, isCurrent: () => true }, view, "wave_hand");
    expect(request).toHaveBeenCalledWith("wave_hand", "physical", undefined, expect.stringMatching(/^web-/));
  });

  it("offers no control that could enable physical execution or bypass the policy", () => {
    const html = page() + ["posture", "head", "trajectory"].map((k) => section(k as MotionCategoryKey)).join("");
    expect(html).not.toMatch(/type="checkbox"/);
    expect(html).not.toMatch(/<button[^>]*>[^<]*(Enable|Accept|Arm|Bypass)/i);
  });
});

describe("locomotion", () => {
  const loco = (t = teleop()) => renderToString(<LocomotionSection n={1} teleop={t} robotId="booster_t2" />);
  const holds = (html: string) => html.match(/<button[^>]*aria-label="Hold to move: [^"]*"[^>]*>/g) ?? [];

  it("draws the eight hold-to-move directions and Stop", () => {
    const html = loco();
    const labels = holds(html).map((b) => /Hold to move: ([^"]*)/.exec(b)?.[1]);
    expect(labels).toEqual(["Forward", "Backward", "Strafe Left", "Strafe Right", "Turn Left", "Turn Right", "Diagonal Forward Left", "Diagonal Forward Right"]);
    expect(html).toMatch(/>Stop<\/button>/);
    expect(html).toContain("Hold to move · Normal preset 0.80 m/s");
  });

  it("moves nothing without a teleop path, and says why when blocked", () => {
    expect(enabled(holds(loco(teleop({ enabled: false }))))).toEqual([]);
    const blocked = loco(teleop({ blockReason: "Backend link not live" }));
    expect(enabled(holds(blocked))).toEqual([]);
    expect(blocked).toContain("Backend link not live");
  });

  it("disables directions the robot's limits do not support", () => {
    const html = loco(teleop({ limits: { vx_max: 2, vy_max: 0, vyaw_max: 1 } }));
    const off = holds(html).filter((b) => b.includes("disabled")).map((b) => /Hold to move: ([^"]*)/.exec(b)?.[1]);
    expect(off).toEqual(["Strafe Left", "Strafe Right", "Diagonal Forward Left", "Diagonal Forward Right"]);
  });

  it("calls STOP a stop, never an emergency stop", () => {
    expect(loco()).not.toMatch(/E-STOP|Emergency/i);
    expect(page()).not.toMatch(/E-STOP|Emergency/i);
  });
});
