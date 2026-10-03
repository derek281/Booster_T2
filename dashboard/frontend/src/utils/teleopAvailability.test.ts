/**
 * Stage 13 availability mapping: words the backend's Stage 10/11 state, never
 * decides it. Health variants derive from the real /api/health fixture.
 */
import { describe, expect, it } from "vitest";
import { boosterRos, refused, robotEntry } from "@/test/healthFixtures";
import { capabilityAvailability } from "./capabilityAvailability";
import { deadmanView, executionBadges, teleopAvailability } from "./teleopAvailability";

const booster = (runtime = {}, patch = {}) => robotEntry("booster_t2", boosterRos(runtime, patch));
const unitree = robotEntry("unitree_r1");

describe("teleopAvailability", () => {
  it("is AVAILABLE only when the backend accepts commands", () => {
    const a = teleopAvailability(robotEntry("booster_t2"), null);
    expect(a).toMatchObject({ state: "AVAILABLE", hasPath: true, canDrive: true, stopAccepted: true });
    const blocked = teleopAvailability(booster({ commands_enabled: false, command_block_reason: "refused", command_permissions: refused(["movement", "stop"], "commands_disabled", "refused") }), null);
    expect(blocked).toMatchObject({ state: "COMMANDS_DISABLED", canDrive: false, stopAccepted: false, reason: "refused" });
  });

  it("connecting refuses motion but keeps STOP (Stage 10 guard)", () => {
    const a = teleopAvailability(booster({ connection_state: "CONNECTING", commands_enabled: false, command_block_reason: "only STOP is accepted",
      command_permissions: refused(["movement"], "connecting", "only STOP is accepted") }), null);
    expect(a).toMatchObject({ state: "CONNECTING", canDrive: false, stopAccepted: true });
    expect(a.reason).toContain("only STOP is accepted");
  });

  it("names connection states and keeps offline apart from error", () => {
    // Stage 21: the backend refuses movement on every one of these links; STOP stays accepted.
    const link = (s: string) => booster({ connection_state: s, commands_enabled: false, command_permissions: refused(["movement"], s.toLowerCase(), `cmd refused: ${s}`) });
    for (const s of ["OFFLINE", "STALE", "DEGRADED", "RECONNECTING", "ERROR"] as const) {
      expect(teleopAvailability(link(s), null)).toMatchObject({ state: s, canDrive: false, stopAccepted: true });
    }
    expect(teleopAvailability(link("OFFLINE"), null).tone).toBe("neutral");
    expect(teleopAvailability(link("ERROR"), null).tone).toBe("error");
  });

  it("a runtime that is not running refuses everything", () => {
    const a = teleopAvailability(booster({ runtime_state: "FAILED", commands_enabled: false, command_permissions: refused(["movement", "stop"], "runtime_failed", "runtime FAILED") }), null);
    expect(a).toMatchObject({ state: "RUNTIME_UNAVAILABLE", hasPath: true, canDrive: false, stopAccepted: false });
  });

  it("Unitree: integration pending, no path, nothing sendable", () => {
    expect(teleopAvailability(unitree, null)).toMatchObject({ state: "INTEGRATION_PENDING", hasPath: false, canDrive: false, stopAccepted: false });
  });

  it("unsupported teleop, and test-later teleop without a path, have no path", () => {
    const caps = (support: string, available: boolean | null = true) => ({
      capabilities: robotEntry("booster_t2").capabilities.map((c) => (c.key === "teleop" ? { ...c, support, available } : c)),
    });
    expect(teleopAvailability(robotEntry("booster_t2", caps("unsupported") as never), null)).toMatchObject({ state: "UNSUPPORTED", hasPath: false });
    expect(teleopAvailability(robotEntry("booster_t2", caps("test_later", false) as never), null)).toMatchObject({ state: "TEST_LATER", hasPath: false });
    // Stage 19: implemented and reachable in software, hardware test later -> usable (the TEST LATER badge says so).
    expect(teleopAvailability(robotEntry("booster_t2", caps("test_later", true) as never), null)).toMatchObject({ state: "AVAILABLE", hasPath: true });
  });

  it("no or old status never allows driving", () => {
    expect(teleopAvailability(null, null)).toMatchObject({ state: "UNKNOWN", hasPath: false, canDrive: false });
    expect(teleopAvailability(robotEntry("booster_t2"), "Status delayed")).toMatchObject({ state: "UNKNOWN", hasPath: true, canDrive: false });
  });
});

describe("executionBadges", () => {
  it("MOCK / DRY RUN plus PHYSICAL DISABLED, from the backend facts", () => {
    expect(executionBadges(robotEntry("booster_t2")).map((b) => b.label)).toEqual(["MOCK", "PHYSICAL DISABLED"]);
    expect(executionBadges(booster()).map((b) => b.label)).toEqual(["DRY RUN", "PHYSICAL DISABLED"]);
    expect(executionBadges(unitree).map((b) => b.label)).toEqual(["PHYSICAL DISABLED"]);
    expect(executionBadges(null)).toEqual([]);
  });
});

describe("deadmanView", () => {
  const base = { hasPath: true, held: false, stopLatched: false, blockReason: null, reported: false };
  it("covers inactive, active, required, disabled, unavailable", () => {
    expect(deadmanView(base).state).toBe("INACTIVE");
    expect(deadmanView({ ...base, held: true, reported: true }).detail).toContain("reports ON");
    expect(deadmanView({ ...base, held: true }).state).toBe("ACTIVE");
    expect(deadmanView({ ...base, stopLatched: true, blockReason: "STOP latched" }).state).toBe("REQUIRED");
    expect(deadmanView({ ...base, blockReason: "Backend link not live" }).state).toBe("DISABLED");
    expect(deadmanView({ ...base, hasPath: false }).state).toBe("UNAVAILABLE");
  });
  it("never reports the deadman active by itself", () => {
    expect(deadmanView({ ...base, reported: true }).state).toBe("INACTIVE");
  });
});

describe("Stage 21: the backend's per-kind permissions decide", () => {
  it("never drives on an offline, stale or error link, and follows the backend's STOP permission", () => {
    for (const s of ["OFFLINE", "STALE", "ERROR"] as const) {
      const a = teleopAvailability(booster({ connection_state: s, commands_enabled: false, command_permissions: refused(["movement"], s.toLowerCase(), "refused") }), null);
      expect(a).toMatchObject({ canDrive: false, stopAccepted: true });
    }
    const noStop = teleopAvailability(booster({ commands_enabled: false, command_permissions: refused(["movement", "stop"], "switching", "switching") }), null);
    expect(noStop).toMatchObject({ canDrive: false, stopAccepted: false });
  });

  it("software modes stay available without a running runtime when the backend accepts them", () => {
    const motions = { key: "motions" as const, kind: "software" as const, name: "motions", requests: "motion requests", accepted: () => "simulated" };
    const entry = robotEntry("booster_t2", { runtime: { runtime_state: "UNLOADED", connection_state: "OFFLINE", commands_enabled: false, command_permissions: refused(["movement", "stop"], "runtime_unavailable", "runtime UNLOADED") } });
    const a = capabilityAvailability(entry, null, motions);
    expect(a).toMatchObject({ state: "AVAILABLE", canCommand: true });
    expect(a.reason).toContain("(robot runtime unloaded: software only)");
  });

  it("falls back to commands_enabled for health without permissions (pre-Stage 21 backend)", () => {
    const old = booster({ commands_enabled: false, command_block_reason: "refused", command_permissions: undefined });
    expect(teleopAvailability(old, null)).toMatchObject({ canDrive: false, reason: "refused" });
  });
});
