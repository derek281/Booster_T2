import { CameraPanel } from "@/components/teleop/CameraPanel";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import "@/styles/simulation.css";

export function PhysicalRobotViews({ depthOnly = false, offline = false }: { depthOnly?: boolean; offline?: boolean }) {
  const cameras = useRobotCameras();
  const streams = offline || cameras.frozen ? [] : cameras.snapshot?.cameras.filter((camera) => camera.position === "head") ?? [];
  const waiting = offline ? "Waiting for the navigation session." : cameras.frozen ?? cameras.missing ?? "Waiting for head camera frames.";

  return (
    <div className={depthOnly ? "navigation__depth" : "simulation__views"} aria-label="Head camera views">
      {!depthOnly && <CameraPanel title="Head RGB camera" streams={streams.filter((camera) => camera.kind === "color").slice(0, 1)}
        showTools={false} noSource={waiting} />}
      <CameraPanel title="Head depth camera" streams={streams.filter((camera) => camera.kind === "depth").slice(0, 1)}
        showTools={false} noSource={waiting} />
    </div>
  );
}
