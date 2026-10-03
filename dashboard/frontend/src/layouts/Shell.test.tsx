/**
 * Stage 03 application shell: frame, top-bar regions, robot identity area and
 * active navigation. Rendered server-side like the page tests.
 */
import { renderToStaticMarkup } from "react-dom/server";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import registered from "@/test/fixtures/robots.json";
import mockSnapshotJson from "@/test/fixtures/snapshot_mock.json";
import type { DashboardConfig, DashboardSnapshot } from "@/types/api";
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
      <TopStatusBar collapsed={false} />
    </MemoryRouter>,
  );

describe("application shell", () => {
  beforeEach(() => {
    useTelemetryStore.setState({ config: null, snapshot: null, snapshotReceivedAt: null });
    useRobotStore.setState({ robots: [], active: null, status: "idle", error: null, pending: null, selectError: null });
  });

  it("renders the frame: skip link, top bar, sidebar and one content viewport", () => {
    const html = shell("/overview");
    expect(html).toContain('<a class="skip-link" href="#main-content">');
    expect(html).toContain('<header class="topbar ');
    expect(html).toContain('<nav class="sidebar ');
    expect(html).toMatch(/<main class="content" id="main-content"[^>]*><p>page body<\/p><\/main>/);
  });

  it("marks exactly the current page as active in the sidebar", () => {
    const html = shell("/sensors");
    const active = html.match(/<a[^>]*sidebar__link--active[^>]*>/g) ?? [];
    expect(active).toHaveLength(1);
    expect(active[0]).toContain('href="/sensors"');
    expect(active[0]).toContain('aria-current="page"');
  });

  it("orders the top bar as brand, active robot, global status, clock", () => {
    const html = topbar();
    const order = ["topbar__brand", "topbar__robot", 'aria-label="Global status"', "topbar__clock"].map((m) => html.indexOf(m));
    expect(order.every((i) => i >= 0)).toBe(true);
    expect([...order].sort((a, b) => a - b)).toEqual(order);
  });

  it("does not hard-code a robot in the brand", () => {
    const brand = /<div class="topbar__brand">.*?<\/div>/.exec(topbar())?.[0] ?? "";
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

  it("marks the integration-pending robot and blocks selecting it, with the reason", () => {
    ready();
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
