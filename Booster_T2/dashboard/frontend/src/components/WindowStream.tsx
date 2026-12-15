import { useEffect, useState } from "react";
import { simulationStreamUrl, type SimulationView } from "@/services/apiClient";

export function WindowStream({ view, label }: { view: SimulationView; label: string }) {
  const [attempt, setAttempt] = useState(0);
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    if (!failed) return;
    const timer = setTimeout(() => {
      setAttempt((value) => value + 1);
      setFailed(false);
    }, 1000);
    return () => clearTimeout(timer);
  }, [failed]);

  return failed ? <div className="simulation__empty">Reconnecting…</div> : (
    <img src={`${simulationStreamUrl(view)}?attempt=${attempt}`} alt={label} onError={() => setFailed(true)} />
  );
}
