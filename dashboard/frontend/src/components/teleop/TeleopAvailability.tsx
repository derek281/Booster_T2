import { AvailabilityItem, AvailabilitySummary } from "@/components/AvailabilitySummary";
import type { RobotHealthSnapshot } from "@/types/health";
import type { DeadmanView, TeleopAvailability as Availability } from "@/utils/teleopAvailability";
import { DeadmanIndicator } from "./DeadmanIndicator";

/**
 * Teleop availability summary (Stage 13): the shared summary plus the teleop
 * facts (commands incl. STOP only, deadman). All from the shared Stage 10/11
 * health; nothing computed here.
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
  return (
    <AvailabilitySummary title="Teleop" availability={availability} health={health} sinceReadMs={sinceReadMs}>
      <AvailabilityItem
        label="Commands"
        state={availability.canDrive ? "AVAILABLE" : availability.stopAccepted ? "DEGRADED" : "UNAVAILABLE"}
        text={availability.canDrive ? "Accepted" : availability.stopAccepted ? "STOP only" : "Not accepted"}
        detail={availability.canDrive ? "Motion requests are accepted" : (health?.runtime.command_block_reason ?? availability.reason)}
      />
      <DeadmanIndicator deadman={deadman} />
    </AvailabilitySummary>
  );
}
