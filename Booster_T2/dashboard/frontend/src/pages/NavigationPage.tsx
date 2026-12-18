import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { EmptyState } from "@/components/EmptyState";
import { MappingControlPanel, MappingInputsPanel, SavedMapsPanel, SlamPanel } from "@/components/navigation/MappingPanels";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { SimulationNavigationPanel, useSimulationNavigation } from "@/components/navigation/SimulationNavigation";
import { ExplorationStatus } from "@/components/navigation/ExplorationStatus";
import { PhysicalMapNavigation, usePhysicalMapNavigation } from "@/components/navigation/PhysicalMapNavigation";
import { PhysicalRobotViews } from "@/components/navigation/PhysicalRobotViews";
import { PageHeader } from "@/components/PageHeader";
import { useRobotMapping } from "@/hooks/useRobotMapping";
import { useRobotStore } from "@/stores/robotStore";

export function NavigationPage() {
  const robot = useRobotStore((s) => s.active);
  const [search] = useSearchParams();

  if (search.get("view") === "mapping" || (robot && robot.id !== "booster_t2")) {
    return <RobotMappingPage />;
  }
  return <GazeboNavigationPage />;
}

function GazeboNavigationPage() {
  const robot = useRobotStore((s) => s.active);
  const simulation = useSimulationNavigation(!robot || robot.id === "booster_t2");
  const [lastSimulation, setLastSimulation] = useState(simulation);
  useEffect(() => {
    if (simulation) setLastSimulation(simulation);
  }, [simulation]);
  const snapshot = simulation ?? lastSimulation;

  return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle="Gazebo · RTAB-Map" />
      <Link className="btn btn--sm nav-workspace__source" to="?view=mapping">Show robot mapping</Link>
      <SimulationNavigationPanel key={snapshot?.session} snapshot={snapshot} online={!!simulation} />
    </div>
  );
}

function RobotMappingPage() {
  const robot = useRobotStore((s) => s.active);
  const mapping = useRobotMapping();
  const [preview, setPreview] = useState<string | null>(null);
  const status = mapping.snapshot;
  const physical = usePhysicalMapNavigation(robot?.id);
  const previewMap = status?.maps.find((m) => m.name === preview) ?? null;

  useEffect(() => setPreview(null), [robot?.id]);

  const [lastPhysical, setLastPhysical] = useState(physical);
  const [lastPhysicalMap, setLastPhysicalMap] = useState(status);
  useEffect(() => {
    if (physical && status) {
      setLastPhysical(physical);
      setLastPhysicalMap(status);
    }
  }, [physical, status]);

  const physicalView = robot?.id === "booster_t2" ? physical ?? lastPhysical : null;
  const physicalMap = status ?? lastPhysicalMap;

  const gazeboLink = (!robot || robot.id === "booster_t2") &&
    <Link className="btn btn--sm nav-workspace__source" to="?">Show Gazebo navigation</Link>;

  if (physicalView && physicalMap) return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle="Physical Booster T2 · RTAB-Map" />
      {gazeboLink}
      <PhysicalMapNavigation status={physicalMap} navigation={physicalView} online={!!physical && !!status && !mapping.frozen} />
      <PhysicalRobotViews depthOnly />
    </div>
  );

  return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle={`RTAB-Map mapping of ${robot?.name ?? "the active robot"} with the head depth camera and IMU`} />
      {gazeboLink}
      {robot?.id === "booster_t2" && <PhysicalRobotViews />}
      {robot && <ExplorationStatus key={robot.id} robotId={robot.id} />}
      {mapping.frozen && (
        <div className="sensors__paused" role="status">
          {mapping.frozen}
        </div>
      )}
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
