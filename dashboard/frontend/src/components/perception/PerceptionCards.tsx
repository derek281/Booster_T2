import type { ReactNode } from "react";
import { Link } from "react-router-dom";
import { Icon, type IconName } from "@/components/Icon";
import { StatusDot } from "@/components/StatusDot";
import type { CameraStream } from "@/types/cameras";
import type {
  FunctionState,
  ObstacleSummary,
  PerceptionFunctionKey,
  PerceptionFunctionStatus,
  PerceptionResults,
  PerceptionRuntimeStatus,
} from "@/types/perceptionRuntime";
import { fixed } from "@/utils/format";
import type { Tone } from "@/utils/status";
import { labelColor, vizColor, ZONE_COLOR } from "./PerceptionStreams";

/** The Display Options checkbox that switches each function on / off. */
export const OPTION_LABELS: Record<PerceptionFunctionKey, string> = {
  detections: "Detections",
  faces: "Face Names",
  poses: "Pose Skeletons",
  obstacles: "Obstacles",
};

const STATE_PILL: Record<FunctionState, { text: string; tone: Tone }> = {
  RUNNING: { text: "RUNNING", tone: "ok" },
  STARTING: { text: "LOADING", tone: "info" },
  WAITING: { text: "WAITING", tone: "warn" },
  ERROR: { text: "ERROR", tone: "error" },
  OFF: { text: "OFF", tone: "neutral" },
};
const STATE_ROW: Record<FunctionState, string> = { RUNNING: "OK", STARTING: "Loading", WAITING: "Waiting", ERROR: "Error", OFF: "Off" };
const CAMERA_TONE: Record<string, Tone> = { LIVE: "ok", STALE: "stale", WAITING: "warn", ERROR: "error" };
/** Classes listed by name in the detection card; the rest are "Others". */
const TOP_CLASSES = 4;

export function Pill({ text, tone, title }: { text: string; tone: Tone; title?: string }) {
  return (
    <span className={`ppill tone-${tone}`} title={title}>
      <span className="ppill__dot" aria-hidden />
      {text}
    </span>
  );
}

export function FunctionPill({ fn }: { fn: PerceptionFunctionStatus }) {
  const p = STATE_PILL[fn.state];
  return <Pill text={p.text} tone={p.tone} title={fn.detail} />;
}

function Card({ title, icon, pill, className = "", children }: { title: string; icon: IconName; pill?: ReactNode; className?: string; children: ReactNode }) {
  return (
    <section className={`pcard ${className}`} aria-label={title}>
      <header className="pcard__head">
        <Icon name={icon} size={20} />
        <h2 className="pcard__title">{title}</h2>
        {pill}
      </header>
      <div className="pcard__body">{children}</div>
    </section>
  );
}

function Rows({ rows }: { rows: [ReactNode, ReactNode, ReactNode?][] }) {
  return (
    <dl className="prows">
      {rows.map(([k, v, extra], i) => (
        <div key={i} className="prows__row">
          <dt>{k}</dt>
          <dd>{v}</dd>
          {extra !== undefined && <dd className="prows__extra">{extra}</dd>}
        </div>
      ))}
    </dl>
  );
}

/** Why a function card is empty: off (and how to switch it on), or its current state. */
function NotRunning({ fn }: { fn: PerceptionFunctionStatus }) {
  return (
    <p className={`pcard__note ${fn.state === "ERROR" ? "tone-error" : ""}`}>
      {fn.state === "OFF" ? `Off: not running. Check “${OPTION_LABELS[fn.key]}” in Display Options to run it.` : fn.detail}
    </p>
  );
}

function Confidence({ values }: { values: number[] }) {
  const avg = values.length ? values.reduce((a, b) => a + b, 0) / values.length : null;
  return (
    <div className="pconf">
      <span className="pconf__label">Avg Confidence</span>
      <span className="pconf__value">{avg === null ? "—" : fixed(avg, 2)}</span>
      <span className="pconf__bar" aria-hidden style={{ ["--pct" as string]: `${Math.round((avg ?? 0) * 100)}%` }} />
    </div>
  );
}

// ---- camera / pipeline status ------------------------------------------------------------------

export function CameraStatusCard({ title, stream, missing }: { title: string; stream: CameraStream | null; missing: string }) {
  const tone = stream ? (CAMERA_TONE[stream.state] ?? "neutral") : "neutral";
  return (
    <Card title={title} icon="camera" pill={<Pill text={stream?.state ?? "NONE"} tone={tone} title={stream?.detail ?? missing} />}>
      {stream ? (
        <Rows
          rows={[
            ["Resolution", stream.width && stream.height ? `${stream.width} × ${stream.height}` : "—"],
            ["Frame Rate", stream.fps === null ? "—" : `${fixed(stream.fps, 0)} FPS`],
            ["Frame Age", stream.age_ms === null ? "—" : `${stream.age_ms} ms`],
            ["Stream Format", stream.encoding ? `${stream.encoding.toUpperCase()}${stream.media === "RAW" ? " (raw)" : ""}` : "—"],
            ["Status", <StatusDot key="s" state={stream.state} tone={tone} label={stream.state === "LIVE" ? "Normal" : undefined} title={stream.detail} />],
          ]}
        />
      ) : (
        <p className="pcard__note">{missing}</p>
      )}
    </Card>
  );
}

export function PipelineCard({ status }: { status: PerceptionRuntimeStatus }) {
  const on = status.functions.filter((f) => f.enabled);
  const state: FunctionState = on.length === 0 ? "OFF" : on.some((f) => f.state === "ERROR") ? "ERROR" : on.some((f) => f.state === "RUNNING") ? "RUNNING" : on.some((f) => f.state === "STARTING") ? "STARTING" : "WAITING";
  const pill = on.length === 0 ? { text: "IDLE", tone: "neutral" as Tone } : STATE_PILL[state];
  const w = status.worker;
  return (
    <Card title="Perception Pipeline Status" icon="pipeline" pill={<Pill text={pill.text} tone={pill.tone} title={status.detail} />}>
      <Rows
        rows={[
          ...status.functions.map((f): [ReactNode, ReactNode, ReactNode] => [
            f.label,
            <StatusDot key="d" state={f.state} tone={STATE_PILL[f.state].tone} label={STATE_ROW[f.state]} title={f.detail} />,
            f.avg_ms === null ? "—" : `${fixed(f.avg_ms, 0)} ms`,
          ]),
          ["Total Latency", status.results ? `~ ${fixed(status.results.total_ms, 0)} ms` : "—"],
          ["Throughput", status.fps === null ? "—" : `${fixed(status.fps, 1)} FPS`],
          [
            "Worker CPU",
            w.running ? `${w.cpu_percent === null ? "…" : `${fixed(w.cpu_percent, 0)} %`}${w.rss_mb === null ? "" : ` · ${fixed(w.rss_mb, 0)} MB`}` : "Not running",
          ],
        ]}
      />
    </Card>
  );
}

// ---- function results ----------------------------------------------------------------------------

function Headline({ value, unit }: { value: number; unit: string }) {
  return (
    <p className="pcard__headline">
      <b>{value}</b>
      {` ${unit}`}
    </p>
  );
}

export function DetectionCard({ fn, results }: { fn: PerceptionFunctionStatus; results: PerceptionResults | null }) {
  const items = fn.enabled ? results?.detections : null;
  const counts = new Map<string, number>();
  for (const d of items ?? []) counts.set(d.label, (counts.get(d.label) ?? 0) + 1);
  const classes = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
  const others = classes.slice(TOP_CLASSES).reduce((n, [, c]) => n + c, 0);
  return (
    <Card title={fn.label} icon="detection" className="pcard--result" pill={<FunctionPill fn={fn} />}>
      {items ? (
        <>
          <Headline value={items.length} unit="objects" />
          <ul className="plist">
            {classes.slice(0, TOP_CLASSES).map(([label, n]) => (
              <li key={label}>
                <span className="plist__dot" style={{ ["--dot" as string]: labelColor(label) }} aria-hidden />
                <span className="plist__name">{label}</span>
                <span className="plist__value">{n}</span>
              </li>
            ))}
            <li className="plist__others">
              <span className="plist__dot" aria-hidden />
              <span className="plist__name">Others</span>
              <span className="plist__value">{others}</span>
            </li>
          </ul>
          <Confidence values={items.map((d) => d.confidence)} />
        </>
      ) : (
        <NotRunning fn={fn} />
      )}
    </Card>
  );
}

export function FaceCard({ fn, results, galleryPeople, facesDir }: { fn: PerceptionFunctionStatus; results: PerceptionResults | null; galleryPeople: number | null; facesDir: string }) {
  const items = fn.enabled ? results?.faces : null;
  const known = (items ?? []).filter((f) => f.name);
  const unknown = (items ?? []).length - known.length;
  return (
    <Card title={fn.label} icon="face" className="pcard--result" pill={<FunctionPill fn={fn} />}>
      {items ? (
        <>
          <Headline value={known.length} unit="recognized" />
          <ul className="plist plist--faces">
            {known.slice(0, 3).map((f, i) => (
              <li key={i}>
                {f.thumbnail ? <span className="pface" style={{ ["--face" as string]: `url("${f.thumbnail}")` }} aria-hidden /> : <Icon name="face" size={18} />}
                <span className="plist__name">{f.name}</span>
                <span className="plist__value">{f.similarity === null ? "—" : fixed(f.similarity, 2)}</span>
              </li>
            ))}
            <li className="plist__others">
              <span className="plist__dot" aria-hidden />
              <span className="plist__name">Unknown</span>
              <span className="plist__value">{unknown}</span>
            </li>
          </ul>
          <p className="pcard__hint" title={`Photos in ${facesDir}/<Name>/ are imported too`}>
            {galleryPeople ? `${galleryPeople} known people · ` : "New faces are saved as Person 1, 2, … · "}
            <Link to="/faces">Name them in Face Recognition</Link>
          </p>
          <Confidence values={items.map((f) => f.confidence)} />
        </>
      ) : (
        <NotRunning fn={fn} />
      )}
    </Card>
  );
}

export function PoseCard({ fn, results }: { fn: PerceptionFunctionStatus; results: PerceptionResults | null }) {
  const items = fn.enabled ? results?.poses : null;
  return (
    <Card title={fn.label} icon="pose" className="pcard--result" pill={<FunctionPill fn={fn} />}>
      {items ? (
        <>
          <Headline value={items.length} unit="people tracked" />
          <ul className="plist">
            {items.slice(0, 5).map((p) => (
              <li key={p.track_id}>
                <span className="plist__dot" style={{ ["--dot" as string]: vizColor(p.track_id + 3) }} aria-hidden />
                <span className="plist__name">{`Track ID ${p.track_id}`}</span>
                <span className="plist__value">{fixed(p.confidence, 2)}</span>
              </li>
            ))}
          </ul>
          <Confidence values={items.map((p) => p.confidence)} />
        </>
      ) : (
        <NotRunning fn={fn} />
      )}
    </Card>
  );
}

// ---- obstacles -----------------------------------------------------------------------------------

export function ObstacleCard({ fn, summary }: { fn: PerceptionFunctionStatus; summary: ObstacleSummary | null }) {
  const s = fn.enabled ? summary : null;
  return (
    <Card title={fn.label} icon="obstacle" pill={<FunctionPill fn={fn} />}>
      {s ? (
        <Rows
          rows={[
            ["Detected Obstacles", <b key="n">{s.obstacles.length}</b>],
            ["In Warning Zone", <b key="w" className="pzone pzone--warning">{s.warning}</b>],
            ["In Caution Zone", <b key="c" className="pzone pzone--caution">{s.caution}</b>],
            ["Safe", <b key="s" className="pzone pzone--safe">{s.safe}</b>],
            ["Closest Distance", <b key="d" className={`pzone pzone--${s.obstacles[0]?.zone ?? "safe"} pzone--big`}>{s.closest_m === null ? "—" : `${fixed(s.closest_m, 1)} m`}</b>],
            ["Status", <StatusDot key="st" state={s.warning ? "WARN" : "OK"} tone={s.warning ? "error" : "ok"} label={s.warning ? "Obstacle near" : "Normal"} />],
          ]}
        />
      ) : (
        <NotRunning fn={fn} />
      )}
    </Card>
  );
}

export function ObstacleTable({ fn, summary }: { fn: PerceptionFunctionStatus; summary: ObstacleSummary | null }) {
  const s = fn.enabled ? summary : null;
  return (
    <Card title="Detected Obstacles" icon="list" className="pcard--table">
      {s ? (
        s.obstacles.length ? (
          <table className="ptable">
            <thead>
              <tr>
                <th>ID</th>
                <th>Type</th>
                <th>Distance (m)</th>
                <th>Zone</th>
              </tr>
            </thead>
            <tbody>
              {s.obstacles.map((o) => (
                <tr key={o.id} style={{ ["--zone" as string]: ZONE_COLOR[o.zone] }}>
                  <td className="ptable__zone">{o.id}</td>
                  <td>{o.type}</td>
                  <td className="ptable__zone">{fixed(o.distance_m, 1)}</td>
                  <td className="ptable__zone">{o.zone[0]!.toUpperCase() + o.zone.slice(1)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p className="pcard__note">No obstacle within range.</p>
        )
      ) : (
        <NotRunning fn={fn} />
      )}
    </Card>
  );
}
