import { useEffect, useState } from "react";
import back from "@/assets/booster_t2_back.png";
import front from "@/assets/booster_t2.png";
import side from "@/assets/booster_t2_side.png";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge } from "@/utils/format";
import type { Tone } from "@/utils/status";

const VIEWS = { front: { src: front, label: "Front View" }, side: { src: side, label: "Side View" }, back: { src: back, label: "Back View" } };
type ViewKey = keyof typeof VIEWS;

/**
 * Robot model (rendered from the official T2 URDF) with a joint-status
 * summary from /low_state. Per-joint colouring is not shown: the model is a
 * static render and /low_state is summarised, so the legend lists the real
 * summary values instead.
 */
export function RobotModelPanel({ snap, view }: { snap: DashboardSnapshot | null; view: LiveView }) {
  const [current, setCurrent] = useState<ViewKey>("front");
  const [zoomed, setZoomed] = useState(false);
  const rs = snap?.robot_state;
  const low = rs?.topics.find((t) => t.key === "low_state");
  const age = low ? view.ageOf(low.freshness) : null;
  const live = !!age?.received && !age.stale;
  const joints = rs?.motors && live ? rs.motors : null;

  useEffect(() => {
    if (!zoomed) return;
    const close = (e: KeyboardEvent) => e.key === "Escape" && setZoomed(false);
    window.addEventListener("keydown", close);
    return () => window.removeEventListener("keydown", close);
  }, [zoomed]);

  const legend: { tone: Tone; text: string }[] = [
    { tone: live ? "ok" : age?.received ? "warn" : "neutral", text: live ? `Live · ${formatAge(age!.ageMs)}` : age?.received ? "Stale" : "No data" },
    { tone: joints ? "ok" : "neutral", text: `${joints ? joints.count : "--"} joints` },
    { tone: joints?.max_temp_c != null && joints.max_temp_c >= 60 ? "warn" : joints ? "info" : "neutral", text: `Max ${joints?.max_temp_c ?? "--"} °C` },
    { tone: joints?.lost_total ? "warn" : joints ? "ok" : "neutral", text: `Lost ${joints?.lost_total ?? "--"}` },
  ];
  const hint = low ? `${low.topic}${low.rate_hz ? ` at ${low.rate_hz.toFixed(0)} Hz` : ""}` : "/low_state";

  return (
    <Panel title="Robot Model & Joint Status" className="ma-model" bodyClassName="model">
      <figure className="model__figure">
        <img src={VIEWS[current].src} alt={`Booster T2 ${VIEWS[current].label.toLowerCase()} rendered from URDF`} />
        <ul className="model__legend" title={`Joint summary from ${hint}${joints?.hottest_index != null ? `, hottest joint index ${joints.hottest_index}` : ""}`}>
          {legend.map((l) => (
            <li key={l.text} className={`tone-${l.tone}`}>
              <span className="model__legend-dot" aria-hidden />
              {l.text}
            </li>
          ))}
        </ul>
        <button type="button" className="model__zoom-btn" onClick={() => setZoomed(true)} aria-label="Enlarge model" title="Enlarge">
          <Icon name="maximize" size={16} />
        </button>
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
      {zoomed && (
        <div className="model__zoom" role="dialog" aria-label="Robot model" onClick={() => setZoomed(false)}>
          <img src={VIEWS[current].src} alt={`Booster T2 ${VIEWS[current].label.toLowerCase()}`} />
        </div>
      )}
    </Panel>
  );
}
