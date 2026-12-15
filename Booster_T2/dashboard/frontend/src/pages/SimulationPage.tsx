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

const views = [
  { key: "gazebo", name: "Gazebo", description: "Corridor and walking robot" },
  { key: "rviz", name: "RViz", description: "RGB-D feeds, SLAM map and walking route" },
] as const;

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

  if (status?.enabled === false || (robot && robot.id !== "booster_t2")) return (
    <div className="page simulation">
      <PageHeader title="Simulation" />
      <p role="status">{status?.enabled === false ? "The current dashboard profile does not control the simulator. Restart with --simulation or --simulation-ros." : "Select Booster T2 to view the virtual corridor."}</p>
    </div>
  );

  return (
    <div className="page simulation">
      <PageHeader title="Simulation" subtitle="Booster T2 corridor" />
      <section className="simulation__task" aria-label="Simulated robot state">
        {status?.robot ? (
          <>
            <strong>{status.robot.activity}</strong>
            <p>Position (x, y, z) {status.robot.position.map((axis) => axis.toFixed(2)).join(", ")} m</p>
            <p>Heading {status.robot.heading_deg.toFixed(1)}° · Ground speed {status.robot.speed_mps.toFixed(2)} m/s · Simulation time {status.robot.sim_seconds.toFixed(1)} s</p>
          </>
        ) : <p>Waiting for simulated robot state</p>}
      </section>
      {status?.profile === "simulation_ros" && (
        <div className="simulation__views">
          <CameraPanel title="Simulated RGB camera" streams={cameras.snapshot?.cameras.filter((item) => item.kind === "color")}
            noSource="Waiting for the simulator RGB publisher." />
          <CameraPanel title="Simulated depth camera" streams={cameras.snapshot?.cameras.filter((item) => item.kind === "depth")}
            noSource="Waiting for the simulator depth publisher." />
        </div>
      )}
      {status?.profile === "simulation_ros" && robot && (
        <ExplorationStatus key={robot.id} robotId={robot.id} />
      )}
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
      {failed && <p role="status">Could not read simulation status. Retrying…</p>}
      <div className="simulation__views">
        {views.map(({ key, name, description }) => (
          <section className="simulation__view" key={key} aria-labelledby={`simulation-${key}`}>
            <div className="simulation__view-header">
              <div>
                <h2 id={`simulation-${key}`}>{name}</h2>
                <p>{description}</p>
              </div>
              <span className="simulation__status">{status?.[key] ? "Live" : "Waiting"}</span>
            </div>
            {status?.[key] ? (
              <WindowStream view={key} label={`Live ${name} view`} />
            ) : (
              <div className="simulation__empty">Waiting for the {name} window</div>
            )}
          </section>
        ))}
      </div>
      {status && !status.gazebo && !status.rviz && (
        <div className="simulation__launch">
          <p>From the repository root, launch the corridor with dashboard streaming.</p>
          <code>bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard</code>
        </div>
      )}
    </div>
  );
}
