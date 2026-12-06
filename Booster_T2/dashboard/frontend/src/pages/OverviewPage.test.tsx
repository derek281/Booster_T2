/**
 * Stage 12 Overview: robot-neutral summary of the active robot from the shared
 * Stage 10/11 health store and the identity-gated telemetry snapshot.
 * Health bodies derive from the backend's real /api/health (health_mock.json);
 * snapshots are real /api/status captures. Rendered server-side.
 */
import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it } from "vitest";
import { useHealthStore } from "@/stores/healthStore";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import { boosterRos, HEALTH, healthWith, issue } from "@/test/healthFixtures";
import mockSnapshot from "@/test/fixtures/snapshot_mock.json";
import registered from "@/test/fixtures/robots.json";
import rosRobot from "@/test/fixtures/snapshot_ros_robot.json";
import type { DashboardSnapshot, HealthResponse } from "@/types/api";
import type { RobotDescriptor } from "@/types/robots";
import { OverviewPage } from "./OverviewPage";

const ROBOTS = registered as RobotDescriptor[];
const booster = ROBOTS[0]!;
const unitree = ROBOTS[1]!;

interface Setup {
  active?: RobotDescriptor | null;
  registry?: "loading" | "ready" | "error";
  health?: HealthResponse | null;
  healthAgeMs?: number;
  healthError?: string | null;
  snapshot?: DashboardSnapshot | null;
}

function render({ active = booster, registry = "ready", health = HEALTH, healthAgeMs = 0, healthError = null, snapshot = mockSnapshot as DashboardSnapshot }: Setup = {}) {
  useRobotStore.setState({ robots: ROBOTS, active, status: registry, error: registry === "error" ? "Backend unreachable" : null, pending: null, selectError: null });
  useHealthStore.setState({ health, receivedAt: health ? performance.now() - healthAgeMs : null, error: healthError });
  useTelemetryStore.setState({
    snapshot,
    snapshotReceivedAt: snapshot ? performance.now() : null,
    connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
  });
  return renderToString(
    <MemoryRouter>
      <OverviewPage />
    </MemoryRouter>,
  );
}

/** Text of one status card: "<title> ... badge ... detail". */
function card(html: string, title: string): string {
  const start = html.indexOf(`>${title}</h3>`);
  if (start < 0) return "";
  const end = html.indexOf("</section>", start);
  return html.slice(start, end);
}

const badgeText = (fragment: string) => /class="badge badge--solid[^"]*"[^>]*>([^<]*)</.exec(fragment)?.[1];

describe("Overview (Stage 12)", () => {
  beforeEach(() => {
    useHealthStore.setState({ health: null, receivedAt: null, error: null });
  });

  it("shows the active robot's identity from the registry, not hard-coded", () => {
    const html = render();
    expect(html).toContain(">Booster T2</h3>");
    expect(html).toContain("Booster Robotics · T2 · <span class=\"mono\">booster_t2</span>");
    const other = render({ active: unitree, health: healthWith("unitree_r1") });
    expect(other).toContain(">Unitree R1</h3>");
    expect(other).toContain("Unitree Robotics · R1");
    expect(other).not.toContain(">Booster T2</h3>");
  });

  it("summarizes a healthy mock Booster with status cards", () => {
    const html = render();
    expect(badgeText(card(html, "Connection"))).toBe("CONNECTED");
    expect(badgeText(card(html, "Runtime"))).toBe("RUNNING");
    expect(badgeText(card(html, "Telemetry"))).toBe("FRESH");
    expect(badgeText(card(html, "Health"))).toBe("HEALTHY");
    expect(card(html, "Connection")).toContain("Mock feed: Connected");
    expect(html).toContain("Health: Healthy");
  });

  it("marks mock data and mock / dry-run commands, never physical execution", () => {
    const html = render();
    expect(html).toContain("MOCK DATA · NOT A REAL ROBOT");
    expect(badgeText(card(html, "Commands"))).toBe("MOCK");
    expect(badgeText(card(html, "Physical execution"))).toBe("DISABLED");
    expect(card(html, "Physical execution")).toContain("no physical motion");

    const ros = render({ health: healthWith("booster_t2", { booster_t2: boosterRos() }), snapshot: rosRobot as DashboardSnapshot });
    expect(ros).not.toContain("MOCK DATA");
    expect(badgeText(card(ros, "Commands"))).toBe("DRY RUN");
    expect(badgeText(card(ros, "Physical execution"))).toBe("DISABLED");
  });

  it("shows stale telemetry as stale, not as error", () => {
    const stale = healthWith("booster_t2", {
      booster_t2: boosterRos(
        { connection_state: "STALE", telemetry: { received: true, last_update: 1, age_ms: 12_000, stale: true, stale_after_ms: 1000 } },
        { status: "STALE", level: "DEGRADED", issues: [issue("TELEMETRY_STALE", "WARN", "Robot telemetry stale (12000 ms old, limit 1000 ms)", "telemetry")] },
      ),
    });
    const html = render({ health: stale, snapshot: rosRobot as DashboardSnapshot });
    expect(badgeText(card(html, "Telemetry"))).toBe("STALE");
    expect(card(html, "Telemetry")).toContain("12.0 s old · stale after 1.0 s");
    expect(badgeText(card(html, "Health"))).toBe("DEGRADED");
    expect(html).toContain("Robot telemetry stale: showing last received values");
    expect(html).not.toMatch(/badge--solid[^"]*tone-error[^>]*>STALE/);
  });

  it("shows degraded and error states with their issues", () => {
    const degraded = render({ health: healthWith("booster_t2", { booster_t2: boosterRos({ connection_state: "DEGRADED" }, { status: "DEGRADED", level: "DEGRADED" }) }) });
    expect(badgeText(card(degraded, "Connection"))).toBe("DEGRADED");

    const failed = healthWith("booster_t2", {
      booster_t2: boosterRos(
        { runtime_state: "FAILED", connection_state: "ERROR", commands_enabled: false, command_block_reason: "stop refused: the booster_t2 runtime is FAILED" },
        { status: "ERROR", level: "UNHEALTHY", issues: [issue("RUNTIME_FAILED", "ERROR", "Runtime failed: start failed (OSError); see the backend log", "runtime")] },
      ),
    });
    const html = render({ health: failed });
    expect(badgeText(card(html, "Runtime"))).toBe("FAILED");
    expect(badgeText(card(html, "Health"))).toBe("UNHEALTHY");
    expect(badgeText(card(html, "Commands"))).toBe("UNAVAILABLE");
    expect(html).toContain("Runtime failed: start failed (OSError); see the backend log");
    expect(html).toContain("runtime · RUNTIME_FAILED");
  });

  it("shows the nine capability areas with common UI states", () => {
    const html = render();
    const caps = html.slice(html.indexOf('aria-label="Capability areas"'));
    for (const label of ["Telemetry", "Teleop", "Motions", "Sensors", "Perception", "Navigation", "Manipulation", "Audio", "AI"]) {
      expect(caps).toContain(`>${label}</span>`);
    }
    expect(caps).toMatch(/>Teleop<\/span><span class="badge[^>]*>DRY RUN</);
    expect(caps).toMatch(/>Perception<\/span><span class="badge[^>]*>UNSUPPORTED</);
    expect(caps).toMatch(/>Telemetry<\/span><span class="badge[^>]*>AVAILABLE</);
  });

  it("renders Unitree honestly: offline, runtime unavailable, pending capabilities, issues", () => {
    const html = render({ active: unitree, health: healthWith("unitree_r1"), snapshot: null });
    expect(html).toMatch(/title="Robot status">Offline</);
    expect(badgeText(card(html, "Runtime"))).toBe("UNAVAILABLE");
    expect(badgeText(card(html, "Connection"))).toBe("OFFLINE");
    expect(badgeText(card(html, "Telemetry"))).toBe("UNAVAILABLE");
    expect(badgeText(card(html, "Commands"))).toBe("UNAVAILABLE");
    expect(badgeText(card(html, "Health"))).toBe("UNKNOWN");
    expect(html).toContain("R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)");
    expect(html).toContain("Not integrated in the dashboard yet: telemetry, teleop, sensors");
    expect(html).toContain("telemetry integration is pending");
    expect(html).not.toContain("MOCK DATA");
    const caps = html.slice(html.indexOf('aria-label="Capability areas"'));
    expect(caps).toMatch(/>Teleop<\/span><span class="badge[^>]*>INTEGRATION PENDING</);
    expect(caps).toMatch(/>Motions<\/span><span class="badge[^>]*>TEST LATER</);
  });

  it("never shows Booster telemetry as Unitree's", () => {
    // Booster's live snapshot is in the store, but Unitree is active.
    const html = render({ active: unitree, health: healthWith("unitree_r1"), snapshot: rosRobot as DashboardSnapshot });
    expect(html).not.toContain("°C");
    expect(html).not.toContain("WALKING");
    expect(html).not.toContain("Reported by the robot runtime");
    expect(html).not.toContain("Live Telemetry");
    expect(html).not.toContain(">Subsystems<");
  });

  it("shows Booster live values and preserved subsystem detail when Booster is active", () => {
    const html = render({ health: healthWith("booster_t2", { booster_t2: boosterRos() }), snapshot: rosRobot as DashboardSnapshot });
    expect(html).toContain("WALKING");
    expect(html).toContain("3 · max 45 °C");
    expect(html).toContain(">Subsystems<");
    expect(html).toContain("Reported by the robot runtime");
  });

  it("has no command controls", () => {
    const html = render({ health: healthWith("booster_t2", { booster_t2: boosterRos() }), snapshot: rosRobot as DashboardSnapshot });
    const buttons = html.match(/<button[^>]*>[\s\S]*?<\/button>/g) ?? [];
    expect(buttons.every((b) => b.includes("Table"))).toBe(true); // the chart's view toggle only
    expect(html).not.toMatch(/btn--danger|btn--primary|<input|<form/);
    for (const word of ["StandUp", "Damp", "ZeroTorque", "StopMove", ">STOP<", "Execute"]) {
      expect(html).not.toContain(word);
    }
  });

  it("shows loading states instead of blank panels", () => {
    expect(render({ active: null, registry: "loading", health: null })).toContain("Loading robots…");
    const waiting = render({ health: null });
    expect(waiting).toContain("Loading robot status…");
    expect(waiting).toContain(">Booster T2</h3>");
  });

  it("shows API errors without inventing state", () => {
    expect(render({ active: null, registry: "error", health: null })).toContain("Active robot unknown");
    const html = render({ health: null, healthError: "Timed out after 5000 ms" });
    expect(html).toContain("Robot status unavailable");
    expect(html).toContain("Timed out after 5000 ms");
    expect(html).not.toContain(">CONNECTED<");
  });

  it("marks old health as stale on every card", () => {
    const html = render({ healthAgeMs: 60_000, healthError: "Backend unreachable" });
    for (const title of ["Connection", "Runtime", "Telemetry", "Commands", "Health", "Physical execution"]) {
      expect(badgeText(card(html, title))).toBe("STALE");
    }
    expect(html).toContain("Status delayed: Backend unreachable");
  });
});
