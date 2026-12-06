import { describe, expect, it } from "vitest";
import { robotNameLookup, scopedToActiveRobot, validateRobotIdentity } from "./robotIdentity";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor } from "@/types/robots";

const names = robotNameLookup(registered as RobotDescriptor[]);

describe("validateRobotIdentity", () => {
  it("MATCH when the payload belongs to the active robot", () => {
    expect(validateRobotIdentity("booster_t2", "booster_t2")).toEqual({
      state: "MATCH", activeRobotId: "booster_t2", payloadRobotId: "booster_t2", reason: null,
    });
  });

  it("MISMATCH names both robots and never relabels the payload", () => {
    const check = validateRobotIdentity("unitree_r1", "booster_t2", names);
    expect(check.state).toBe("MISMATCH");
    expect(check.payloadRobotId).toBe("booster_t2");
    expect(check.activeRobotId).toBe("unitree_r1");
    expect(check.reason).toBe("Data belongs to Booster T2, not the active robot Unitree R1: not shown");
  });

  it("MISSING_IDENTITY for absent, empty or non-string robot_id", () => {
    for (const bad of [undefined, null, "", 42, {}]) {
      expect(validateRobotIdentity("booster_t2", bad).state).toBe("MISSING_IDENTITY");
    }
  });

  it("NO_ACTIVE_ROBOT before the registry is loaded, whatever the payload says", () => {
    expect(validateRobotIdentity(null, "booster_t2").state).toBe("NO_ACTIVE_ROBOT");
    expect(validateRobotIdentity(undefined, undefined).state).toBe("NO_ACTIVE_ROBOT");
  });
});

describe("scopedToActiveRobot", () => {
  const payload = { robot_id: "booster_t2", value: 1 };

  it("returns the same object on a match", () => {
    expect(scopedToActiveRobot("booster_t2", payload)).toBe(payload);
  });

  it("returns null otherwise and leaves the payload untouched", () => {
    expect(scopedToActiveRobot("unitree_r1", payload)).toBeNull();
    const anonymous: { robot_id?: string; value: number } = { value: 1 };
    expect(scopedToActiveRobot("booster_t2", anonymous)).toBeNull();
    expect(scopedToActiveRobot(null, payload)).toBeNull();
    expect(payload).toEqual({ robot_id: "booster_t2", value: 1 });
  });
});
