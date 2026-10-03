import { EmptyState } from "@/components/EmptyState";
import { MapPanel } from "@/components/navigation/MapPanel";
import { GoalPanel, NavigationAvailabilityPanel, NavigationWarningsPanel, PosePanel, StatePathPanel } from "@/components/navigation/NavPanels";
import { PageHeader } from "@/components/PageHeader";
import { useRobotNavigation } from "@/hooks/useRobotNavigation";
import { useRobotStore } from "@/stores/robotStore";

/**
 * Navigation of the active robot in the common model (Stage 26,
 * `/api/robots/{robot_id}/navigation`). The robot's own navigation plans and
 * drives; the dashboard shows its state and, only when offered, sends
 * robot-scoped goals and navigation stops through the backend's guards.
 */
export function NavigationPage() {
  const robot = useRobotStore((s) => s.active);
  const view = useRobotNavigation();
  const snap = view.snapshot;
  return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle={`Navigation state of ${robot?.name ?? "the active robot"}: map, pose, goal and path`} />
      {view.frozen && (
        <div className="sensors__paused" role="status">
          {view.frozen}
        </div>
      )}
      {!snap ? (
        <EmptyState title={robot ? `No navigation data for ${robot.name}` : "No active robot"} description={view.missing ?? "Reading navigation state…"} />
      ) : (
        <div className="navigation__grid">
          <NavigationAvailabilityPanel snapshot={snap} />
          <MapPanel
            health={view.health(snap.pose)}
            frame={snap.pose.values?.frame ?? null}
            goal={snap.goal?.pose ?? null}
            mapAvailable={snap.map.available}
          />
          <PosePanel snapshot={snap} view={view} />
          <GoalPanel key={snap.robot_id} snapshot={snap} />
          <StatePathPanel snapshot={snap} view={view} />
          <NavigationWarningsPanel snapshot={snap} view={view} />
        </div>
      )}
    </div>
  );
}
