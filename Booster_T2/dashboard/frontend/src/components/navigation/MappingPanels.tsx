import { useState, type FormEvent, type ReactNode } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotMappingView } from "@/hooks/useRobotMapping";
import type { MappingInputState, MappingState, MappingStatus, OdometryStatus, SavedMap } from "@/types/mapping";
import { EMPTY, fixed, formatDuration } from "@/utils/format";
import type { Tone } from "@/utils/status";

export const STATE_TONE: Record<MappingState, Tone> = {
  UNAVAILABLE: "neutral",
  IDLE: "neutral",
  STARTING: "info",
  MAPPING: "ok",
  STOPPING: "warn",
  ERROR: "error",
};
const INPUT_TONE: Record<MappingInputState, Tone> = { OK: "ok", WAITING: "neutral", WARNING: "warn", MISSING: "error" };
const INPUT_LABEL: Record<MappingInputState, string> = { OK: "OK", WAITING: "Waiting", WARNING: "Check", MISSING: "Missing" };
const TRACKING_TONE: Record<OdometryStatus["tracking"], Tone> = { OK: "ok", LOST: "error", WAITING: "neutral" };
/** The backend's map name rule (letters, digits, spaces, - _ . ; at most 40). */
export const MAP_NAME = /^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$/;

/** Whole degrees from radians, never "-0°". */
const deg = (radians: number | null | undefined) => (radians === null || radians === undefined ? EMPTY : `${fixed((radians * 180) / Math.PI, 0)}°`);
const confirmed = (question: string) => typeof window === "undefined" || window.confirm(question);

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="maprows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

function workingMap(status: MappingStatus): string {
  const db = status.database;
  if (!db?.exists) return "No working map yet";
  const size = db.size_mb !== null ? `${fixed(db.size_mb, 1)} MB` : "";
  const saved = db.unsaved ? "not saved" : db.loaded_from ? `saved as “${db.loaded_from}”` : "saved";
  return [size, saved].filter(Boolean).join(" · ");
}

/** Start a new map, continue the working one, stop (RTAB-Map writes its database), save the stopped map. */
export function MappingControlPanel({ status, view }: { status: MappingStatus; view: RobotMappingView }) {
  const [name, setName] = useState("");
  const busy = view.pending !== null;
  const db = status.database;
  const nameOk = MAP_NAME.test(name) && name.trim() === name;
  const startNew = () => {
    if (db?.exists && db.unsaved && !confirmed("The working map is not saved. Start a new map and discard it?")) return;
    view.start("new");
  };
  const save = (event: FormEvent) => {
    event.preventDefault();
    if (!nameOk || !status.can_save || busy) return;
    view.save(name);
    setName("");
  };
  const running = status.state === "STARTING" || status.state === "MAPPING" || status.state === "STOPPING";
  const lines = status.log;
  return (
    <Panel
      title="Mapping"
      icon="map_pin"
      className="na-ctl"
      bodyClassName="mapctl"
      meta={<StatusBadge state={status.state} tone={STATE_TONE[status.state]} label={status.state} size="sm" />}
    >
      <p className={`mapctl__detail${status.state === "ERROR" ? " mapctl__detail--error" : ""}`}>{status.detail}</p>
      {running && (
        <p className="mapctl__facts mono">
          {[
            status.mode === "continue" ? (db?.loaded_from ? `Continuing “${db.loaded_from}”` : "Continuing the working map") : "New map",
            `running ${formatDuration(status.elapsed_s)}`,
            status.cpu_percent !== null ? `CPU ${fixed(status.cpu_percent, 0)} % of a core` : null,
          ]
            .filter(Boolean)
            .join(" · ")}
        </p>
      )}
      <div className="mapctl__actions">
        <button type="button" className="btn btn--primary" disabled={!status.can_start || busy} onClick={startNew}>
          <Icon name="map_pin" size={15} /> Start New Map
        </button>
        <button
          type="button"
          className="btn"
          disabled={!status.can_start || !db?.exists || busy}
          onClick={() => view.start("continue")}
          title="Extend the working map: RTAB-Map joins the new session to it when it recognises a mapped place"
        >
          Continue Map
        </button>
        <button type="button" className="btn btn--danger" disabled={!status.can_stop || busy} onClick={view.stop}>
          <Icon name="stop_square" size={15} /> Stop
        </button>
      </div>
      <p className="mapctl__db">
        <span className="muted">Working map</span> {workingMap(status)}
      </p>
      <form className="mapctl__save" onSubmit={save}>
        <input
          className="input input--sm"
          value={name}
          maxLength={40}
          placeholder="Map name"
          aria-label="Map name"
          disabled={!status.can_save}
          onChange={(e) => setName(e.target.value)}
        />
        <button
          type="submit"
          className="btn btn--sm"
          disabled={!status.can_save || !nameOk || busy}
          title={status.can_save ? "Save the working map under this name" : "Stop mapping to save (RTAB-Map writes its database when it stops)"}
        >
          <Icon name="database" size={14} /> Save Map
        </button>
      </form>
      {view.actionError && (
        <p className="mapctl__error" role="alert">
          {view.actionError}
        </p>
      )}
      {lines.length > 0 && (
        <details className="mapctl__log" open={status.state === "ERROR"}>
          <summary>{`RTAB-Map messages (${lines.length})`}</summary>
          <ol className="mono">
            {lines.slice(-12).map((line, i) => (
              <li key={i} title={line}>
                {line}
              </li>
            ))}
          </ol>
        </details>
      )}
    </Panel>
  );
}

/** What mapping reads: the head colour and depth images, camera info, IMU, the camera's TF and the robot's clock. */
export function MappingInputsPanel({ status }: { status: MappingStatus }) {
  const ok = status.inputs.filter((i) => i.state === "OK").length;
  const missing = status.inputs.some((i) => i.state === "MISSING");
  return (
    <Panel
      title="Inputs"
      icon="cameras"
      className="na-inp"
      meta={
        status.inputs.length > 0 && (
          <StatusDot state={null} tone={missing ? "error" : ok === status.inputs.length ? "ok" : "neutral"} label={`${ok} of ${status.inputs.length} OK`} strong />
        )
      }
    >
      {status.inputs.length === 0 ? (
        <p className="muted">{status.detail}</p>
      ) : (
        <ul className="mapin">
          {status.inputs.map((input, i) => (
            <li key={`${input.key}${i}`} className="mapin__row">
              <StatusDot state={null} tone={INPUT_TONE[input.state]} label={input.label} title={INPUT_LABEL[input.state]} />
              <span className="mapin__value mono">{input.value ?? INPUT_LABEL[input.state]}</span>
              {input.source && (
                <span className="mapin__source mono" title={input.source}>
                  {input.source}
                </span>
              )}
              {input.detail && (
                <span className="mapin__detail muted" title={input.detail}>
                  {input.detail}
                </span>
              )}
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}

/** Visual odometry, the SLAM graph and the robot's pose in the map. */
export function SlamPanel({ status }: { status: MappingStatus }) {
  const o = status.odometry;
  const s = status.slam;
  const p = status.pose;
  const b = status.body;
  return (
    <Panel
      title="SLAM"
      icon="pipeline"
      className="na-slam"
      meta={o && <StatusBadge state={o.tracking} tone={TRACKING_TONE[o.tracking]} label={o.tracking === "OK" ? "TRACKING" : o.tracking} size="sm" />}
    >
      <Rows
        rows={[
          ["Odometry", <span key="o" className="mono">{o?.rate_hz ? `${fixed(o.rate_hz, 0)} Hz · ${fixed(o.time_ms, 0)} ms` : EMPTY}</span>],
          ["Features", <span key="f" className="mono">{o?.inliers != null ? `${o.inliers} inliers / ${o.features ?? EMPTY}` : EMPTY}</span>],
          ["Graph nodes", <span key="n" className="mono">{s?.nodes != null ? `${s.nodes}${s.working_memory != null ? ` (${s.working_memory} in memory)` : ""}` : EMPTY}</span>],
          ["Loop closures", <span key="l" className="mono">{s ? `${s.loop_closures}${s.last_loop_id ? ` (last with node ${s.last_loop_id})` : ""}` : EMPTY}</span>],
          ["Map update", <span key="u" className="mono">{s?.time_ms != null ? `${fixed(s.time_ms, 0)} ms · ${fixed(s.rate_hz, 0)} Hz` : EMPTY}</span>],
          ["Trajectory", <span key="t" className="mono">{s?.path_length_m != null ? `${fixed(s.path_length_m, 1)} m` : EMPTY}</span>],
          ["Pose (map)", <span key="p" className="mono">{p ? `x ${fixed(p.x)} · y ${fixed(p.y)} m · ${deg(p.yaw)}` : EMPTY}</span>],
          ["Trunk height", <span key="h" className="mono">{b?.height_m != null ? `${fixed(b.height_m)} m` : EMPTY}</span>],
          ["Head", <span key="hd" className="mono">{b?.head_yaw != null ? `yaw ${deg(b.head_yaw)} · pitch ${deg(b.head_pitch)}` : EMPTY}</span>],
          ["Odometry lost", <span key="lo" className="mono">{o ? `${o.lost_events}×` : EMPTY}</span>],
        ]}
      />
    </Panel>
  );
}

function savedFacts(map: SavedMap): string {
  const date = map.created_ms ? new Date(map.created_ms).toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" }) : "";
  const size = map.width && map.height && map.resolution_m ? `${fixed(map.width * map.resolution_m, 1)} × ${fixed(map.height * map.resolution_m, 1)} m` : "";
  return [date, size, map.nodes != null ? `${map.nodes} nodes` : "", `${fixed(map.size_mb, 1)} MB`].filter(Boolean).join(" · ");
}

/** Saved maps: preview one on the map, continue mapping it, or delete it. */
export function SavedMapsPanel({
  status,
  view,
  preview,
  onPreview,
}: {
  status: MappingStatus;
  view: RobotMappingView;
  preview: string | null;
  onPreview: (name: string | null) => void;
}) {
  const busy = view.pending !== null;
  const continueFrom = (name: string) => {
    if (status.database?.exists && status.database.unsaved && !confirmed(`The working map is not saved. Replace it with “${name}”?`)) return;
    onPreview(null);
    view.start("continue", name);
  };
  const remove = (name: string) => {
    if (!confirmed(`Delete the saved map “${name}”? This cannot be undone.`)) return;
    if (preview === name) onPreview(null);
    view.remove(name);
  };
  return (
    <Panel title="Saved Maps" icon="database" className="na-maps" meta={<span className="muted">{`${status.maps.length} saved`}</span>}>
      {status.maps.length === 0 ? (
        <p className="muted">No saved maps yet: stop mapping, name the map and save it.</p>
      ) : (
        <ul className="mapsaved">
          {status.maps.map((map) => (
            <li key={map.name} className={`mapsaved__row${preview === map.name ? " mapsaved__row--on" : ""}`}>
              <div className="mapsaved__text">
                <strong>{map.name}</strong>
                <span className="muted">{savedFacts(map)}</span>
              </div>
              <div className="mapsaved__actions">
                <button
                  type="button"
                  className={`btn btn--sm btn--ghost${preview === map.name ? " btn--on" : ""}`}
                  aria-pressed={preview === map.name}
                  onClick={() => onPreview(preview === map.name ? null : map.name)}
                  disabled={!map.grid_url}
                >
                  View
                </button>
                <button type="button" className="btn btn--sm" disabled={!status.can_start || busy} onClick={() => continueFrom(map.name)}>
                  Continue
                </button>
                <button type="button" className="btn btn--sm btn--ghost" disabled={busy} onClick={() => remove(map.name)} aria-label={`Delete ${map.name}`}>
                  <Icon name="eraser" size={14} />
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}
