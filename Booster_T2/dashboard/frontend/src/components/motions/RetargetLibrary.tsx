import { useEffect, useState } from "react";
import { Panel } from "@/components/Panel";
import { api, type RetargetLibrarySnapshot } from "@/services/apiClient";
import type { RobotId } from "@/types/robots";

export function RetargetLibrary({ robotId }: { robotId: RobotId }) {
  const [library, setLibrary] = useState<RetargetLibrarySnapshot | null>(null);
  const [selected, setSelected] = useState("");
  const [error, setError] = useState(false);
  const [refresh, setRefresh] = useState(0);

  useEffect(() => {
    let active = true;
    api.retargetLibrary(robotId).then(
      (value) => {
        if (!active) return;
        setLibrary(value);
        setError(false);
      },
      () => {
        if (!active) return;
        setLibrary(null);
        setError(true);
      },
    );
    return () => { active = false; };
  }, [robotId, refresh]);

  const clip = library?.clips.find((item) => item.artifact === selected);
  return (
    <Panel title="Retargeted motion library">
      <button className="btn btn--sm" type="button" onClick={() => setRefresh(refresh + 1)}>Refresh library</button>
      <p role="status">{error ? "Could not read the motion library." : library?.detail ?? "Reading the motion library…"}</p>
      {library?.available && library.clips.length > 0 && (
        <>
          <label>
            Motion clip{" "}
            <select value={selected} onChange={(event) => setSelected(event.target.value)}>
              <option value="">Select a clip</option>
              {library.clips.map((item) => <option key={item.artifact} value={item.artifact}>{item.label}</option>)}
            </select>
          </label>
          {clip && (
            <>
              <p>{clip.mode} body · {clip.duration_s.toFixed(2)} s · {clip.frames} frames</p>
              <p>Open the MuJoCo preview from a sourced ROS terminal with the library directory set.</p>
              <code>{`ros2 launch booster_t2_retarget bvh_retarget.launch.py library_path:="$DASHBOARD_RETARGET_LIBRARY/${clip.artifact}"`}</code>
            </>
          )}
        </>
      )}
    </Panel>
  );
}
