import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useManipulationStore } from "@/stores/manipulationStore";
import { useRobotStore } from "@/stores/robotStore";
import boosterDryRun from "@/test/fixtures/manipulation_booster_dry_run.json";
import boosterStale from "@/test/fixtures/manipulation_booster_stale.json";
import boosterTargets from "@/test/fixtures/manipulation_booster_targets.json";
import interfaceSimulate from "@/test/fixtures/manipulation_interface_simulate.json";
import unitreePending from "@/test/fixtures/manipulation_unitree_pending.json";
import registered from "@/test/fixtures/robots.json";
import type { ManipulationSnapshot } from "@/types/manipulation";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { ManipulationPage } from "./ManipulationPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const clone = (s: unknown) => structuredClone(s) as ManipulationSnapshot;
const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

function load(snapshot: ManipulationSnapshot | null, active: RobotId = snapshot?.robot_id ?? "booster_t2") {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  useManipulationStore.setState({ snapshot, receivedAt: snapshot ? performance.now() : null, error: null });
  return renderToString(
    <MemoryRouter>
      <ManipulationPage />
    </MemoryRouter>,
  );
}

const panel = (html: string, title: string) => {
  const start = html.indexOf(`aria-label="${title}"`);
  expect(start, title).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
/** Buttons that would send a manipulation request (mode selector excluded). */
const requestButtons = (html: string) => (html.match(/<button[^>]*class="mbtn[^"]*"[^>]*>[\s\S]*?<\/button>/g) ?? []).map((b) => text(b).trim());

describe("ManipulationPage (Stage 27)", () => {
  beforeEach(() => useManipulationStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("renders availability, mode, arm & hand, actions, targets, request and issues in order", () => {
    const html = load(clone(boosterDryRun));
    let last = -1;
    for (const t of ["Manipulation Availability", "Execution Mode", "Arm &amp; Hand State", "High-Level Actions", "Object Targets", "Current / Last Request", "Issues"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
  });

  it("Booster: its SDK end-effector actions in dry run only; unsupported actions have no control", () => {
    const html = load(clone(boosterDryRun));
    expect(html).toContain(">AVAILABLE<");
    expect(text(panel(html, "Execution Mode"))).toContain("Dry run");
    expect(panel(html, "Execution Mode")).not.toMatch(/>Simulate<|>Physical</);
    const actions = text(panel(html, "High-Level Actions"));
    for (const label of ["Open Left", "Close Right", "Open Left Hand", "Custom Grasp Right Hand", "Hand End-Effector Move", "Upper-Body Custom Control"]) {
      expect(actions).toContain(label);
    }
    // 4 gripper + 4 hand open / close + 2 grasp: dry run; Cartesian / custom arm control: listed with the reason only.
    expect(requestButtons(html)).toEqual(Array(10).fill("Dry run"));
    expect(actions).toContain("Not supported on T2");
    expect(actions).toContain("Excluded by project policy");
    expect(html).toContain('aria-label="Grasp closure"');
  });

  it("arm state shows the joints the robot reports, by name, with units; hand state is not reported", () => {
    const html = load(clone(boosterDryRun));
    const arms = text(panel(html, "Arm &amp; Hand State"));
    expect(arms).toContain("Left Arm");
    expect(arms).toContain("Right Arm");
    expect(arms).toMatch(/left_\w+ 0\.00 rad/);
    expect(arms).toContain("booster_hand_data");
    expect(arms).toContain("Manipulation activity");
  });

  it("stale arm state is labelled stale", () => {
    const html = load(clone(boosterStale));
    expect(panel(html, "Arm &amp; Hand State")).toContain(">Stale<");
  });

  it("Unitree: integration pending, no actions, no controls, no arm values", () => {
    const html = load(clone(unitreePending), "unitree_r1");
    expect(html).toContain(">INTEGRATION PENDING<");
    expect(requestButtons(html)).toEqual([]);
    expect(html).not.toMatch(/<button[^>]*class="seg/); // no mode selector
    expect(text(panel(html, "High-Level Actions"))).toContain("GetActionList");
    expect(text(panel(html, "Arm &amp; Hand State"))).toContain("No arm state");
    expect(html).not.toMatch(/ rad<|booster|Booster/);
  });

  it("no perception source: no targets and the reason", () => {
    const html = load(clone(boosterDryRun));
    expect(text(panel(html, "Object Targets"))).toContain("No object source");
    expect(panel(html, "Object Targets")).not.toContain("<table");
  });

  it("targets come from the robot's perception detections, without detector internals or invented poses", () => {
    const html = load(clone(boosterTargets));
    const targets = text(panel(html, "Object Targets"));
    expect(targets).toContain("person");
    expect(targets).toContain("50 %");
    expect(targets).toContain("fixture:/perception/frame");
    expect(targets).not.toMatch(/class_id|obj_conf/);
    expect(panel(html, "Object Targets")).toMatch(/<td class="mono">—<\/td><\/tr>/); // no pose
  });

  it("a robot that offers simulation gets that mode; the last request is its own", () => {
    const html = load(clone(interfaceSimulate));
    expect(text(panel(html, "Execution Mode"))).toMatch(/Dry run Simulate/);
    const req = text(panel(html, "Current / Last Request"));
    expect(req).toContain("simulation");
    expect(req).toContain("sim-1");
    expect(req).toContain("Reached hardware no");
  });

  it("physical is never a selectable mode", () => {
    for (const fixture of [boosterDryRun, interfaceSimulate, unitreePending]) {
      const snap = clone(fixture);
      expect(panel(load(snap, snap.robot_id), "Execution Mode")).not.toMatch(/<button[^>]*>Physical</);
    }
  });

  it("another robot's manipulation is never shown for the active robot", () => {
    const html = load(clone(boosterDryRun), "unitree_r1");
    expect(html).toContain("No manipulation data for Unitree R1");
    expect(html).toContain("Data belongs to Booster T2");
    expect(requestButtons(html)).toEqual([]);
  });

  it("a robot switch drops the previous robot's manipulation state", () => {
    load(clone(boosterDryRun));
    expect(useManipulationStore.getState().snapshot).not.toBeNull();
    useRobotStore.setState({ active: robot("unitree_r1") });
    expect(useManipulationStore.getState().snapshot).toBeNull();
  });
});
