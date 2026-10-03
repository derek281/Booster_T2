import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import {
  CameraViewPanel,
  DepthPanel,
  DetectionSummaryPanel,
  ObjectListPanel,
  PerceptionAvailabilityPanel,
  PerceptionIssuesPanel,
} from "@/components/perception/PerceptionPanels";
import { useRobotPerception } from "@/hooks/useRobotPerception";
import { useRobotStore } from "@/stores/robotStore";

/**
 * Perception outputs of the active robot in the common model (Stage 25,
 * `/api/robots/{robot_id}/perception`). The dashboard runs no perception: it
 * shows what the robot's own perception system publishes, or why nothing is
 * published. Mock fixtures are labelled MOCK DATA.
 */
export function PerceptionPage() {
  const robot = useRobotStore((s) => s.active);
  const view = useRobotPerception();
  const snap = view.snapshot;
  return (
    <div className="page perception">
      <PageHeader title="Perception" subtitle={`Perception outputs published by ${robot?.name ?? "the active robot"} (read-only)`} />
      {view.frozen && (
        <div className="sensors__paused" role="status">
          {view.frozen}
        </div>
      )}
      {!snap ? (
        <EmptyState
          title={robot ? `No perception data for ${robot.name}` : "No active robot"}
          description={view.missing ?? "Reading perception outputs…"}
        />
      ) : (
        <div className="perception__grid">
          <PerceptionAvailabilityPanel snapshot={snap} view={view} />
          <CameraViewPanel snapshot={snap} view={view} />
          <DetectionSummaryPanel snapshot={snap} view={view} />
          <ObjectListPanel snapshot={snap} view={view} />
          <DepthPanel snapshot={snap} view={view} />
          <PerceptionIssuesPanel snapshot={snap} view={view} />
        </div>
      )}
    </div>
  );
}
