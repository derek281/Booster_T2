import type { ReactNode } from "react";
import { StatusBadge } from "@/components/StatusBadge";
import type { RobotHealthSnapshot } from "@/types/health";
import type { CapabilityAvailability } from "@/utils/capabilityAvailability";
import { telemetrySummary } from "@/utils/overview";
import { titleLabel } from "@/utils/status";

export function AvailabilityItem({ label, state, text, detail }: { label: string; state: string; text?: string; detail: string }) {
  return (
    <div className="tavail__item" title={detail}>
      <span className="tavail__label">{label}</span>
      <StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" />
      <span className="tavail__detail">{detail}</span>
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
  children,
}: {
  title: string;
  availability: CapabilityAvailability;
  health: RobotHealthSnapshot | null;
  sinceReadMs: number;
  children?: ReactNode;
}) {
  const r = health?.runtime ?? null;
  const telemetry = r ? telemetrySummary(r, sinceReadMs) : null;
  return (
    <section className={`tavail tone-${availability.tone}`} aria-label={`${title} availability`}>
      <div className="tavail__head">
        <span className="tavail__title">{title}</span>
        <StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="md" />
        <p className="tavail__reason" role="status">
          {availability.reason}
        </p>
      </div>
      {r && telemetry && (
        <div className="tavail__items">
          <AvailabilityItem label="Connection" state={r.connection_state} text={titleLabel(r.connection_state)} detail={r.hops.map((h) => `${h.label}: ${titleLabel(h.state)}`).join(" · ") || "No hops reported"} />
          <AvailabilityItem label="Runtime" state={r.runtime_state} detail={r.detail} />
          <AvailabilityItem label="Telemetry" state={telemetry.state} detail={telemetry.detail} />
          {children}
        </div>
      )}
    </section>
  );
}
