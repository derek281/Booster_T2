import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import type { TopicHealth } from "@/hooks/useSensorView";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { OdomPoint } from "@/stores/odometryTrail";

const MIN_SPAN_M = 4;
const LEGEND: { label: string; cls: string; live: boolean }[] = [
  { label: "Robot", cls: "robot", live: true },
  { label: "Odometry Trail", cls: "trail", live: true },
  { label: "Goal", cls: "goal", live: false },
  { label: "Planned Path", cls: "path", live: false },
  { label: "Obstacles", cls: "obstacle", live: false },
  { label: "SLAM Map", cls: "map", live: false },
];

function bounds(points: OdomPoint[]) {
  if (points.length === 0) return { cx: 0, cy: 0, span: MIN_SPAN_M };
  let [minX, maxX, minY, maxY] = [Infinity, -Infinity, Infinity, -Infinity];
  for (const p of points) {
    minX = Math.min(minX, p.x);
    maxX = Math.max(maxX, p.x);
    minY = Math.min(minY, p.y);
    maxY = Math.max(maxY, p.y);
  }
  return { cx: (minX + maxX) / 2, cy: (minY + maxY) / 2, span: Math.max(MIN_SPAN_M, (maxX - minX) * 1.3, (maxY - minY) * 1.3) };
}

/**
 * Top-down odometry view: the robot pose and the trail it has driven since
 * the page was opened. There is no SLAM map, goal or planned path yet; the
 * legend marks those as not available instead of drawing anything.
 */
export function OdometryMapPanel({ health }: { health: TopicHealth }) {
  const points = useTelemetryStore((s) => s.odomTrail.points);
  const clear = useTelemetryStore((s) => s.clearOdomTrail);
  const [zoom, setZoom] = useState(1);
  const [grid, setGrid] = useState(true);

  const robot = points[points.length - 1] ?? null;
  const { cx, cy, span: fitSpan } = bounds(points);
  const span = fitSpan / zoom;
  // Wide viewBox (16:9), centred on the trail; world y is up, SVG y is down.
  const w = span * (16 / 9);
  const h = span;
  const step = span > 20 ? 5 : span > 8 ? 2 : 1;
  const lines: number[] = [];
  for (let v = Math.floor((cx - w) / step) * step; v <= cx + w; v += step) lines.push(v);
  const rows: number[] = [];
  for (let v = Math.floor((cy - h) / step) * step; v <= cy + h; v += step) rows.push(v);

  return (
    <Panel
      title="2D Map (Odometry)"
      className="na-map"
      bodyClassName="navmap"
      meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}
    >
      <div className="navmap__canvas">
        <svg viewBox={`${cx - w / 2} ${-cy - h / 2} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Odometry trail and robot pose">
          {grid && (
            <g className="navmap__grid">
              {lines.map((x) => (
                <line key={`x${x}`} x1={x} x2={x} y1={-cy - h} y2={-cy + h} vectorEffect="non-scaling-stroke" className={x === 0 ? "navmap__axis" : undefined} />
              ))}
              {rows.map((y) => (
                <line key={`y${y}`} y1={-y} y2={-y} x1={cx - w} x2={cx + w} vectorEffect="non-scaling-stroke" className={y === 0 ? "navmap__axis" : undefined} />
              ))}
            </g>
          )}
          {points.length > 1 && (
            <polyline className="navmap__trail" points={points.map((p) => `${p.x},${-p.y}`).join(" ")} vectorEffect="non-scaling-stroke" />
          )}
          {robot && (
            <g transform={`translate(${robot.x} ${-robot.y}) rotate(${(-robot.theta * 180) / Math.PI})`} className={health.live ? "navmap__robot" : "navmap__robot navmap__robot--stale"}>
              <circle r={span * 0.025} />
              <path d={`M ${span * 0.06} 0 L ${span * 0.02} ${span * 0.02} L ${span * 0.02} ${-span * 0.02} Z`} />
            </g>
          )}
        </svg>
        {!robot && <p className="navmap__empty muted">No fresh odometry yet: the trail starts when /odometer_state is live.</p>}
        <ul className="navmap__legend">
          {LEGEND.map((l) => (
            <li key={l.label} className={l.live ? "" : "navmap__legend--na"} title={l.live ? undefined : "Not available: no navigation stack yet"}>
              <span className={`navmap__swatch navmap__swatch--${l.cls}`} aria-hidden />
              {l.label}
              {!l.live && <span className="navmap__na">N/A</span>}
            </li>
          ))}
        </ul>
        <span className="navmap__scale mono">grid {step} m</span>
      </div>
      <div className="navmap__tools" role="group" aria-label="Map view">
        <button type="button" className="navmap__tool" onClick={() => setZoom((z) => Math.min(z * 1.5, 20))} title="Zoom in" aria-label="Zoom in">
          +
        </button>
        <button type="button" className="navmap__tool" onClick={() => setZoom((z) => Math.max(z / 1.5, 0.2))} title="Zoom out" aria-label="Zoom out">
          −
        </button>
        <button type="button" className="navmap__tool" onClick={() => setZoom(1)} title="Fit trail" aria-label="Fit trail">
          <Icon name="maximize" size={16} />
        </button>
        <button type="button" className={`navmap__tool ${grid ? "navmap__tool--on" : ""}`} onClick={() => setGrid((g) => !g)} title="Show grid" aria-pressed={grid} aria-label="Show grid">
          <Icon name="state" size={16} />
        </button>
        <button type="button" className="navmap__tool" onClick={clear} title="Clear the trail (view only)" aria-label="Clear trail">
          <Icon name="refresh" size={16} />
        </button>
      </div>
    </Panel>
  );
}
