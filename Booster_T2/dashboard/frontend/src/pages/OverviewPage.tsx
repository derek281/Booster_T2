import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { ActiveRobotPanel } from "@/components/overview/ActiveRobotPanel";
import { AttentionPanel } from "@/components/overview/AttentionPanel";
import { CapabilitySummary } from "@/components/overview/CapabilitySummary";
import { LiveTelemetryPanel } from "@/components/overview/LiveTelemetryPanel";
import { RecentLogsPanel } from "@/components/overview/RecentLogsPanel";
import { RobotDataPanel } from "@/components/overview/RobotDataPanel";
import { StatusCards } from "@/components/overview/StatusCards";
import { SubsystemsPanel } from "@/components/overview/SubsystemsPanel";
import { useActiveRobotHealth } from "@/hooks/useActiveRobotHealth";
import { useLiveView } from "@/hooks/useLiveView";
import { useRobotStore } from "@/stores/robotStore";
import { telemetrySummary } from "@/utils/overview";

/**
 * Overview (Stage 12): the robot-neutral operational summary of the active
 * robot. Status comes from the shared Stage 10/11 health store (one App-level
 * poller); live values from the identity-gated telemetry snapshot. The page
 * is informational only: no command controls.
 */
export function OverviewPage() {
  const { robot, health, stale, error, receivedAt, now } = useActiveRobotHealth();
  const registry = useRobotStore((s) => s.status);
  const registryError = useRobotStore((s) => s.error);
  const view = useLiveView();
  const snap = view.snapshot;
  const mock = health?.runtime.data_source === "MOCK";

  const header = (
    <PageHeader
      title="Overview"
      subtitle={robot ? `Operational summary of the active robot, ${robot.name}` : "Operational summary of the active robot"}
      badges={
        mock && (
          <span className="source-badge tone-mock" title="All robot data on this page is simulated">
            MOCK DATA · NOT A REAL ROBOT
          </span>
        )
      }
    />
  );

  if (!robot) {
    return (
      <div className="page">
        {header}
        {registry === "error" ? (
          <EmptyState tone="error" title="Active robot unknown" description={registryError ?? "The robot registry could not be loaded."} />
        ) : (
          <EmptyState title="Loading robots…" description="Reading the robot registry from the backend." />
        )}
      </div>
    );
  }

  if (!health) {
    return (
      <div className="page">
        {header}
        <div className="overview">
          <ActiveRobotPanel robot={robot} health={null} stale={stale} />
          {error ? (
            <EmptyState tone="error" title="Robot status unavailable" description={`The backend status could not be read: ${error}. Retrying.`} />
          ) : (
            <EmptyState title="Loading robot status…" description="Waiting for the first status from the backend." />
          )}
        </div>
      </div>
    );
  }

  const sinceReadMs = receivedAt === null ? 0 : now - receivedAt;
  const telemetryStale = telemetrySummary(health.runtime, sinceReadMs).state === "STALE";
  const teleop = health.capabilities.find((c) => c.key === "teleop");

  return (
    <div className="page">
      {header}
      <div className="overview">
        <ActiveRobotPanel robot={robot} health={health} stale={stale} />
        <StatusCards health={health} stale={stale} sinceReadMs={sinceReadMs} />
        <div className="ov-row ov-row--mid">
          <AttentionPanel issues={health.issues} stale={stale} />
          <CapabilitySummary health={health} runtimeCapabilities={snap ? snap.capabilities : null} stale={stale} />
        </div>
        <div className="ov-row ov-row--data">
          <RobotDataPanel view={view} health={health} telemetryStale={telemetryStale} />
          <SubsystemsPanel health={health} stale={stale} />
        </div>
        <div className="ov-row ov-row--bottom">
          {snap && teleop?.available ? <LiveTelemetryPanel snap={snap} view={view} /> : null}
          <RecentLogsPanel />
        </div>
      </div>
    </div>
  );
}
