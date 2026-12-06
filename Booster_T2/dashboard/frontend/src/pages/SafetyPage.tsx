import { EmptyState } from "@/components/EmptyState";
import { PageHeader } from "@/components/PageHeader";
import { Panel } from "@/components/Panel";
import { FactPanel, FactTable, HazardousActionsPanel, SafetyIssuesPanel, SafetySummaryPanel } from "@/components/safety/SafetyPanels";
import { useRobotSafety } from "@/hooks/useRobotSafety";
import { useRobotStore } from "@/stores/robotStore";

/**
 * Safety status of the active robot (Stage 24, `/api/robots/{robot_id}/safety`):
 * what the dashboard's policies decide and what the backend and the robot
 * report, side by side. Read-only: there is no control on this page, and the
 * dashboard is not the robot's safety authority.
 */
export function SafetyPage() {
  const robot = useRobotStore((s) => s.active);
  const safety = useRobotSafety();
  const snap = safety.snapshot;

  return (
    <div className="page safety">
      <PageHeader
        title="Safety"
        subtitle={`Policy decisions and reported safety state of ${robot?.name ?? "the active robot"} (observation only, read-only)`}
      />
      {safety.frozen && (
        <div className="sensors__paused" role="status">
          {safety.frozen}
        </div>
      )}
      {!snap ? (
        <EmptyState
          title={robot ? `No safety status for ${robot.name}` : "No active robot"}
          description={safety.missing ?? "Reading the safety status…"}
        />
      ) : (
        <div className="safety__grid">
          <SafetySummaryPanel snapshot={snap} />
          <Panel title="Command Permission" className="sf-commands">
            <FactTable facts={[...snap.command_permissions, snap.stop]} />
          </Panel>
          <FactPanel title="Connection & Runtime" facts={snap.connection} className="sf-connection" />
          <Panel title="Physical Execution" className="sf-physical">
            <FactTable facts={[snap.physical_execution, ...snap.physical_prerequisites]} />
          </Panel>
          <FactPanel title="Hardware Acceptance" facts={[snap.hardware_acceptance]} className="sf-acceptance" />
          <FactPanel
            title="Robot-Specific Prerequisites"
            facts={snap.robot_prerequisites}
            className="sf-prereq"
            empty="This robot has no robot-specific prerequisites in the dashboard"
          />
          <FactPanel title="Robot-Reported State" facts={snap.robot_reported} className="sf-reported" />
          <SafetyIssuesPanel issues={snap.issues} facts={[...snap.connection, ...snap.robot_reported, ...snap.robot_prerequisites]} />
          <HazardousActionsPanel actions={snap.hazardous_actions} detail={snap.hazardous_actions_detail} />
        </div>
      )}
    </div>
  );
}
