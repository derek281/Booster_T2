/**
 * Stage 03 application shell: frame, top-bar regions, robot identity area and
 * active navigation. Rendered server-side like the page tests.
 */
import { renderToStaticMarkup } from "react-dom/server";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import healthJson from "@/test/fixtures/health_mock.json";
import registered from "@/test/fixtures/robots.json";
import mockSnapshotJson from "@/test/fixtures/snapshot_mock.json";
import type { DashboardConfig, DashboardSnapshot, HealthResponse } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import { DashboardLayout } from "./DashboardLayout";
import { TopStatusBar } from "./TopStatusBar";

const ROBOTS = registered as RobotDescriptor[];
const mockSnapshot = mockSnapshotJson as DashboardSnapshot;
const booster = ROBOTS[0]!;
const configFor = (robot_model: string) => ({ version: "0.1.0", mode: "MOCK", identity: { robot_model, robot_variant: "" } }) as unknown as DashboardConfig;
const ready = (active: RobotDescriptor | null = booster) =>
  useRobotStore.setState({ robots: ROBOTS, active, status: "ready", error: null, pending: null, selectError: null });

function shell(path: string) {
  return renderToStaticMarkup(
    <MemoryRouter initialEntries={[path]}>
      <Routes>
        <Route element={<DashboardLayout />}>
          <Route path="*" element={<p>page body</p>} />
        </Route>
      </Routes>
    </MemoryRouter>,
  );
}

const topbar = () =>
  renderToStaticMarkup(
    <MemoryRouter>
      <TopStatusBar />
    </MemoryRouter>,
  );

describe("application shell", () => {
  beforeEach(() => {
    useTelemetryStore.setState({ config: null, snapshot: null, snapshotReceivedAt: null });
    useRobotStore.setState({ robots: [], active: null, status: "idle", error: null, pending: null, selectError: null });
    useHealthStore.setState({ health: null, receivedAt: null, error: null });
  });

  it("renders the frame: skip link, top bar with the page tabs and one content viewport", () => {
    const html = shell("/overview");
    expect(html).toContain('<a class="skip-link" href="#main-content">');
    expect(html).toContain('<header class="topbar">');
    expect(html).toContain('<nav class="topnav" aria-label="Primary">');
    expect(html).not.toContain("sidebar");
    expect(html).toMatch(/<main class="content" id="main-content"[^>]*><p>page body<\/p><\/main>/);
  });

  it("gives the shell the active robot's identity accent by registry position, not by name", () => {
    expect(shell("/overview")).not.toContain("data-robot-accent");
    ready(booster);
    expect(shell("/overview")).toContain('data-robot-accent="1"');
    ready(ROBOTS[1]!);
    expect(shell("/overview")).toContain('data-robot-accent="2"');
    // Same robot moved to the first registry position: the accent follows the position.
    useRobotStore.setState({ robots: [...ROBOTS].reverse() });
    expect(shell("/overview")).toContain('data-robot-accent="1"');
  });

  it("marks exactly the current page as active in the tabs and names it in the title", () => {
    const html = shell("/sensors");
    const active = html.match(/<a[^>]*topnav__link--active[^>]*>/g) ?? [];
    expect(active).toHaveLength(1);
    expect(active[0]).toContain('href="/sensors"');
    expect(active[0]).toContain('aria-current="page"');
    expect(html).toContain('<strong class="topbar__title">Sensors</strong>');
    expect(shell("/teleop")).toContain('<strong class="topbar__title">Teleoperation</strong>');
  });

  it("lists every registered page as a tab", () => {
    const tabs = shell("/teleop").match(/<a[^>]*class="topnav__link[^"]*"[^>]*>[^<]*<\/a>/g) ?? [];
    expect(tabs.map((t) => />([^<]*)<\/a>$/.exec(t)?.[1])).toEqual([
      "Teleoperation", "Motions", "Sensors", "Safety", "Perception", "Faces",
      "Navigation", "Simulation", "Manipulation", "AI", "Replay", "Logs", "Settings",
    ]);
  });

  it("offers STOP ROBOT only while the active robot has a teleop path", () => {
    const stop = (html: string) => /<button type="button" class="topbar__stop"[^>]*>/.exec(html)?.[0] ?? "";
    ready();
    expect(stop(topbar())).toContain('disabled=""'); // no health yet
    freshHealth();
    expect(stop(topbar())).not.toContain("disabled");
    expect(topbar()).toContain("STOP ROBOT");
    expect(topbar()).not.toMatch(/E-STOP|Emergency/i);
  });

  it("orders the top bar as brand, active robot, global status, clock", () => {
    const html = topbar();
    const order = ["topbar__brand", "topbar__robot", 'aria-label="Global status"', "topbar__clock"].map((m) => html.indexOf(m));
    expect(order.every((i) => i >= 0)).toBe(true);
    expect([...order].sort((a, b) => a - b)).toEqual(order);
  });

  it("does not hard-code a robot in the brand", () => {
    const brand = /<div class="topbar__brand"[^>]*>.*?<\/div>/.exec(topbar())?.[0] ?? "";
    expect(brand).toContain("Control Center");
    expect(brand).not.toMatch(/Booster|Unitree/);
  });

  it("mounts the one robot selector in the top-bar robot area", () => {
    ready();
    const html = topbar();
    const area = /<div class="topbar__robot">[\s\S]*?<\/select>/.exec(html)?.[0] ?? "";
    expect(area).toContain('<select id="active-robot-select"');
    expect(html.match(/<select/g)).toHaveLength(1);
  });

  it("renders the registered robots from the registry with Booster selected", () => {
    ready();
    const html = topbar();
    expect(html).toMatch(/<option value="booster_t2" selected="">Booster T2<\/option>/);
    expect(html).toContain(">Booster Robotics · T2<");
  });

  it("marks an integration-pending robot and blocks selecting it, with the reason", () => {
    // Unitree R1 is selectable since Stage 19; the pending rule is checked on a pending variant.
    useRobotStore.setState({
      robots: [booster, { ...ROBOTS[1]!, integration_state: "integration_pending", selectable: false }],
      active: booster, status: "ready", error: null, pending: null, selectError: null,
    });
    const html = topbar();
    const option = /<option value="unitree_r1"[^>]*>[^<]*<\/option>/.exec(html)?.[0] ?? "";
    expect(option).toContain('disabled=""');
    expect(option).toContain("Unitree R1 (integration pending)");
    expect(option).toMatch(/title="Unitree R1: integration pending\./);
    expect(html).toMatch(/class="badge badge--soft badge--sm tone-pending"[^>]*>1 PENDING</);
  });

  it("shows loading and error states instead of a robot", () => {
    useRobotStore.setState({ status: "loading" });
    expect(topbar()).toContain("Loading robots…");
    useRobotStore.setState({ status: "error", error: "Backend unreachable" });
    const html = topbar();
    expect(html).toContain('role="alert">Backend unreachable<');
    expect(html).toContain(">Retry</button>");
    expect(html).not.toContain("<select");
  });

  it("shows a failed selection without changing the shown robot", () => {
    ready();
    useRobotStore.setState({ selectError: "Could not select Unitree R1: rejected" });
    const html = topbar();
    expect(html).toContain('role="alert" title="Could not select Unitree R1: rejected"');
    expect(html).toMatch(/<option value="booster_t2" selected="">/);
  });

  it("warns from the snapshot's own robot_id when it is not the active robot", () => {
    ready();
    useTelemetryStore.setState({ snapshot: mockSnapshot, snapshotReceivedAt: 0 });
    expect(shell("/overview")).not.toContain("Active robot is");
    ready({ ...ROBOTS[1]!, integration_state: "available", selectable: true });
    expect(shell("/overview")).toContain(
      "Active robot is Unitree R1, but the backend telemetry comes from Booster T2. Its data is hidden and its commands are refused.",
    );
  });

  it("ignores /api/config identity for the banner (no Booster-only fallback)", () => {
    ready({ ...ROBOTS[1]!, integration_state: "available", selectable: true });
    useTelemetryStore.setState({ config: configFor("Booster T2"), snapshot: null });
    expect(shell("/overview")).not.toContain("Active robot is");
  });

  it("flags telemetry without a robot identity", () => {
    ready();
    const { robot_id: _drop, ...anonymous } = mockSnapshot;
    useTelemetryStore.setState({ snapshot: anonymous as unknown as DashboardSnapshot, snapshotReceivedAt: 0 });
    expect(shell("/overview")).toContain("Backend telemetry has no robot identity. Robot data is hidden.");
  });
});

/* ---- Stage 11: global status from the shared health store ---- */

const HEALTH = healthJson as HealthResponse;
const unitree = ROBOTS[1]!;
const freshHealth = (health: HealthResponse = HEALTH) =>
  useHealthStore.setState({ health, receivedAt: performance.now(), error: null });
const status = (html: string) => /<section class="topbar__items" aria-label="Global status">[\s\S]*?<\/section>/.exec(html)?.[0] ?? "";
const indicator = (html: string, label: string) =>
  new RegExp(`<div class="conn tone-(\\w+)" title="${label}[^"]*">[\\s\\S]*?conn__label">${label}<[\\s\\S]*?<\\/span>([^<]*)<\\/span>`).exec(html);

describe("global status (Stage 11)", () => {
  beforeEach(() => {
    useTelemetryStore.setState({ config: null, snapshot: null, snapshotReceivedAt: null });
    useHealthStore.setState({ health: null, receivedAt: null, error: null });
  });

  it("shows the active Booster's status, its adapter hops and the mock badge", () => {
    ready();
    freshHealth();
    const html = status(topbar());
    expect(indicator(html, "Robot")?.slice(1)).toEqual(["ok", "Connected"]);
    expect(indicator(html, "Mock feed")?.slice(1)).toEqual(["ok", "Connected"]);
    expect(topbar()).toMatch(/source-badge tone-mock"[^>]*>MOCK</);
    expect(topbar()).toMatch(/topbar__pill tone-ok"[^>]*>.*?Connected</);
    expect(html).not.toContain("R1 runtime");
  });

  it("follows the active robot only: Unitree shows its own state and hops", () => {
    ready({ ...unitree });
    freshHealth({ ...HEALTH, active_robot_id: "unitree_r1" });
    const html = status(topbar());
    expect(indicator(html, "Robot")?.slice(1)).toEqual(["neutral", "Offline"]);
    expect(indicator(html, "R1 runtime")?.slice(1)).toEqual(["neutral", "Offline"]);
    expect(indicator(html, "DDS")?.slice(1)).toEqual(["neutral", "Offline"]);
    expect(topbar()).not.toContain(">MOCK<");
    expect(html).not.toContain("Mock feed");
  });

  it("counts warnings and errors from the active robot's issues", () => {
    ready();
    const booster = HEALTH.robots[0]!;
    freshHealth({
      ...HEALTH,
      robots: [{ ...booster, issues: [
        { code: "TELEMETRY_STALE", severity: "WARN", message: "Robot telemetry stale", subsystem: "telemetry", retryable: true, timestamp: 0 },
        { code: "RUNTIME_FAILED", severity: "ERROR", message: "Runtime failed", subsystem: "runtime", retryable: false, timestamp: 0 },
      ] }, HEALTH.robots[1]!],
    });
    const html = status(topbar());
    expect(html).toMatch(/tone-warn"[^>]*>.*?<span class="mono">1<\/span> Warnings/);
    expect(html).toMatch(/tone-error"[^>]*>.*?<span class="mono">1<\/span> Errors/);
  });

  it("shows old health as stale, never as current", () => {
    ready();
    useHealthStore.setState({ health: HEALTH, receivedAt: performance.now() - 60_000, error: "Backend unreachable" });
    const html = status(topbar());
    expect(indicator(html, "Robot")?.slice(1)).toEqual(["stale", "Stale"]);
    expect(html).toContain("Status delayed: Backend unreachable");
  });

  it("shows unknown before any health arrives", () => {
    ready();
    expect(indicator(status(topbar()), "Robot")?.slice(1)).toEqual(["neutral", "Unknown"]);
  });

  it("selector options carry each robot's status from the same store", () => {
    ready();
    freshHealth();
    const html = topbar();
    const booster = /<option value="booster_t2"[^>]*>[^<]*<\/option>/.exec(html)?.[0] ?? "";
    expect(booster).toContain('title="Booster T2: Connected. Mock feed: simulated robot data"');
    expect(booster).toContain(">Booster T2 · Connected<");
    const option = /<option value="unitree_r1"[^>]*>[^<]*<\/option>/.exec(html)?.[0] ?? "";
    expect(option).not.toContain('disabled=""'); // selectable since Stage 19
    expect(option).toContain(">Unitree R1 · Offline<");
    expect(option).toContain('title="Unitree R1: Offline. no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)"');
  });
});
