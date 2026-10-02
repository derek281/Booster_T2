import { useState } from "react";
import back from "@/assets/booster_t2_back.png";
import front from "@/assets/booster_t2.png";
import side from "@/assets/booster_t2_side.png";
import { Panel } from "@/components/Panel";
import { StatusDot } from "@/components/StatusDot";
import { TelemetryValue } from "@/components/TelemetryValue";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge } from "@/utils/format";

const VIEWS = { front: { src: front, label: "Front View" }, side: { src: side, label: "Side View" }, back: { src: back, label: "Back View" } };
type ViewKey = keyof typeof VIEWS;

/**
 * Robot model (rendered from the official T2 URDF) and a joint-status summary
 * from /low_state. Per-joint colouring is not shown: the model is a static
 * render, so joint state is summarised instead of painted on.
 */
export function RobotModelPanel({ snap, view }: { snap: DashboardSnapshot | null; view: LiveView }) {
  const [current, setCurrent] = useState<ViewKey>("front");
  const rs = snap?.robot_state;
  const low = rs?.topics.find((t) => t.key === "low_state");
  const age = low ? view.ageOf(low.freshness) : null;
  const live = !!age?.received && !age.stale;
  const motors = rs?.motors ?? null;
  const joints = motors && live ? motors : null;

  return (
    <Panel title="Robot Model & Joint Status" className="ma-model" bodyClassName="model">
      <figure className="model__figure">
        <img src={VIEWS[current].src} alt={`Booster T2 ${VIEWS[current].label.toLowerCase()} rendered from URDF`} />
      </figure>
      <div className="model__views" role="group" aria-label="Model view">
        {(Object.keys(VIEWS) as ViewKey[]).map((key) => (
          <button
            key={key}
            type="button"
            className={`seg ${current === key ? "seg--on" : ""}`}
            aria-pressed={current === key}
            onClick={() => setCurrent(key)}
          >
            {VIEWS[key].label}
          </button>
        ))}
      </div>
      <div className="kv-list model__joints">
        <TelemetryValue
          label="Joint data"
          value={
            !age?.received ? null : <StatusDot state={live ? "OK" : "STALE"} label={live ? `Live · ${formatAge(age.ageMs)}` : "Stale"} />
          }
          hint={low ? `${low.topic}${low.rate_hz ? ` at ${low.rate_hz.toFixed(0)} Hz` : ""}` : undefined}
        />
        <TelemetryValue label="Joints reporting" value={joints ? String(joints.count) : null} mono />
        <TelemetryValue label="Max temperature" value={joints?.max_temp_c != null ? `${joints.max_temp_c} °C` : null} mono hint={joints?.hottest_index != null ? `Hottest joint index ${joints.hottest_index}` : undefined} />
        <TelemetryValue label="Mean temperature" value={joints?.mean_temp_c != null ? `${joints.mean_temp_c} °C` : null} mono />
        <TelemetryValue label="Lost packets (total)" value={joints?.lost_total != null ? String(joints.lost_total) : null} mono />
      </div>
    </Panel>
  );
}
