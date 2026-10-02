import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot, SocketState } from "@/types/api";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import { TeleopPage } from "./TeleopPage";

function load(snapshot: DashboardSnapshot | null, socket: SocketState = "CONNECTED") {
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() : null,
    connection: { socket, attempt: 0, nextRetryAt: null, lastError: null },
  });
  return renderToString(
    <MemoryRouter>
      <TeleopPage />
    </MemoryRouter>,
  );
}

describe("TeleopPage", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));

  it("renders every section of the keyboard teleop layout", () => {
    const html = load(mockSnapshot as DashboardSnapshot);
    for (const text of [
      "Teleoperation (Keyboard Only)",
      "KEYBOARD MODE",
      "Current Command (Software)",
      "Teleop Status (From ROS 2)",
      "Velocity Presets (Keyboard)",
      "Motion Limits (Development)",
      "Help (Keyboard Shortcuts)",
      "Keyboard Controls",
      "STOP (All Motion)",
    ]) {
      expect(html).toContain(text);
    }
    expect(html).toContain("MOCK");
    expect(html).not.toContain("failed to render");
  });

  it("never shows a fake camera feed", () => {
    const html = load(mockSnapshot as DashboardSnapshot);
    expect(html).toContain("NO SIGNAL");
    expect(html).not.toContain("LIVE");
  });

  it("idle keyboard requests zero velocity within limits", () => {
    const html = load(mockSnapshot as DashboardSnapshot);
    expect(html.match(/0\.00(<!-- -->)? <small>/g)?.length).toBe(3);
    expect(html).toContain("±1.50");
    expect(html).toContain("±0.50");
    expect(html).toContain("±1.00");
  });

  it("explains why keyboard control is blocked", () => {
    expect(load(mockSnapshot as DashboardSnapshot, "RECONNECTING")).toContain("Backend link not live");
    expect(load(rosNoData as DashboardSnapshot)).toContain("Teleop node not running");
  });
});
