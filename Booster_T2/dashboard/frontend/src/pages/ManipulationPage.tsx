import { useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import {
  ActionsPanel,
  ArmHandPanel,
  ExecutionModePanel,
  ManipulationAvailabilityPanel,
  ManipulationIssuesPanel,
  RequestPanel,
  TargetPanel,
} from "@/components/manipulation/ManipPanels";
import { PageHeader } from "@/components/PageHeader";
import { useRobotManipulation, type RobotManipulationView } from "@/hooks/useRobotManipulation";
import { isManipulationMode, type ManipulationMode } from "@/services/robotManipulation";
import { useRobotStore } from "@/stores/robotStore";
import type { ManipulationSnapshot } from "@/types/manipulation";
import type { MotionRequestRecord } from "@/types/motions";

/** One robot's manipulation view; remounted per robot so no mode, result or error carries over. */
function RobotManipulation({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  const modes = snapshot.commands.modes.filter(isManipulationMode);
  const [mode, setMode] = useState<ManipulationMode | null>(modes[0] ?? null);
  const [local, setLocal] = useState<MotionRequestRecord | null>(null);
  const [error, setError] = useState<string | null>(null);
  const offered = mode !== null && modes.includes(mode) ? mode : (modes[0] ?? null);
  return (
    <div className="manipulation__grid">
      <ManipulationAvailabilityPanel snapshot={snapshot} />
      <ExecutionModePanel snapshot={snapshot} mode={offered} onMode={setMode} />
      <ArmHandPanel snapshot={snapshot} view={view} />
      <ActionsPanel
        snapshot={snapshot}
        mode={offered}
        onResult={(r, e) => {
          if (r) setLocal(r);
          setError(e);
        }}
      />
      <TargetPanel snapshot={snapshot} view={view} />
      <RequestPanel snapshot={snapshot} local={local} error={error} />
      <ManipulationIssuesPanel snapshot={snapshot} view={view} />
    </div>
  );
}

/**
 * Manipulation of the active robot in the common model (Stage 27,
 * `/api/robots/{robot_id}/manipulation`). The robot's own action authority
 * moves its arms and hands; the dashboard shows their state and, only when the
 * robot offers them, requests its high-level actions through the backend's guards.
 */
export function ManipulationPage() {
  const robot = useRobotStore((s) => s.active);
  const view = useRobotManipulation();
  const snap = view.snapshot;
  return (
    <div className="page manipulation">
      <PageHeader title="Manipulation" subtitle={`Arm and hand state and high-level actions of ${robot?.name ?? "the active robot"}`} />
      {view.frozen && (
        <div className="sensors__paused" role="status">
          {view.frozen}
        </div>
      )}
      {!snap ? (
        <EmptyState title={robot ? `No manipulation data for ${robot.name}` : "No active robot"} description={view.missing ?? "Reading manipulation state…"} />
      ) : (
        <RobotManipulation key={snap.robot_id} snapshot={snap} view={view} />
      )}
    </div>
  );
}
