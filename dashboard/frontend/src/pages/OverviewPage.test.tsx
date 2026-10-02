/**
 * Render smoke tests for the Overview page using real backend snapshots
 * (fixtures captured from /api/status). Server-side rendering keeps these
 * fast and browser-free; they guard against crashes and fake-live display.
 */
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import type { StateCreator } from "zustand";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot, SocketState } from "@/types/api";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import rosNoData from "@/test/fixtures/snapshot_ros_no_data.json";
import rosRobot from "@/test/fixtures/snapshot_ros_robot.json";
import { OverviewPage } from "./OverviewPage";

// During server rendering Zustand reads the store's *initial* state. Point the
// server snapshot at the current state so tests can set state before render.
vi.mock("zustand", async (importOriginal) => {
  const z = await importOriginal<typeof import("zustand")>();
  const impl = (createState: StateCreator<object>) => {
    const api = z.createStore(createState);
    api.getInitialState = api.getState;
    const hook = (selector: (s: unknown) => unknown) => z.useStore(api, selector as never);
    return Object.assign(hook, api);
  };
  return { ...z, create: (createState?: StateCreator<object>) => (createState ? impl(createState) : impl) };
});

function load(snapshot: DashboardSnapshot | null, socket: SocketState = "CONNECTED", ageMs = 0) {
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() - ageMs : null,
    connection: { socket, attempt: socket === "CONNECTED" ? 0 : 2, nextRetryAt: null, lastError: "Connection closed (1006)" },
  });
  return renderToString(
    <MemoryRouter>
      <OverviewPage />
    </MemoryRouter>,
  );
}

describe("OverviewPage", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));

  it("renders the mock snapshot and labels it as mock", () => {
    const html = load(mockSnapshot as DashboardSnapshot);
    expect(html).toContain("MOCK DATA");
    for (const title of ["Robot Status", "Motion Status", "System Health", "Capabilities", "Recent Logs", "Live Telemetry"]) {
      expect(html).toContain(title);
    }
    for (const label of ["Robot", "ROS 2", "Backend", "Network", "Sensors", "Perception", "Navigation", "AI"]) {
      expect(html).toContain(`>${label}<`);
    }
    expect(html).not.toContain("failed to render");
  });

  it("renders ROS mode without data as unavailable, not as values", () => {
    const html = load(rosNoData as DashboardSnapshot);
    expect(html).toContain("ROS 2 LIVE");
    expect(html).not.toContain("MOCK DATA");
    expect(html).toContain("N/A");
    expect(html).toContain("Disconnected");
    expect(html).not.toContain("WALKING");
    expect(html).not.toContain("failed to render");
  });

  it("renders real robot state from robot topics", () => {
    const html = load(rosRobot as DashboardSnapshot);
    expect(html).toContain("WALKING");
    expect(html).toContain("HUMANLIKE GAIT");
    expect(html).toContain("Is ready");
    expect(html).toContain("3 · max 45 °C");
    expect(html).toContain("0.50, 0.10 m");
    expect(html).not.toContain("MOCK DATA");
  });

  it("shows a connecting state before the first snapshot", () => {
    expect(load(null, "CONNECTING")).toContain("Connecting to dashboard backend");
    expect(load(null, "RECONNECTING")).toContain("No telemetry from backend");
  });

  it("marks everything not-live when the backend link is lost", () => {
    const html = load(mockSnapshot as DashboardSnapshot, "RECONNECTING");
    expect(html).toContain("Backend link lost");
    expect(html).toContain("panel--frozen");
  });

  it("marks data not-live when snapshots stop arriving", () => {
    expect(load(mockSnapshot as DashboardSnapshot, "CONNECTED", 5000)).toContain("Telemetry delayed");
  });
});
