import { formatNumber } from "@/utils/format";

interface MetricCardProps {
  label: string;
  value: number | null | undefined;
  unit: string;
  /** Symmetric limit: draws a scale from -limit to +limit with a marker. */
  limit: number;
  /** CSS colour for the value and marker (series colour). */
  color: string;
  digits?: number;
  stale?: boolean;
}

/** Large numeric readout with a ±limit scale and position marker. */
export function MetricCard({ label, value, unit, limit, color, digits = 2, stale }: MetricCardProps) {
  const has = value !== null && value !== undefined && Number.isFinite(value);
  const ratio = has ? Math.max(-1, Math.min(1, value / limit)) : 0;
  const ticks = Array.from({ length: 11 }, (_, i) => i);
  return (
    <div className={`metric ${stale ? "metric--stale" : ""}`} style={{ ["--metric-color" as string]: color }}>
      <span className="metric__label">
        {label} <span className="metric__unit">({unit})</span>
      </span>
      <div className="metric__row">
        <span className="metric__value mono">{has ? formatNumber(value, digits).replace(/^\+/, "") : "—"}</span>
        <div className="metric__scale" aria-hidden>
          <div className="metric__track">
            {ticks.map((i) => (
              <span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} />
            ))}
            {has && <span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} />}
          </div>
          <div className="metric__ends mono">
            <span>-{limit.toFixed(2)}</span>
            <span>{limit.toFixed(2)}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
