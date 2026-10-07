import { useEffect, useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import type { LiveView } from "@/hooks/useLiveView";
import { useRobotSensors } from "@/hooks/useRobotSensors";
import type { DashboardSnapshot } from "@/types/api";
import { fixed, formatAge } from "@/utils/format";
import type { ModelView } from "@/utils/robotMedia";
import { titleLabel, type Tone } from "@/utils/status";

/** Battery changes slowly; the Sensors page reads the full set faster. */
const SENSOR_POLL_MS = 2000;
const NOT_REPORTED = "Not reported";

function uptime(seconds: number | null | undefined): string | null {
  if (seconds == null) return null;
  const s = Math.floor(seconds);
  const pad = (n: number) => String(n).padStart(2, "0");
  return `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`;
}

/**
 * Robot model (renders per robot from `robotModelViews`; Booster T2: from its
 * official URDF) with the robot's information: model, mode, battery and
 * uptime as reported, and the joint summary from /low_state. Per-joint
 * colouring is not shown: the model is a static render and /low_state is
 * summarised, so the list gives the real summary values instead.
 */
export function RobotModelPanel({
  robotName,
  model,
  views,
  snap,
  view,
}: {
  robotName: string;
  /** "Booster Robotics T2": the registry's maker and model. */
  model: string;
  views: ModelView[];
  snap: DashboardSnapshot | null;
  view: LiveView;
}) {
  const [currentKey, setCurrent] = useState(views[0]?.key);
  const current = views.find((v) => v.key === currentKey) ?? views[0]!;
  const [zoomed, setZoomed] = useState(false);
  const sensors = useRobotSensors(true, SENSOR_POLL_MS);
  const percent = sensors.snapshot?.battery.values?.percent ?? null;
  const rs = snap?.robot_state;
  const low = rs?.topics.find((t) => t.key === "low_state");
  const age = low ? view.ageOf(low.freshness) : null;
  const live = !!age?.received && !age.stale;
  const joints = rs?.motors && live ? rs.motors : null;
  const fresh = snap && !view.frozen ? snap : null;
  const mode = fresh?.robot.robot_mode ?? fresh?.robot_state.mode ?? null;

  useEffect(() => {
    if (!zoomed) return;
    const close = (e: KeyboardEvent) => e.key === "Escape" && setZoomed(false);
    window.addEventListener("keydown", close);
    return () => window.removeEventListener("keydown", close);
  }, [zoomed]);

  const hint = low ? `${low.topic}${low.rate_hz ? ` at ${low.rate_hz.toFixed(0)} Hz` : ""}` : "/low_state";
  const info: { label: string; value: string; tone?: Tone; title?: string }[] = [
    { label: "Model", value: model },
    { label: "Mode", value: mode ? titleLabel(mode) : NOT_REPORTED },
    { label: "Battery", value: percent === null ? NOT_REPORTED : `${fixed(percent, 0)} %`, title: percent === null ? sensors.snapshot?.battery.reason : undefined },
    { label: "Uptime", value: uptime(fresh?.robot.uptime_s) ?? NOT_REPORTED },
    {
      label: "Joint data",
      value: live ? `Live · ${formatAge(age!.ageMs)}` : age?.received ? "Stale" : "No data",
      tone: live ? "ok" : age?.received ? "warn" : "neutral",
      title: `Joint summary from ${hint}${joints?.hottest_index != null ? `, hottest joint index ${joints.hottest_index}` : ""}`,
    },
    { label: "Joints", value: joints ? String(joints.count) : "--" },
    { label: "Max temp", value: joints?.max_temp_c != null ? `${joints.max_temp_c} °C` : "-- °C", tone: joints?.max_temp_c != null && joints.max_temp_c >= 60 ? "warn" : undefined },
    { label: "Lost", value: joints?.lost_total != null ? String(joints.lost_total) : "--", tone: joints?.lost_total ? "warn" : undefined },
  ];

  return (
    <Panel title="Robot Model" icon="robot" className="ma-model" bodyClassName="model">
      <span className="model__name">{robotName}</span>
      <figure className="model__figure">
        <span className="model__floor" aria-hidden />
        <img key={current.key} src={current.src} alt={`${robotName} ${current.label.toLowerCase()} rendered from its model`} />
        <button type="button" className="model__zoom-btn" onClick={() => setZoomed(true)} aria-label="Enlarge model" title="Enlarge">
          <Icon name="maximize" size={15} />
        </button>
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
      </div>
      <section className="model__info" aria-label="Robot information">
        <h3 className="model__info-title">Robot Information</h3>
        <dl>
          {info.map((row) => (
            <div key={row.label} title={row.title}>
              <dt>{row.label}</dt>
              <dd className={row.tone ? `tone-${row.tone}` : undefined}>{row.value}</dd>
            </div>
          ))}
        </dl>
      </section>
      {zoomed && (
        <div className="model__zoom" role="dialog" aria-label="Robot model" onClick={() => setZoomed(false)}>
          <img src={current.src} alt={`${robotName} ${current.label.toLowerCase()}`} />
        </div>
      )}
    </Panel>
  );
}
