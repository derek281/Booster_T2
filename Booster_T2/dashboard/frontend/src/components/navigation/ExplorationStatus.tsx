import { useEffect, useState } from "react";
import { Panel } from "@/components/Panel";
import { api, type ExplorationSnapshot } from "@/services/apiClient";
import type { RobotId } from "@/types/robots";

export function ExplorationStatus({ robotId }: { robotId: RobotId }) {
  const [status, setStatus] = useState<ExplorationSnapshot | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function refresh() {
      try {
        const snapshot = await api.exploration(robotId);
        if (active && snapshot.robot_id === robotId) {
          setStatus(snapshot);
          setError(false);
        }
      } catch {
        if (active) {
          setStatus(null);
          setError(true);
        }
      } finally {
        if (active) timer = setTimeout(refresh, 1500);
      }
    }
    void refresh();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [robotId]);

  return (
    <Panel title={status?.source === "simulation_ros" ? "Simulated stationary scan" : "Exploration monitor"} className="nav-exploration">
      {error ? <p role="status">Could not read exploration status. Retrying…</p>
        : !status ? <p>Reading the exploration interface…</p>
        : !status.available ? <p>Exploration monitoring requires a reachable ROS dashboard profile.</p>
        : !status.connected ? <p>Waiting for exploration messages from ROS.</p>
        : <>
          <p role="status">{status.scan ?? status.status ?? "Receiving exploration data"}</p>
          {status.source === "simulation_ros" ? (
            status.joints?.length ? <details>
              <summary>Simulated joint positions ({status.joints.length})</summary>
              <ul>{status.joints.map((joint) => <li key={joint.name}>{joint.name} {joint.position_rad.toFixed(3)} rad</li>)}</ul>
            </details> : <p>Waiting for simulated joint states.</p>
          ) : <>
            <p>Observed area {status.coverage_m2 == null ? "—" : `${status.coverage_m2.toFixed(2)} m²`}</p>
            <p>Route points {status.path?.length ?? "—"}</p>
          </>}
        </>}
    </Panel>
  );
}
