import { renderToString } from "react-dom/server";
import { describe, expect, it } from "vitest";
import type { TelemetrySample } from "@/stores/telemetryHistory";
import { TelemetryChart, type SeriesDef } from "./TelemetryChart";

const vx: SeriesDef = { key: "vx", title: "Linear X", unit: "m/s", color: "red", limit: 0.25 };

function render(samples: TelemetrySample[]) {
  return renderToString(
    <TelemetryChart
      series={vx}
      allSeries={[vx]}
      samples={samples}
      now={10_000}
      windowMs={10_000}
      hoverAgoMs={null}
      hovered={false}
      onHover={() => undefined}
    />,
  );
}

const s = (t: number, v: number | null): TelemetrySample => ({ t, vx: v, vy: null, vyaw: null });

describe("TelemetryChart", () => {
  it("breaks the line where data is missing", () => {
    const html = render([s(1000, 0.1), s(2000, 0.1), s(3000, null), s(4000, 0.2), s(5000, 0.2)]);
    expect(html.match(/<polyline/g)).toHaveLength(2);
  });

  it("maps values onto a fixed ±limit scale", () => {
    const html = render([s(9000, 0.25), s(10_000, -0.25)]);
    expect(html).toContain('points="90.00,0.00 100.00,100.00"');
  });

  it("shows no value when the latest sample is a gap", () => {
    expect(render([s(9000, 0.1), s(10_000, null)])).toContain("—");
  });
});
