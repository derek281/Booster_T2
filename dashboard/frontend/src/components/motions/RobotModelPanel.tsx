import { Icon } from "@/components/Icon";
import type { LiveView } from "@/hooks/useLiveView";
import { useRobotSensors } from "@/hooks/useRobotSensors";
import type { DashboardSnapshot } from "@/types/api";
import { fixed } from "@/utils/format";
import type { ModelView } from "@/utils/robotMedia";
import { titleLabel } from "@/utils/status";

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
 * Robot model (its render from `robotModelViews`; Booster T2: from its
 * official URDF) with the robot's information as reported: mode and uptime
 * from the live telemetry, battery from its sensors. A value the robot does
 * not report says so.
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
  const render = views[0]!;
  const sensors = useRobotSensors(true, SENSOR_POLL_MS);
  const percent = sensors.snapshot?.battery.values?.percent ?? null;
  const fresh = snap && !view.frozen ? snap : null;
  const mode = fresh?.robot.robot_mode ?? fresh?.robot_state.mode ?? null;

  const info: { label: string; value: string; title?: string }[] = [
    { label: "Model", value: robotName },
    { label: "Mode", value: mode ? titleLabel(mode) : NOT_REPORTED },
    { label: "Battery", value: percent === null ? NOT_REPORTED : `${fixed(percent, 0)} %`, title: percent === null ? sensors.snapshot?.battery.reason : undefined },
    { label: "Uptime", value: uptime(fresh?.robot.uptime_s) ?? NOT_REPORTED },
  ];

  return (
    <section className="mmodel ma-model" aria-label="Robot Model">
      <h2 className="mmodel__title">
        <Icon name="cameras" size={17} />
        Robot Model
      </h2>
      <span className="mmodel__name">{robotName}</span>
      <figure className="mmodel__figure">
        <img src={render.src} alt={`${robotName} ${render.label.toLowerCase()} rendered from its model`} />
        <span className="mmodel__floor" aria-hidden />
      </figure>
      <section className="mmodel__info" aria-label="Robot information">
        <h3 className="mmodel__info-title">Robot Information</h3>
        <dl>
          {info.map((row) => (
            <div key={row.label} title={row.title}>
              <dt>{row.label}</dt>
              <dd>{row.value}</dd>
            </div>
          ))}
        </dl>
      </section>
    </section>
  );
}
