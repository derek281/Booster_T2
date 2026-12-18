import { useCallback, useEffect, useRef, useState } from "react";
import { api, type SimulationMotion } from "@/services/apiClient";

const directions = ["forward", "backward", "left", "right"] as const;

const movementKeys: Record<string, typeof directions[number]> = {
  KeyW: "forward", ArrowUp: "forward", KeyS: "backward", ArrowDown: "backward",
  KeyA: "left", ArrowLeft: "left", KeyD: "right", ArrowRight: "right",
};

export function combinedMotion(codes: Iterable<string>): SimulationMotion {
  const held = new Set(Array.from(codes, (code) => movementKeys[code]));
  const linear = held.has("forward") === held.has("backward") ? "" : held.has("forward") ? "forward" : "backward";
  const turn = held.has("left") === held.has("right") ? "" : held.has("left") ? "left" : "right";
  if (linear && turn) return `${linear}_${turn}`;
  return linear || turn || "stop";
}

export function useSimulationDrive(automatic: boolean | null, keyboard = false, motionDisabled = false) {
  const [direction, setDirection] = useState<SimulationMotion>("stop");
  const [error, setError] = useState("");
  const [switching, setSwitching] = useState(false);
  const held = useRef(new Set<string>());
  const clear = useCallback(() => {
    held.current.clear();
    setDirection("stop");
  }, []);

  const stop = useCallback(async () => {
    clear();
    try {
      // Enter manual mode to interrupt an automatic route before sending stop.
      await api.simulationMotion("manual");
      await api.simulationMotion("stop");
    } catch (error) {
      setError(error instanceof Error ? error.message : "Virtual stop command failed.");
    }
  }, [clear]);

  useEffect(() => {
    if (direction === "stop" || automatic !== false || switching || motionDisabled) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    const release = () => setDirection("stop");
    async function drive() {
      try {
        await api.simulationMotion(direction);
      } catch (error) {
        if (active) {
          setError(error instanceof Error ? error.message : "Virtual drive command failed.");
          release();
        }
      } finally {
        if (active) timer = setTimeout(drive, 120);
        else void api.simulationMotion("stop").catch(() => {});
      }
    }
    void drive();
    window.addEventListener("blur", release);
    document.addEventListener("visibilitychange", release);
    return () => {
      active = false;
      clearTimeout(timer);
      window.removeEventListener("blur", release);
      document.removeEventListener("visibilitychange", release);
      void api.simulationMotion("stop").catch(() => {});
    };
  }, [automatic, direction, switching, motionDisabled]);

  const listen = keyboard && automatic !== null;
  useEffect(() => {
    if (!listen) return;
    const press = (event: KeyboardEvent) => {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
          (event.target instanceof HTMLElement &&
            (event.target.isContentEditable || event.target.closest("input:not([type=checkbox]), textarea, select")))) return;
      if (event.code === "Space" || event.code === "Escape") {
        event.preventDefault();
        event.stopPropagation();
        if (!event.repeat) void stop();
      } else if (movementKeys[event.code]) {
        event.preventDefault();
        if (!event.repeat) {
          held.current.add(event.code);
          setDirection(combinedMotion(held.current));
        }
      }
    };
    const release = (event: KeyboardEvent) => {
      if (held.current.delete(event.code)) setDirection(combinedMotion(held.current));
    };
    window.addEventListener("keydown", press, true);
    window.addEventListener("keyup", release);
    window.addEventListener("blur", clear);
    document.addEventListener("visibilitychange", clear);
    return () => {
      window.removeEventListener("keydown", press, true);
      window.removeEventListener("keyup", release);
      window.removeEventListener("blur", clear);
      document.removeEventListener("visibilitychange", clear);
      clear();
    };
  }, [listen, clear, stop]);

  useEffect(() => {
    if (automatic === null) setDirection("stop");
  }, [automatic]);

  async function switchMode(enabled: boolean) {
    setDirection("stop");
    setError("");
    setSwitching(true);
    try {
      await api.simulationMotion(enabled ? "automatic" : "manual");
      return true;
    } catch {
      setError("Could not change the virtual drive mode.");
      return false;
    } finally {
      setSwitching(false);
    }
  }

  return { direction, setDirection, error, switching, switchMode, stop };
}

export function SimulationDrive({ automatic }: { automatic: boolean | null }) {
  const { direction, setDirection, error, switching, switchMode } = useSimulationDrive(automatic);
  return (
    <section className="simulation__task" aria-label="Virtual robot movement">
      <label>
        <input type="checkbox" checked={automatic === true} disabled={automatic === null || switching}
          onChange={(event) => void switchMode(event.target.checked)} /> Automation
      </label>
      <div>
        {directions.map((value) => (
          <button key={value} type="button" disabled={automatic !== false || switching}
            aria-pressed={direction === value}
            onPointerDown={(event) => {
              if (event.button !== 0) return;
              event.currentTarget.setPointerCapture(event.pointerId);
              setDirection(value);
            }}
            onPointerUp={() => setDirection("stop")}
            onPointerCancel={() => setDirection("stop")}
            onLostPointerCapture={() => setDirection("stop")}
            onKeyDown={(event) => {
              if (event.key === " " || event.key === "Enter") {
                event.preventDefault();
                setDirection(value);
              }
            }}
            onKeyUp={() => setDirection("stop")}
            onBlur={() => setDirection("stop")}>
            {value[0]!.toUpperCase() + value.slice(1)}
          </button>
        ))}
      </div>
      <p role="status">{error || (automatic === null ? "Waiting for virtual drive" :
        automatic ? "Automatic movement enabled" : "Hold a direction to move. Release to stop.")}</p>
    </section>
  );
}
