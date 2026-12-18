import { renderToString } from "react-dom/server";
import { SimulationNavigationPanel } from "@/components/navigation/SimulationNavigation";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useMappingStore } from "@/stores/mappingStore";
import { useRobotStore } from "@/stores/robotStore";
import liveJson from "@/test/fixtures/mapping_booster_live.json";
import savedJson from "@/test/fixtures/mapping_booster_saved.json";
import mockJson from "@/test/fixtures/mapping_mock_unavailable.json";
import registered from "@/test/fixtures/robots.json";
import type { MappingStatus } from "@/types/mapping";
import type { RobotDescriptor, RobotId } from "@/types/robots";
import { NavigationPage } from "./NavigationPage";

const ROBOTS = registered as RobotDescriptor[];
const live = liveJson as unknown as MappingStatus;
const saved = savedJson as unknown as MappingStatus;
const mock = mockJson as unknown as MappingStatus;
const robot = (id: RobotId) => ({ ...ROBOTS.find((r) => r.id === id)!, integration_state: "available" as const, selectable: true });
const clone = (s: unknown) => structuredClone(s) as MappingStatus;
const text = (html: string) =>
  html
    .replace(/<!-- -->/g, "")
    .replace(/<[^>]+>/g, " ")
    .replace(/&#x27;/g, "'")
    .replace(/&quot;/g, '"')
    .replace(/&amp;/g, "&")
    .replace(/\s+/g, " ");

function load(status: MappingStatus | null, active: RobotId = status?.robot_id ?? "booster_t2") {
  useRobotStore.setState({ robots: ROBOTS.map((r) => robot(r.id)), active: robot(active), status: "ready", pending: null, selectError: null });
  useMappingStore.setState({ snapshot: status, receivedAt: status ? performance.now() : null, error: null });
  return renderToString(
    <MemoryRouter initialEntries={["/navigation?view=mapping"]}>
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
/** label -> disabled, for every button of a panel (map view tools excluded). */
const buttons = (html: string) =>
  Object.fromEntries(
    (html.match(/<button(?![^>]*omap__tool)[^>]*>[\s\S]*?<\/button>/g) ?? []).map((b) => [text(b).trim() || (/aria-label="([^"]+)"/.exec(b)?.[1] ?? ""), /\sdisabled=""/.test(b)]),
  );

describe("NavigationPage: RTAB-Map mapping", () => {
  beforeEach(() => useMappingStore.setState({ snapshot: null, receivedAt: null, error: null }));

  it("shows mapping, map, inputs, SLAM and saved maps on one page", () => {
    const html = load(clone(live));
    let last = -1;
    for (const t of ["Mapping", "Map", "Inputs", "SLAM", "Saved Maps"]) {
      const at = html.indexOf(`>${t}</h2>`);
      expect(at, t).toBeGreaterThan(last);
      last = at;
    }
    expect(text(html)).toContain("RTAB-Map mapping of Booster T2 with the head depth camera and IMU");
  });

  it("while mapping: Stop only, the run's facts, live inputs", () => {
    const html = load(clone(live));
    const ctl = panel(html, "Mapping");
    expect(ctl).toContain(">MAPPING<");
    expect(buttons(ctl)).toEqual({ "Start New Map": true, "Continue Map": true, Stop: false, "Save Map": true });
    expect(text(ctl)).toContain("New map · running 00:01:48 · CPU 94 % of a core");
    expect(text(ctl)).toContain("Working map 16.5 MB · not saved");
    const inputs = text(panel(html, "Inputs"));
    expect(inputs).toContain("5 of 6 OK");
    expect(inputs).toContain("Head colour 480×272 · 8 FPS /camera/head/color/image_raw");
    expect(inputs).toContain("Head depth 480×272 · 8 FPS /camera/head/aligned_depth_to_color/image_raw");
    expect(inputs).toContain("IMU 45 Hz /low_state");
    expect(inputs).toContain("Robot clock -1.18 s");
  });

  it("SLAM: tracking, graph, loop closures, pose and the robot's body", () => {
    const slam = text(panel(load(clone(live)), "SLAM"));
    expect(slam).toContain("TRACKING");
    for (const row of [
      "Odometry 9 Hz · 50 ms", // 8.5 Hz rounds up
      "Features 527 inliers / 827",
      "Graph nodes 69 (60 in memory)",
      "Loop closures 37 (last with node 40)",
      "Map update 139 ms · 1 Hz",
      "Trajectory 22.2 m",
      "Pose (map) x -2.67 · y 0.32 m · -161°",
      "Trunk height 0.98 m",
      "Head yaw 12° · pitch -14°",
      "Odometry lost 0×",
    ]) expect(slam, row).toContain(row);
  });

  it("the map: live grid size, trajectory, start and the robot's pose", () => {
    const map = panel(load(clone(live)), "Map");
    expect(text(map)).toContain("9.1 × 7.2 m · 5 cm cells");
    expect(text(map)).toContain("Live");
    const points = /<polyline class="omap__path" points="([^"]+)"/.exec(map)?.[1]?.split(" ") ?? [];
    expect(points).toHaveLength(69);
    expect(points[0]).toBe(`${live.path[0]![0]},${-live.path[0]![1]}`); // y up in the map, down in SVG
    expect(map).toContain('class="omap__start"');
    expect(map).toMatch(/class="omap__robot" transform="translate\(-2\.669 -0\.316\) rotate\(161\.\d+\)"/);
    for (const label of ["Free", "Occupied", "Unknown", "Trajectory", "Robot"]) expect(text(map)).toContain(label);
    expect(map).not.toContain("omap__empty");
  });

  it("stopped: start, continue and save; the last run stays on the map", () => {
    const html = load(clone(saved));
    const ctl = panel(html, "Mapping");
    expect(ctl).toContain(">IDLE<");
    expect(buttons(ctl)).toEqual({ "Start New Map": false, "Continue Map": false, Stop: true, "Save Map": true }); // no name typed yet
    expect(text(ctl)).toContain("Working map 16.5 MB · saved as “Lab room”");
    expect(text(panel(html, "Map"))).toContain("Last map");
    const slam = text(panel(html, "SLAM"));
    expect(slam).toContain("Graph nodes 69 (60 in memory)");
    expect(slam).toContain("Map update —");
    expect(slam).toContain("Pose (map) —");
    expect(slam).not.toContain("TRACKING");
  });

  it("saved maps: view, continue and delete each one", () => {
    const maps = panel(load(clone(saved)), "Saved Maps");
    expect(text(maps)).toContain("1 saved");
    expect(text(maps)).toMatch(/Lab room .* · 9\.1 × 7\.2 m · 69 nodes · 16\.5 MB/);
    expect(buttons(maps)).toEqual({ View: false, Continue: false, "Delete Lab room": false });
    expect(text(panel(load(clone(live)), "Saved Maps"))).toContain("No saved maps yet");
    const running = buttons(panel(load({ ...clone(saved), can_start: false }), "Saved Maps"));
    expect(running.Continue).toBe(true); // continuing needs RTAB-Map stopped
  });

  it("a saved map previews on the map without the live trajectory", () => {
    load(clone(saved));
    const html = renderToString(<OccupancyMapPanel status={clone(live)} preview={saved.maps[0]!} onClosePreview={() => undefined} />);
    expect(text(html)).toContain("Saved Map “Lab room”");
    expect(text(html)).toContain("9.1 × 7.2 m · 5 cm cells");
    expect(html).toContain(">PREVIEW<");
    expect(text(html)).toContain("Show Working Map");
    expect(html).not.toContain("omap__path");
    expect(html).not.toContain("omap__robot");
    expect(text(html)).not.toContain("Trajectory");
  });

  it("mock mode: unavailable with the reason; saved maps stay listed", () => {
    const status = clone(mock);
    status.maps = clone(saved).maps;
    const html = load(status);
    const ctl = panel(html, "Mapping");
    expect(ctl).toContain(">UNAVAILABLE<");
    expect(text(ctl)).toContain("Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)");
    expect(Object.values(buttons(ctl)).every((disabled) => disabled)).toBe(true);
    expect(text(panel(html, "Inputs"))).toContain("Mock mode: mapping needs");
    expect(text(panel(html, "Map"))).toContain("Mock mode: mapping needs");
    expect(text(panel(html, "Saved Maps"))).toContain("Lab room");
  });

  it("missing inputs: start is refused and the inputs say what is missing", () => {
    const status = clone(saved);
    status.can_start = false;
    status.detail = "Mapping cannot start: No depth image with a publisher on the ROS 2 graph";
    status.inputs = status.inputs.map((i) => (i.key === "depth" ? { ...i, state: "MISSING", source: null, value: null, detail: "No depth image" } : i));
    const html = load(status);
    expect(buttons(panel(html, "Mapping"))["Start New Map"]).toBe(true);
    const inputs = text(panel(html, "Inputs"));
    expect(inputs).toContain("Head depth Missing No depth image");
  });

  it("an error shows RTAB-Map's messages", () => {
    const status = clone(saved);
    status.state = "ERROR";
    status.detail = "RTAB-Map exited by itself (code 1): [ERROR] [rtabmap-4]: process has died";
    status.log = ["[ERROR] [rtabmap-4]: process has died [pid 4, exit code -11]"];
    const ctl = panel(load(status), "Mapping");
    expect(ctl).toContain("mapctl__detail--error");
    expect(ctl).toMatch(/<details class="mapctl__log" open="">/);
    expect(text(ctl)).toContain("RTAB-Map messages (1)");
    expect(text(ctl)).toContain("process has died [pid 4, exit code -11]");
  });

  it("before the first status, and for another robot's status, nothing is shown", () => {
    expect(text(load(null))).toContain("Reading the mapping status…");
    const other = load(clone(live), "unitree_r1");
    expect(other).not.toContain("omap__path");
    expect(text(other)).not.toContain("Lab room");
  });

  it("offers no robot command: mapping reads sensors only", () => {
    const html = load(clone(live));
    expect(Object.keys(buttons(html)).sort()).toEqual(["Continue Map", "Save Map", "Start New Map", "Stop"].sort());
    expect(text(html)).not.toMatch(/teleop|cmd_vel|goal/i);
  });
});

it("retains the cart map and disables commands when the simulator disconnects", () => {
  const html = renderToString(<SimulationNavigationPanel online={false} snapshot={{
    session: "cart-run", vehicle: "cart", ready: true, state: "Navigating",
    grid: live.grid, pose: live.pose, path: [[1, 1], [2, 2]], goal: { x: 2, y: 2, yaw: 0 },
    request_id: null, error: null, detail: "Moving to target",
  }} />);
  expect(text(panel(html, "SLAM Map (2D Occupancy Grid)"))).toContain("Last map");
  expect(text(html)).toContain("Showing the last map. Waiting for Gazebo to reconnect.");
  expect(buttons(panel(html, "Navigation Controls"))).toEqual({
    "Start Navigation": true, Pause: true, Cancel: true,
  });
});

it("opens the same Gazebo workspace before a simulator has connected", () => {
  useRobotStore.setState({ active: robot("booster_t2") });
  const html = renderToString(<MemoryRouter initialEntries={["/navigation"]}><NavigationPage /></MemoryRouter>);
  for (const title of ["SLAM Map (2D Occupancy Grid)", "Goal (Target Pose)", "Navigation Controls", "Navigation Status", "Head depth camera"]) {
    expect(html).toContain(`aria-label="${title}"`);
  }
  expect(text(html)).toContain("Start Gazebo to receive the map and enable navigation.");
  expect(html).not.toContain('aria-label="Mapping"');
});

it("shows the session-relative coordinates, measured velocity and SDK command below the map", () => {
  const html = renderToString(<SimulationNavigationPanel snapshot={{
    session: "cart-run", vehicle: "cart", ready: true, state: "Navigating",
    grid: live.grid, pose: live.pose, path: [], goal: { x: 6, y: -1, yaw: 0 },
    origin: { x: 4, y: -3 }, velocity: { linear_mps: 0.3, angular_radps: -0.4 },
    move_command: { vx: 0.26, vy: 0, vyaw: -0.55 },
    request_id: null, error: null, detail: null,
  }} />);
  const output = text(panel(html, "State console"));
  expect(html.indexOf('aria-label="State console"')).toBeGreaterThan(html.indexOf('aria-label="SLAM Map (2D Occupancy Grid)"'));
  expect(output).toContain("Start origin x 0.00 m y 0.00 m");
  expect(output).toContain("Target position x 2.00 m y 2.00 m");
  expect(output).toContain("Current velocity 0.30 m/s yaw -0.40 rad/s");
  expect(output).toContain("SDK Move command vx 0.26 m/s vy 0.00 m/s vyaw -0.55 rad/s");
});
