import { useEffect, useState } from "react";
import { Panel } from "@/components/Panel";
import { api, type CartPerceptionSnapshot } from "@/services/apiClient";

const portraits: Record<string, string> = {
  "person-1": "Demo person 1 portrait",
  "person-2": "Demo person 2 portrait",
  "portrait-cheerful": "Cheerful portrait",
  "portrait-sad": "Sad portrait",
  "portrait-surprised": "Surprised portrait",
};

export function useCartPerception(enabled = true) {
  const [snapshot, setSnapshot] = useState<CartPerceptionSnapshot | null>(null);
  useEffect(() => {
    if (!enabled) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      try {
        const result = await api.cartPerception();
        if (active) setSnapshot(result);
      } catch {
        if (active) setSnapshot(null);
      } finally {
        if (active) timer = setTimeout(poll, 1000);
      }
    }
    void poll();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [enabled]);
  return enabled ? snapshot : null;
}

export function CartPerceptionConsole({ physical }: { physical?: CartPerceptionSnapshot["landmarks"] }) {
  const cart = useCartPerception(physical === undefined);
  const snapshot = physical === undefined ? cart : { landmarks: physical };
  const landmarks = snapshot?.landmarks ?? [];
  return (
    <Panel title="Perception console" icon="map_pin" className="perception__cart-console">
      <p role="status">{!snapshot ? "Waiting for the RGB-D recognition feed." :
        landmarks.length === 0 ? "Enable Detections or Face Names and drive within view of a target." :
          `${landmarks.length} recognized landmarks · ROS map frame`}</p>
      {landmarks.length > 0 && <div className="perception__landmark-log">
        <table className="mono">
          <thead><tr><th scope="col">Recognition</th><th scope="col">X (m)</th><th scope="col">Y (m)</th><th scope="col">Z (m)</th><th scope="col">{physical ? "Seen" : "Seen (sim s)"}</th></tr></thead>
          <tbody>{[...landmarks].reverse().map(({ label, xyz_m, sim_seconds }) =>
            <tr key={`${label}-${xyz_m.join(",")}-${sim_seconds}`}>
              <th scope="row">{portraits[label] ?? label}</th>
              {xyz_m.map((coordinate, axis) => <td key={axis}>{coordinate.toFixed(2)}</td>)}
              <td>{physical ? new Date(sim_seconds * 1000).toLocaleTimeString() : sim_seconds.toFixed(1)}</td>
            </tr>
          )}</tbody>
        </table>
      </div>}
    </Panel>
  );
}
