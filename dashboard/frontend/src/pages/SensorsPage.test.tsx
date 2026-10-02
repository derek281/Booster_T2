import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import type { DashboardSnapshot, JointState } from "@/types/api";
import { SensorsPage } from "./SensorsPage";

const T2_NAMES = ["head_yaw", "head_pitch"];

function withJoints(count: number, named: boolean): DashboardSnapshot {
  const snap = structuredClone(mockSnapshot) as DashboardSnapshot;
  snap.robot_state.joints = Array.from(
    { length: count },
    (_, i): JointState => ({ index: i, name: named ? (T2_NAMES[i] ?? `j${i}`) : null, q: -0.0001, dq: 0.5, tau: 1.25, temp_c: 40 + i, lost: 0 }),
  );
  snap.robot_state.joint_layout = named ? "T2 (SDK JointIndexWith7DofArm)" : null;
  return snap;
}

function load(snapshot: DashboardSnapshot | null) {
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() : null,
    connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
  });
  return renderToString(
    <MemoryRouter>
      <SensorsPage />
    </MemoryRouter>,
  );
}

describe("SensorsPage", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));

  it("renders every section of the mockup", () => {
    const html = load(withJoints(29, true));
    for (const title of ["Head Stereo Camera", "Abdominal / Waist Stereo Camera", "IMU (Body)", "Joint States", "Battery", "Temperature",
      "Cameras (All)", "LiDAR (If Equipped)", "Microphone (If Equipped)", "Other Sensors", "Grid", "Details", "Auto Refresh", "Open in New Window"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("shows live joint rows with SDK names and no negative zero", () => {
    const html = load(withJoints(29, true));
    expect(html).toContain("head_yaw");
    expect(html).toMatch(/>29</);
    expect(html).not.toContain("-0.00");
    expect(html).toMatch(/Head<\/span>.*41 °C/);
  });

  it("never guesses joint names for an unknown layout", () => {
    const html = load(withJoints(31, false));
    expect(html).toContain("joint 30");
    expect(html).not.toContain("head_yaw");
    expect(html).toContain("All Motors");
  });

  it("never shows sample data for sensors without a source", () => {
    const html = load(withJoints(29, true));
    const battery = html.slice(html.indexOf('aria-label="Battery"'), html.indexOf('aria-label="Temperature"'));
    expect(battery).toContain("SOC");
    expect(battery).not.toMatch(/\d+\s*%|\d+(\.\d+)?\s*V\b/); // no charge level or voltage
    expect(html).toContain("Battery state is not bridged to ROS 2 yet.");
    expect(html).toContain("Camera stream not integrated yet");
    expect(html).toContain("LiDAR not configured");
    expect(html).toMatch(/<button[^>]*disabled[^>]*>Configure/);
  });

  it("ROS mode without robot data shows no values", () => {
    const html = load(rosNoData as DashboardSnapshot);
    expect(html).toContain("No joint data from /low_state.");
    expect(html).toContain("No data");
    expect(html).not.toContain(">OK<");
  });
});
