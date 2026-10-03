import { StatusBadge } from "@/components/StatusBadge";
import type { RobotHealthSnapshot } from "@/types/health";
import { telemetrySummary } from "@/utils/overview";
import { titleLabel } from "@/utils/status";
import type { DeadmanView, TeleopAvailability as Availability } from "@/utils/teleopAvailability";
import { DeadmanIndicator } from "./DeadmanIndicator";

function Item({ label, state, text, detail }: { label: string; state: string; text?: string; detail: string }) {
  return (
    <div className="tavail__item" title={detail}>
      <span className="tavail__label">{label}</span>
      <StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" />
      <span className="tavail__detail">{detail}</span>
    </div>
  );
}

/**
 * Teleop availability summary (Stage 13): the headline state and why, then
 * the operator-relevant facts (connection, runtime, telemetry, commands,
 * deadman). All from the shared Stage 10/11 health; nothing computed here.
 */
export function TeleopAvailability({
  availability,
  health,
  deadman,
  sinceReadMs,
}: {
  availability: Availability;
  health: RobotHealthSnapshot | null;
  deadman: DeadmanView;
  sinceReadMs: number;
}) {
  const r = health?.runtime ?? null;
  const telemetry = r ? telemetrySummary(r, sinceReadMs) : null;
  return (
    <section className={`tavail tone-${availability.tone}`} aria-label="Teleop availability">
      <div className="tavail__head">
        <span className="tavail__title">Teleop</span>
        <StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="md" />
        <p className="tavail__reason" role="status">
          {availability.reason}
        </p>
      </div>
      {r && telemetry && (
        <div className="tavail__items">
          <Item label="Connection" state={r.connection_state} text={titleLabel(r.connection_state)} detail={r.hops.map((h) => `${h.label}: ${titleLabel(h.state)}`).join(" · ") || "No hops reported"} />
          <Item label="Runtime" state={r.runtime_state} detail={r.detail} />
          <Item label="Telemetry" state={telemetry.state} detail={telemetry.detail} />
          <Item
            label="Commands"
            state={availability.canDrive ? "AVAILABLE" : availability.stopAccepted ? "DEGRADED" : "UNAVAILABLE"}
            text={availability.canDrive ? "Accepted" : availability.stopAccepted ? "STOP only" : "Not accepted"}
            detail={availability.canDrive ? "Motion requests are accepted" : (r.command_block_reason ?? availability.reason)}
          />
          <DeadmanIndicator deadman={deadman} />
        </div>
      )}
    </section>
  );
}
