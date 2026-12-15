import { useEffect, useState } from "react";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { WindowStream } from "@/components/WindowStream";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import { api } from "@/services/apiClient";
import "@/styles/simulation.css";

export function PhysicalRobotViews() {
  const cameras = useRobotCameras();
  const [rviz, setRviz] = useState(false);
  const headColor = cameras.snapshot?.cameras.filter(
    (camera) => camera.position === "head" && camera.kind === "color",
  );

  useEffect(() => {
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      try {
        const status = await api.simulationStatus();
        if (active) setRviz(status["physical-rviz"] ?? false);
      } catch {
        if (active) setRviz(false);
      } finally {
        if (active) timer = setTimeout(poll, 1000);
      }
    }
    void poll();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, []);

  return (
    <div className="simulation__views" aria-label="Booster T2 deployment views">
      <CameraPanel title="Booster T2 head camera" streams={headColor?.slice(0, 1)} showTools={false}
        noSource={cameras.snapshot?.detail || cameras.missing || "Waiting for the Booster T2 color camera."} />
      <section className="simulation__view" aria-labelledby="physical-rviz">
        <div className="simulation__view-header">
          <h2 id="physical-rviz">Physical RViz</h2>
          <span className="simulation__status">{rviz ? "Live" : "Waiting"}</span>
        </div>
        {rviz ? <WindowStream view="physical-rviz" label="Live physical RViz view" /> : (
          <div className="simulation__empty">Waiting for the physical RViz window</div>
        )}
      </section>
    </div>
  );
}
