import { useEffect, useState } from "react";
import { api, type SimulationMotion } from "@/services/apiClient";

const directions = ["forward", "backward", "left", "right"] as const;

export function SimulationDrive({ automatic }: { automatic: boolean | null }) {
  const [direction, setDirection] = useState<SimulationMotion>("stop");
  const [error, setError] = useState("");
  const [switching, setSwitching] = useState(false);

  useEffect(() => {
    if (direction === "stop" || automatic !== false) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    const release = () => setDirection("stop");
    async function drive() {
      try {
        await api.simulationMotion(direction);
      } catch {
        if (active) {
          setError("Virtual drive command failed.");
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
  }, [automatic, direction]);

  async function switchMode(enabled: boolean) {
    setDirection("stop");
    setError("");
    setSwitching(true);
    try {
      await api.simulationMotion(enabled ? "automatic" : "manual");
    } catch {
      setError("Could not change the virtual drive mode.");
    } finally {
      setSwitching(false);
    }
  }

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
