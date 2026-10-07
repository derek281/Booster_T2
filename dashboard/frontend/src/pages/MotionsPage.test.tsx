/**
 * Stage 15 Motions page: robot-neutral, availability from the shared Stage
 * 10/11 health store, catalog from the robot's own motion path. Health bodies
 * derive from the backend's real /api/health (health_mock.json); the catalog
 * and record are real backend captures.
 */
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { ActionLogPanel } from "@/components/motions/ActionLogPanel";
import { ActiveMotionPanel, ExecutionControlPanel, executeBlockReason } from "@/components/motions/ExecutionControlPanel";
import { MotionCatalogPanel } from "@/components/motions/MotionCatalogPanel";
import type { Motions } from "@/hooks/useMotions";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { boosterRos, HEALTH, healthWith, refused, robotEntry } from "@/test/healthFixtures";
import catalogFixture from "@/test/fixtures/motion_catalog.json";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import rejectedRecord from "@/test/fixtures/motion_record_rejected.json";
import statusFixture from "@/test/fixtures/motion_status.json";
import statusCompleted from "@/test/fixtures/motion_status_completed.json";
import statusRunning from "@/test/fixtures/motion_status_running.json";
import unitreeCatalogFixture from "@/test/fixtures/motion_catalog_unitree.json";
import unitreeStatusFixture from "@/test/fixtures/motion_status_unitree.json";
import registered from "@/test/fixtures/robots.json";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import type { DashboardSnapshot, HealthResponse } from "@/types/api";
import type { MotionCatalog, MotionCategoryKey, MotionRequestRecord, MotionStatus } from "@/types/motions";
import type { RobotDescriptor } from "@/types/robots";
import { MotionsPage } from "./MotionsPage";

/** Execution Control and Active Motion, the two panels that show the motion status. */
const execPanels = (m: Motions) => renderToString(<><ExecutionControlPanel motions={m} /><ActiveMotionPanel motions={m} /></>);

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

const renderCatalog = (tab: MotionCategoryKey | null, onlyAvailable: boolean, m = motions(), commandBlock: string | null = null) =>
  renderToString(<MotionCatalogPanel motions={m} tab={tab} onTab={() => undefined} onlyAvailable={onlyAvailable} commandBlock={commandBlock} />);

/** The availability summary's headline badge text. */
const headline = (html: string) => /class="tavail__title">Motions<\/span><span class="badge[^"]*"[^>]*>([^<]*)</.exec(html)?.[1];
const item = (html: string, label: string) => new RegExp(`tavail__label">${label}</span><span class="badge[^"]*"[^>]*>([^<]*)<`).exec(html)?.[1];
const buttons = (html: string) => (html.match(/<button[^>]*class="btn acard__btn[^"]*"[^>]*>/g) ?? []).filter((b) => b.includes('aria-label="Dry run'));
const simButtons = (html: string) => (html.match(/<button[^>]*class="btn acard__btn[^"]*"[^>]*>/g) ?? []).filter((b) => b.includes('aria-label="Simulate'));
const ros = (runtime = {}) => healthWith("booster_t2", { booster_t2: boosterRos(runtime) });

describe("Motions page (Stage 15)", () => {
  beforeEach(() => useHealthStore.setState({ health: null, receivedAt: null, error: null }));

  it("is a robot-neutral Motions page that names the active robot", () => {
    const html = page();
    expect(html).toContain('<h1 class="page-header__title">Motions</h1>');
    expect(html).toContain("motion catalog of the active robot, Booster T2");
    expect(html).toContain("Using Booster T2 built-in controllers");
    expect(html).not.toContain("Booster T2 official SDK");
  });

  it("shows Booster motions as available with its panels", () => {
    const html = page();
    expect(headline(html)).toBe("AVAILABLE");
    expect(item(html, "Execution Permission")).toBe("ACCEPTED");
    expect(html).toContain("Booster T2 accepts motion requests; dry runs and simulations are accepted; physical execution is disabled");
    for (const text of ["Show Only Available", "Refresh Catalog", "Robot Model", "Robot Information", "STOP ROBOT", "Front View", "Side View", "Back View",
      "Execution Control", "Execution Mode", "Active Motion", "Stop Action", "Action Log", "Loading motion catalog…"]) {
      expect(html).toContain(text);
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
    const html = page({ health: ros({ commands_enabled: false, command_block_reason: "Booster T2 is not the active robot; its commands are refused", command_permissions: refused(["movement", "stop", "software"], "commands_disabled", "Booster T2 is not the active robot; its commands are refused") }) });
    expect(headline(html)).toBe("COMMANDS DISABLED");
    expect(item(html, "Execution Permission")).toBe("NOT ACCEPTED");
    expect(html).toContain("Booster T2 is not the active robot; its commands are refused");
  });

  it("keeps dry runs and simulations while the robot link is connecting (software only, Stage 21)", () => {
    const block = "cmd_vel refused: booster_t2 is CONNECTING; only STOP is accepted";
    const html = page({ health: ros({ connection_state: "CONNECTING", commands_enabled: false, command_block_reason: block, command_permissions: refused(["movement"], "connecting", block) }) });
    expect(headline(html)).toBe("AVAILABLE");
    expect(item(html, "Execution Permission")).toBe("ACCEPTED");
    expect(html).toContain("(robot connecting: software only)");
  });

  it("follows the backend when it refuses software requests too (e.g. switching)", () => {
    const why = "motion request refused: the active robot is switching";
    const html = page({ health: ros({ commands_enabled: false, command_permissions: refused(["movement", "stop", "software"], "switching", why) }) });
    expect(headline(html)).toBe("COMMANDS DISABLED");
    expect(item(html, "Execution Permission")).toBe("NOT ACCEPTED");
    expect(html).toContain(why);
  });

  it("renders a robot whose motions are integration pending honestly: no catalog, no actions", () => {
    const pendingCaps = robotEntry("unitree_r1").capabilities.map((c) => (c.key === "motions" ? { ...c, support: "integration_pending" as const, available: false } : c));
    const html = page({ active: unitree, health: healthWith("unitree_r1", { unitree_r1: { capabilities: pendingCaps } }) });
    expect(headline(html)).toBe("INTEGRATION PENDING");
    expect(html).toContain("Motions are not available for Unitree R1");
    expect(html).toContain("No motion catalog or actions are shown and no request is made.");
    for (const absent of ["Motion catalog", "Show Only Available", "Robot Model", "Dry run", "Execution Control", "Loading motion catalog"]) {
      expect(html).not.toContain(absent);
    }
    expect(html).not.toMatch(/<button/);
    expect(html).toContain(">PHYSICAL DISABLED<");
  });

  it("shows loading and error states instead of a blank page", () => {
    expect(page({ active: null, health: null })).toContain("Loading robots…");
    expect(page({ health: null })).toContain("Loading motions status…");
    const failed = page({ health: null, healthError: "Backend unreachable" });
    expect(failed).toContain("Motions status unavailable");
    expect(failed).not.toContain("Motion catalog");
  });
});

describe("motion catalog", () => {
  it("shows the robot's own categories and actions, nothing invented", () => {
    const html = renderCatalog(null, true);
    for (const text of ["Prepare (Stand)", "Get Up", "Lie Down", "Available"]) {
      expect(html).toContain(text);
    }
    // One flat grid per tab: the catalog's groups are not sub-sections.
    for (const group of ["Robot Modes", "Transitions"]) expect(html).not.toContain(group);
    expect(html).not.toContain("mgroup");
    for (const tab of ["Posture", "Built-in Actions", "Head", "Arms", "Gripper", "Dexterous Hand", "Custom Trajectory"]) {
      expect(html).toContain(tab);
    }
    for (const invented of ["Stand Narrow", "Stand Wide", "Relax Stand", "Crouch", "Balance Adjust", "Reset Posture"]) {
      expect(html).not.toContain(invented);
    }
  });

  it("derives its tabs from the catalog, not from one robot's category list", () => {
    const other: MotionCatalog = {
      robot_id: "unitree_r1",
      categories: [{ key: "gesture" as MotionCategoryKey, label: "Gestures", total: 1, available: 1 }],
      actions: [{ ...catalog.actions[0]!, id: "wave", label: "Wave", category: "gesture" as MotionCategoryKey, group: "Greeting" }],
      execution: { dry_run: true, software_execution: false, physical_execution: false, cancel: false, detail: "dry run only" },
    };
    const html = renderCatalog("posture", true, motions({ catalog: other }));
    expect(html).toContain("Gestures");
    expect(html).toContain("Wave");
    expect(html).not.toContain("Posture");
    expect(html).not.toMatch(/acard__thumb"[^>]*><img/); // the Booster pose renders are not this robot
  });

  it("gives every Booster card its pose thumbnail", () => {
    const html = renderCatalog("builtin", false);
    const cards = html.match(/<article/g)?.length ?? 0;
    expect(cards).toBeGreaterThan(0);
    expect(html.match(/<div class="acard__thumb"[^>]*><img/g)?.length).toBe(cards);
  });

  it("searches every category from the catalog, narrowing only the view", () => {
    const search = (query: string) =>
      renderToString(<MotionCatalogPanel motions={motions()} tab="posture" onTab={() => undefined} onlyAvailable query={query} />);
    const html = search("wave");
    expect(html).toContain('aria-label="Dry run Wave Hand"'); // a Built-in action, found from the Posture tab
    expect(html).not.toContain("Prepare (Stand)");
    expect(html).toContain("1 action(s) match");
    expect(html).not.toContain('aria-selected="true"'); // no tab claims the results
    expect(search("no such motion")).toContain("No actions match the search");
    expect(search("  ")).toContain("Prepare (Stand)"); // blank = the selected tab again
  });

  it("hides unavailable actions only in the view, and says so", () => {
    expect(renderCatalog("posture", true)).not.toContain("Get Up → Soccer");
    expect(renderCatalog("posture", false)).toContain("Get Up → Soccer");
    expect(renderCatalog("arms", true)).toContain("No available actions in this category");
  });

  it("enables a named Dry run button exactly for available actions", () => {
    const html = renderCatalog("builtin", false);
    const enabled = buttons(html).filter((b) => !b.includes("disabled"));
    const runnable = catalog.actions.filter((a) => a.category === "builtin" && a.availability === "DRY_RUN" && !a.param);
    expect(enabled.length).toBe(runnable.length);
    expect(buttons(html).length).toBeGreaterThan(enabled.length);
    expect(html).toContain(`aria-label="Dry run ${runnable[0]!.label.replace(/&/g, "&amp;")}"`);
    expect(html).toContain("Test Later");
    expect(html).not.toMatch(/>Execute</);
  });

  it("shows why an action is disabled, visibly", () => {
    const html = renderCatalog("posture", false);
    const soccer = catalog.actions.find((a) => a.label === "Get Up → Soccer")!;
    expect(html).toContain(`<p class="acard__why">${soccer.availability_detail}</p>`);
  });

  it("disables every action while the backend refuses motion requests, with its reason", () => {
    const html = renderCatalog("posture", true, motions(), "command refused: booster_t2 is CONNECTING");
    expect(buttons(html).every((b) => b.includes("disabled"))).toBe(true);
    expect(html).toContain('<p class="acard__why">command refused: booster_t2 is CONNECTING</p>');
  });

  it("renders a catalog without any robot-specific fields; extensions are optional", () => {
    const plain: MotionCatalog = { ...catalog, actions: catalog.actions.map(({ extensions: _, ...a }) => a) };
    const html = renderCatalog(null, true, motions({ catalog: plain }));
    expect(html).toContain("Prepare (Stand)");
    expect(html).not.toContain("Sdk call");
    // Booster reports its facts as extensions: shown generically in the card notes.
    expect(renderCatalog(null, true)).toMatch(/title="[^"]*Sdk call: ChangeMode\(RobotMode::kPrepare\)/);
  });

  it("labels hazards in text, not by colour only", () => {
    const html = renderCatalog("posture", true);
    expect(html).toMatch(/role="img" aria-label="Hazard: Motors go limp/);
  });

  it("handles an empty catalog and a catalog error", () => {
    expect(renderCatalog(null, true, motions({ catalog: { ...catalog, actions: [], categories: [] } }))).toContain("No motions in the catalog");
    const failed = renderCatalog(null, true, motions({ catalog: null, catalogError: "Unitree R1: motions integration is pending" }));
    expect(failed).toContain("Motion catalog unavailable");
    expect(failed).toContain("Unitree R1: motions integration is pending");
  });
});

describe("execution and motion status (Stage 16)", () => {
  const status = statusFixture as MotionStatus;
  const withLast = (last: MotionRequestRecord | null) => motions({ status: { ...status, last } });
  const panel = (m: Motions) => execPanels(m);

  it("shows the execution facts separately and offers no physical button", () => {
    const html = panel(motions({ status }));
    expect(html).toContain("Not available: physical execution disabled");
    for (const fact of [">AVAILABLE<", ">PRESENT<", ">INSTALLED<", ">DISABLED<", ">NOT SUPPORTED<"]) expect(html).toContain(fact);
    expect(html).toContain("<strong>Simulate</strong>");
    expect(html).toContain("<strong>Physical</strong>");
    expect(html).toMatch(/<button[^>]*disabled[^>]*>.*Stop Action.*Not supported/);
    expect(html.match(/<button/g)?.length).toBe(1); // the disabled Stop Action only: no Execute button
    expect(html).not.toMatch(/E-STOP|Emergency/i);
  });

  it("Physical stays unavailable while physical execution is disabled, even with a hardware adapter", () => {
    const facts = { dry_run: true, software_execution: true, simulation: true, real_adapter: true, physical_execution: false, cancel: false, detail: "" };
    expect(executeBlockReason(facts)).toBe("Not available: physical execution disabled");
    expect(executeBlockReason({ ...facts, real_adapter: false })).toBe("Not available: no hardware adapter, physical execution disabled");
    expect(executeBlockReason(null)).toBe("Execution facts not read yet");
  });

  it("says No active motion from the status, and does not guess before it is read", () => {
    const html = panel(motions({ status }));
    expect(html).toContain("No active motion");
    expect(html).toContain("physical execution disabled");
    expect(html).toContain("Robot reports: no action running");
    expect(panel(motions())).toContain("Motion status not read yet");
    expect(panel(motions())).not.toContain("No active motion");
    expect(panel(motions())).not.toContain(">NONE<");
  });

  it("says when there is no request yet", () => {
    expect(panel(withLast(null))).toContain("No motion request recorded for this robot yet.");
    expect(renderToString(<ActionLogPanel motions={motions()} />)).toContain("No motion requests recorded for this robot yet.");
  });

  it("shows the last request as the backend recorded it, with its request id", () => {
    const html = panel(withLast(dampingRecord as MotionRequestRecord));
    expect(html).toContain(">VALIDATED<");
    expect(html).toContain("op-damping-1 · dry run");
    expect(html).toContain("Nothing was sent to the robot");
    expect(html).toContain("Hazard");
  });

  it("shows a rejected request and its reason", () => {
    const rejected = rejectedRecord as MotionRequestRecord;
    const html = panel(withLast(rejected));
    expect(html).toContain(">REJECTED<");
    expect(html).toContain(rejected.message.replace(/'/g, "&#x27;"));
    const log = renderToString(<ActionLogPanel motions={motions({ log: [rejected] })} />);
    expect(log).toContain(">REJECTED<");
    expect(log).toContain(rejected.request_id!);
  });

  it("shows a refused request with the backend's message", () => {
    const html = panel(motions({ requestError: "Execution is not available from the dashboard" }));
    expect(html).toContain('role="alert">Request refused: Execution is not available from the dashboard<');
  });
});

describe("simulation (Stage 18)", () => {
  const running = statusRunning as MotionStatus;
  const completed = statusCompleted as MotionStatus;

  it("offers Simulate only where the catalog allows it, never a physical button", () => {
    const html = renderCatalog("builtin", false);
    const offered = catalog.actions.filter((a) => a.category === "builtin" && a.modes?.includes("simulate"));
    expect(offered.length).toBeGreaterThan(0);
    expect(simButtons(html).length).toBe(offered.length);
    expect(simButtons(html).every((b) => !b.includes("disabled"))).toBe(true);
    expect(html).toContain(`aria-label="Simulate ${offered[0]!.label}"`);
    expect(html).not.toMatch(/aria-label="(Execute|Physical)/);
    expect(html).not.toMatch(/>Execute</);
  });

  it("explains a protected action instead of offering Simulate", () => {
    const html = renderCatalog("posture", true);
    const damping = catalog.actions.find((a) => a.id === "mode_damping")!;
    expect(damping.modes).toEqual(["dry_run"]);
    expect(html).toContain(`<p class="acard__why">${damping.mode_detail}</p>`);
    expect(html).not.toContain('aria-label="Simulate Damping"');
  });

  it("allows one motion at a time: Simulate waits while another motion runs", () => {
    const html = renderCatalog("builtin", false, motions({ status: running }));
    expect(simButtons(html).every((b) => b.includes("disabled"))).toBe(true);
    expect(html).toContain("Wave Hand is running: one motion at a time");
    expect(buttons(html).some((b) => !b.includes("disabled"))).toBe(true); // dry runs still allowed
  });

  it("disables Simulate while the backend refuses motion requests", () => {
    const html = renderCatalog("builtin", false, motions(), "command refused: booster_t2 is CONNECTING");
    expect(simButtons(html).every((b) => b.includes("disabled"))).toBe(true);
  });

  it("shows the active simulated motion from the status", () => {
    const html = execPanels(motions({ status: running }));
    expect(html).toContain("<strong>Wave Hand</strong>");
    expect(html).toContain(">RUNNING<");
    expect(html).toMatch(/sim-wave-1 · Simulation · /);
    expect(html).not.toContain("No active motion");
  });

  it("shows the completed result as the backend recorded it", () => {
    const html = execPanels(motions({ status: completed }));
    expect(html).toContain("No active motion");
    expect(html).toContain(">COMPLETED<");
    expect(html).toContain("sim-wave-1 · simulate · Simulation");
    expect(completed.last!.physical).toBe(false);
  });

  it("names a simulated request apart from a dry run in the log", () => {
    const html = renderToString(<ActionLogPanel motions={motions({ log: [completed.last!, dampingRecord as MotionRequestRecord] })} />);
    expect(html).toContain(">COMPLETED<");
    expect(html).toContain(">VALIDATED<");
  });
});

describe("Unitree R1 motions (Stage 19)", () => {
  const unitreeCatalog = unitreeCatalogFixture as MotionCatalog;
  const unitreeStatus = unitreeStatusFixture as MotionStatus;
  const m = (overrides: Partial<Motions> = {}) => motions({ catalog: unitreeCatalog, status: unitreeStatus, ...overrides });

  it("shows the Unitree page with its own catalog path, test later, and why requests are refused", () => {
    const html = page({ active: unitree, health: healthWith("unitree_r1") });
    expect(headline(html)).toBe("RUNTIME UNAVAILABLE");
    expect(html).toContain(">TEST LATER<");
    expect(html).toContain(">PHYSICAL DISABLED<");
    expect(html).toContain("Loading motion catalog…"); // its catalog is read (SSR: not yet)
    expect(html).not.toContain("Robot Model"); // no Booster renders for Unitree
    expect(html).not.toContain("Using Booster T2");
  });

  it("renders the R1 catalog: its own categories and commands, nothing of Booster's", () => {
    const html = renderCatalog(null, false, m());
    for (const text of ["Posture", "Gestures", "Stance", "Start", "Lie to Stand", "Zero Torque", "Damp"]) expect(html).toContain(text);
    for (const booster of ["Prepare (Stand)", "Built-in Actions", "Charleston", "mode_prepare"]) expect(html).not.toContain(booster);
    expect(html).not.toMatch(/acard__thumb"[^>]*><img/); // no Booster pose renders
    expect(html).toMatch(/title="[^"]*Command: stance[^"]*Fsm id: 4/); // vendor facts as generic extensions
  });

  it("protects hazardous R1 commands: no Simulate, a visible reason", () => {
    const html = renderCatalog(null, false, m());
    for (const label of ["Zero Torque", "Damp", "Stand to Lie"]) expect(html).not.toContain(`aria-label="Simulate ${label}"`);
    expect(html).toContain('aria-label="Simulate Stance"');
    expect(html.match(/acard__why">Protected: may drop the robot/g)?.length).toBe(3);
  });

  it("disables every request while the backend refuses Unitree commands, with its reason", () => {
    const html = renderCatalog(null, false, m(), "The unitree_r1 runtime is unavailable");
    expect(buttons(html).every((b) => b.includes("disabled"))).toBe(true);
    expect(simButtons(html).every((b) => b.includes("disabled"))).toBe(true);
  });

  it("shows the R1 session prerequisites, never as met when they are not", () => {
    const html = execPanels(m());
    expect(html).toContain("Prerequisites");
    for (const name of ["Commands enabled", "Initialized", "Armed"]) {
      expect(html).toMatch(new RegExp(`<dt title="[^"]*">${name}</dt><dd[^>]*><span class="badge[^"]*"[^>]*>NOT MET<`));
    }
    expect(html).toContain("UNKNOWN (requested, not physically confirmed)");
    expect(html).toMatch(/<button[^>]*disabled[^>]*>.*Stop Action.*Not supported/); // the R1 runtime has no cancel
  });
});

describe("lifecycle states in the panel (Stage 20)", () => {
  const done = (statusCompleted as MotionStatus).last!;
  const ended = (state: MotionRequestRecord["state"], reason: string): MotionRequestRecord => ({
    ...done,
    state,
    accepted: true,
    message: reason,
    events: [done.events![0]!, { state, at: done.finished_at!, reason }],
  });

  it.each([
    ["FAILED", "simulated Wave Hand failed"],
    ["TIMED_OUT", "Wave Hand did not finish within 17 s"],
    ["UNCONFIRMED", "contact lost: outcome unknown"],
  ] as const)("shows %s with its reason, never as completed", (state, reason) => {
    const html = execPanels(motions({ status: { ...(statusCompleted as MotionStatus), last: ended(state, reason) } }));
    expect(html).toContain(`>${state.replace("_", " ")}<`);
    expect(html).toContain(reason);
    expect(html).not.toContain(">COMPLETED<");
  });

  it("marks a status that is not current, and shows the last known state as such", () => {
    const stale = execPanels(motions({ status: statusRunning as MotionStatus, statusError: "Backend unreachable" }));
    expect(stale).toContain('role="status">Status not current (Backend unreachable): last known state shown<');
    expect(stale).toMatch(/sim-wave-1 · Simulation · [^<]* · last known/);
    const none = execPanels(motions({ statusError: "Backend unreachable" }));
    expect(none).toContain("Motion status unavailable: Backend unreachable");
    expect(execPanels(motions({ status: statusRunning as MotionStatus }))).not.toContain("not current");
  });
});

describe("physical execution policy (Stage 22)", () => {
  const booster = statusFixture as MotionStatus;
  const unitreeStatus = unitreeStatusFixture as MotionStatus;
  const panel = (status: MotionStatus) => {
    const m = motions({ status });
    return execPanels(m);
  };

  it("shows physical execution disabled with the backend's reasons and acceptance state", () => {
    const html = panel(booster);
    expect(html).toContain("Physical Execution");
    expect(html).toMatch(/aria-label="Physical execution policy"[\s\S]*>DISABLED</);
    expect(html).toContain(">ACCEPTANCE NOT ACCEPTED<");
    for (const reason of ["Hardware backend not configured", "Physical execution disabled by project policy", "Hardware acceptance pending (NOT_ACCEPTED)"]) {
      expect(html).toContain(reason);
    }
    expect(html).toMatch(/Booster action port physical switch<\/dt><dd[^>]*><span class="badge[^"]*"[^>]*>NOT MET</);
  });

  it("shows the R1 physical prerequisites, unknown ones as unknown", () => {
    const html = panel(unitreeStatus);
    expect(html).toContain("Robot is not the active robot");
    expect(html).toMatch(/R1 commands enabled<\/dt><dd[^>]*><span class="badge[^"]*"[^>]*>NOT MET</);
    expect(html).toMatch(/R1 command session armed<\/dt><dd[^>]*><span class="badge[^"]*"[^>]*>UNKNOWN</);
  });

  it("offers no control that could enable physical execution", () => {
    const html = page() + panel(booster) + renderCatalog(null, false, motions({ status: booster }));
    expect(html).not.toMatch(/type="checkbox"/);
    expect(html).not.toMatch(/<button[^>]*>[^<]*(Enable|Physical|Execute)/i);
    expect(html).not.toMatch(/<(button|input|select)[^>]*aria-label="(Enable|Physical|Execute)/i);
    expect(html).toMatch(/exec__mode exec__mode--off" aria-disabled="true" role="button"[^>]*>[\s\S]*?<strong>Physical<\/strong>/);
  });

  it("keeps simulation usable while physical execution is disabled", () => {
    const html = renderCatalog("builtin", false, motions({ status: booster }));
    expect(simButtons(html).some((b) => !b.includes("disabled"))).toBe(true);
  });

  it("shows a physical refusal from the backend as such", () => {
    const html = execPanels(motions({ status: booster, requestError: "Physical execution disabled: hardware backend configured, hardware acceptance complete" }));
    expect(html).toContain('role="alert">Request refused: Physical execution disabled: hardware backend configured, hardware acceptance complete<');
  });
});
