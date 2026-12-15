import { useEffect, useState, type FormEvent } from "react";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { Panel } from "@/components/Panel";
import { api } from "@/services/apiClient";
import type { MappingStatus, OccupancyGrid } from "@/types/mapping";
import type { NavigationAction, SimulationNavigation, TargetPose } from "@/types/simulationNavigation";
import { isFreeAt } from "@/utils/occupancyGrid";

export function useSimulationNavigation(enabled: boolean) {
  const [snapshot, setSnapshot] = useState<SimulationNavigation | null>(null);
  useEffect(() => {
    if (!enabled) return;
    let alive = true;
    let timer: ReturnType<typeof setTimeout>;
    const poll = async () => {
      try {
        const current = await api.simulationNavigation();
        if (alive) setSnapshot(current);
      } catch {
        if (alive) setSnapshot(null);
      } finally {
        if (alive) timer = setTimeout(poll, 750);
      }
    };
    void poll();
    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [enabled]);
  return enabled ? snapshot : null;
}

const axes = [["x", "X (m)"], ["y", "Y (m)"], ["yaw", "Yaw (rad)"]] as const;

export function SimulationNavigationPanel({ snapshot }: { snapshot: SimulationNavigation }) {
  const [grid, setGrid] = useState<OccupancyGrid | null>(null);
  const [selecting, setSelecting] = useState(true);
  const [fields, setFields] = useState({ x: "", y: "", yaw: "0" });
  const [draft, setDraft] = useState<TargetPose | null>(null);
  const [message, setMessage] = useState("");
  const [pending, setPending] = useState<string | null>(null);
  const [dirty, setDirty] = useState(false);

  const acknowledged = pending !== null && snapshot.request_id === pending;
  const waiting = pending !== null && !acknowledged;
  useEffect(() => {
    if (!pending || acknowledged) return;
    const timeout = setTimeout(() => {
      setPending(null);
      setMessage("No confirmation from the walking controller. Check the live status before retrying.");
    }, 5000);
    return () => clearTimeout(timeout);
  }, [pending, acknowledged]);

  const mapStatus: MappingStatus = {
    robot_id: "booster_t2", server_time: Date.now(), state: "MAPPING", available: true, active: true,
    detail: "", mode: null, elapsed_s: null, pid: null, cpu_percent: null, inputs: [],
    odometry: null, slam: null, body: null, pose: snapshot.pose, path: [], grid: snapshot.grid,
    database: null, maps: [], log: [], can_start: false, can_stop: false, can_save: false,
  };
  const apply = (target: TargetPose) => {
    if (waiting) return;
    if (!Number.isFinite(target.yaw) || Math.abs(target.yaw) > Math.PI) {
      setMessage("Enter a yaw between −π and π radians.");
    } else if (!grid || !isFreeAt(grid, target.x, target.y)) {
      setMessage("Select an observed free cell on the live map.");
    } else {
      setDraft(target);
      setDirty(false);
      setFields({ x: String(target.x), y: String(target.y), yaw: String(target.yaw) });
      setMessage("Goal set. Press Start Navigation to send it to Gazebo.");
      setPending(null);
    }
  };
  const onSetGoal = (event: FormEvent) => {
    event.preventDefault();
    const numeric = (value: string) => value.trim() ? Number(value) : NaN;
    apply({ x: numeric(fields.x), y: numeric(fields.y), yaw: numeric(fields.yaw) });
  };
  const send = async (action: NavigationAction) => {
    setMessage("");
    const requestId = crypto.randomUUID();
    setPending(requestId);
    try {
      await api.submitSimulationNavigation(snapshot.session, requestId, action, action === "start" ? draft ?? snapshot.goal ?? undefined : undefined);
      if (action === "cancel") setDraft(null);
    } catch (error) {
      setPending(null);
      setMessage(error instanceof Error ? error.message : "The navigation command could not be sent.");
    }
  };
  const target = draft ?? snapshot.goal;
  const distance = target && snapshot.pose ? Math.hypot(target.x - snapshot.pose.x, target.y - snapshot.pose.y) : null;
  const canStart = !dirty && snapshot.ready && target && grid && isFreeAt(grid, target.x, target.y) && !waiting;
  return (
    <div className="nav-workspace">
      <OccupancyMapPanel status={mapStatus} preview={null} onClosePreview={() => {}} goal={target}
        route={snapshot.pose ? [[snapshot.pose.x, snapshot.pose.y], ...snapshot.path] : snapshot.path}
        selecting={selecting} onGrid={setGrid}
        onSelect={(x, y) => apply({ x: +x.toFixed(4), y: +y.toFixed(4), yaw: fields.yaw.trim() ? Number(fields.yaw) : NaN })} />
      <aside className="nav-workspace__controls">
        <Panel title="Goal (Target Pose)" icon="map_pin">
          <button type="button" className="btn btn--sm" aria-pressed={selecting} onClick={() => setSelecting(!selecting)}>
            {selecting ? "Switch to pan" : "Pick goal on map"}
          </button>
          <form onSubmit={onSetGoal}>
            <div className="nav-workspace__coordinates">
              {axes.map(([key, label]) => (
                <label key={key}>{label}<input type="number" step="any" required value={fields[key]}
                  onChange={(event) => {
                    setFields({ ...fields, [key]: event.target.value });
                    setDraft(null);
                    setDirty(true);
                  }} /></label>
              ))}
            </div>
            <div className="nav-workspace__actions">
              <button className="btn btn--sm" type="submit" disabled={!grid || waiting}>Set Goal</button>
              <button className="btn btn--sm" type="button" disabled={waiting} onClick={() => {
                setDraft(null);
                setDirty(false);
                setFields({ x: "", y: "", yaw: "0" });
                setPending(null);
                setMessage("");
              }}>Clear Draft</button>
            </div>
          </form>
        </Panel>
        <Panel title="Navigation Controls" icon="teleop_path">
          <p>Gazebo · Virtual Booster T2</p>
          <div className="nav-workspace__actions">
            <button className="btn btn--primary" type="button" disabled={!canStart} onClick={() => void send("start")}>
              {snapshot.state === "Paused" && !draft ? "Resume Navigation" : "Start Navigation"}
            </button>
            <button className="btn" type="button" disabled={snapshot.state !== "Navigating" || waiting} onClick={() => void send("pause")}>Pause</button>
            <button className="btn" type="button" disabled={!snapshot.goal || waiting} onClick={() => void send("cancel")}>Cancel</button>
          </div>
        </Panel>
        <Panel title="Navigation Status" icon="map_pin">
          <strong>{waiting ? "Sending command…" : snapshot.state}</strong>
          <p role="status">{(acknowledged && snapshot.error) || message || snapshot.detail || "Click a free cell to set a destination."}</p>
          <dl className="nav-workspace__facts">
            <dt>Robot pose</dt>
            <dd>{snapshot.pose ? `X ${snapshot.pose.x.toFixed(2)} m · Y ${snapshot.pose.y.toFixed(2)} m · ${snapshot.pose.yaw?.toFixed(2) ?? "—"} rad` : "Waiting for localization"}</dd>
            <dt>Distance to goal</dt><dd>{distance === null ? "—" : `${distance.toFixed(2)} m`}</dd>
            <dt>Map source</dt><dd>Gazebo · RTAB-Map</dd>
          </dl>
        </Panel>
      </aside>
    </div>
  );
}
