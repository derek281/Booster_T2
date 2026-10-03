import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useNavigationStore, useNavigationTrailStore } from "@/stores/navigationStore";
import { emptyTrail } from "@/stores/odometryTrail";
import { useRobotStore } from "@/stores/robotStore";
import boosterOdometry from "@/test/fixtures/navigation_booster_odometry.json";
import boosterStale from "@/test/fixtures/navigation_booster_stale.json";
import interfaceActive from "@/test/fixtures/navigation_interface_active.json";
import interfaceIdle from "@/test/fixtures/navigation_interface_idle.json";
import interfaceNoCancel from "@/test/fixtures/navigation_interface_no_cancel.json";
import unitreeUnsupported from "@/test/fixtures/navigation_unitree_unsupported.json";
import registered from "@/test/fixtures/robots.json";
import type { NavigationSnapshot } from "@/types/navigation";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { NavigationPage } from "./NavigationPage";

const ROBOTS = registered as RobotDescriptor[];
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const clone = (s: unknown) => structuredClone(s) as NavigationSnapshot;
const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

function load(snapshot: NavigationSnapshot | null, active: RobotId = snapshot?.robot_id ?? "booster_t2", trail = true) {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  useNavigationStore.setState({ snapshot, receivedAt: snapshot ? performance.now() : null, error: null });
  useNavigationTrailStore.setState({ robotId: null, frame: null, trail: emptyTrail });
  if (snapshot && trail) useNavigationTrailStore.getState().add(snapshot, performance.now());
  return renderToString(
    <MemoryRouter>
      <NavigationPage />
    </MemoryRouter>,
  );
}

const panel = (html: string, title: string) => {
  const start = html.indexOf(`aria-label="${title}"`);
  expect(start, title).toBeGreaterThan(-1);
  const next = html.indexOf('<section class="panel', start + 1);
  return html.slice(start, next === -1 ? undefined : next);
};
/** Buttons that would command a robot (map view tools excluded). */
const commandButtons = (html: string) => (html.match(/<button(?![^>]*navmap__tool)[^>]*>[\s\S]*?<\/button>/g) ?? []).map((b) => text(b).trim());

describe("NavigationPage (Stage 26)", () => {
  beforeEach(() => useNavigationStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("renders availability, map, pose, goal, state & path and warnings in order", () => {
    const html = load(clone(interfaceActive));
    let last = -1;
    for (const t of ["Navigation Availability", "2D Map (map)", "Localization &amp; Pose", "Goal", "Navigation State &amp; Path", "Warnings"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
  });

  it("Booster: no navigation interface, odometry pose shown, no command at all", () => {
    const html = load(clone(boosterOdometry));
    expect(html).toContain(">UNSUPPORTED<");
    expect(html).toContain("2D Map (odom)");
    const pose = text(panel(html, "Localization &amp; Pose"));
    expect(pose).toContain("1.00 m");
    expect(pose).toContain("2.00 m");
    expect(pose).toContain("0.50 rad (29°)");
    expect(pose).toContain("not localization");
    expect(html).toContain('class="navmap__robot"');
    expect(text(html)).toContain("Goals: not supported");
    expect(text(html)).toContain("Navigation stop: not supported for this robot");
    expect(commandButtons(html)).toEqual([]); // no fake actionable controls
    expect(html).not.toMatch(/<input|<select/);
  });

  it("Unitree: nothing claimed, no pose, no controls", () => {
    const html = load(clone(unitreeUnsupported), "unitree_r1");
    expect(panel(html, "Localization &amp; Pose")).toContain("Not supported");
    expect(html).not.toContain('class="navmap__robot');
    expect(commandButtons(html)).toEqual([]);
    expect(html).not.toMatch(/odom|Booster/);
  });

  it("a stale pose is shown stale and does not extend the trail", () => {
    const html = load(clone(boosterStale));
    expect(panel(html, "Localization &amp; Pose")).toContain(">Stale<");
    expect(useNavigationTrailStore.getState().trail.points).toEqual([]);
    expect(html).not.toContain('class="navmap__robot"');
  });

  it("a robot whose navigation offers goals and stop gets exactly those controls", () => {
    const html = load(clone(interfaceIdle));
    expect(html).toContain("MOCK DATA");
    expect(commandButtons(html)).toEqual(["Send goal (map)", "Navigation stop"]);
    expect(html).toMatch(/<select[^>]*>.*<option value="dry_run"[^>]*>dry_run<\/option><option value="simulate"/);
    expect(html).not.toMatch(/value="physical"/);
  });

  it("an active goal: record, path summary and the goal on the map", () => {
    const html = load(clone(interfaceActive));
    const goal = text(panel(html, "Goal"));
    expect(goal).toContain("ACCEPTED");
    expect(goal).toContain("1.00, 2.00 m");
    expect(goal).toContain("booster_t2-nav-1");
    expect(text(panel(html, "Navigation State &amp; Path"))).toMatch(/Waypoints 5 Path length 2.40 m/);
    expect(html).toContain("navmap__goal");
  });

  it("navigation stop is capability-aware: no stop button without a cancel interface", () => {
    const html = load(clone(interfaceNoCancel));
    expect(commandButtons(html)).toEqual(["Send goal (map)"]);
    expect(text(html)).toContain("Navigation stop: not supported for this robot");
    expect(text(html)).toContain("The teleop STOP (Teleop page) is not a navigation stop");
    expect(panel(html, "Navigation State &amp; Path")).toContain("Not available");
  });

  it("another robot's navigation is never shown for the active robot", () => {
    const html = load(clone(boosterOdometry), "unitree_r1");
    expect(html).toContain("No navigation data for Unitree R1");
    expect(html).toContain("Data belongs to Booster T2");
    expect(html).not.toContain("2.00 m");
  });

  it("the trail belongs to one robot and frame: a switch or a new frame starts over", () => {
    load(clone(boosterOdometry));
    expect(useNavigationTrailStore.getState().trail.points).toHaveLength(1);
    useRobotStore.setState({ active: robot("unitree_r1") });
    expect(useNavigationTrailStore.getState().trail.points).toEqual([]);
    useRobotStore.setState({ active: robot("booster_t2") });
    useNavigationTrailStore.getState().add(clone(boosterOdometry), 1);
    useNavigationTrailStore.getState().add(clone(interfaceIdle), 2); // frame "map", not "odom"
    expect(useNavigationTrailStore.getState()).toMatchObject({ frame: "map" });
    expect(useNavigationTrailStore.getState().trail.points).toHaveLength(1);
  });
});
