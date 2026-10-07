import { useEffect, useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { LiveView } from "@/hooks/useLiveView";
import type { DashboardSnapshot } from "@/types/api";
import { formatAge } from "@/utils/format";
import type { ModelView } from "@/utils/robotMedia";
import type { Tone } from "@/utils/status";
import type { IconName } from "@/components/Icon";

/**
 * Robot model (renders per robot from `robotModelViews`; Booster T2: from its
 * official URDF) with a joint-status summary from /low_state. Per-joint colouring is not shown: the model is a
 * static render and /low_state is summarised, so the legend lists the real
 * summary values instead.
 */
export function RobotModelPanel({
  robotName,
  views,
  snap,
  view,
}: {
  robotName: string;
  views: ModelView[];
  snap: DashboardSnapshot | null;
  view: LiveView;
}) {
  const [currentKey, setCurrent] = useState(views[0]?.key);
  const current = views.find((v) => v.key === currentKey) ?? views[0]!;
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

  const legend: { tone: Tone; text: string; icon: IconName }[] = [
    { icon: "telemetry", tone: live ? "ok" : age?.received ? "warn" : "neutral", text: live ? `Live · ${formatAge(age!.ageMs)}` : age?.received ? "Stale" : "No data" },
    { icon: "arms", tone: joints ? "ok" : "neutral", text: `${joints ? joints.count : "--"} joints` },
    { icon: "thermometer", tone: joints?.max_temp_c != null && joints.max_temp_c >= 60 ? "warn" : joints ? "info" : "neutral", text: `Max ${joints?.max_temp_c ?? "--"} °C` },
    { icon: "warning", tone: joints?.lost_total ? "warn" : joints ? "ok" : "neutral", text: `Lost ${joints?.lost_total ?? "--"}` },
  ];
  const hint = low ? `${low.topic}${low.rate_hz ? ` at ${low.rate_hz.toFixed(0)} Hz` : ""}` : "/low_state";

  return (
    <Panel title="Robot Model & Joint Status" icon="robot" className="ma-model" bodyClassName="model">
      <figure className="model__figure">
        <span className="model__floor" aria-hidden />
        <img key={current.key} src={current.src} alt={`${robotName} ${current.label.toLowerCase()} rendered from its model`} />
        <ul className="model__legend" title={`Joint summary from ${hint}${joints?.hottest_index != null ? `, hottest joint index ${joints.hottest_index}` : ""}`}>
          {legend.map((l) => (
            <li key={l.text} className={`tone-${l.tone}`}>
              <Icon name={l.icon} size={15} />
              {l.text}
            </li>
          ))}
        </ul>
      </figure>
      <div className="model__views" role="group" aria-label="Model view">
        {views.map((v) => (
          <button
            key={v.key}
            type="button"
            className={`seg ${current.key === v.key ? "seg--on" : ""}`}
            aria-pressed={current.key === v.key}
            onClick={() => setCurrent(v.key)}
          >
            {v.label}
          </button>
        ))}
        <button type="button" className="model__zoom-btn" onClick={() => setZoomed(true)} aria-label="Enlarge model" title="Enlarge">
          <Icon name="maximize" size={16} />
        </button>
      </div>
      {zoomed && (
        <div className="model__zoom" role="dialog" aria-label="Robot model" onClick={() => setZoomed(false)}>
          <img src={current.src} alt={`${robotName} ${current.label.toLowerCase()}`} />
        </div>
      )}
    </Panel>
  );
}
