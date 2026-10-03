import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import type { RobotPerceptionView } from "@/hooks/useRobotPerception";
import { PERCEPTION_KEYS, type Detection, type PerceptionSection, type PerceptionSnapshot } from "@/types/perception";
import { EMPTY, fixed, formatAge } from "@/utils/format";
import type { SensorHealth } from "@/utils/sensorView";

const ORIGIN = {
  ROBOT: { label: "ROBOT DATA", tone: "ok" as const, text: "Published by the robot's own perception system" },
  MOCK: { label: "MOCK DATA", tone: "mock" as const, text: "Deterministic perception fixture: not a robot" },
  NONE: { label: "NO PERCEPTION SOURCE", tone: "neutral" as const, text: "No perception output reaches the dashboard for this robot" },
};

function SectionStatus({ health }: { health: SensorHealth }) {
  return <StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />;
}

/** Why a section shows nothing: its state and the backend's reason. */
function Notice<V>({ section, health }: { section: PerceptionSection<V>; health: SensorHealth }) {
  return (
    <div className="snotice" role="status">
      <strong className={`snotice__state tone-${health.tone}`}>{health.label}</strong>
      <span className="snotice__reason">{health.detail}</span>
      {section.devices.length > 0 && <span className="snotice__devices muted">Hardware: {section.devices.join(", ")}</span>}
    </div>
  );
}

/** Availability and freshness: where perception data comes from and each section's state. */
export function PerceptionAvailabilityPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const origin = ORIGIN[snapshot.origin];
  return (
    <Panel
      title="Perception Availability"
      className="pe-avail"
      bodyClassName="ssum"
      meta={<StatusBadge state={snapshot.origin} tone={origin.tone} label={origin.label} size="sm" title={origin.text} />}
    >
      <p className="ssum__detail muted">{snapshot.detail || origin.text}</p>
      <ul className="ssum__groups">
        {PERCEPTION_KEYS.map((key) => {
          const h = view.health(snapshot[key]);
          return (
            <li key={key} title={h.detail}>
              <span className="ssum__name">{snapshot[key].label}</span>
              <StatusDot state={null} tone={h.tone} label={h.label} />
            </li>
          );
        })}
      </ul>
      {snapshot.sources.map((s) => {
        const age = view.ageOf(s.freshness);
        return (
          <p key={s.key} className="muted ssum__detail mono">
            {s.name}: {age?.received ? `last frame ${formatAge(age.ageMs)} ago` : "nothing received"}
            {s.freshness ? ` · stale after ${formatAge(s.freshness.stale_after_ms)}` : ""}
          </p>
        );
      })}
    </Panel>
  );
}

function scaled(d: Detection, width: number, height: number) {
  const b = d.bbox!;
  return b.unit === "normalized" ? { x: b.x * width, y: b.y * height, w: b.width * width, h: b.height * height } : { x: b.x, y: b.y, w: b.width, h: b.height };
}

/**
 * The primary camera: frame metadata and, when the robot publishes detections,
 * their boxes. No image reaches the dashboard (Stage 40 owns image transport),
 * so the frame area never shows a picture, only the boxes the data describes.
 */
export function CameraViewPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const camera = snapshot.camera;
  const health = view.health(camera);
  const frame = camera.available ? camera.values : null;
  const detections = snapshot.detections.available ? (snapshot.detections.values?.detections ?? []) : [];
  const w = frame?.width ?? null;
  const h = frame?.height ?? null;
  const boxes = w && h ? detections.filter((d) => d.bbox) : [];
  const age = view.ageOf(camera.freshness);
  return (
    <Panel
      title="Primary Camera"
      className="pe-camera"
      meta={<SectionStatus health={health} />}
      frozen={frame && health.state === "STALE" ? `Stale: ${health.detail}` : null}
    >
      {!frame ? (
        <Notice section={camera} health={health} />
      ) : (
        <>
          <p className="pe-camera__meta mono">
            {frame.camera} · {w ?? EMPTY} × {h ?? EMPTY} · {frame.encoding ?? EMPTY} · frame {frame.sequence ?? EMPTY} ·{" "}
            {age?.received ? `${formatAge(age.ageMs)} ago` : EMPTY}
          </p>
          <div className="pe-frame" role="img" aria-label={`${frame.camera}: frame metadata only, no image`}>
            {w && h ? (
              <svg className="pe-frame__boxes" viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="xMidYMid meet" aria-hidden>
                <rect x={0} y={0} width={w} height={h} className="pe-frame__area" />
                {boxes.map((d, i) => {
                  const r = scaled(d, w, h);
                  return (
                    <g key={`${d.track_id ?? i}-${i}`} className={`pe-box ${health.state === "STALE" ? "pe-box--stale" : ""}`}>
                      <rect x={r.x} y={r.y} width={r.w} height={r.h} />
                      <text x={r.x + 4} y={r.y + 18}>
                        {d.label}
                        {d.confidence !== null ? ` ${fixed(d.confidence)}` : ""}
                      </text>
                    </g>
                  );
                })}
              </svg>
            ) : null}
            <span className="pe-frame__note">
              <Icon name="camera_off" size={16} /> No image transport (Stage 40): {boxes.length ? "detection boxes only" : "metadata only"}
            </span>
          </div>
        </>
      )}
    </Panel>
  );
}

/** Detection and segmentation summary: counts by label and mean confidence. */
export function DetectionSummaryPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const det = snapshot.detections;
  const seg = snapshot.segmentation;
  const dh = view.health(det);
  const sh = view.health(seg);
  const list = det.available ? (det.values?.detections ?? []) : null;
  const counts = new Map<string, number>();
  for (const d of list ?? []) counts.set(d.label, (counts.get(d.label) ?? 0) + 1);
  const confs = (list ?? []).map((d) => d.confidence).filter((c): c is number => c !== null);
  return (
    <Panel title="Detections & Segmentation" className="pe-summary" meta={<SectionStatus health={dh} />}>
      {list === null ? (
        <Notice section={det} health={dh} />
      ) : (
        <dl className="kv3">
          <dt>Detections</dt>
          <dd className="mono">{list.length}</dd>
          <dt>By label</dt>
          <dd>{counts.size ? [...counts.entries()].map(([l, n]) => `${l} ${n}`).join(" · ") : "none in this frame"}</dd>
          <dt>Mean confidence</dt>
          <dd className="mono">{confs.length ? fixed(confs.reduce((a, b) => a + b, 0) / confs.length) : EMPTY}</dd>
        </dl>
      )}
      <div className="pe-sub">
        <span className="netc__title">Segmentation</span> <SectionStatus health={sh} />
        {seg.available && seg.values ? (
          <p className="muted">Classes: {seg.values.classes.join(", ") || "none"}</p>
        ) : (
          <p className="muted">{sh.detail}</p>
        )}
      </div>
    </Panel>
  );
}

/** Detected and tracked objects as published (label, confidence, box, track id, camera). */
export function ObjectListPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const det = snapshot.detections;
  const health = view.health(det);
  const list = det.available ? (det.values?.detections ?? []) : null;
  const tracked = snapshot.tracked_objects.available ? (snapshot.tracked_objects.values?.objects ?? []) : [];
  return (
    <Panel title="Objects" className="pe-objects" meta={<SectionStatus health={health} />}>
      {list === null ? (
        <Notice section={det} health={health} />
      ) : list.length === 0 ? (
        <p className="muted safety__empty">No objects detected in this frame.</p>
      ) : (
        <div className="table-wrap pe-objects__table">
          <table className="data-table data-table--dense">
            <thead>
              <tr>
                <th>Label</th>
                <th>Confidence</th>
                <th>Box (x, y, w, h)</th>
                <th>Track</th>
                <th>Camera</th>
              </tr>
            </thead>
            <tbody>
              {list.map((d, i) => (
                <tr key={`${d.track_id ?? "n"}-${i}`}>
                  <td>{d.label}</td>
                  <td className="mono">{fixed(d.confidence)}</td>
                  <td className="mono">
                    {d.bbox ? `${fixed(d.bbox.x, 0)}, ${fixed(d.bbox.y, 0)}, ${fixed(d.bbox.width, 0)}, ${fixed(d.bbox.height, 0)}${d.bbox.unit === "normalized" ? " (norm.)" : ""}` : EMPTY}
                  </td>
                  <td className="mono">{d.track_id ?? EMPTY}</td>
                  <td>{d.source_camera ?? EMPTY}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {tracked.length > 0 && (
        <p className="muted pe-sub">
          Tracked: {tracked.map((o) => `${o.label} #${o.track_id}`).join(" · ")}
        </p>
      )}
    </Panel>
  );
}

/** Depth and point-cloud metadata, or why there is none. */
export function DepthPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const depth = snapshot.depth;
  const cloud = snapshot.point_cloud;
  const dh = view.health(depth);
  const ch = view.health(cloud);
  return (
    <Panel title="Depth & Point Cloud" className="pe-depth" bodyClassName="netc">
      <div className="netc__section">
        <div className="netc__head">
          <span className="netc__title">Depth</span>
          <SectionStatus health={dh} />
        </div>
        {depth.available && depth.values ? (
          <dl className="kv3">
            <dt>Camera</dt>
            <dd>{depth.values.camera ?? EMPTY}</dd>
            <dt>Size</dt>
            <dd className="mono">
              {depth.values.width ?? EMPTY} × {depth.values.height ?? EMPTY}
            </dd>
            <dt>Range</dt>
            <dd className="mono">
              {fixed(depth.values.min_range_m, 1)} – {fixed(depth.values.max_range_m, 1)} m
            </dd>
          </dl>
        ) : (
          <Notice section={depth} health={dh} />
        )}
      </div>
      <div className="netc__section">
        <div className="netc__head">
          <span className="netc__title">Point cloud</span>
          <SectionStatus health={ch} />
        </div>
        {cloud.available && cloud.values ? (
          <p className="mono">
            {cloud.values.points ?? EMPTY} points · {cloud.values.frame ?? EMPTY}
          </p>
        ) : (
          <Notice section={cloud} health={ch} />
        )}
      </div>
    </Panel>
  );
}

/** Errors and stale sections, with the backend's reasons. */
export function PerceptionIssuesPanel({ snapshot, view }: { snapshot: PerceptionSnapshot; view: RobotPerceptionView }) {
  const flagged = PERCEPTION_KEYS.map((k) => ({ s: snapshot[k], h: view.health(snapshot[k]) })).filter(({ h }) => h.state === "ERROR" || h.state === "STALE");
  return (
    <Panel title="Issues" className="pe-issues">
      {flagged.length === 0 ? (
        <p className="muted safety__empty">No perception error or stale section.</p>
      ) : (
        <ul className="safety__issues">
          {flagged.map(({ s, h }) => (
            <li key={s.key}>
              <StatusDot state={null} tone={h.tone} label={h.label} />
              <span>
                {s.label}: {h.detail}
              </span>
            </li>
          ))}
        </ul>
      )}
    </Panel>
  );
}
