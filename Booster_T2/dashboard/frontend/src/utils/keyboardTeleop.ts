/**
 * Keyboard teleoperation logic (pure, no React, no I/O).
 *
 * The reducer turns key events into operator intent plus a list of side
 * effects (publish deadman / execute request / STOP) that the hook performs.
 * The browser never authorizes motion: it only sends requests, and the ROS
 * teleop core decides. These rules only ever *restrict* what is sent:
 *
 * - Deadman (Z) is hold-to-enable. Key-up, window blur, tab hidden and page
 *   unmount all release it.
 * - STOP (Space / Esc) latches: nothing is sent until Z is released and
 *   pressed again (auto-repeat key-downs do not count).
 * - Velocities are clamped to the configured limits; slow wins over fast.
 * - Keys are matched by KeyboardEvent.code (physical position), so W/A/S/D
 *   keep working when a non-Latin IME such as Hangul is active.
 */

import type { LocomotionLimits, Velocity } from "@/types/api";

export type MotionKey = "forward" | "backward" | "left" | "right" | "rotateLeft" | "rotateRight";
export type PresetId = "slow" | "normal" | "fast" | "custom";

export const MOTION_KEYS: Record<string, MotionKey> = {
  KeyW: "forward",
  KeyS: "backward",
  KeyA: "left",
  KeyD: "right",
  KeyQ: "rotateLeft",
  KeyE: "rotateRight",
};

/** Physical key codes the teleop page handles (default browser action suppressed). */
export const HANDLED_CODES = new Set([
  ...Object.keys(MOTION_KEYS),
  "KeyZ",
  "KeyX",
  "KeyC",
  "KeyR",
  "KeyH",
  "Space",
  "Escape",
  "ShiftLeft",
  "ShiftRight",
  "F1",
  "F2",
  "F3",
  "F4",
]);

export const PRESET_KEYS: Record<string, PresetId> = { F1: "slow", F2: "normal", F3: "fast", F4: "custom" };

/** Velocity axis a motion key drives (its limit decides whether the robot supports it). */
export const MOTION_AXIS: Record<MotionKey, "vx" | "vy" | "vyaw"> = {
  forward: "vx",
  backward: "vx",
  left: "vy",
  right: "vy",
  rotateLeft: "vyaw",
  rotateRight: "vyaw",
};

export const MOTION_LABELS: Record<MotionKey, { caption: string; sub: string }> = {
  forward: { caption: "Forward", sub: "+X" },
  backward: { caption: "Backward", sub: "−X" },
  left: { caption: "Left", sub: "+Y" },
  right: { caption: "Right", sub: "−Y" },
  rotateLeft: { caption: "Rotate left", sub: "Yaw +" },
  rotateRight: { caption: "Rotate right", sub: "Yaw −" },
};

/** "KeyW" -> "W", "Space" -> "Space", "Escape" -> "Esc". */
export function keyLabel(code: string): string {
  if (code === "Escape") return "Esc";
  return code.replace(/^Key/, "");
}

/** The motion key for each action, from MOTION_KEYS (the one mapping). */
export const MOTION_KEY_CODES = Object.fromEntries(
  Object.entries(MOTION_KEYS).map(([code, motion]) => [motion, code]),
) as Record<MotionKey, string>;

/**
 * Every non-motion key the reducer handles, in display order. The help and
 * legend render this list; a test checks it matches the reducer.
 */
export const KEY_LEGEND: { keys: string; action: string; note?: string }[] = [
  { keys: "Space", action: "STOP (all motion)", note: "Latches until Z is pressed again" },
  { keys: "Esc", action: "STOP", note: "Same as Space" },
  { keys: "Z", action: "Deadman", note: "Hold to enable · release stops" },
  { keys: "Shift", action: "Fast (×2)", note: "Hold while moving · clamped to limits" },
  { keys: "C", action: "Slow (×0.5)", note: "Hold while moving · Ctrl is reserved by the browser" },
  { keys: "X", action: "Toggle execute request", note: "Operator intent only (dry run)" },
  { keys: "R", action: "Reset velocities", note: "Back to the Normal preset" },
  { keys: "F1–F3", action: "Slow / Normal / Fast preset" },
  { keys: "H", action: "Show / hide help" },
];

export interface Preset {
  id: PresetId;
  label: string;
  key: string;
  /** null = not configurable yet (custom). */
  velocity: Velocity | null;
}

export const FAST_FACTOR = 2;
export const SLOW_FACTOR = 0.5;

/** Presets; "normal" uses the backend's configured development defaults. */
export function buildPresets(normal: Velocity): Preset[] {
  return [
    { id: "slow", label: "Slow", key: "F1", velocity: { vx: 0.20, vy: 0.10, vyaw: 0.20 } },
    { id: "normal", label: "Normal", key: "F2", velocity: normal },
    { id: "fast", label: "Fast", key: "F3", velocity: { vx: 2.00, vy: 0.50, vyaw: 1.00 } },
    { id: "custom", label: "Custom", key: "F4", velocity: null },
  ];
}

export interface KeyboardTeleopState {
  motion: Record<MotionKey, boolean>;
  deadman: boolean;
  executeRequested: boolean;
  fast: boolean;
  slow: boolean;
  preset: PresetId;
  stopLatched: boolean;
  helpVisible: boolean;
  focused: boolean;
}

export type KeyEventLike = { code: string; repeat: boolean };

export type TeleopEvent =
  | { type: "keydown"; key: KeyEventLike }
  | { type: "keyup"; key: KeyEventLike }
  | { type: "blur" }
  | { type: "focus" }
  /** Sending became blocked (link lost, teleop stale...): drop deadman and keys. */
  | { type: "release" }
  /** The active robot changed (Stage 14): drop what was held for the previous one; sends nothing. */
  | { type: "retarget" }
  | { type: "stop" }
  | { type: "preset"; id: PresetId }
  | { type: "toggleHelp" };

export type TeleopEffect = "publishDeadman" | "publishExecute" | "stop";

const NO_MOTION: Record<MotionKey, boolean> = {
  forward: false,
  backward: false,
  left: false,
  right: false,
  rotateLeft: false,
  rotateRight: false,
};

export const initialTeleopState: KeyboardTeleopState = {
  motion: { ...NO_MOTION },
  deadman: false,
  executeRequested: false,
  fast: false,
  slow: false,
  preset: "normal",
  stopLatched: false,
  helpVisible: true,
  focused: true,
};

export interface TeleopTransition {
  state: KeyboardTeleopState;
  effects: TeleopEffect[];
}

function releaseAll(state: KeyboardTeleopState): TeleopTransition {
  return {
    state: { ...state, motion: { ...NO_MOTION }, fast: false, slow: false, deadman: false },
    effects: state.deadman ? ["publishDeadman"] : [],
  };
}

function applyStop(state: KeyboardTeleopState): TeleopTransition {
  return {
    state: {
      ...state,
      motion: { ...NO_MOTION },
      deadman: false,
      executeRequested: false,
      stopLatched: true,
    },
    // Backend /stop publishes zero cmd_vel, deadman=false and execute=false.
    effects: ["stop"],
  };
}

export function teleopReducer(state: KeyboardTeleopState, event: TeleopEvent): TeleopTransition {
  switch (event.type) {
    case "blur": {
      const released = releaseAll(state);
      return { state: { ...released.state, focused: false }, effects: released.effects };
    }
    case "focus":
      return { state: { ...state, focused: true }, effects: [] };
    case "release":
      return releaseAll(state);
    case "retarget":
      // Local cleanup only: nothing goes to the previous robot (its commands are
      // refused once it is not active) or to the new one.
      return { state: { ...initialTeleopState, helpVisible: state.helpVisible, focused: state.focused }, effects: [] };
    case "stop":
      return applyStop(state);
    case "toggleHelp":
      return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] };
    case "preset":
      if (event.id === "custom") return { state, effects: [] };
      return { state: { ...state, preset: event.id }, effects: [] };
    case "keyup": {
      const { code } = event.key;
      const motion = MOTION_KEYS[code];
      if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: false } }, effects: [] };
      if (code === "KeyZ" && state.deadman) {
        return { state: { ...state, deadman: false }, effects: ["publishDeadman"] };
      }
      if (code === "ShiftLeft" || code === "ShiftRight") return { state: { ...state, fast: false }, effects: [] };
      if (code === "KeyC") return { state: { ...state, slow: false }, effects: [] };
      return { state, effects: [] };
    }
    case "keydown": {
      const { code, repeat } = event.key;
      if (code === "Space" || code === "Escape") return repeat ? { state, effects: [] } : applyStop(state);

      const motion = MOTION_KEYS[code];
      if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: true } }, effects: [] };

      if (code === "KeyZ") {
        // A fresh press (not auto-repeat) is required, which also clears a STOP latch.
        if (repeat || state.deadman) return { state, effects: [] };
        return { state: { ...state, deadman: true, stopLatched: false }, effects: ["publishDeadman"] };
      }
      if (repeat) return { state, effects: [] };
      if (code === "ShiftLeft" || code === "ShiftRight") return { state: { ...state, fast: true }, effects: [] };
      if (code === "KeyC") return { state: { ...state, slow: true }, effects: [] };
      if (code === "KeyX") {
        return { state: { ...state, executeRequested: !state.executeRequested }, effects: ["publishExecute"] };
      }
      if (code === "KeyR") return { state: { ...state, preset: "normal", motion: { ...NO_MOTION } }, effects: [] };
      if (code === "KeyH") return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] };
      const preset = PRESET_KEYS[code];
      if (preset) return teleopReducer(state, { type: "preset", id: preset });
      return { state, effects: [] };
    }
  }
}

/**
 * Which reducer effects may be sent (Stage 13 UI gating; only ever removes).
 * Disabled (no teleop path): nothing. Blocked: no enabling request (deadman
 * press, execute toggle); STOP and a deadman release still go out.
 */
export function effectsToSend(
  effects: TeleopEffect[],
  next: KeyboardTeleopState,
  gate: { enabled: boolean; blocked: boolean },
): TeleopEffect[] {
  if (!gate.enabled) return [];
  if (!gate.blocked) return effects;
  return effects.filter((e) => e === "stop" || (e === "publishDeadman" && !next.deadman));
}

export interface CommandResult {
  command: Velocity;
  /** True when any axis was reduced to its limit. */
  clamped: boolean;
  /** True when any motion key is held. */
  moving: boolean;
  factor: number;
}

function axis(pos: boolean, neg: boolean): number {
  return (pos ? 1 : 0) - (neg ? 1 : 0);
}

function clamp(value: number, limit: number): number {
  return Math.max(-limit, Math.min(limit, value));
}

/** Velocity request for the current keys. Opposite keys cancel; zero when idle. */
export function computeCommand(
  state: KeyboardTeleopState,
  preset: Velocity,
  limits: LocomotionLimits,
  turnWithAD = false,
): CommandResult {
  // Slow wins when both modifiers are held (the conservative choice).
  const factor = state.slow ? SLOW_FACTOR : state.fast ? FAST_FACTOR : 1;
  const m = state.motion;
  const raw = {
    vx: axis(m.forward, m.backward) * preset.vx * factor,
    vy: turnWithAD ? 0 : axis(m.left, m.right) * preset.vy * factor,
    vyaw: axis(m.rotateLeft || (turnWithAD && m.left), m.rotateRight || (turnWithAD && m.right)) * preset.vyaw * factor,
  };
  const command = {
    vx: clamp(raw.vx, limits.vx_max),
    vy: clamp(raw.vy, limits.vy_max),
    vyaw: clamp(raw.vyaw, limits.vyaw_max),
  };
  // Normalise -0 so the UI never shows "-0.00".
  for (const k of ["vx", "vy", "vyaw"] as const) if (Object.is(command[k], -0)) command[k] = 0;
  return {
    command,
    clamped: command.vx !== raw.vx || command.vy !== raw.vy || command.vyaw !== raw.vyaw,
    moving: Object.values(m).some(Boolean),
    factor,
  };
}

/** Why the page must not send anything right now, or null when it may. */
export function sendBlockReason(args: {
  socket: string;
  frozen: string | null;
  /** Why the backend does not accept motion commands now (Stage 10/11), or null. */
  commandBlock?: string | null;
  teleopState: string | null;
  stopLatched: boolean;
  focused: boolean;
}): string | null {
  if (args.socket !== "CONNECTED" || args.frozen) return "Backend link not live";
  if (args.commandBlock) return args.commandBlock;
  if (!args.focused) return "Keyboard inactive: click the page to focus";
  if (args.stopLatched) return "STOP latched: release and press Z to resume";
  if (args.teleopState === "UNAVAILABLE") return "Teleop node not running";
  if (args.teleopState === "STALE") return "Teleop status stale";
  if (args.teleopState === "ERROR") return "Teleop status error";
  return null;
}

/**
 * The robot a keyboard command may go to (Stage 14): the active robot, only
 * while it has a teleop path (`enabled`) and the keyboard state was built for
 * it (`owner`). Otherwise null, and nothing is sent: a command is never
 * redirected to a newly selected robot and never relies on the server's
 * notion of the active robot.
 */
export function commandTarget<Id extends string>(owner: Id | null, active: Id | null, enabled: boolean): Id | null {
  return enabled && active !== null && owner === active ? active : null;
}
