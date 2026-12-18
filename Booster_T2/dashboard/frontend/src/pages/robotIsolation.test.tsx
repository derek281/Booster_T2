/**
 * Stage 05.06 page integration: every snapshot-driven page shows robot data
 * only when the snapshot's robot_id is the active robot. With another robot
 * active (test-only "available" Unitree R1) or with no identity, Booster
 * values must not appear as if they were the active robot's.
 */
import type { ComponentType } from "react";
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useAiContextStore, useAiTasksStore } from "@/stores/aiStore";
import { useConfigStore } from "@/stores/configStore";
import { useManipulationStore } from "@/stores/manipulationStore";
import { useMappingStore } from "@/stores/mappingStore";
import { useSensorStore } from "@/stores/sensorStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import registered from "@/test/fixtures/robots.json";
import rosRobot from "@/test/fixtures/snapshot_ros_robot.json";
import boosterAiContext from "@/test/fixtures/ai_context_booster.json";
import configSchema from "@/test/fixtures/config_schema.json";
import boosterAiTasks from "@/test/fixtures/ai_tasks_booster.json";
import boosterManipulation from "@/test/fixtures/manipulation_booster_dry_run.json";
import boosterMapping from "@/test/fixtures/mapping_booster_live.json";
import boosterSensors from "@/test/fixtures/sensors_booster_mock.json";
import { CONFIG } from "@/test/fixtures/config";
import { boosterRos, healthWith } from "@/test/healthFixtures";
import type { DashboardSnapshot, JointState } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import type { AiContext, TaskList } from "@/types/aiTasks";
import type { ConfigView } from "@/types/config";
import type { ManipulationSnapshot } from "@/types/manipulation";
import type { MappingStatus } from "@/types/mapping";
import type { SensorSnapshot } from "@/types/sensors";
import { AiPage } from "./AiPage";
import { ManipulationPage } from "./ManipulationPage";
import { NavigationPage } from "./NavigationPage";
import { OverviewPage } from "./OverviewPage";
import { SensorsPage } from "./SensorsPage";
import { SettingsPage } from "./SettingsPage";
import { TeleopPage } from "./TeleopPage";

const ROBOTS = registered as RobotDescriptor[];
const booster = ROBOTS[0]!;
const unitree: RobotDescriptor = { ...ROBOTS[1]!, integration_state: "available", selectable: true };

function boosterSnapshot(): DashboardSnapshot {
  const snap = structuredClone(rosRobot) as DashboardSnapshot;
  snap.robot_state.joints = [
    { index: 0, name: "head_yaw", q: 0.1, dq: 0, tau: 0, temp_c: 41, lost: 0 } as JointState,
  ];
  snap.robot_state.joint_layout = "T2 (SDK JointIndexWith7DofArm)";
  return snap;
}

const config = CONFIG;

/** The same robot's robot-scoped REST snapshot (Stages 23, 26, 27, 28), with the telemetry snapshot's identity. */
function sameIdentity<T extends { robot_id: string }>(snapshot: DashboardSnapshot | null, fixture: unknown): T | null {
  if (!snapshot) return null;
  const { robot_id: _drop, ...rest } = structuredClone(fixture) as T;
  return ("robot_id" in snapshot ? { ...rest, robot_id: snapshot.robot_id } : rest) as T;
}

function render(Page: ComponentType, snapshot: DashboardSnapshot | null, active: RobotDescriptor | null) {
  useRobotStore.setState({ robots: [booster, unitree], active, status: active ? "ready" : "loading" });
  // Stage 11 health of the active robot (Overview reads it; other pages ignore it).
  useHealthStore.setState({
    health: healthWith(active?.id ?? "booster_t2", { booster_t2: boosterRos() }),
    receivedAt: performance.now(),
    error: null,
  });
  useSensorStore.setState({ snapshot: sameIdentity<SensorSnapshot>(snapshot, boosterSensors), receivedAt: snapshot ? performance.now() : null, error: null });
  useMappingStore.setState({ snapshot: sameIdentity<MappingStatus>(snapshot, boosterMapping), receivedAt: snapshot ? performance.now() : null, error: null });
  useManipulationStore.setState({ snapshot: sameIdentity<ManipulationSnapshot>(snapshot, boosterManipulation), receivedAt: snapshot ? performance.now() : null, error: null });
  useAiContextStore.setState({ snapshot: sameIdentity<AiContext>(snapshot, boosterAiContext), receivedAt: snapshot ? performance.now() : null, error: null });
  useAiTasksStore.setState({ snapshot: sameIdentity<TaskList>(snapshot, boosterAiTasks), receivedAt: snapshot ? performance.now() : null, error: null });
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() : null,
    connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
    config,
  });
  return renderToString(
    <MemoryRouter initialEntries={[Page === NavigationPage ? "/navigation?view=mapping" : "/"]}>
      <Page />
    </MemoryRouter>,
  );
}

/** A value each page shows only from Booster's live snapshot. */
const PAGES: [string, ComponentType, string][] = [
  ["Overview", OverviewPage, "max 45 °C"],
  ["Sensors", SensorsPage, "head_yaw"],
  ["Navigation", NavigationPage, "69 (60 in memory)"],
  ["Manipulation", ManipulationPage, "Open Left Hand"],
  ["AI", AiPage, "Requestable actions"],
];

describe("robot-scoped pages", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));

  it.each(PAGES)("%s renders Booster data when Booster is active", (_name, Page, marker) => {
    expect(render(Page, boosterSnapshot(), booster)).toContain(marker);
  });

  it.each(PAGES)("%s hides Booster data while another robot is active", (_name, Page, marker) => {
    const html = render(Page, boosterSnapshot(), unitree);
    expect(html).not.toContain(marker);
    expect(html).not.toContain("failed to render");
  });

  it.each(PAGES)("%s hides data that has no robot identity", (_name, Page, marker) => {
    const { robot_id: _drop, ...anonymous } = boosterSnapshot();
    expect(render(Page, anonymous as unknown as DashboardSnapshot, booster)).not.toContain(marker);
  });

  it.each(PAGES)("%s hides robot data before the active robot is known", (_name, Page, marker) => {
    expect(render(Page, boosterSnapshot(), null)).not.toContain(marker);
  });

  it("matching data shows again once the active robot matches", () => {
    expect(render(OverviewPage, boosterSnapshot(), unitree)).not.toContain("max 45 °C");
    expect(render(OverviewPage, boosterSnapshot(), booster)).toContain("max 45 °C");
  });

  it("Teleop offers no controls for another robot and shows none of Booster's data", () => {
    const html = render(TeleopPage, boosterSnapshot(), unitree);
    expect(html).toContain("Teleop is not available for Unitree R1");
    expect(html).toContain("Keyboard control unavailable");
    expect(html).not.toContain("kb__pad");
    expect(html).not.toContain("Teleop path status");
  });

  it("Overview names the active robot from the registry, never the feed's robot", () => {
    expect(render(OverviewPage, boosterSnapshot(), booster)).toContain(">Booster T2</h3>");
    const other = render(OverviewPage, boosterSnapshot(), unitree);
    expect(other).toContain(">Unitree R1</h3>");
    expect(other).not.toContain(">Booster T2</h3>");
    expect(other).not.toContain("T2 · 31 DoF"); // Booster feed config never shown for another robot
  });

  it("Settings labels every section with its own robot, whichever robot is active (Stage 31)", () => {
    useConfigStore.setState({ view: structuredClone(configSchema) as ConfigView, drafts: {}, rejected: [], result: null, error: null });
    for (const active of [booster, unitree]) {
      const html = render(SettingsPage, boosterSnapshot(), active);
      expect(html).toContain(">Booster T2</h2>");
      expect(html).toContain(">Unitree R1</h2>");
      expect(html).toContain("T2 · 31 DoF"); // only inside the Booster T2 section
      expect(html.indexOf("T2 · 31 DoF")).toBeGreaterThan(html.indexOf(">Booster T2</h2>"));
      expect(html.indexOf("T2 · 31 DoF")).toBeLessThan(html.indexOf(">Unitree R1</h2>"));
    }
  });
});
