import { useEffect, useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import { MappingControlPanel, MappingInputsPanel, SavedMapsPanel, SlamPanel } from "@/components/navigation/MappingPanels";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { SimulationNavigationPanel, useSimulationNavigation } from "@/components/navigation/SimulationNavigation";
import { ExplorationStatus } from "@/components/navigation/ExplorationStatus";
import { PhysicalRobotViews } from "@/components/navigation/PhysicalRobotViews";
import { PageHeader } from "@/components/PageHeader";
import { useRobotMapping } from "@/hooks/useRobotMapping";
import { useRobotStore } from "@/stores/robotStore";

export function NavigationPage() {
  const robot = useRobotStore((s) => s.active);
  const mapping = useRobotMapping();
  const [source, setSource] = useState<"robot" | "simulation">("simulation");
  const simulation = useSimulationNavigation(robot?.id === "booster_t2");
  const [preview, setPreview] = useState<string | null>(null);
  const status = mapping.snapshot;
  const previewMap = status?.maps.find((m) => m.name === preview) ?? null;

  useEffect(() => setPreview(null), [robot?.id]);

  if (simulation && source === "simulation") return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle="Gazebo · Virtual Booster T2" />
      <button type="button" className="btn btn--sm nav-workspace__source" onClick={() => setSource("robot")}>Show robot mapping</button>
      <SimulationNavigationPanel key={simulation.session} snapshot={simulation} />
    </div>
  );

  return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle={`RTAB-Map mapping of ${robot?.name ?? "the active robot"} with the head depth camera and IMU`} />
      {simulation && <button type="button" className="btn btn--sm nav-workspace__source" onClick={() => setSource("simulation")}>Show Gazebo navigation</button>}
      {robot?.id === "booster_t2" && <PhysicalRobotViews />}
      {robot && <ExplorationStatus key={robot.id} robotId={robot.id} />}
      {mapping.frozen && (
        <div className="sensors__paused" role="status">
          {mapping.frozen}
        </div>
      )}
      {robot?.id === "booster_t2" && <p className="muted">For map-click navigation, start the virtual walker with <code>--click-to-walk --dashboard</code>. This view shows the robot mapping session.</p>}
      {!status ? (
        <EmptyState title={robot ? `No mapping status for ${robot.name}` : "No active robot"} description={mapping.missing ?? "Reading the mapping status…"} />
      ) : (
        <div className="navigation__grid">
          <MappingControlPanel status={status} view={mapping} />
          <OccupancyMapPanel status={status} preview={previewMap} onClosePreview={() => setPreview(null)} />
          <MappingInputsPanel status={status} />
          <SlamPanel status={status} />
          <SavedMapsPanel status={status} view={mapping} preview={previewMap ? preview : null} onPreview={setPreview} />
        </div>
      )}
    </div>
  );
}
