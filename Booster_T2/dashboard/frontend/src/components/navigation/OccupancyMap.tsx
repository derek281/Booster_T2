import { useEffect, useMemo, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { useOccupancyGrid } from "@/hooks/useOccupancyGrid";
import type { TargetPose } from "@/types/simulationNavigation";
import type { OccupancyGrid, MappingStatus, SavedMap } from "@/types/mapping";
import { fixed } from "@/utils/format";
import { knownBounds, scaleStep, unionBounds } from "@/utils/occupancyGrid";

/** Visible height of the view in metres (the width follows the panel's shape). */
interface View {
  cx: number;
  cy: number;
  span: number;
}

const MIN_SPAN = 1.5;
const MAX_SPAN = 300;
const clampSpan = (span: number) => Math.min(MAX_SPAN, Math.max(MIN_SPAN, span));
const RUNNING = new Set(["STARTING", "MAPPING", "STOPPING"]);

function emptyText(status: MappingStatus, preview: SavedMap | null, error: string | null): string {
  if (preview) return error ?? "Loading the saved map…";
  if (error) return error;
  switch (status.state) {
    case "UNAVAILABLE":
      return status.detail;
    case "STARTING":
      return "Waiting for RTAB-Map's first map…";
    case "MAPPING":
      return "Waiting for the first occupancy grid: walk the robot slowly";
    default:
      return "No map yet: start a new map";
  }
}

/**
 * The occupancy grid RTAB-Map builds from the head depth camera (free, occupied, unknown),
 * the optimised trajectory and the robot's pose, in the map frame (metres, y up).
 * A saved map can be previewed instead (its grid only). View tools change the view only.
 */
export function OccupancyMapPanel({ status, preview, onClosePreview, goal, route, selecting, onSelect, onGrid, landmarks }: {
  status: MappingStatus;
  preview: SavedMap | null;
  onClosePreview: () => void;
  goal?: TargetPose | null;
  route?: [number, number][];
  landmarks?: {label: string; kind?: "object" | "face"; xyz_m: [number, number, number]}[];
  selecting?: boolean;
  onSelect?: (x: number, y: number) => void;
  onGrid?: (grid: OccupancyGrid | null) => void;
}) {
  const url = preview ? preview.grid_url : (status.grid?.url ?? null);
  const { grid, image, error } = useOccupancyGrid(url);
  useEffect(() => onGrid?.(error ? null : grid), [error, grid, onGrid]);
  const path = preview ? [] : status.path;
  const pose = preview ? null : status.pose;
  const known = useMemo(() => (grid ? knownBounds(grid) : null), [grid]);

  const box = useRef<HTMLDivElement>(null);
  const [size, setSize] = useState({ w: 1600, h: 900 });
  const [manual, setManual] = useState<View | null>(null);
  const [follow, setFollow] = useState(false);
  const drag = useRef<{ x: number; y: number; view: View } | null>(null);

  useEffect(() => {
    const el = box.current;
    if (!el || typeof ResizeObserver === "undefined") return;
    const observer = new ResizeObserver(([entry]) => {
      if (entry && entry.contentRect.width > 0 && entry.contentRect.height > 0) setSize({ w: entry.contentRect.width, h: entry.contentRect.height });
    });
    observer.observe(el);
    return () => observer.disconnect();
  }, []);
  useEffect(() => setManual(null), [preview?.name]);

  const aspect = size.w / size.h;
  const bounds = unionBounds([known], [...path, ...(pose ? ([[pose.x, pose.y]] as const) : [])]);
  const fitted: View = bounds
    ? {
        cx: (bounds.minX + bounds.maxX) / 2,
        cy: (bounds.minY + bounds.maxY) / 2,
        span: clampSpan(Math.max(bounds.maxY - bounds.minY, (bounds.maxX - bounds.minX) / aspect) * 1.15 + 0.6),
      }
    : { cx: 0, cy: 0, span: 6 };
  let view = manual ?? fitted;
  if (follow && pose) view = { ...view, cx: pose.x, cy: pose.y };
  const h = view.span;
  const w = view.span * aspect;
  const perPixel = h / size.h;
  const left = view.cx - w / 2;
  const top = -view.cy - h / 2;

  const zoom = (factor: number, at?: { x: number; y: number }) => {
    const anchor = at ?? { x: view.cx, y: view.cy };
    const span = clampSpan(view.span * factor);
    const k = span / view.span;
    setManual({ cx: anchor.x + (view.cx - anchor.x) * k, cy: anchor.y + (view.cy - anchor.y) * k, span });
  };
  const viewRef = useRef({ view, perPixel, left, top, zoom });
  viewRef.current = { view, perPixel, left, top, zoom };

  // Wheel zoom around the cursor (a non-passive listener, so the page does not scroll).
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const onWheel = (e: WheelEvent) => {
      e.preventDefault();
      const r = el.getBoundingClientRect();
      const v = viewRef.current;
      const at = { x: v.left + (e.clientX - r.left) * v.perPixel, y: -(v.top + (e.clientY - r.top) * v.perPixel) };
      v.zoom(Math.exp(e.deltaY * 0.0015), at);
    };
    el.addEventListener("wheel", onWheel, { passive: false });
    return () => el.removeEventListener("wheel", onWheel);
  }, []);

  const onPointerDown = (e: ReactPointerEvent<HTMLDivElement>) => {
    if (e.button !== 0) return;
    if (selecting && onSelect && grid && !error && !preview) {
      const svg = e.currentTarget.querySelector("svg");
      const transform = svg?.getScreenCTM();
      if (!svg || !transform) return;
      const point = svg.createSVGPoint();
      point.x = e.clientX;
      point.y = e.clientY;
      const world = point.matrixTransform(transform.inverse());
      onSelect(world.x, -world.y);
      return;
    }
    e.currentTarget.setPointerCapture(e.pointerId);
    drag.current = { x: e.clientX, y: e.clientY, view };
    setFollow(false);
  };
  const onPointerMove = (e: ReactPointerEvent<HTMLDivElement>) => {
    const d = drag.current;
    if (!d) return;
    setManual({ ...d.view, cx: d.view.cx - (e.clientX - d.x) * perPixel, cy: d.view.cy + (e.clientY - d.y) * perPixel });
  };
  const onPointerUp = () => {
    drag.current = null;
  };

  const step = h > 60 ? 10 : h > 15 ? 5 : 1;
  const lines: number[] = [];
  for (let x = Math.floor(left / step) * step; x <= left + w; x += step) lines.push(x);
  const rows: number[] = [];
  for (let y = Math.floor((-top - h) / step) * step; y <= -top; y += step) rows.push(y);
  const scale = scaleStep(w);
  const marker = Math.max(0.1, h * 0.02);
  const live = !preview && RUNNING.has(status.state) && status.grid !== null && (status.grid.age_s ?? Infinity) < 5;
  // Size from the status (or the saved map's facts), shown before the cells arrive.
  const info = preview
    ? preview.width && preview.height && preview.resolution_m
      ? { width: preview.width, height: preview.height, resolution: preview.resolution_m }
      : null
    : status.grid && { width: status.grid.width, height: status.grid.height, resolution: status.grid.resolution_m };
  const dims = info ? `${fixed(info.width * info.resolution, 1)} × ${fixed(info.height * info.resolution, 1)} m · ${fixed(info.resolution * 100, 0)} cm cells` : null;
  const empty = !image && path.length === 0 && !pose;

  return (
    <Panel
      title={preview ? `Saved Map “${preview.name}”` : onSelect ? "SLAM Map (2D Occupancy Grid)" : "Map"}
      icon="map_pin"
      className="na-map"
      bodyClassName="omap"
      meta={
        <>
          {dims && <span className="omap__dims mono">{dims}</span>}
          {preview ? (
            <StatusBadge state="PREVIEW" tone="info" label="PREVIEW" size="sm" />
          ) : (
            <StatusDot state={null} tone={live ? "ok" : "neutral"} label={live ? "Live" : status.grid ? "Last map" : "No map"} strong />
          )}
        </>
      }
    >
      <div
        ref={box}
        className={`omap__canvas${selecting ? " omap__canvas--pick" : ""}`}
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUp={onPointerUp}
        onPointerCancel={onPointerUp}
      >
        <svg viewBox={`${left} ${top} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Occupancy grid, trajectory and robot pose">
          {image && grid && (
            <image
              className="omap__grid"
              href={image}
              x={grid.originX}
              y={-(grid.originY + grid.height * grid.resolution)}
              width={grid.width * grid.resolution}
              height={grid.height * grid.resolution}
              preserveAspectRatio="none"
            />
          )}
          <g className="omap__lines">
            {lines.map((x) => (
              <line key={`x${x}`} x1={x} x2={x} y1={top} y2={top + h} vectorEffect="non-scaling-stroke" className={x === 0 ? "omap__axis" : undefined} />
            ))}
            {rows.map((y) => (
              <line key={`y${y}`} y1={-y} y2={-y} x1={left} x2={left + w} vectorEffect="non-scaling-stroke" className={y === 0 ? "omap__axis" : undefined} />
            ))}
          </g>
          {path.length > 1 && <polyline className="omap__path" points={path.map(([x, y]) => `${x},${-y}`).join(" ")} vectorEffect="non-scaling-stroke" />}
          {path.length > 0 && <circle className="omap__start" cx={path[0]![0]} cy={-path[0]![1]} r={marker * 0.6} />}
          {!preview && route && route.length > 1 && <polyline className="omap__route" points={route.map(([x, y]) => `${x},${-y}`).join(" ")} vectorEffect="non-scaling-stroke" />}
          {!preview && landmarks?.map(({ label, kind, xyz_m: [x, y, z] }) => (
            <g key={`${kind}:${label}:${x}:${y}:${z}`} className={`omap__landmark omap__landmark--${kind ?? "object"}`}
              transform={`translate(${x} ${-y})`}>
              <title>{`${label} (${x.toFixed(2)}, ${y.toFixed(2)}, ${z.toFixed(2)}) m`}</title>
              <circle r={marker * 0.52} vectorEffect="non-scaling-stroke" />
              <text x={marker * 0.75} y={-marker * 0.65} fontSize={marker * 1.3}>{label}</text>
            </g>
          ))}
          {!preview && goal && (
            <g className="omap__goal" transform={`translate(${goal.x} ${-goal.y}) rotate(${-goal.yaw * 180 / Math.PI})`}>
              <title>{`Goal (${goal.x.toFixed(2)}, ${goal.y.toFixed(2)})`}</title>
              <circle r={marker} vectorEffect="non-scaling-stroke" />
              <path d={`M ${-marker * 1.5} 0 H ${marker * 1.8} M 0 ${-marker * 1.5} V ${marker * 1.5}`} vectorEffect="non-scaling-stroke" />
            </g>
          )}
          {pose && (
            <g className="omap__robot" transform={`translate(${pose.x} ${-pose.y}) rotate(${(-(pose.yaw ?? 0) * 180) / Math.PI})`}>
              <circle r={marker} />
              <path d={`M ${marker * 2.6} 0 L ${marker * 0.7} ${marker * 0.9} L ${marker * 0.7} ${-marker * 0.9} Z`} />
            </g>
          )}
        </svg>
        {empty && <p className="omap__empty">{emptyText(status, preview, error)}</p>}
        {preview && (
          <button type="button" className="btn btn--sm omap__back" onClick={onClosePreview}>
            Show Working Map
          </button>
        )}
        <ul className="omap__legend">
          {!preview && route && route.length > 1 && <li><span className="omap__swatch omap__swatch--route" aria-hidden />Planned route</li>}
          {!preview && goal && <li><span className="omap__swatch omap__swatch--goal" aria-hidden />Target</li>}
          <li>
            <span className="omap__swatch omap__swatch--free" aria-hidden />
            Free
          </li>
          <li>
            <span className="omap__swatch omap__swatch--occupied" aria-hidden />
            Occupied
          </li>
          <li>
            <span className="omap__swatch omap__swatch--unknown" aria-hidden />
            Unknown
          </li>
          {!preview && (
            <>
              {!onSelect && <li><span className="omap__swatch omap__swatch--path" aria-hidden />Trajectory</li>}
              <li>
                <span className="omap__swatch omap__swatch--robot" aria-hidden />
                Robot
              </li>
            </>
          )}
        </ul>
        <div className="omap__scale mono" aria-label="Scale">
          <span className="omap__scale-bar" style={{ ["--scale-px" as string]: `${scale / perPixel}px` }} />
          {`${scale} m · grid ${step} m`}
        </div>
      </div>
      <div className="omap__tools" role="group" aria-label="Map view">
        <button type="button" className="omap__tool" onClick={() => zoom(1 / 1.5)} title="Zoom in" aria-label="Zoom in">
          +
        </button>
        <button type="button" className="omap__tool" onClick={() => zoom(1.5)} title="Zoom out" aria-label="Zoom out">
          −
        </button>
        <button
          type="button"
          className="omap__tool"
          onClick={() => {
            setManual(null);
            setFollow(false);
          }}
          title="Fit the map"
          aria-label="Fit the map"
        >
          <Icon name="maximize" size={16} />
        </button>
        <button
          type="button"
          className={`omap__tool ${follow ? "omap__tool--on" : ""}`}
          onClick={() => setFollow((f) => !f)}
          disabled={!pose}
          title="Follow the robot"
          aria-pressed={follow}
          aria-label="Follow the robot"
        >
          <Icon name="teleop_path" size={16} />
        </button>
      </div>
    </Panel>
  );
}
