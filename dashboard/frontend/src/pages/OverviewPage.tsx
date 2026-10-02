import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { CapabilitiesPanel } from "@/components/overview/CapabilitiesPanel";
import { LiveTelemetryPanel } from "@/components/overview/LiveTelemetryPanel";
import { MotionStatusPanel } from "@/components/overview/MotionStatusPanel";
import { RecentLogsPanel } from "@/components/overview/RecentLogsPanel";
import { RobotIdentityPanel } from "@/components/overview/RobotIdentityPanel";
import { RobotStatusPanel } from "@/components/overview/RobotStatusPanel";
import { SystemHealthPanel } from "@/components/overview/SystemHealthPanel";
import { useLiveView } from "@/hooks/useLiveView";
import { useTelemetryStore } from "@/stores/telemetryStore";

export function OverviewPage() {
  const view = useLiveView();
  const connection = useTelemetryStore((s) => s.connection);
  const snap = view.snapshot;

  return (
    <div className="page">
      <PageHeader
        title="Overview"
        subtitle="Robot status, system health and live telemetry"
        actions={
          snap?.source === "MOCK" && (
            <span className="source-badge tone-mock" title="All robot data on this page is simulated">
              MOCK DATA · NOT A REAL ROBOT
            </span>
          )
        }
      />

      {!snap ? (
        <EmptyState
          tone={connection.socket === "CONNECTING" ? "neutral" : "error"}
          title={connection.socket === "CONNECTING" ? "Connecting to dashboard backend…" : "No telemetry from backend"}
          description={
            <>
              Waiting for the first snapshot on <span className="mono">/ws/telemetry</span>.
              {connection.lastError && <> Last error: {connection.lastError}.</>} Is the backend running
              (scripts/start_dashboard.sh)?
            </>
          }
        />
      ) : (
        <div className="overview">
          <div className="ov-row ov-row--top">
            <RobotStatusPanel snap={snap} view={view} />
            <RobotIdentityPanel snap={snap} view={view} />
            <MotionStatusPanel snap={snap} view={view} />
          </div>
          <div className="ov-row ov-row--mid">
            <SystemHealthPanel snap={snap} view={view} />
            <CapabilitiesPanel snap={snap} view={view} />
          </div>
          <div className="ov-row ov-row--bottom">
            <RecentLogsPanel />
            <LiveTelemetryPanel snap={snap} view={view} />
          </div>
        </div>
      )}
    </div>
  );
}
