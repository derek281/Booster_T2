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
    expect(using(/localStorage/)).toEqual(["layouts/useSidebarCollapsed.ts", "utils/theme.ts"]);
  });

  it("never sets a payload robot_id from the active robot", () => {
    expect(using(/robot_id\s*[:=][^,;\n]*\bactive/)).toEqual([]);
  });

  it("reads the raw snapshot only in the identity-gated places", () => {
    expect(using(/\(s\)\s*=>\s*\(?s\.snapshot\b/)).toEqual(["hooks/useLiveView.ts", "layouts/DashboardLayout.tsx"]);
  });

  it("reads robot-specific config only through the identity gate", () => {
    // Sidebar and SettingsPage use global config fields (version, mode, network).
    expect(using(/\(s\)\s*=>\s*s\.config\b/)).toEqual(["hooks/useRobotIdentity.ts", "layouts/Sidebar.tsx", "pages/SettingsPage.tsx"]);
  });

  it("sends teleop commands only through the robot-scoped client (Stage 14)", () => {
    // The deprecated /api/teleop/* aliases are for external callers only.
    expect(using(/\/api\/teleop\b/)).toEqual([]);
    expect(using(/\/teleop\/(cmd-vel|deadman|execute-request|stop)\b/)).toEqual([]);
    // Every teleop client is built for the active robot of the one robot store.
    const callers = using(/\bapi\.teleop\b/);
    expect(callers).toEqual(["components/navigation/NavPanels.tsx", "hooks/useKeyboardTeleop.ts"]);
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

  it("needs no robot-specific motion field and never requests physical execution (Stages 16-18)", () => {
    // Booster facts (t2_support, sdk_call, section) are optional extensions, never read by name.
    expect(using(/\b(sdk_call|t2_support|T2Support|DRY_RUN_OK|execution_path)\b/)).toEqual([]);
    // One place sends motion requests, with the page's modes only: dry run and simulate.
    expect(using(/\.request\(\s*actionId/)).toEqual(["services/robotMotions.ts"]);
    expect(code("services/robotMotions.ts")).toMatch(/client\.request\(actionId, mode, closure, requestId\)/);
    expect(code("services/robotMotions.ts")).toMatch(/type PageMotionMode = "dry_run" \| "simulate";/);
    expect(using(/["']physical["']/)).toEqual(["types/motions.ts"]); // the mode type mirror only
    expect(using(/["']execute["']/)).toEqual([]);
  });

  it("validates identity wherever robot-specific REST data is fetched", () => {
    for (const f of using(/api\.(motions|ai|status)\b/)) {
      expect(code(f), f).toMatch(/robotIdentity|useRobotIdentity/);
    }
  });
});
