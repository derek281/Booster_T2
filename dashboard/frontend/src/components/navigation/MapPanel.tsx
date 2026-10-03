import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import { useNavigationTrailStore } from "@/stores/navigationStore";
import type { OdomPoint } from "@/stores/odometryTrail";
import type { Pose } from "@/types/navigation";
import type { SensorHealth } from "@/utils/sensorView";

const MIN_SPAN_M = 4;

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

interface MapPanelProps {
  /** Health of the robot's pose (Stage 26 navigation snapshot). */
  health: SensorHealth;
  /** Frame of the pose; the trail is in this frame. */
  frame: string | null;
  /** The robot's current navigation goal, drawn only in the pose frame. */
  goal: Pose | null;
  /** Whether the robot publishes a map (metadata only: no map image reaches the dashboard). */
  mapAvailable: boolean;
}

/**
 * Top-down view of the robot's pose and the trail it has moved since the page
 * was opened, in the pose's own frame. Goal is drawn only when the robot's
 * navigation reports one; planned path geometry and map images are not
 * published, so the legend marks them not available instead of drawing anything.
 */
export function MapPanel({ health, frame, goal, mapAvailable }: MapPanelProps) {
  const points = useNavigationTrailStore((s) => s.trail.points);
  const clear = useNavigationTrailStore((s) => s.clear);
  const goalHere = goal && goal.frame === frame ? goal : null;
  const LEGEND: { label: string; cls: string; live: boolean; why?: string }[] = [
    { label: "Robot", cls: "robot", live: true },
    { label: "Pose Trail", cls: "trail", live: true },
    { label: "Goal", cls: "goal", live: goalHere !== null, why: goal ? `Goal in frame ${goal.frame}, not ${frame}` : "No navigation goal" },
    { label: "Planned Path", cls: "path", live: false, why: "Path geometry is not published" },
    { label: "Map", cls: "map", live: false, why: mapAvailable ? "Map metadata only: no map image reaches the dashboard" : "No map published" },
  ];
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
      title={`2D Map (${frame ?? "no pose frame"})`}
      className="na-map"
      bodyClassName="navmap"
      meta={<StatusDot state={null} tone={health.tone} label={health.label} title={health.detail} strong />}
    >
      <div className="navmap__canvas">
        <svg viewBox={`${cx - w / 2} ${-cy - h / 2} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Pose trail and robot pose">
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
          {goalHere && (
            <g transform={`translate(${goalHere.x} ${-goalHere.y})`} className="navmap__goal">
              <circle r={span * 0.03} />
            </g>
          )}
          {robot && (
            <g transform={`translate(${robot.x} ${-robot.y}) rotate(${(-robot.theta * 180) / Math.PI})`} className={health.live ? "navmap__robot" : "navmap__robot navmap__robot--stale"}>
              <circle r={span * 0.025} />
              <path d={`M ${span * 0.06} 0 L ${span * 0.02} ${span * 0.02} L ${span * 0.02} ${-span * 0.02} Z`} />
            </g>
          )}
        </svg>
        {!robot && <p className="navmap__empty muted">No live pose yet: the trail starts when the robot's pose is live.</p>}
        <ul className="navmap__legend">
          {LEGEND.map((l) => (
            <li key={l.label} className={l.live ? "" : "navmap__legend--na"} title={l.live ? undefined : l.why}>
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
