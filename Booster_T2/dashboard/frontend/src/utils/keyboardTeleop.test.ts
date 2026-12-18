import { describe, expect, it } from "vitest";
import {
  buildPresets,
  commandTarget,
  computeCommand,
  effectsToSend,
  HANDLED_CODES,
  initialTeleopState,
  KEY_LEGEND,
  keyLabel,
  MOTION_KEY_CODES,
  MOTION_KEYS,
  PRESET_KEYS,
  sendBlockReason,
  teleopReducer,
  type KeyboardTeleopState,
  type TeleopEvent,
} from "./keyboardTeleop";

const LIMITS = { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 };
const NORMAL = { vx: 0.80, vy: 0.30, vyaw: 0.50 };
const down = (code: string, repeat = false): TeleopEvent => ({ type: "keydown", key: { code, repeat } });
const up = (code: string): TeleopEvent => ({ type: "keyup", key: { code, repeat: false } });

function run(events: TeleopEvent[], start: KeyboardTeleopState = initialTeleopState) {
  let state = start;
  const effects: string[] = [];
  for (const e of events) {
    const t = teleopReducer(state, e);
    state = t.state;
    effects.push(...t.effects);
  }
  return { state, effects };
}

describe("deadman (Z) is hold-to-enable", () => {
  it("holds on key-down and releases on key-up", () => {
    const held = run([down("KeyZ")]);
    expect(held.state.deadman).toBe(true);
    expect(held.effects).toEqual(["publishDeadman"]);
    const released = run([down("KeyZ"), up("KeyZ")]);
    expect(released.state.deadman).toBe(false);
    expect(released.effects).toEqual(["publishDeadman", "publishDeadman"]);
  });

  it("ignores auto-repeat", () => {
    expect(run([down("KeyZ"), down("KeyZ", true), down("KeyZ", true)]).effects).toHaveLength(1);
  });

  it("is released when the window loses focus", () => {
    const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "blur" }]);
    expect(state.deadman).toBe(false);
    expect(state.motion.forward).toBe(false);
    expect(state.focused).toBe(false);
    expect(effects).toEqual(["publishDeadman", "publishDeadman"]);
  });
});

describe("STOP (Space / Esc) latches", () => {
  it("clears motion, deadman and execute request", () => {
    const { state, effects } = run([down("KeyZ"), down("KeyX"), down("KeyW"), down("Space")]);
    expect(state).toMatchObject({ deadman: false, executeRequested: false, stopLatched: true });
    expect(state.motion.forward).toBe(false);
    expect(effects.at(-1)).toBe("stop");
    expect(run([down("Escape")]).effects).toEqual(["stop"]);
  });

  it("needs a fresh Z press to clear, not a held/auto-repeated Z", () => {
    const stopped = run([down("KeyZ"), down("Space"), down("KeyZ", true)]);
    expect(stopped.state.stopLatched).toBe(true);
    expect(stopped.state.deadman).toBe(false);
    const resumed = run([up("KeyZ"), down("KeyZ")], stopped.state);
    expect(resumed.state.stopLatched).toBe(false);
    expect(resumed.state.deadman).toBe(true);
  });
});

describe("other keys", () => {
  it("X toggles the execute request once per press", () => {
    const { state, effects } = run([down("KeyX"), down("KeyX", true)]);
    expect(state.executeRequested).toBe(true);
    expect(effects).toEqual(["publishExecute"]);
    expect(run([down("KeyX"), up("KeyX"), down("KeyX")]).state.executeRequested).toBe(false);
  });

  it("F1-F3 choose presets, F4 (custom) is not selectable yet, R resets to normal", () => {
    expect(run([down("F1")]).state.preset).toBe("slow");
    expect(run([down("F3")]).state.preset).toBe("fast");
    expect(run([down("F1"), down("F4")]).state.preset).toBe("slow");
    expect(run([down("F3"), down("KeyR")]).state.preset).toBe("normal");
  });

  it("H toggles help", () => {
    expect(run([down("KeyH")]).state.helpVisible).toBe(!initialTeleopState.helpVisible);
  });
});

describe("computeCommand", () => {
  const withKeys = (...codes: string[]) => run(codes.map((c) => down(c))).state;

  it("maps keys to axes with the preset magnitude", () => {
    expect(computeCommand(withKeys("KeyW"), NORMAL, LIMITS).command).toEqual({ vx: 0.80, vy: 0, vyaw: 0 });
    expect(computeCommand(withKeys("KeyD", "KeyE"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: -0.30, vyaw: -0.50 });
    expect(computeCommand(withKeys("KeyA", "KeyQ"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: 0.30, vyaw: 0.50 });
  });

  it("combines forward velocity and right yaw in Booster T2 dashboard mode", () => {
    expect(computeCommand(withKeys("KeyW", "KeyD"), NORMAL, LIMITS, true).command)
      .toEqual({ vx: 0.80, vy: 0, vyaw: -0.50 });
    expect(computeCommand(withKeys("KeyA"), NORMAL, LIMITS, true).command)
      .toEqual({ vx: 0, vy: 0, vyaw: 0.50 });
  });

  it("opposite keys cancel and idle is zero", () => {
    const r = computeCommand(withKeys("KeyW", "KeyS"), NORMAL, LIMITS);
    expect(r.command.vx).toBe(0);
    expect(computeCommand(initialTeleopState, NORMAL, LIMITS)).toMatchObject({ moving: false, command: { vx: 0, vy: 0, vyaw: 0 } });
  });

  it("applies fast/slow factors, slow wins, and clamps to limits", () => {
    const fastPreset = buildPresets(NORMAL)[2]!.velocity!;
    const fast = computeCommand(withKeys("ShiftLeft", "KeyW", "KeyQ"), fastPreset, LIMITS);
    expect(fast.command.vx).toBeCloseTo(2.00); // Fast 2.00 * Shift 2 = 4.00 -> clamped to 2.00
    expect(fast.command.vyaw).toBe(1.0); // Fast 1.00 * Shift 2 = 2.00 -> clamped to 1.00
    expect(fast.clamped).toBe(true);
    const both = computeCommand(withKeys("ShiftLeft", "KeyC", "KeyW"), NORMAL, LIMITS);
    expect(both.factor).toBe(0.5);
    expect(both.command.vx).toBeCloseTo(0.40);
  });

  it("never exceeds limits for any preset and modifier", () => {
    for (const p of buildPresets(NORMAL)) {
      if (!p.velocity) continue;
      for (const mod of ["ShiftLeft", "KeyC", "KeyF"]) {
        const r = computeCommand(withKeys(mod, "KeyW", "KeyA", "KeyQ"), p.velocity, LIMITS).command;
        expect(Math.abs(r.vx)).toBeLessThanOrEqual(LIMITS.vx_max);
        expect(Math.abs(r.vy)).toBeLessThanOrEqual(LIMITS.vy_max);
        expect(Math.abs(r.vyaw)).toBeLessThanOrEqual(LIMITS.vyaw_max);
      }
    }
  });
});

describe("sendBlockReason", () => {
  const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };
  it("allows sending only when everything is live", () => {
    expect(sendBlockReason(ok)).toBeNull();
    expect(sendBlockReason({ ...ok, socket: "RECONNECTING" })).not.toBeNull();
    expect(sendBlockReason({ ...ok, frozen: "lost" })).not.toBeNull();
    expect(sendBlockReason({ ...ok, focused: false })).not.toBeNull();
    expect(sendBlockReason({ ...ok, stopLatched: true })).toContain("STOP");
    for (const s of ["UNAVAILABLE", "STALE", "ERROR"]) expect(sendBlockReason({ ...ok, teleopState: s })).not.toBeNull();
  });
});

describe("release", () => {
  it("drops deadman and keys but keeps focus", () => {
    const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "release" }]);
    expect(state).toMatchObject({ deadman: false, focused: true });
    expect(state.motion.forward).toBe(false);
    expect(effects).toEqual(["publishDeadman", "publishDeadman"]);
  });
});

describe("Stage 13 legend and UI gating", () => {
  it("the legend shows exactly the keys the reducer handles", () => {
    const legendKeys = new Set(KEY_LEGEND.flatMap((k) => (k.keys === "F1–F3" ? ["F1", "F2", "F3"] : [k.keys])));
    const shown = new Set([...Object.values(MOTION_KEY_CODES).map(keyLabel), ...legendKeys, "ShiftLeft", "ShiftRight", "F4"]);
    for (const code of HANDLED_CODES) {
      const label = code.startsWith("Shift") ? "Shift" : keyLabel(code);
      expect(shown.has(label) || shown.has(code), code).toBe(true);
    }
    expect(Object.keys(MOTION_KEYS).map(keyLabel).sort()).toEqual(["A", "D", "E", "Q", "S", "W"]);
    expect(PRESET_KEYS.F4).toBe("custom"); // F4 exists but is not configurable: not advertised
  });

  it("STOP is a motion stop in the legend, never an emergency stop", () => {
    const text = KEY_LEGEND.map((k) => `${k.action} ${k.note ?? ""}`).join(" ");
    expect(text).not.toMatch(/E-STOP|Emergency/i);
    expect(KEY_LEGEND.find((k) => k.keys === "Esc")?.action).toBe("STOP");
  });

  it("a disabled keyboard sends nothing, STOP included", () => {
    const { state } = run([down("KeyZ")]);
    expect(effectsToSend(["stop", "publishDeadman", "publishExecute"], state, { enabled: false, blocked: false })).toEqual([]);
  });

  it("while blocked, no enabling request goes out; STOP and a release do", () => {
    const pressed = run([down("KeyZ")]).state;
    expect(effectsToSend(["publishDeadman"], pressed, { enabled: true, blocked: true })).toEqual([]);
    expect(effectsToSend(["publishExecute"], pressed, { enabled: true, blocked: true })).toEqual([]);
    const released = run([down("KeyZ"), up("KeyZ")]).state;
    expect(effectsToSend(["publishDeadman"], released, { enabled: true, blocked: true })).toEqual(["publishDeadman"]);
    expect(effectsToSend(["stop"], pressed, { enabled: true, blocked: true })).toEqual(["stop"]);
    expect(effectsToSend(["publishDeadman", "publishExecute"], pressed, { enabled: true, blocked: false })).toEqual(["publishDeadman", "publishExecute"]);
  });

  it("the backend's command block stops sending after the link check", () => {
    const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };
    expect(sendBlockReason({ ...ok, commandBlock: "only STOP is accepted" })).toBe("only STOP is accepted");
    expect(sendBlockReason({ ...ok, socket: "RECONNECTING", commandBlock: "x" })).toBe("Backend link not live");
    expect(sendBlockReason({ ...ok, commandBlock: null })).toBeNull();
  });
});

describe("Stage 14 robot switch", () => {
  it("retarget drops everything held for the previous robot and sends nothing", () => {
    const held = run([down("KeyZ"), down("KeyW"), down("KeyX"), down("ShiftLeft"), down("F3")]).state;
    expect(held.deadman && held.motion.forward && held.executeRequested && held.fast).toBe(true);
    const { state, effects } = teleopReducer({ ...held, helpVisible: false }, { type: "retarget" });
    expect(effects).toEqual([]);
    expect(state).toEqual({ ...initialTeleopState, helpVisible: false });
    // A STOP latch from the previous robot does not carry over either.
    expect(teleopReducer(run([down("Space")]).state, { type: "retarget" }).state.stopLatched).toBe(false);
  });

  it("commands go only to the robot the keyboard state was built for", () => {
    expect(commandTarget("booster_t2", "booster_t2", true)).toBe("booster_t2");
    // Selection moved on, state not yet re-owned: nothing to either robot.
    expect(commandTarget("booster_t2", "unitree_r1", true)).toBeNull();
    expect(commandTarget("unitree_r1", "booster_t2", true)).toBeNull();
    // No teleop path (Unitree today) or no active robot: nothing.
    expect(commandTarget("unitree_r1", "unitree_r1", false)).toBeNull();
    expect(commandTarget(null, null, true)).toBeNull();
  });

  it("keyboard behaviour is unchanged: same transitions and effects as Stage 13", () => {
    const { state, effects } = run([down("KeyZ"), down("KeyW"), up("KeyW"), down("Space"), down("KeyZ"), up("KeyZ")]);
    expect(effects).toEqual(["publishDeadman", "stop", "publishDeadman", "publishDeadman"]);
    expect(state.deadman).toBe(false);
    expect(state.stopLatched).toBe(false);
  });
});
