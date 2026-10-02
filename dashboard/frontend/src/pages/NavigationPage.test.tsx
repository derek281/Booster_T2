import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { emptyTrail } from "@/stores/odometryTrail";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import type { DashboardSnapshot } from "@/types/api";
import { NavigationPage } from "./NavigationPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

function load(snapshot: DashboardSnapshot) {
  const odom = snapshot.robot_state.odometry;
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: performance.now(),
    connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
    odomTrail: odom?.x != null ? { points: [{ t: 0, x: odom.x, y: odom.y!, theta: odom.theta! }], recent: [] } : emptyTrail,
  });
  return renderToString(
    <MemoryRouter>
      <NavigationPage />
    </MemoryRouter>,
  );
}

function withPose(x: number, y: number, theta: number): DashboardSnapshot {
  const s = structuredClone(mockSnapshot) as DashboardSnapshot;
  s.robot_state.odometry = { x, y, theta };
  return s;
}

describe("NavigationPage", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null, odomTrail: emptyTrail }));

  it("renders every section of the mockup", () => {
    const html = load(withPose(0, 0, 0));
    for (const title of ["Head Camera (Navigation View)", "Waist Camera (Depth + Obstacle Detection)", "2D Map (Odometry)", "3D Map (Point Cloud)",
      "Navigation Status", "Current Pose", "Goal Pose", "Navigation Controls", "Path Planning", "Obstacle Detection (Waist Depth)",
      "Navigation Metrics", "Manual Goal", "Auto Explore", "Follow Me", "Waypoint"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("shows the real odometry pose and draws the robot", () => {
    const html = load(withPose(2.35, 1.12, Math.PI / 2));
    expect(text(html)).toContain("2.35 m");
    expect(text(html)).toContain("1.57 rad (90°)");
    expect(html).toContain('class="navmap__robot"');
  });

  it("draws the driven trail as a polyline", () => {
    useTelemetryStore.setState({ odomTrail: emptyTrail });
    const snap = withPose(1, 1, 0);
    load(snap);
    useTelemetryStore.setState({
      odomTrail: { points: [{ t: 0, x: 0, y: 0, theta: 0 }, { t: 1, x: 0.5, y: 0.5, theta: 0 }, { t: 2, x: 1, y: 1, theta: 0 }], recent: [] },
    });
    const html = renderToString(
      <MemoryRouter>
        <NavigationPage />
      </MemoryRouter>,
    );
    expect(html).toContain('points="0,0 0.5,-0.5 1,-1"');
    expect(text(html)).toContain("1.41 m"); // distance travelled
  });

  it("only Stop can be pressed; goal and mode controls are disabled", () => {
    const html = load(withPose(0, 0, 0));
    for (const label of ["Set Goal", "Cancel Goal", "Clear Map", "Pause", "Resume", "Manual Goal", "Auto Explore"]) {
      expect(html).toMatch(new RegExp(`<button[^>]*disabled[^>]*>(<svg.*?</svg>)?${label}<`));
    }
    expect(html).toMatch(/<button[^>]*class="navctl__btn navctl__btn--stop"(?![^>]*disabled)[^>]*>/);
  });

  it("without robot data shows no pose and no robot marker", () => {
    const html = load(rosNoData as DashboardSnapshot);
    expect(html).not.toContain('class="navmap__robot');
    expect(text(html)).toContain("No fresh odometry yet");
    expect(text(html)).toMatch(/x — y — yaw —/);
  });
});
