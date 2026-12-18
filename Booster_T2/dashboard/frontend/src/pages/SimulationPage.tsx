import { useEffect, useState } from "react";
import { ExplorationStatus } from "@/components/navigation/ExplorationStatus";
import { PageHeader } from "@/components/PageHeader";
import { api, type SimulationStatus } from "@/services/apiClient";
import { useRobotStore } from "@/stores/robotStore";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { SimulationDrive } from "@/components/SimulationDrive";
import { WindowStream } from "@/components/WindowStream";
import "@/styles/simulation.css";

export function SimulationPage() {
  const robot = useRobotStore((s) => s.active);
  const cameras = useRobotCameras();
  const [status, setStatus] = useState<SimulationStatus | null>(null);
  const [failed, setFailed] = useState(false);
  const [task, setTask] = useState<Awaited<ReturnType<typeof api.simulationTask>>>(null);
  const [input, setInput] = useState("");
  const [submission, setSubmission] = useState("");

  useEffect(() => {
    let active = true;
    let next: ReturnType<typeof setTimeout>;
    async function refresh() {
      await Promise.all([
        api.simulationStatus().then((value) => {
          if (active) {
            setStatus(value);
            setFailed(false);
          }
        }, () => {
          if (active) {
            setStatus(null);
            setFailed(true);
          }
        }),
        api.simulationTask().then((value) => {
          if (active) setTask(value);
        }, () => {
          if (active) setTask(null);
        }),
      ]);
      if (active) next = setTimeout(refresh, 1000);
    }
    void refresh();
    return () => {
      active = false;
      clearTimeout(next);
    };
  }, []);

  if (robot && robot.id !== "booster_t2") return (
    <div className="page simulation">
      <PageHeader title="Simulation" />
      <p role="status">Select Booster T2 to view the virtual corridor.</p>
    </div>
  );

  const headStreams = status?.profile === "simulation_ros"
    ? cameras.snapshot?.cameras.filter((camera) => camera.position === "head") ?? []
    : [];
  const cameraMessage = status?.profile === "simulation"
    ? "Start the dashboard with --simulation-ros to receive simulated head camera images."
    : "Waiting for the simulator head camera.";

  return (
    <div className="page simulation">
      <PageHeader title="Simulation" subtitle="Booster T2 corridor"
        badges={<span className="simulation__status">{status?.enabled ? "Simulator profile" : "Simulator offline"}</span>} />
      <div className="simulation__views">
        <CameraPanel title="Head depth camera" streams={headStreams.filter((camera) => camera.kind === "depth").slice(0, 1)}
          noSource={cameraMessage} />
        <CameraPanel title="Head RGB camera" showDetections streams={headStreams.filter((camera) => camera.kind === "color").slice(0, 1)}
          noSource={cameraMessage} />
        <section className="simulation__view" aria-labelledby="simulation-gazebo">
          <div className="simulation__view-header">
            <h2 id="simulation-gazebo">Gazebo</h2>
            <span className="simulation__status">{status?.gazebo ? "Live" : "Waiting"}</span>
          </div>
          {status?.gazebo ? <WindowStream view="gazebo" label="Live Gazebo view" />
            : <div className="simulation__empty">Waiting for the Gazebo window</div>}
        </section>
        <section className="simulation__view simulation__controls" aria-labelledby="simulation-controls">
          <div className="simulation__view-header"><h2 id="simulation-controls">Robot controls</h2></div>
          <SimulationDrive automatic={status?.robot?.automatic ?? null} />
          <form className="simulation__task" onSubmit={async (event) => {
            event.preventDefault();
            setSubmission("");
            try {
              await api.submitSimulationTask(input.trim());
              setInput("");
            } catch (error) {
              setSubmission(error instanceof Error ? error.message : "Task submission failed.");
            }
          }}>
            <label htmlFor="simulation-task">Give me the task</label>
            <div>
              <input id="simulation-task" maxLength={120} value={input}
                placeholder="Find the football and then fetch it"
                onChange={(event) => setInput(event.target.value)} />
              <button type="submit" disabled={!task?.accepting_tasks || !input.trim()}>Send task</button>
            </div>
            <div>
              <button type="button" onClick={() => setInput("Find the football and then fetch it")}>Fetch the football</button>
              <button type="button" onClick={() => setInput("Find the first person in the demo")}>Find the first person</button>
            </div>
            <p role="status">{submission || (task ? `${task.task} · ${task.message}` : "Start the corridor survey to send tasks.")}</p>
            {task && <small>RGB-D and map database <code>{task.database}</code><br />
              Observation log <code>{task.observations}</code><br />
              Landmark memory <code>{task.landmarks}</code></small>}
          </form>
          <section className="simulation__task" aria-label="Simulated robot state">
            {status?.robot ? (
              <>
                <strong>{status.robot.activity}</strong>
                {status.robot.position ? <p>Position (x, y, z) {status.robot.position.map((axis) => axis.toFixed(2)).join(", ")} m</p> : <p>Waiting for localization</p>}
                {status.robot.heading_deg !== null && <p>Heading {status.robot.heading_deg.toFixed(1)}°</p>}
                {status.robot.speed_mps !== null && <p>Ground speed {status.robot.speed_mps.toFixed(2)} m/s</p>}
                <p>Simulation time {status.robot.sim_seconds.toFixed(1)} s</p>
              </>
            ) : <p>Waiting for simulated robot state</p>}
          </section>
          {status?.profile === "simulation_ros" && robot && (
            <details><summary>Simulated joints and scan</summary><ExplorationStatus key={robot.id} robotId={robot.id} /></details>
          )}
          {failed && <p role="status">Could not read simulation status. Retrying…</p>}
          {!status?.gazebo && (
            <div className="simulation__launch">
              <p>Start the corridor with dashboard streaming from the repository root.</p>
              <code>bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard</code>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
