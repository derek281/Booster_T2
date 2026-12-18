import { describe, expect, it } from "vitest";
import { combinedMotion } from "./SimulationDrive";

describe("virtual cart movement keys", () => {
  it("combines forward and right and keeps driving after right is released", () => {
    expect(combinedMotion(["KeyW", "KeyD"])).toBe("forward_right");
    expect(combinedMotion(["KeyW"])).toBe("forward");
    expect(combinedMotion([])).toBe("stop");
  });

  it("cancels opposite directions and accepts the arrow keys", () => {
    expect(combinedMotion(["KeyW", "ArrowDown", "ArrowLeft"])).toBe("left");
    expect(combinedMotion(["ArrowDown", "KeyA"])).toBe("backward_left");
  });
});
