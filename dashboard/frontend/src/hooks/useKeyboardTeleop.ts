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
 */
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { api, ApiError } from "@/services/apiClient";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { Velocity } from "@/types/api";
import {
  buildPresets,
  computeCommand,
  HANDLED_CODES,
  initialTeleopState,
  sendBlockReason,
  teleopReducer,
  type KeyboardTeleopState,
  type PresetId,
  type TeleopEffect,
  type TeleopEvent,
} from "@/utils/keyboardTeleop";
import { useLiveView } from "./useLiveView";
import { useRobotConfig } from "@/hooks/useRobotIdentity";

const SEND_PERIOD_MS = 100;
const DEADMAN_REFRESH_MS = 300;
const DEFAULT_NORMAL: Velocity = { vx: 0.08, vy: 0.06, vyaw: 0.15 };
const DEFAULT_LIMITS = { vx_max: 1.5, vy_max: 0.5, vyaw_max: 1.0 };

function isTypingTarget(target: EventTarget | null): boolean {
  const el = target as HTMLElement | null;
  return !!el && (el.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(el.tagName));
}

function describeError(err: unknown): string {
  return err instanceof ApiError ? err.message : "Request failed";
}

export function useKeyboardTeleop() {
  const { snapshot, frozen, identity } = useLiveView();
  const socket = useTelemetryStore((s) => s.connection.socket);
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

  const presets = useMemo(() => buildPresets(config?.teleop_defaults ?? DEFAULT_NORMAL), [config]);
  const limits = snapshot?.limits ?? config?.limits ?? DEFAULT_LIMITS;
  const presetVelocity = presets.find((p) => p.id === state.preset)?.velocity ?? presets[1]!.velocity!;
  const command = computeCommand(state, presetVelocity, limits);

  // Another robot's (or unidentified) telemetry: send nothing. The backend
  // also refuses commands for a robot that is not active (Stage 05.05).
  const identityBlock = identity.state === "MATCH" ? null : identity.reason;
  const blockReason = identityBlock ?? sendBlockReason({
    socket,
    frozen,
    teleopState: snapshot?.teleop.state ?? "UNAVAILABLE",
    stopLatched: state.stopLatched,
    focused: state.focused,
  });

  // Latest values for the timer loop without re-creating it.
  const live = useRef({ blockReason, command });
  live.current = { blockReason, command };

  const runEffects = useCallback((effects: TeleopEffect[], next: KeyboardTeleopState) => {
    for (const effect of effects) {
      const request =
        effect === "publishDeadman"
          ? api.teleop.deadman(next.deadman)
          : effect === "publishExecute"
            ? api.teleop.executeRequest(next.executeRequested)
            : api.teleop.stop();
      if (effect === "publishDeadman" && next.deadman) lastDeadmanRefresh.current = performance.now();
      request.then(
        () => setLastError(null),
        (err) => setLastError(`${effect === "stop" ? "STOP" : effect === "publishDeadman" ? "Deadman" : "Execute request"}: ${describeError(err)}`),
      );
    }
  }, []);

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
      if (isTypingTarget(e.target) || !HANDLED_CODES.has(e.code)) return;
      e.preventDefault(); // Space would scroll, F1/F3 open help/find
      dispatch({ type: "keydown", key: { code: e.code, repeat: e.repeat } });
    };
    const onKeyUp = (e: KeyboardEvent) => {
      if (!HANDLED_CODES.has(e.code)) return;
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
      if (s.deadman || Object.values(s.motion).some(Boolean)) void api.teleop.stop().catch(() => undefined);
    };
  }, [dispatch]);

  // Drop deadman/keys as soon as sending becomes blocked for a non-focus reason.
  useEffect(() => {
    if (blockReason && stateRef.current.deadman) dispatch({ type: "release" });
  }, [blockReason, dispatch]);

  // 10 Hz command stream + deadman refresh.
  useEffect(() => {
    const timer = setInterval(() => {
      const s = stateRef.current;
      const { blockReason: blocked, command: cmd } = live.current;
      if (blocked) {
        wasActive.current = false;
        return;
      }
      const now = performance.now();
      if (s.deadman && now - lastDeadmanRefresh.current >= DEADMAN_REFRESH_MS) {
        lastDeadmanRefresh.current = now;
        void api.teleop.deadman(true).catch((err) => setLastError(`Deadman: ${describeError(err)}`));
      }
      const active = s.deadman || cmd.moving;
      // Keep streaming while active; send exactly one zero command after release.
      if (!active && !wasActive.current) return;
      const toSend = active ? cmd.command : { vx: 0, vy: 0, vyaw: 0 };
      wasActive.current = active;
      if (inflight.current) return;
      inflight.current = true;
      api.teleop
        .cmdVel(toSend.vx, toSend.vy, toSend.vyaw)
        .then(
          () => {
            setLastSentAt(Date.now());
            setLastError(null);
          },
          (err) => setLastError(`cmd_vel: ${describeError(err)}`),
        )
        .finally(() => {
          inflight.current = false;
        });
    }, SEND_PERIOD_MS);
    return () => clearInterval(timer);
  }, []);

  return {
    state,
    command,
    presets,
    limits,
    blockReason,
    lastSentAt,
    lastError,
    stop: () => dispatch({ type: "stop" }),
    setPreset: (id: PresetId) => dispatch({ type: "preset", id }),
    toggleHelp: () => dispatch({ type: "toggleHelp" }),
  };
}

export type KeyboardTeleop = ReturnType<typeof useKeyboardTeleop>;
