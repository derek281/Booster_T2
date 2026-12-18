/**
 * Wires the pure keyboard teleop rules (utils/keyboardTeleop) to the browser
 * and the backend REST API.
 *
 * - window key listeners (only while the Teleop page is mounted)
 * - blur / tab hidden -> release deadman and keys
 * - while deadman or a motion key is held: POST cmd-vel at 10 Hz (one request
 *   in flight at a time), and a final zero command when released
 * - deadman refreshed every 300 ms while held (backend lease is 1 s)
 * - leaving the page while active sends STOP
 * Nothing is sent while sendBlockReason() reports a reason.
 *
 * Stage 13 (UI gating only; transport and command semantics unchanged):
 * - `enabled` false (the active robot has no teleop path): keys are ignored
 *   and nothing is sent at all, STOP included (there is nothing to stop);
 * - `commandBlock` (the backend's reason it does not accept motion commands
 *   now) blocks motion, deadman and execute requests; STOP is still sent;
 * - while blocked, a deadman press or execute toggle is not published
 *   (a deadman *release* still is).
 *
 * Stage 14 (routing only): every request names the active robot explicitly
 * (`/api/robots/{robot_id}/teleop/...`, robot from the shared robot store).
 * Keyboard state belongs to the robot it was built for: when the active
 * robot changes it is dropped locally (nothing is sent to either robot), and
 * nothing is sent until it belongs to the new robot. A request already made
 * keeps its robot; its late response does not update the new robot's view.
 *
 * The top bar's STOP ROBOT button (`useRobotStop`) goes through this page's
 * reducer STOP while the page is mounted, so the STOP latch applies; on other
 * pages it sends the same high-level STOP request directly.
 */
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { api, ApiError, type TeleopClient } from "@/services/apiClient";
import { useRobotStore } from "@/stores/robotStore";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { Velocity } from "@/types/api";
import {
  buildPresets,
  commandTarget,
  computeCommand,
  effectsToSend,
  HANDLED_CODES,
  initialTeleopState,
  sendBlockReason,
  teleopReducer,
  type KeyboardTeleopState,
  type PresetId,
  type TeleopEffect,
  type TeleopEvent,
} from "@/utils/keyboardTeleop";
import { teleopAvailability } from "@/utils/teleopAvailability";
import { useActiveRobotHealth } from "./useActiveRobotHealth";
import { useLiveView } from "./useLiveView";
import { useRobotConfig } from "@/hooks/useRobotIdentity";

const SEND_PERIOD_MS = 100;
const DEADMAN_REFRESH_MS = 300;
const DEFAULT_NORMAL: Velocity = { vx: 0.80, vy: 0.30, vyaw: 0.50 };
const DEFAULT_LIMITS = { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 };

function isTypingTarget(target: EventTarget | null): boolean {
  const el = target as HTMLElement | null;
  return !!el && (el.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(el.tagName));
}

function describeError(err: unknown): string {
  return err instanceof ApiError ? err.message : "Request failed";
}

/** The mounted Teleop page's STOP (reducer path: latches and stops streaming), or null. */
let pageStop: (() => void) | null = null;

/** Keys the on-screen hold buttons may press (same reducer path as the keyboard; KeyZ = deadman). */
export type HoldCode = "KeyW" | "KeyS" | "KeyA" | "KeyD" | "KeyQ" | "KeyE" | "KeyZ";

export interface KeyboardTeleopOptions {
  /** The active robot has a dashboard teleop path; false = keyboard does nothing. */
  enabled: boolean;
  /** Listen to the physical keyboard (Teleop page); false = on-screen hold buttons only (Motions page). */
  keyboard?: boolean;
  turnWithAD?: boolean;
  /** Why the backend does not accept motion commands now, or null. */
  commandBlock: string | null;
}

export function useKeyboardTeleop({ enabled, commandBlock, keyboard = true, turnWithAD = false }: KeyboardTeleopOptions) {
  const { snapshot, frozen, identity } = useLiveView();
  const socket = useTelemetryStore((s) => s.connection.socket);
  // The command target: the active robot from the one shared robot store.
  const robotId = useRobotStore((s) => s.active?.id ?? null);
  const client = useMemo(() => (robotId ? api.teleop(robotId) : null), [robotId]);
  // Teleop defaults and limits belong to the feed robot: only for the active robot.
  const config = useRobotConfig();

  const [state, setState] = useState<KeyboardTeleopState>(() => ({
    ...initialTeleopState,
    focused: typeof document === "undefined" ? true : document.hasFocus(),
  }));
  const [lastSentAt, setLastSentAt] = useState<number | null>(null);
  const [lastError, setLastError] = useState<string | null>(null);

  const stateRef = useRef(state);
  const inflight = useRef(false);
  const wasActive = useRef(false);
  const lastDeadmanRefresh = useRef(0);
  // Robot the keyboard state was built for (see commandTarget).
  const owner = useRef(robotId);

  const presets = useMemo(() => buildPresets(config?.teleop_defaults ?? DEFAULT_NORMAL), [config]);
  const limits = snapshot?.limits ?? config?.limits ?? DEFAULT_LIMITS;
  const presetVelocity = presets.find((p) => p.id === state.preset)?.velocity ?? presets[1]!.velocity!;
  const command = computeCommand(state, presetVelocity, limits, turnWithAD);

  // Another robot's (or unidentified) telemetry: send nothing. The backend
  // also refuses commands for a robot that is not active (Stage 05.05).
  const identityBlock = identity.state === "MATCH" ? null : identity.reason;
  const blockReason = (enabled ? null : "Teleop unavailable for the active robot") ?? identityBlock ?? sendBlockReason({
    socket,
    frozen,
    commandBlock,
    teleopState: snapshot?.teleop.state ?? "UNAVAILABLE",
    stopLatched: state.stopLatched,
    focused: state.focused,
  });

  // External blocks only (link, backend, identity, teleop state): the local
  // STOP latch and focus are cleared by the very key press being handled.
  const externalBlock =
    identityBlock ??
    sendBlockReason({ socket, frozen, commandBlock, teleopState: snapshot?.teleop.state ?? "UNAVAILABLE", stopLatched: false, focused: true });

  // Latest values for the timer loop and key handlers without re-creating them.
  const live = useRef({ blockReason, externalBlock, command, enabled, client });
  live.current = { blockReason, externalBlock, command, enabled, client };

  /** The client of the robot commands may go to now, or null (send nothing). */
  const target = useCallback((): TeleopClient | null => {
    const { client: c, enabled: on } = live.current;
    return c && commandTarget(owner.current, c.robotId, on) ? c : null;
  }, []);
  /** A response is shown only while it concerns the robot the keyboard serves. */
  const current = useCallback((c: TeleopClient) => owner.current === c.robotId, []);

  const runEffects = useCallback(
    (effects: TeleopEffect[], next: KeyboardTeleopState) => {
      const c = target();
      if (!c) return;
      const { externalBlock: blocked, enabled: on } = live.current;
      for (const effect of effectsToSend(effects, next, { enabled: on, blocked: blocked !== null })) {
        const request =
          effect === "publishDeadman"
            ? c.deadman(next.deadman)
            : effect === "publishExecute"
              ? c.executeRequest(next.executeRequested)
              : c.stop();
        if (effect === "publishDeadman" && next.deadman) lastDeadmanRefresh.current = performance.now();
        const label = effect === "stop" ? "STOP" : effect === "publishDeadman" ? "Deadman" : "Execute request";
        request.then(
          () => current(c) && setLastError(null),
          (err) => current(c) && setLastError(`${label}: ${describeError(err)}`),
        );
      }
    },
    [target, current],
  );

  const dispatch = useCallback(
    (event: TeleopEvent) => {
      const { state: next, effects } = teleopReducer(stateRef.current, event);
      if (next === stateRef.current && effects.length === 0) return;
      stateRef.current = next;
      setState(next);
      runEffects(effects, next);
    },
    [runEffects],
  );

  // Keyboard, focus and visibility listeners.
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (!keyboard) return;
      if (!live.current.enabled || isTypingTarget(e.target) || !HANDLED_CODES.has(e.code)) return;
      e.preventDefault(); // Space would scroll, F1/F3 open help/find
      dispatch({ type: "keydown", key: { code: e.code, repeat: e.repeat } });
    };
    const onKeyUp = (e: KeyboardEvent) => {
      if (!keyboard || !HANDLED_CODES.has(e.code)) return;
      dispatch({ type: "keyup", key: { code: e.code, repeat: false } });
    };
    const onBlur = () => dispatch({ type: "blur" });
    const onFocus = () => dispatch({ type: "focus" });
    const onVisibility = () => {
      if (document.visibilityState === "hidden") dispatch({ type: "blur" });
    };
    window.addEventListener("keydown", onKeyDown);
    window.addEventListener("keyup", onKeyUp);
    window.addEventListener("blur", onBlur);
    window.addEventListener("focus", onFocus);
    document.addEventListener("visibilitychange", onVisibility);
    return () => {
      window.removeEventListener("keydown", onKeyDown);
      window.removeEventListener("keyup", onKeyUp);
      window.removeEventListener("blur", onBlur);
      window.removeEventListener("focus", onFocus);
      document.removeEventListener("visibilitychange", onVisibility);
      // Leaving the page while operating: request a high-level STOP.
      const s = stateRef.current;
      const c = target();
      if (c && (s.deadman || Object.values(s.motion).some(Boolean))) {
        void c.stop().catch(() => undefined);
      }
    };
  }, [dispatch, target, keyboard]);

  // The top bar's STOP ROBOT uses this page's STOP while it is mounted.
  useEffect(() => {
    const stop = () => dispatch({ type: "stop" });
    pageStop = stop;
    return () => {
      if (pageStop === stop) pageStop = null;
    };
  }, [dispatch]);

  // Another robot became active: drop what was held for the previous one.
  useEffect(() => {
    if (owner.current === robotId) return;
    owner.current = robotId;
    wasActive.current = false;
    setLastSentAt(null);
    setLastError(null);
    dispatch({ type: "retarget" });
  }, [robotId, dispatch]);

  // Drop deadman/keys as soon as sending becomes blocked for a non-focus reason.
  useEffect(() => {
    if (blockReason && stateRef.current.deadman) dispatch({ type: "release" });
  }, [blockReason, dispatch]);

  // 10 Hz command stream + deadman refresh.
  useEffect(() => {
    const timer = setInterval(() => {
      const s = stateRef.current;
      const { blockReason: blocked, command: cmd } = live.current;
      const c = target();
      if (blocked || !c) {
        wasActive.current = false;
        return;
      }
      const now = performance.now();
      if (s.deadman && now - lastDeadmanRefresh.current >= DEADMAN_REFRESH_MS) {
        lastDeadmanRefresh.current = now;
        void c.deadman(true).catch((err) => current(c) && setLastError(`Deadman: ${describeError(err)}`));
      }
      const active = s.deadman || cmd.moving;
      // Keep streaming while active; send exactly one zero command after release.
      if (!active && !wasActive.current) return;
      const toSend = active ? cmd.command : { vx: 0, vy: 0, vyaw: 0 };
      wasActive.current = active;
      if (inflight.current) return;
      inflight.current = true;
      c.cmdVel(toSend.vx, toSend.vy, toSend.vyaw)
        .then(
          () => {
            if (!current(c)) return;
            setLastSentAt(Date.now());
            setLastError(null);
          },
          (err) => current(c) && setLastError(`cmd_vel: ${describeError(err)}`),
        )
        .finally(() => {
          inflight.current = false;
        });
    }, SEND_PERIOD_MS);
    return () => clearInterval(timer);
  }, [target, current]);

  return {
    state,
    command,
    presets,
    limits,
    blockReason,
    externalBlock,
    enabled,
    lastSentAt,
    lastError,
    stop: () => dispatch({ type: "stop" }),
    setPreset: (id: PresetId) => dispatch({ type: "preset", id }),
    toggleHelp: () => dispatch({ type: "toggleHelp" }),
    /** On-screen hold button: the same key-down / key-up the keyboard would send. */
    hold: (code: HoldCode | "KeyX", down: boolean) => {
      if (down && !live.current.enabled) return;
      dispatch({ type: down ? "keydown" : "keyup", key: { code, repeat: false } });
    },
  };
}

export type KeyboardTeleop = ReturnType<typeof useKeyboardTeleop>;

export interface RobotStop {
  /** The active robot has a teleop path to send STOP to. */
  available: boolean;
  /** Why STOP cannot be sent, or the last STOP error; null otherwise. */
  detail: string | null;
  stop: () => void;
}

/**
 * Global STOP (top bar): the same high-level STOP request as the Space key,
 * for the active robot only. While the Teleop page is mounted it goes through
 * that page's reducer, so the keyboard STOP latch applies too.
 */
export function useRobotStop(): RobotStop {
  const robotId = useRobotStore((s) => s.active?.id ?? null);
  const { health, stale } = useActiveRobotHealth();
  const availability = teleopAvailability(health, stale);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => setError(null), [robotId]);
  const available = robotId !== null && availability.hasPath;
  const stop = () => {
    if (!available || !robotId) return;
    if (pageStop) {
      pageStop();
      return;
    }
    const client = api.teleop(robotId);
    client.stop().then(
      () => setError(null),
      (err) => setError(`STOP: ${describeError(err)}`),
    );
  };
  return { available, detail: available ? error : (health ? availability.reason : "Waiting for the robot status"), stop };
}
