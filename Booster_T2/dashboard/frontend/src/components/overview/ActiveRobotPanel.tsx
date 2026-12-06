import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import type { RobotHealthSnapshot } from "@/types/health";
import type { RobotDescriptor } from "@/types/robots";
import { robotImage } from "@/utils/robotMedia";
import { titleLabel } from "@/utils/status";

/**
 * Who the Overview is about: the active robot's identity (registry) and its
 * one-word status and health level (Stage 11). Nothing robot-specific is
 * hard-coded; the picture is optional per robot id.
 */
export function ActiveRobotPanel({
  robot,
  health,
  stale,
}: {
  robot: RobotDescriptor;
  health: RobotHealthSnapshot | null;
  stale: string | null;
}) {
  const image = robotImage(robot.id);
  const source = health?.runtime.data_source ?? null;
  return (
    <Panel title="Active robot" className="ov-active" bodyClassName="ov-active__body" frozen={health ? stale : null}>
      {image && (
        <figure className="ov-active__figure">
          <img src={image.src} alt={image.alt} />
        </figure>
      )}
      <div className="ov-active__identity">
        <h3 className="ov-active__name">{robot.name}</h3>
        <p className="ov-active__model">
          {`${robot.manufacturer} · ${robot.model} · `}
          <span className="mono">{robot.id}</span>
        </p>
        <div className="ov-active__badges">
          {health ? (
            <>
              <StatusBadge state={health.status} label={titleLabel(health.status)} variant="solid" size="md" title="Robot status" />
              <StatusBadge state={health.level} label={`Health: ${titleLabel(health.level)}`} size="md" title="Health level" />
            </>
          ) : (
            <StatusBadge state="UNKNOWN" label="Status unknown" size="md" title={stale ?? undefined} />
          )}
          {robot.integration_state !== "active" && robot.integration_state !== "available" && (
            <StatusBadge state={robot.integration_state.toUpperCase()} label={`Integration: ${robot.integration_state.replace(/_/g, " ")}`} size="md" />
          )}
          {source && (
            <StatusBadge
              state={source}
              tone={source === "MOCK" ? "mock" : "info"}
              label={source === "MOCK" ? "Mock data" : `${source} data`}
              size="md"
            />
          )}
        </div>
        <p className="ov-active__detail">{health ? health.detail : stale ?? "Waiting for status"}</p>
      </div>
    </Panel>
  );
}
