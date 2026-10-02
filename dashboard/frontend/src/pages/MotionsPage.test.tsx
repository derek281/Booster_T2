import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { describe, expect, it } from "vitest";
import { ExecutionControlPanel } from "@/components/motions/ExecutionControlPanel";
import { MotionCatalogPanel } from "@/components/motions/MotionCatalogPanel";
import type { Motions } from "@/hooks/useMotions";
import catalogFixture from "@/test/fixtures/motion_catalog.json";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import type { MotionCatalog, MotionCategoryKey, MotionRequestRecord } from "@/types/motions";
import { MotionsPage } from "./MotionsPage";

const catalog = catalogFixture as MotionCatalog;

function motions(overrides: Partial<Motions> = {}): Motions {
  return {
    catalog,
    catalogError: null,
    loading: false,
    refreshCatalog: async () => undefined,
    log: [],
    last: null,
    pending: null,
    requestError: null,
    dryRun: async () => undefined,
    ...overrides,
  };
}

const renderCatalog = (tab: MotionCategoryKey, onlyAvailable: boolean, m = motions()) =>
  renderToString(<MotionCatalogPanel motions={m} tab={tab} onTab={() => undefined} onlyAvailable={onlyAvailable} />);

describe("Motions", () => {
  it("renders the page shell with the mockup's sections", () => {
    const html = renderToString(
      <MemoryRouter>
        <MotionsPage />
      </MemoryRouter>,
    );
    for (const text of ["Motions", "Using Booster T2 built-in controllers", "Show Only Available", "Refresh Capabilities",
      "Robot Model &amp; Joint Status", "Front View", "Side View", "Back View", "Execution Control", "Execution Mode",
      "Execution Status", "Stop Action", "Action Log"]) {
      expect(html).toContain(text);
    }
  });

  it("shows real SDK postures grouped, all seven tabs, and no invented postures", () => {
    const html = renderCatalog("posture", true);
    for (const text of ["Robot Modes", "Transitions", "Prepare (Stand)", "Get Up", "Lie Down", "ChangeMode(RobotMode::kPrepare)", "Available"]) {
      expect(html).toContain(text);
    }
    for (const tab of ["Posture", "Built-in Actions", "Head", "Arms", "Gripper", "Dexterous Hand", "Custom Trajectory"]) {
      expect(html).toContain(tab);
    }
    for (const invented of ["Stand Narrow", "Stand Wide", "Relax Stand", "Crouch", "Balance Adjust", "Reset Posture"]) {
      expect(html).not.toContain(invented);
    }
  });

  it("hides actions not supported on T2 unless the toggle is off", () => {
    expect(renderCatalog("posture", true)).not.toContain("Get Up → Soccer");
    expect(renderCatalog("posture", false)).toContain("Get Up → Soccer");
    expect(renderCatalog("arms", true)).toContain("No available actions in this category on T2");
  });

  it("every card has a pose thumbnail", () => {
    const html = renderCatalog("builtin", false);
    const cards = html.match(/<article/g)?.length ?? 0;
    const thumbs = html.match(/<div class="acard__thumb"[^>]*><img/g)?.length ?? 0;
    expect(cards).toBeGreaterThan(0);
    expect(thumbs).toBe(cards);
  });

  it("only T2-supported actions have an enabled Execute button, and config-dependent ones say Test Later", () => {
    const html = renderCatalog("builtin", false);
    expect(html).toContain("Test Later");
    const buttons = html.match(/<button[^>]*class="btn acard__btn[^"]*"[^>]*>/g) ?? [];
    const enabled = buttons.filter((b) => !b.includes("disabled")).length;
    const supported = catalog.actions.filter((a) => a.category === "builtin" && a.availability === "DRY_RUN").length;
    expect(enabled).toBe(supported);
    expect(buttons.length).toBeGreaterThan(enabled);
  });

  it("execution is dry-run only: Execute Request and Stop are disabled", () => {
    const html = renderToString(<ExecutionControlPanel motions={motions()} />);
    expect(html).toContain("Not available: no execution path");
    expect(html).toMatch(/<button[^>]*disabled[^>]*>.*Stop Action/);
  });

  it("shows the last dry run's checks including the hazard", () => {
    const html = renderToString(<ExecutionControlPanel motions={motions({ last: dampingRecord as MotionRequestRecord })} />);
    expect(html).toContain("DRY RUN OK");
    expect(html).toContain("Nothing was sent to the robot");
    expect(html).toContain("Hazard");
    expect(html).toContain("IDLE");
  });
});
