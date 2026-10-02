import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { TelemetryChart, type SeriesDef, type SeriesKey } from "@/components/TelemetryChart";
import type { LiveView } from "@/hooks/useLiveView";
import { useNow } from "@/hooks/useNow";
import { useTelemetryStore } from "@/stores/telemetryStore";
import type { DashboardSnapshot } from "@/types/api";

const WINDOW_MS = 10_000;

/**
 * Small multiples of the teleop core's accepted command over the last 10 s.
 * Gaps mean no fresh teleop data (stale/unavailable), not zero.
 */
export function LiveTelemetryPanel({ snap, view }: { snap: DashboardSnapshot; view: LiveView }) {
  const now = useNow(200);
  const samples = useTelemetryStore((s) => s.history);
  const [hover, setHover] = useState<{ ago: number | null; owner: SeriesKey | null }>({ ago: null, owner: null });
  const [showTable, setShowTable] = useState(false);

  const series: SeriesDef[] = [
    { key: "vx", title: "Linear X", unit: "m/s", color: "var(--series-vx)", limit: snap.limits.vx_max },
    { key: "vy", title: "Linear Y", unit: "m/s", color: "var(--series-vy)", limit: snap.limits.vy_max },
    { key: "vyaw", title: "Yaw", unit: "rad/s", color: "var(--series-vyaw)", limit: snap.limits.vyaw_max },
  ];

  // Table view: newest sample per second, last 10 s.
  const tableRows = (() => {
    const rows: { ago: number; s: (typeof samples)[number] }[] = [];
    const seen = new Set<number>();
    for (let i = samples.length - 1; i >= 0; i--) {
      const s = samples[i]!;
      const ago = Math.floor((now - s.t) / 1000);
      if (ago >= WINDOW_MS / 1000) break;
      if (!seen.has(ago)) {
        seen.add(ago);
        rows.push({ ago, s });
      }
    }
    return rows;
  })();

  return (
    <Panel
      title="Live Telemetry"
      frozen={view.frozen}
      className="ov-telemetry"
      meta={
        <>
          <span className="muted">Last 10 seconds · accepted command</span>
          <button
            type="button"
            className={`btn btn--sm btn--ghost ${showTable ? "btn--on" : ""}`}
            onClick={() => setShowTable((v) => !v)}
            aria-pressed={showTable}
            title="Show values as a table"
          >
            <Icon name="table" size={14} /> Table
          </button>
        </>
      }
    >
      {showTable ? (
        <div className="table-wrap">
          <table className="data-table">
            <thead>
              <tr>
                <th>Time</th>
                {series.map((s) => (
                  <th key={s.key}>
                    {s.title} ({s.unit})
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {tableRows.map(({ ago, s }) => (
                <tr key={ago}>
                  <td className="mono">{ago === 0 ? "now" : `−${ago} s`}</td>
                  {series.map((def) => (
                    <td key={def.key} className="mono">
                      {s[def.key] === null ? "—" : s[def.key]!.toFixed(3)}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <div className="chart-row">
          {series.map((s) => (
            <TelemetryChart
              key={s.key}
              series={s}
              allSeries={series}
              samples={samples}
              now={now}
              windowMs={WINDOW_MS}
              hoverAgoMs={hover.ago}
              hovered={hover.owner === s.key}
              onHover={(ago, owner) => setHover({ ago, owner })}
            />
          ))}
        </div>
      )}
    </Panel>
  );
}
