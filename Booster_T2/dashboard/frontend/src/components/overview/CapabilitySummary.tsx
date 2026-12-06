import { CapabilityCard } from "@/components/CapabilityCard";
import { CapabilityStateBadge } from "@/components/CapabilityStateBadge";
import { Panel } from "@/components/Panel";
import type { CapabilityStatus } from "@/types/api";
import type { RobotHealthSnapshot } from "@/types/health";
import { capabilityUiState } from "@/utils/overview";

const LABELS: Record<string, string> = {
  telemetry: "Telemetry",
  teleop: "Teleop",
  motions: "Motions",
  sensors: "Sensors",
  perception: "Perception",
  navigation: "Navigation",
  manipulation: "Manipulation",
  audio: "Audio",
  ai: "AI",
};

/**
 * The nine common capability areas of the active robot (support from its
 * adapter, availability from Stage 11), plus, when the active robot's live
 * telemetry is shown, the capability states its runtime itself reports.
 */
export function CapabilitySummary({
  health,
  runtimeCapabilities,
  stale,
}: {
  health: RobotHealthSnapshot;
  runtimeCapabilities: CapabilityStatus[] | null;
  stale: string | null;
}) {
  return (
    <Panel title="Capabilities" className="ov-capabilities" frozen={stale}>
      <ul className="cap-list" aria-label="Capability areas">
        {health.capabilities.map((cap) => (
          <li key={cap.key} className="cap-list__item">
            <span className="cap-list__label">{LABELS[cap.key] ?? cap.key}</span>
            <CapabilityStateBadge state={capabilityUiState(cap, health.runtime)} detail={cap.detail} />
          </li>
        ))}
      </ul>
      {runtimeCapabilities && runtimeCapabilities.length > 0 && (
        <>
          <h3 className="ov-subhead">Reported by the robot runtime</h3>
          <div className="tile-grid tile-grid--caps">
            {runtimeCapabilities.map((c) => (
              <CapabilityCard key={c.key} capability={c} frozen={stale !== null} />
            ))}
          </div>
        </>
      )}
    </Panel>
  );
}
