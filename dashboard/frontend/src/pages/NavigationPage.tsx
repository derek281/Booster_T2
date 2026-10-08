import { useEffect, useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import { MappingControlPanel, MappingInputsPanel, SavedMapsPanel, SlamPanel } from "@/components/navigation/MappingPanels";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { PageHeader } from "@/components/PageHeader";
import { useRobotMapping } from "@/hooks/useRobotMapping";
import { useRobotStore } from "@/stores/robotStore";

/**
 * Navigation: RTAB-Map mapping of the active robot with its head depth camera and IMU
 * (`/api/robots/{robot_id}/navigation/mapping`). The dashboard runs RTAB-Map only while
 * mapping; it reads the robot's sensors and never commands the robot.
 */
export function NavigationPage() {
  const robot = useRobotStore((s) => s.active);
  const mapping = useRobotMapping();
  const [preview, setPreview] = useState<string | null>(null);
  const status = mapping.snapshot;
  const previewMap = status?.maps.find((m) => m.name === preview) ?? null;

  useEffect(() => setPreview(null), [robot?.id]);

  return (
    <div className="page navigation">
      <PageHeader title="Navigation" subtitle={`RTAB-Map mapping of ${robot?.name ?? "the active robot"} with the head depth camera and IMU`} />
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
