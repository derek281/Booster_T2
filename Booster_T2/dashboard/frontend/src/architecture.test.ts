/**
 * Stage 05.07 frontend architecture guards (robot identity and isolation).
 * Reads source files as text; test files are excluded so they may stub.
 */
import { readdirSync, readFileSync } from "node:fs";
import { join, relative } from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";

const SRC = fileURLToPath(new URL(".", import.meta.url));
const files = readdirSync(SRC, { recursive: true, encoding: "utf8" })
  .filter((f) => /\.(ts|tsx)$/.test(f) && !/\.test\.tsx?$/.test(f) && !f.startsWith("test/"))
  .map((f) => relative(SRC, join(SRC, f)).split("\\").join("/"));
const source = Object.fromEntries(files.map((f) => [f, readFileSync(join(SRC, f), "utf8")]));
const code = (f: string) => source[f]!.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
const using = (pattern: RegExp) => files.filter((f) => pattern.test(code(f))).sort();

describe("frontend architecture (Stage 05)", () => {
  it("imports no robot SDK, ROS or DDS client", () => {
    expect(using(/from\s+["'][^"']*(unitree|booster_robotics|rclpy|roslib|rosbridge|cyclonedds)/i)).toEqual([]);
  });

  it("has exactly one active-robot store", () => {
    expect(using(/\bactive\s*:\s*RobotDescriptor\b/)).toEqual(["stores/robotStore.ts"]);
  });

  it("talks to the backend only through apiClient and the telemetry socket", () => {
    expect(using(/\bfetch\s*\(/)).toEqual(["services/apiClient.ts"]);
    expect(using(/new\s+WebSocket\s*\(/)).toEqual(["services/telemetrySocket.ts"]);
  });

  it("never reloads the page and keeps no robot state in browser storage", () => {
    expect(using(/location\.reload/)).toEqual([]);
    expect(using(/localStorage/)).toEqual(["utils/theme.ts"]);
  });

  it("never sets a payload robot_id from the active robot", () => {
    expect(using(/robot_id\s*[:=][^,;\n]*\bactive/)).toEqual([]);
  });

  it("reads the raw snapshot only in the identity-gated places", () => {
    // useRobotScopedSnapshot (Stages 23–26) gates every robot-scoped REST snapshot on its robot_id.
    expect(using(/\(s\)\s*=>\s*\(?s\.snapshot\b/)).toEqual(["hooks/useLiveView.ts", "hooks/useRobotScopedSnapshot.ts", "layouts/DashboardLayout.tsx"]);
  });

  it("reads robot-specific config only through the identity gate", () => {
    // The top bar's status menu uses global config fields (version, mode). Stage 31: Settings reads the robot-neutral schema instead.
    expect(using(/\(s\)\s*=>\s*s\.config\b/)).toEqual(["hooks/useRobotIdentity.ts", "layouts/TopStatusBar.tsx"]);
  });

  it("sends teleop commands only through the robot-scoped client (Stage 14)", () => {
    // The deprecated /api/teleop/* aliases are for external callers only.
    expect(using(/\/api\/teleop\b/)).toEqual([]);
    expect(using(/\/teleop\/(cmd-vel|deadman|execute-request|stop)\b/)).toEqual([]);
    // Every teleop client is built for the active robot of the one robot store.
    // Stage 26: Navigation no longer sends the teleop STOP (G14); only the keyboard teleop does.
    const callers = using(/\bapi\.teleop\b/);
    expect(callers).toEqual(["hooks/useKeyboardTeleop.ts"]);
    for (const f of callers) {
      expect(code(f), f).toMatch(/useRobotStore\(\(s\) => s\.active\?\.id/);
      expect(code(f), f).toMatch(/\bapi\.teleop\(robotId\)/);
      expect(code(f), f).not.toMatch(/api\.teleop\(\s*["'`]/); // never a literal robot id
    }
  });

  it("reads and requests motions only through the robot-scoped client (Stage 15)", () => {
    // The deprecated /api/motions/* aliases are for external callers only.
    expect(using(/\/api\/motions\b/)).toEqual([]);
    expect(using(/["'`/]motions\/(catalog|log)\b|\/request["'`]/).filter((f) => f !== "services/apiClient.ts")).toEqual([]);
    // One caller, bound to the active robot of the one robot store.
    expect(using(/\bapi\.motions\b/)).toEqual(["hooks/useMotions.ts"]);
    expect(code("hooks/useMotions.ts")).toMatch(/useActiveRobotId\(\)/);
    expect(code("hooks/useMotions.ts")).toMatch(/\bapi\.motions\(id\)/);
    expect(code("hooks/useMotions.ts")).not.toMatch(/api\.motions\(\s*["'`]/); // never a literal robot id
  });

  it("needs no robot-specific motion field; only the motion service may request physical execution (Stages 16-18; 2026-10-07)", () => {
    // Booster facts (t2_support, sdk_call, section) are optional extensions, never read by name.
    expect(using(/\b(sdk_call|t2_support|T2Support|DRY_RUN_OK|execution_path)\b/)).toEqual([]);
    // One place sends motion requests (and one manipulation requests, Stage 27), with software modes only.
    expect(using(/\.request\(\s*actionId/)).toEqual(["services/robotManipulation.ts", "services/robotMotions.ts"]);
    expect(code("services/robotManipulation.ts")).toMatch(/type ManipulationMode = "dry_run" \| "simulate";/);
    expect(code("services/robotMotions.ts")).toMatch(/client\.request\(actionId, mode, closure, requestId\)/);
    // Execute (Motions page) is a physical request the backend's physical execution policy decides.
    expect(code("services/robotMotions.ts")).toMatch(/type PageMotionMode = "dry_run" \| "simulate" \| "physical";/);
    expect(using(/["']physical["']/)).toEqual([
      "components/motions/ActionCard.tsx", "services/robotMotions.ts", "types/motions.ts", "utils/capabilityAvailability.ts",
    ]);
    expect(using(/["']execute["']/)).toEqual([]);
  });

  it("validates identity wherever robot-specific REST data is fetched", () => {
    // Stage 28: AI reads use the shared robot-scoped hook (identity-gated); AI commands check isCurrent + robot_id.
    for (const f of using(/api\.(motions|ai|status)\b/)) {
      expect(code(f), f).toMatch(/robotIdentity|useRobotIdentity|useRobotScopedSnapshot|isCurrent/);
    }
  });
});

describe("Sensors page (Stage 23, robot-neutral)", () => {
  const sensorFiles = files.filter((f) => f.startsWith("components/sensors/") || f === "pages/SensorsPage.tsx");

  it("reads only the common sensor model, never the Booster-shaped telemetry snapshot", () => {
    expect(sensorFiles.length).toBeGreaterThan(5);
    for (const f of sensorFiles) {
      expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|RobotLiveState|robot_state\b|JointState\b/);
    }
  });

  it("knows no robot: no robot names, topics, layouts or joint counts", () => {
    for (const f of sensorFiles) {
      expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|low_state|lowstate|JointIndexWith7DofArm|stereo|\b(29|26)\b/i);
    }
  });

  it("sensor data reaches the page only through the robot-scoped sensor route", () => {
    expect(using(/\bapi\.sensors\b/)).toEqual(["hooks/useRobotSensors.ts"]);
    // The microphone (status, level, live sound) only through its robot-scoped hook.
    expect(using(/\bapi\.audio\b/)).toEqual(["hooks/useRobotAudio.ts"]);
    expect(using(/\buseSensorStore\b/)).toEqual(["hooks/useRobotSensors.ts", "stores/sensorStore.ts"]);
  });
});

describe("Safety page (Stage 24, observation only)", () => {
  const safetyFiles = files.filter((f) => f.startsWith("components/safety/") || f === "pages/SafetyPage.tsx" || f === "utils/safetyView.ts");

  it("has no control and no handler: nothing can enable, accept, arm or bypass", () => {
    expect(safetyFiles.length).toBeGreaterThanOrEqual(3);
    for (const f of safetyFiles) {
      expect(code(f), f).not.toMatch(/<button|<input|<select|onClick|onChange|role="switch"|\bpost\b|\bfetch\b/);
    }
  });

  it("reads the safety status only through the robot-scoped GET client", () => {
    expect(using(/\bapi\.safety\b/)).toEqual(["hooks/useRobotSafety.ts"]);
    expect(code("services/apiClient.ts")).toMatch(/safety: \(robotId: RobotId\) => forRobot\(robotId, \(\) => request<SafetySnapshot>\(safetyUrl\(robotId\)\)\)/);
    expect(using(/post<[^>]*>\(safetyUrl/)).toEqual([]);
  });

  it("never shows unknown in a healthy tone and never labels STOP an emergency stop", () => {
    expect(code("utils/safetyView.ts")).toMatch(/UNKNOWN: "neutral"/);
    for (const f of safetyFiles) expect(code(f), f).not.toMatch(/e-?stop/i);
  });
});

describe("Perception page (2026-10-07: the dashboard's own perception functions)", () => {
  const perceptionFiles = files.filter(
    (f) => f.startsWith("components/perception/") || f === "pages/PerceptionPage.tsx" || f === "types/perceptionRuntime.ts",
  );

  it("knows no robot: no robot names, vendors or SDK clients", () => {
    expect(perceptionFiles.length).toBeGreaterThanOrEqual(3);
    for (const f of perceptionFiles) {
      expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|VisionClient/i);
    }
  });

  it("shows only the frames the backend processed: no socket, object URL or raw camera decode", () => {
    for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/new WebSocket|createObjectURL|telemetrySocket|fetchCameraFrame|rawImage/);
  });

  it("reads and switches perception functions only through the robot-scoped client", () => {
    expect(using(/\bapi\.perceptionRuntime\b/)).toEqual(["hooks/usePerceptionRuntime.ts"]);
    expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/useRobotScopedSnapshot/);
    expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/current\.current === id && status\.robot_id === id/);
  });

  it("offers no command: perception switches only run or stop analysis", () => {
    for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|useKeyboardTeleop|useMotions/);
  });
});

describe("Navigation page (RTAB-Map mapping)", () => {
  const navFiles = files.filter(
    (f) =>
      f.startsWith("components/navigation/") ||
      ["pages/NavigationPage.tsx", "hooks/useRobotMapping.ts", "hooks/useOccupancyGrid.ts", "stores/mappingStore.ts", "utils/occupancyGrid.ts"].includes(f),
  );

  it("never reaches a command path: mapping reads the robot's sensors only", () => {
    expect(navFiles.length).toBeGreaterThanOrEqual(7);
    for (const f of navFiles) {
      expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|ai)\b|teleopCommandUrl|useKeyboardTeleop|cmdVel|navigation\/goal|navigation\/cancel/);
    }
  });

  it("reads and runs mapping only through the robot-scoped client", () => {
    expect(using(/\bapi\.mapping\b/)).toEqual(["hooks/useRobotMapping.ts"]);
    expect(code("hooks/useRobotMapping.ts")).toMatch(/useRobotScopedSnapshot/);
    expect(code("hooks/useRobotMapping.ts")).toMatch(/current\.current === id && status\.robot_id === id/);
    expect(using(/\bfetchMapGrid\b/)).toEqual(["hooks/useOccupancyGrid.ts", "services/apiClient.ts"]);
    expect(code("hooks/useOccupancyGrid.ts")).toMatch(/headers\.get\("X-Robot-Id"\) !== activeId/);
    // The page sends no navigation goal and no navigation stop (no robot offers them).
    expect(using(/navigation\/goal|navigation\/cancel|\bapi\.navigation\b/)).toEqual([]);
  });

  it("keeps generic mapping independent from the deployment and Gazebo UI", () => {
    for (const f of navFiles.filter((name) => !["pages/NavigationPage.tsx", "components/navigation/PhysicalRobotViews.tsx", "components/navigation/SimulationNavigation.tsx", "components/navigation/PhysicalMapNavigation.tsx"].includes(name))) {
      expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|low_state|imu\/data|\/camera\/|\bnav2\b|move_base/i);
    }
    expect(using(/api\.submitSimulationNavigation\(/)).toEqual(["components/navigation/SimulationNavigation.tsx"]);
  });
});

describe("Manipulation page (Stage 27)", () => {
  const manipFiles = files.filter(
    (f) => f.startsWith("components/manipulation/") || ["pages/ManipulationPage.tsx", "services/robotManipulation.ts", "hooks/useRobotManipulation.ts", "stores/manipulationStore.ts"].includes(f),
  );

  it("reads only the common manipulation model and knows no robot, layout or SDK call", () => {
    expect(manipFiles.length).toBeGreaterThanOrEqual(5);
    for (const f of manipFiles) {
      expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|robot_state|low_state|useMotions|api\.motions|motionUrls/);
      expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|JointIndexWith7DofArm|ControlDexterousHand|ControlGripper|sdk_call|t2_support|GetActionList|\.png/i);
    }
  });

  it("has no low-level arm control: no joint, motor, Cartesian or trajectory command", () => {
    for (const f of manipFiles) expect(code(f), f).not.toMatch(/lowcmd|joint_command|setJoint|motor_cmd|cartesian\s*\(|trajectory|inverseKinematics|\bik\(/i);
    expect(using(/manipulation\/request/)).toEqual(["services/apiClient.ts"]);
  });

  it("sends manipulation requests only for an explicit robot through the robot-scoped client", () => {
    expect(using(/\bapi\.manipulation\(/).sort()).toEqual(["components/manipulation/ManipPanels.tsx", "hooks/useRobotManipulation.ts"]);
    expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/api\.manipulation\(commandRobot\)/);
    expect(code("components/manipulation/ManipPanels.tsx")).not.toMatch(/api\.manipulation\(\s*["'`]/);
  });

  it("offers a request control only for an action the robot offers in the selected mode", () => {
    expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/snapshot\.commands\.supported && mode !== null && a\.modes\.includes\(mode\)/);
  });
});

describe("AI page (Stage 28)", () => {
  const aiFiles = files.filter(
    (f) => f.startsWith("components/ai/") || ["pages/AiPage.tsx", "services/robotTasks.ts", "hooks/useRobotAi.ts", "stores/aiStore.ts"].includes(f),
  );

  it("reads only common AI context, tasks and conversation; knows no robot, SDK or provider", () => {
    expect(aiFiles.length).toBeGreaterThanOrEqual(5);
    for (const f of aiFiles) {
      expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|robot_state|useMotions|api\.motions|api\.teleop|api\.manipulation|api\.navigation/);
      expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|sdk_call|ChangeMode|LowCmd|openai|anthropic|ollama|gpt-|apiKey|api_key/i);
    }
  });

  it("can never request physical execution or change the physical policy", () => {
    for (const f of aiFiles) expect(code(f), f).not.toMatch(/["']physical["']|policy_enabled|hardware_accept|physical_enabled/);
    expect(code("services/robotTasks.ts")).toMatch(/type TaskMode = "dry_run" \| "simulate";/);
  });

  it("sends AI task commands only for an explicit robot through the robot-scoped client", () => {
    expect(using(/\bapi\.ai\(/).sort()).toEqual(["components/ai/AiPanels.tsx", "hooks/useRobotAi.ts"]);
    expect(code("components/ai/AiPanels.tsx")).not.toMatch(/api\.ai\(\s*["'`]/);
    expect(using(/ai\/tasks|ai\/context|ai\/conversation/)).toEqual(["services/apiClient.ts"]);
    expect(using(/\/api\/ai\/state/)).toEqual([]);
  });
});


describe("Replay page (Stage 29)", () => {
  const replayFiles = files.filter(
    (f) => f.startsWith("components/replay/") || ["pages/ReplayPage.tsx", "services/replayPlayer.ts", "hooks/useReplay.ts", "stores/replayStore.ts", "utils/replayTimeline.ts"].includes(f),
  );

  it("has no command path: no teleop, motion, manipulation, navigation or AI client", () => {
    expect(replayFiles.length).toBeGreaterThanOrEqual(6);
    for (const f of replayFiles) {
      expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|useKeyboardTeleop|sendGoal|sendManipulation|runTask|proposeTask|requestMotion/);
    }
  });

  it("never writes or reads live state: no live, health, runtime or robot-scoped store, no telemetry socket", () => {
    for (const f of replayFiles) {
      expect(code(f), f).not.toMatch(/useTelemetryStore|useHealthStore|useSensorStore|useNavigationStore|useManipulationStore|useAi\w*Store|createRobotScopedStore|telemetrySocket|useLiveView|useSensorView/);
      // A session belongs to the robot that recorded it: the active selection is never read.
      expect(code(f), f).not.toMatch(/useActiveRobotId|useRobotIdentity|s\.active\b/);
    }
  });

  it("reads replay data only through the replay client", () => {
    expect(using(/\bapi\.replay\./).sort()).toEqual(["components/replay/ReplayPanels.tsx", "services/replayPlayer.ts"]);
    expect(using(/\/api\/replay\//)).toEqual(["services/apiClient.ts"]);
    expect(code("services/replayPlayer.ts")).not.toMatch(/\bpost\b|method:/);
  });
});

describe("Logs page (Stage 30)", () => {
  const logFiles = files.filter(
    (f) => f.startsWith("components/logs/") || ["pages/LogsPage.tsx", "services/logsQuery.ts", "hooks/useLogs.ts", "stores/logsStore.ts"].includes(f),
  );

  it("never renders log text as markup", () => {
    expect(logFiles.length).toBeGreaterThanOrEqual(5);
    expect(using(/dangerouslySetInnerHTML|innerHTML\s*=/)).toEqual([]);
  });

  it("never infers ownership from the active robot and sends no command", () => {
    for (const f of logFiles) {
      expect(code(f), f).not.toMatch(/useActiveRobotId|s\.active\b|robot_id\s*[:=][^,;\n]*active/);
      expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|\bpost</);
    }
  });
});

describe("Settings page (Stage 31)", () => {
  const settingsFiles = files.filter(
    (f) => f.startsWith("components/settings/") || ["pages/SettingsPage.tsx", "services/configActions.ts", "hooks/useConfigSchema.ts", "stores/configStore.ts"].includes(f),
  );

  it("is schema-driven: no robot identity, topic or limit written into the page", () => {
    expect(settingsFiles.length).toBeGreaterThanOrEqual(5);
    for (const f of settingsFiles) {
      expect(code(f), f).not.toMatch(/T2 · 31 DoF|booster|unitree|\/low_state|vx_max|robot_variant|useRobotConfig|s\.config\b/i);
    }
  });

  it("offers no physical-enable, acceptance, arming or safety-bypass control", () => {
    for (const f of settingsFiles) expect(code(f), f).not.toMatch(/enable physical|physical_enable|hardware accepted|arm robot|initiali[sz]e robot|bypass/i);
  });

  it("changes configuration only through the configuration client", () => {
    expect(using(/\bapi\.configChange\(/)).toEqual(["services/configActions.ts"]);
    expect(using(/\/api\/config\/values/)).toEqual(["services/apiClient.ts"]);
  });
});


describe("Configuration persistence UI (Stage 32)", () => {
  it("applies an import only through an explicit action, never from the preview", () => {
    expect(using(/\bapi\.configImportApply\(/)).toEqual(["services/configActions.ts"]);
    const preview = code("services/configActions.ts").split("export async function previewImport")[1]!.split("export function")[0]!;
    expect(preview).not.toMatch(/configImportApply|configChange|configRollback/);
  });
});
