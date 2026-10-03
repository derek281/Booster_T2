/**
 * Stage 03 application shell: frame, top-bar regions, robot identity area and
 * active navigation. Rendered server-side like the page tests.
 */
import { renderToStaticMarkup } from "react-dom/server";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardConfig } from "@/types/api";
import { DashboardLayout } from "./DashboardLayout";
import { TopStatusBar } from "./TopStatusBar";

const config = { version: "0.1.0", mode: "MOCK", identity: { robot_model: "Unitree R1", robot_variant: "R1 · test" } } as unknown as DashboardConfig;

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
  beforeEach(() => useTelemetryStore.setState({ config: null, snapshot: null, snapshotReceivedAt: null }));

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

  it("shows the active robot from the backend, or Unknown before it loads", () => {
    expect(topbar()).toContain('topbar__robot-name topbar__robot-name--unknown">Unknown<');
    useTelemetryStore.setState({ config });
    const html = topbar();
    expect(html).toContain(">Unitree R1</strong>");
    expect(html).toContain(">R1 · test<");
  });
});
