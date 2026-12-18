import { useEffect, useState, type ReactNode } from "react";
import type {
  DepthZones,
  DetectedObject,
  ObstacleSummary,
  ObstacleZone,
  PerceptionResults,
  ProcessedFrame,
  RecognizedFace,
  TrackedPose,
} from "@/types/perceptionRuntime";

/** Overlay colours (tokens.css --viz-1..8). */
const VIZ = ["var(--viz-1)", "var(--viz-2)", "var(--viz-3)", "var(--viz-4)", "var(--viz-5)", "var(--viz-6)", "var(--viz-7)", "var(--viz-8)"];
export const vizColor = (i: number) => VIZ[((i % VIZ.length) + VIZ.length) % VIZ.length]!;

/** A stable colour per class label. */
export function labelColor(label: string): string {
  let h = 5381;
  for (let i = 0; i < label.length; i++) h = (h * 33 + label.charCodeAt(i)) >>> 0;
  return vizColor(h);
}

export const ZONE_COLOR: Record<ObstacleZone, string> = {
  warning: "var(--tone-error)",
  caution: "var(--tone-warn)",
  safe: "var(--tone-ok)",
};

/** COCO-17 limbs (keypoint index pairs). */
const LIMBS: [number, number][] = [
  [15, 13], [13, 11], [16, 14], [14, 12], [11, 12], [5, 11], [6, 12], [5, 6], [5, 7],
  [6, 8], [7, 9], [8, 10], [1, 2], [0, 1], [0, 2], [1, 3], [2, 4], [3, 5], [4, 6],
];
const KEYPOINT_MIN = 0.5;

interface Shown {
  frame: ProcessedFrame;
  results: PerceptionResults;
}

/**
 * The frame on screen and the results drawn on it change together: a new
 * frame is shown (with its own results) only once its JPEG has loaded.
 */
function useShownFrame(frame: ProcessedFrame | null, results: PerceptionResults | null): Shown | null {
  const [shown, setShown] = useState<Shown | null>(() => (frame && results ? { frame, results } : null));
  const url = frame?.url ?? null;
  useEffect(() => {
    if (!frame || !results) {
      setShown(null);
      return;
    }
    let live = true;
    const img = new Image();
    img.onload = () => live && setShown({ frame, results });
    img.src = frame.url;
    return () => {
      live = false;
      img.onload = null;
    };
    // The URL names the result sequence: a new URL is a new frame.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [url]);
  return shown;
}

function Tag({ x, y, text, color, size }: { x: number; y: number; text: string; color: string; size: number }) {
  const w = text.length * size * 0.6 + size * 0.8;
  const h = size * 1.45;
  const top = y - h < 0 ? y : y - h;
  return (
    <g className="pviz__tag">
      <rect x={x} y={top} width={w} height={h} fill={color} rx={size * 0.2} />
      <text x={x + size * 0.4} y={top + h * 0.74} fontSize={size}>
        {text}
      </text>
    </g>
  );
}

function BoxShape({ box, color, dashed }: { box: { x: number; y: number; width: number; height: number }; color: string; dashed?: boolean }) {
  return (
    <rect
      className={`pviz__box ${dashed ? "pviz__box--dashed" : ""}`}
      x={box.x}
      y={box.y}
      width={box.width}
      height={box.height}
      stroke={color}
      vectorEffect="non-scaling-stroke"
    />
  );
}

function Detections({ items, size }: { items: DetectedObject[]; size: number }) {
  return (
    <g aria-label="Detections">
      {items.map((d, i) => (
        <g key={i}>
          <BoxShape box={d.box} color={labelColor(d.label)} />
          <Tag x={d.box.x} y={d.box.y} text={`${d.label} ${d.confidence.toFixed(2)}`} color={labelColor(d.label)} size={size} />
        </g>
      ))}
    </g>
  );
}

function Faces({ items, size, labels }: { items: RecognizedFace[]; size: number; labels?: "names" | "expression" }) {
  return (
    <g aria-label="Face names">
      {items.map((f, i) => {
        const color = f.name ? "var(--viz-5)" : "var(--tone-neutral)";
        const name = f.name ?? "Unknown";
        const text = labels === "expression"
          ? (f.expression ? `${f.expression.label} · ${f.expression.score.toFixed(1)}/100` : "Expression unavailable")
          : labels === "names" ? `${name} · ${f.name && f.similarity !== null ? `match ${f.similarity.toFixed(2)}` : `${Math.round(f.confidence * 100)}%`}` : name;
        return (
          <g key={i}>
            <BoxShape box={f.box} color={color} dashed={!f.name} />
            <Tag x={labels ? f.box.x : f.box.x + f.box.width + 2} y={labels ? f.box.y : f.box.y + size * 1.45} text={text} color={color} size={size} />
          </g>
        );
      })}
    </g>
  );
}

function Skeletons({ items, size }: { items: TrackedPose[]; size: number }) {
  return (
    <g aria-label="Pose skeletons">
      {items.map((p) => {
        const color = vizColor(p.track_id + 3);
        const k = p.keypoints;
        const seen = (i: number) => (k[i]?.confidence ?? 0) >= KEYPOINT_MIN;
        return (
          <g key={p.track_id} stroke={color} fill={color}>
            {LIMBS.filter(([a, b]) => seen(a) && seen(b)).map(([a, b]) => (
              <line key={`${a}-${b}`} className="pviz__limb" x1={k[a]!.x} y1={k[a]!.y} x2={k[b]!.x} y2={k[b]!.y} vectorEffect="non-scaling-stroke" />
            ))}
            {k.map((pt, i) => seen(i) && <circle key={i} cx={pt.x} cy={pt.y} r={size * 0.32} className="pviz__joint" />)}
          </g>
        );
      })}
    </g>
  );
}

function Obstacles({ summary, size, zones }: { summary: ObstacleSummary; size: number; zones: boolean }) {
  return (
    <g aria-label="Obstacles">
      {summary.obstacles.map((o) => (
        <g key={o.id}>
          {zones && <rect className={`pviz__zone pviz__zone--${o.zone}`} x={o.box.x} y={o.box.y} width={o.box.width} height={o.box.height} />}
          <BoxShape box={o.box} color={ZONE_COLOR[o.zone]} />
          <Tag x={o.box.x} y={o.box.y} text={`${o.distance_m.toFixed(1)} m`} color={ZONE_COLOR[o.zone]} size={size} />
        </g>
      ))}
    </g>
  );
}

function Frame({ shown, children, label }: { shown: Shown; children: ReactNode; label: string }) {
  const { width, height, url } = shown.frame;
  return (
    <svg className="pviz" viewBox={`0 0 ${width} ${height}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label={label}>
      <image href={url} x={0} y={0} width={width} height={height} preserveAspectRatio="none" />
      {children}
    </svg>
  );
}

/** Label size in frame pixels: readable at any frame resolution. */
const tagSize = (frame: ProcessedFrame) => Math.max(11, Math.round(frame.width / 55));

/** The processed colour frame with the results of the functions that ran on it. */
export function ColorStream({ results, waiting, label, faceLabels }: {
  results: PerceptionResults | null; waiting: string; label: string; faceLabels?: "names" | "expression";
}) {
  const shown = useShownFrame(results?.color ?? null, results);
  if (!shown) return <p className="pviz__waiting">{waiting}</p>;
  const size = tagSize(shown.frame);
  const r = shown.results;
  return (
    <Frame shown={shown} label={label}>
      {!faceLabels && r.poses && <Skeletons items={r.poses} size={size} />}
      {!faceLabels && r.detections && <Detections items={r.detections} size={size} />}
      {r.faces && <Faces items={r.faces} size={size} labels={faceLabels} />}
    </Frame>
  );
}

/** The colourised depth frame with the obstacles found in it. */
export function DepthStream({
  results,
  waiting,
  label,
  obstacles,
  zones,
}: {
  results: PerceptionResults | null;
  waiting: string;
  label: string;
  obstacles: boolean;
  zones: boolean;
}) {
  const shown = useShownFrame(results?.depth ?? null, results);
  if (!shown) return <p className="pviz__waiting">{waiting}</p>;
  const summary = shown.results.obstacles;
  return (
    <Frame shown={shown} label={label}>
      {summary && obstacles && <Obstacles summary={summary} size={tagSize(shown.frame)} zones={zones} />}
    </Frame>
  );
}

/** Distance colour scale of the depth image (near = red, far = blue). */
export function DepthScale({ zones }: { zones: DepthZones }) {
  const ticks = [zones.max_m, (zones.max_m + zones.caution_m) / 2, zones.caution_m, zones.warning_m, zones.min_m];
  return (
    <div className="pdepth__scale" aria-label="Distance scale">
      <span className="pdepth__scale-title">Distance (m)</span>
      <div className="pdepth__scale-body">
        <span className="pdepth__scale-bar" aria-hidden />
        <ol>
          {ticks.map((t) => (
            <li key={t} style={{ ["--at" as string]: `${((zones.max_m - t) / (zones.max_m - zones.min_m)) * 100}%` }}>
              {t.toFixed(1)}
            </li>
          ))}
        </ol>
      </div>
    </div>
  );
}
