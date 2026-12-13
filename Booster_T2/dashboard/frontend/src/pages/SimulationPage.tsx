import { useEffect, useState } from "react";
import { PageHeader } from "@/components/PageHeader";
import { api, simulationStreamUrl, type SimulationStatus } from "@/services/apiClient";
import "@/styles/simulation.css";

const views = [
  { key: "gazebo", name: "Gazebo", description: "Corridor and walking robot" },
  { key: "rviz", name: "RViz", description: "RGB-D feeds, SLAM map and walking route" },
] as const;

export function SimulationPage() {
  const [status, setStatus] = useState<SimulationStatus | null>(null);
  const [failed, setFailed] = useState(false);
  const [task, setTask] = useState<Awaited<ReturnType<typeof api.simulationTask>>>(null);
  const [input, setInput] = useState("");
  const [submission, setSubmission] = useState("");

  useEffect(() => {
    let active = true;
    let next: ReturnType<typeof setTimeout>;
    async function refresh() {
      try {
        const [current, currentTask] = await Promise.all([api.simulationStatus(), api.simulationTask()]);
        if (active) {
          setStatus(current);
          setTask(currentTask);
          setFailed(false);
        }
      } catch {
        if (active) {
          setStatus(null);
          setTask(null);
          setFailed(true);
        }
      } finally {
        if (active) next = setTimeout(refresh, 1000);
      }
    }
    void refresh();
    return () => {
      active = false;
      clearTimeout(next);
    };
  }, []);

  return (
    <div className="page simulation">
      <PageHeader title="Simulation" subtitle="Booster T2 corridor" />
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
              <img src={simulationStreamUrl(key)} alt={`Live ${name} view`} />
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
