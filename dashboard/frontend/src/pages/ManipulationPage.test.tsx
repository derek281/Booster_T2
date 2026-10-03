import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { ArmStatePanel, EndEffectorPanel, RecentActionsPanel } from "@/components/manipulation/ManipPanels";
import type { Motions } from "@/hooks/useMotions";
import { useTelemetryStore } from "@/stores/telemetryStore";
import catalogFixture from "@/test/fixtures/motion_catalog.json";
import dampingRecord from "@/test/fixtures/motion_record_damping.json";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import type { DashboardSnapshot, JointState } from "@/types/api";
import type { MotionCatalog, MotionRequestRecord } from "@/types/motions";
import { ManipulationPage } from "./ManipulationPage";

const text = (html: string) => html.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");

const T2_ARM = ["shoulder_pitch", "shoulder_roll", "elbow_pitch", "elbow_yaw", "wrist_pitch", "wrist_yaw", "hand_roll"];

function motions(overrides: Partial<Motions> = {}): Motions {
  return {
    catalog: catalogFixture as MotionCatalog,
    catalogError: null,
    loading: false,
    refreshCatalog: async () => undefined,
    log: [],
    last: null,
    status: null,
    statusError: null,
    pending: null,
    requestError: null,
    dryRun: async () => undefined,
    simulate: async () => undefined,
    ...overrides,
  };
}

function snapWithArms(): DashboardSnapshot {
  const s = structuredClone(mockSnapshot) as DashboardSnapshot;
  s.robot_state.joints = Array.from({ length: 29 }, (_, i): JointState => {
    const side = i >= 2 && i <= 8 ? "left" : i >= 9 && i <= 15 ? "right" : null;
    const name = side ? `${side}_${T2_ARM[side === "left" ? i - 2 : i - 9]}` : `j${i}`;
    return { index: i, name, q: i === 4 ? 0.28 : 0, dq: 0, tau: 0, temp_c: 40, lost: 0 };
  });
  s.robot_state.joint_layout = "T2 (SDK JointIndexWith7DofArm)";
  return s;
}

const live = { tone: "ok" as const, label: "OK", live: true, detail: "" };

describe("ManipulationPage", () => {
  beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));

  it("renders every section of the mockup", () => {
    const html = renderToString(
      <MemoryRouter>
        <ManipulationPage />
      </MemoryRouter>,
    );
    for (const title of ["Head Camera (Manipulation View)", "Detections (Head Camera)", "Selected Target", "3D View (Robot + Target)",
      "Arm &amp; Hand State", "End Effector Control", "Arm Motion Control", "Target &amp; Grasp", "Manipulation Sequence",
      "Execution Status", "Recent Actions", "SDK (Built-in)", "Teleop (Keyboard)", "Dexterous Hand"]) {
      expect(html).toContain(title);
    }
    expect(html).not.toContain("failed to render");
  });

  it("shows the 7 arm joints per side from /low_state; hand state is N/A", () => {
    const t = text(renderToString(<ArmStatePanel snap={snapWithArms()} health={live} />));
    expect(t).toContain("Elbow P 0.28 rad");
    expect(t.match(/Hand Roll/g)).toHaveLength(2);
    expect(t).toMatch(/Hand State N\/A/);
  });

  it("Open / Close request the real catalog action for the chosen end effector", () => {
    const hand = renderToString(<EndEffectorPanel motions={motions()} effector="dexterous_hand" />);
    expect(hand).toContain("ControlDexterousHand(LEFT, ...)");
    const grip = renderToString(<EndEffectorPanel motions={motions()} effector="gripper" />);
    expect(text(grip)).toContain("Gripper Control");
    // Stop and named grasp presets are not in the SDK.
    expect(hand).toMatch(/<button[^>]*disabled[^>]*>Stop</);
    for (const preset of ["Power Grasp", "Pinch", "Tripod", "Lateral", "Hook", "Point"]) {
      expect(hand).toMatch(new RegExp(`<button[^>]*disabled[^>]*>${preset}<`));
    }
    // Custom grasp (ControlDexterousHand with one closure) only for the hand.
    expect(hand).not.toMatch(/<input[^>]*type="range"[^>]*disabled/);
    expect(hand).toMatch(/<button[^>]*class="mbtn mbtn--accent"(?![^>]*disabled)[^>]*>Execute</);
    expect(grip).toMatch(/<input[^>]*type="range"[^>]*disabled/);
  });

  it("Recent Actions lists only manipulation dry runs", () => {
    const handRecord = { ...(dampingRecord as MotionRequestRecord), seq: 2, action_id: "hand_open_left", label: "Open Left Hand", category: "dexterous_hand" as const };
    const html = text(renderToString(<RecentActionsPanel motions={motions({ log: [handRecord, dampingRecord as MotionRequestRecord] })} />));
    expect(html).toContain("Open Left Hand");
    expect(html).not.toContain("Damping");
  });
});
