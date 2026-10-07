import type { ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { StatusBadge } from "@/components/StatusBadge";
import type { RobotHealthSnapshot } from "@/types/health";
import type { CapabilityAvailability } from "@/utils/capabilityAvailability";
import { telemetrySummary } from "@/utils/overview";
import { titleLabel } from "@/utils/status";

export function AvailabilityItem({ label, state, text, detail, icon }: { label: string; state: string; text?: string; detail: string; icon?: IconName }) {
  return (
    <div className="tavail__item" title={detail}>
      {icon && (
        <span className="tavail__icon" aria-hidden>
          <Icon name={icon} size={20} />
        </span>
      )}
      <div className="tavail__body">
        <span className="tavail__label">{label}</span>
        <StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" />
        <span className="tavail__detail">{detail}</span>
      </div>
    </div>
  );
}

/**
 * Availability summary of one command capability (Teleop since Stage 13,
 * Motions since Stage 15): the headline state and why, then connection,
 * runtime and telemetry from the shared Stage 10/11 health, then the page's
 * own items (`children`). Nothing is computed here.
 */
export function AvailabilitySummary({
  title,
  availability,
  health,
  sinceReadMs,
  builtIns = ["connection", "runtime", "telemetry"],
  children,
}: {
  title: string;
  availability: CapabilityAvailability;
  health: RobotHealthSnapshot | null;
  sinceReadMs: number;
  /** Which shared health items to show before the page's own (all by default). */
  builtIns?: ("connection" | "runtime" | "telemetry")[];
  children?: ReactNode;
}) {
  const r = health?.runtime ?? null;
  const telemetry = r ? telemetrySummary(r, sinceReadMs) : null;
  return (
    <section className={`tavail tone-${availability.tone}`} aria-label={`${title} availability`}>
      <div className="tavail__head" title={availability.reason}>
        <span className="tavail__icon" aria-hidden>
          <Icon name="state" size={20} />
        </span>
        <div className="tavail__body">
          <div className="tavail__title-row">
            <span className="tavail__title">{title}</span>
            <StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="sm" />
          </div>
          <p className="tavail__reason" role="status">
            {availability.reason}
          </p>
        </div>
      </div>
      {r && telemetry && (
        <div className="tavail__items">
          {builtIns.includes("connection") && <AvailabilityItem icon="network" label="Connection" state={r.connection_state} text={titleLabel(r.connection_state)} detail={r.hops.map((h) => `${h.label}: ${titleLabel(h.state)}`).join(" · ") || "No hops reported"} />}
          {builtIns.includes("runtime") && <AvailabilityItem icon="replay" label="Runtime" state={r.runtime_state} detail={r.detail} />}
          {builtIns.includes("telemetry") && <AvailabilityItem icon="telemetry" label="Telemetry" state={telemetry.state} detail={telemetry.detail} />}
          {children}
        </div>
      )}
    </section>
  );
}
