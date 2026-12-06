/**
 * Single-series rolling line chart (one small multiple).
 *
 * - fixed y-scale at ±limit so the three charts compare honestly
 * - null samples break the line: missing/stale data is a gap, never a line
 * - crosshair is shared across small multiples via `hoverAgoMs`; the hovered
 *   chart shows one tooltip listing every series at that instant
 * - keyboard: focus the chart, ←/→ move the crosshair, Esc clears it
 */
import { useMemo, type KeyboardEvent, type PointerEvent } from "react";
import type { TelemetrySample } from "@/stores/telemetryHistory";
import { formatNumber } from "@/utils/format";

export type SeriesKey = "vx" | "vy" | "vyaw";

export interface SeriesDef {
  key: SeriesKey;
  title: string;
  unit: string;
  color: string;
  limit: number;
}

interface TelemetryChartProps {
  series: SeriesDef;
  /** All series, for the tooltip readout. */
  allSeries: SeriesDef[];
  samples: TelemetrySample[];
  now: number;
  windowMs: number;
  hoverAgoMs: number | null;
  hovered: boolean;
  onHover: (agoMs: number | null, owner: SeriesKey | null) => void;
}

const X_TICKS_S = [10, 8, 6, 4, 2, 0];
const NEAREST_TOLERANCE_MS = 450;

function nearestSample(samples: TelemetrySample[], t: number): TelemetrySample | null {
  let best: TelemetrySample | null = null;
  let bestDt = Infinity;
  for (const s of samples) {
    const dt = Math.abs(s.t - t);
    if (dt < bestDt) {
      best = s;
      bestDt = dt;
    }
  }
  return best && bestDt <= NEAREST_TOLERANCE_MS ? best : null;
}

export function TelemetryChart({
  series,
  allSeries,
  samples,
  now,
  windowMs,
  hoverAgoMs,
  hovered,
  onHover,
}: TelemetryChartProps) {
  const { key, limit } = series;

  const segments = useMemo(() => {
    const out: string[] = [];
    let current: string[] = [];
    for (const s of samples) {
      const age = now - s.t;
      const v = s[key];
      if (age > windowMs || v === null) {
        if (current.length > 1) out.push(current.join(" "));
        current = [];
        continue;
      }
      const x = 100 * (1 - age / windowMs);
      const y = 50 - 50 * Math.max(-1, Math.min(1, v / limit));
      current.push(`${x.toFixed(2)},${y.toFixed(2)}`);
    }
    if (current.length > 1) out.push(current.join(" "));
    else if (current.length === 1) out.push(`${current[0]} ${current[0]}`);
    return out;
  }, [samples, now, windowMs, key, limit]);

  const latest = samples.length ? samples[samples.length - 1]![key] : null;
  const hoverSample = hoverAgoMs === null ? null : nearestSample(samples, now - hoverAgoMs);
  const crossX = hoverAgoMs === null ? null : 100 * (1 - hoverAgoMs / windowMs);

  const handleMove = (e: PointerEvent<HTMLDivElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const frac = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
    onHover((1 - frac) * windowMs, key);
  };
  const handleKey = (e: KeyboardEvent<HTMLDivElement>) => {
    const ago = hoverAgoMs ?? 0;
    if (e.key === "ArrowLeft") onHover(Math.min(windowMs, ago + 500), key);
    else if (e.key === "ArrowRight") onHover(Math.max(0, ago - 500), key);
    else if (e.key === "Escape") onHover(null, null);
    else return;
    e.preventDefault();
  };

  return (
    <figure className="tchart" style={{ ["--series" as string]: series.color }}>
      <figcaption className="tchart__head">
        <span className="tchart__title">
          {series.title} <span className="muted">({series.unit})</span>
        </span>
        <span className="tchart__value mono">{latest === null ? "—" : formatNumber(latest, 2).replace(/^\+/, "")}</span>
      </figcaption>

      <div className="tchart__grid">
        <div className="tchart__yaxis mono" aria-hidden>
          <span>{limit.toFixed(2)}</span>
          <span>0.00</span>
          <span>-{limit.toFixed(2)}</span>
        </div>

        <div
          className="tchart__plot"
          role="img"
          tabIndex={0}
          aria-label={`${series.title}, last ${windowMs / 1000} seconds. Current ${latest === null ? "no data" : latest.toFixed(3)} ${series.unit}. Use arrow keys to inspect.`}
          onPointerMove={handleMove}
          onPointerLeave={() => onHover(null, null)}
          onFocus={() => onHover(0, key)}
          onBlur={() => onHover(null, null)}
          onKeyDown={handleKey}
        >
          <svg viewBox="0 0 100 100" preserveAspectRatio="none" className="tchart__svg">
            {[0, 25, 75, 100].map((y) => (
              <line key={y} x1="0" x2="100" y1={y} y2={y} className="tchart__gridline" vectorEffect="non-scaling-stroke" />
            ))}
            <line x1="0" x2="100" y1="50" y2="50" className="tchart__zero" vectorEffect="non-scaling-stroke" />
            {segments.map((points, i) => (
              <polyline key={i} points={points} className="tchart__line" vectorEffect="non-scaling-stroke" />
            ))}
            {crossX !== null && (
              <line x1={crossX} x2={crossX} y1="0" y2="100" className="tchart__cross" vectorEffect="non-scaling-stroke" />
            )}
          </svg>

          {hovered && crossX !== null && (
            <div className={`tchart__tooltip ${crossX > 60 ? "tchart__tooltip--left" : ""}`} style={{ left: `${crossX}%` }}>
              <div className="tchart__tooltip-time mono">−{((hoverAgoMs ?? 0) / 1000).toFixed(1)} s</div>
              {hoverSample === null ? (
                <div className="muted">No data</div>
              ) : (
                allSeries.map((s) => (
                  <div key={s.key} className="tchart__tooltip-row">
                    <span className="tchart__key" style={{ background: s.color }} aria-hidden />
                    <strong className="mono">
                      {hoverSample[s.key] === null ? "—" : hoverSample[s.key]!.toFixed(3)}
                    </strong>
                    <span className="muted">
                      {s.key} {s.unit}
                    </span>
                  </div>
                ))
              )}
            </div>
          )}
        </div>

        <div />
        <div className="tchart__xaxis mono" aria-hidden>
          {X_TICKS_S.map((s) => (
            <span key={s}>{s === 0 ? "0s" : `-${s}s`}</span>
          ))}
        </div>
      </div>
    </figure>
  );
}
