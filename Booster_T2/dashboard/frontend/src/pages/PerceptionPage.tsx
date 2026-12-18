import { useState } from "react";
import { EmptyState } from "@/components/EmptyState";
import {
  CameraStatusCard,
  DetectionCard,
  FaceCard,
  ObstacleCard,
  ObstacleTable,
  OPTION_LABELS,
  Pill,
  PipelineCard,
  PoseCard,
} from "@/components/perception/PerceptionCards";
import { ColorStream, DepthScale, DepthStream } from "@/components/perception/PerceptionStreams";
import { usePhysicalMapNavigation } from "@/components/navigation/PhysicalMapNavigation";
import { CartPerceptionConsole } from "@/components/perception/CartPerceptionConsole";
import { CameraImage } from "@/components/teleop/CameraPanel";
import { OcrResults } from "@/components/perception/OcrResults";
import { PageHeader } from "@/components/PageHeader";
import { usePerceptionRuntime } from "@/hooks/usePerceptionRuntime";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import { useRobotStore } from "@/stores/robotStore";
import type { CameraStream } from "@/types/cameras";
import {
  PERCEPTION_FUNCTIONS,
  type PerceptionFunctionKey,
  type PerceptionFunctionStatus,
  type PerceptionRuntimeStatus,
} from "@/types/perceptionRuntime";
import { fixed } from "@/utils/format";

type View = "merged" | "color" | "depth";
const VIEWS: { value: View; label: string }[] = [
  { value: "merged", label: "Merged View (All)" },
  { value: "color", label: "Colour Camera" },
  { value: "depth", label: "Depth Camera" },
];
const COLOR_FUNCTIONS: PerceptionFunctionKey[] = ["detections", "faces", "poses"];
const STREAM_TONE = { LIVE: "ok", STALE: "stale", WAITING: "warn", ERROR: "error" } as const;

const off = (key: PerceptionFunctionKey): PerceptionFunctionStatus => ({
  key, label: OPTION_LABELS[key], enabled: false, state: "OFF", detail: "", model: null, last_ms: null, avg_ms: null,
});

/**
 * Perception: the dashboard's own perception functions on the active robot's
 * cameras. Display Options switch each function on or off in the backend:
 * a checked function runs, an unchecked one is not loaded and never runs, and
 * with nothing checked no perception process runs at all.
 */
export function PerceptionPage() {
  const robot = useRobotStore((s) => s.active);
  const physicalNavigation = usePhysicalMapNavigation(robot?.id);
  const runtime = usePerceptionRuntime();
  const cameras = useRobotCameras();
  const [view, setView] = useState<View>("merged");
  const [showObstacles, setShowObstacles] = useState(true);
  const [showZones, setShowZones] = useState(true);
  const status = runtime.snapshot;
  const fn = (key: PerceptionFunctionKey) => status?.functions.find((f) => f.key === key) ?? off(key);
  const streams = cameras.frozen ? [] : cameras.snapshot?.cameras ?? [];
  const findStream = (key: string | undefined, kind: CameraStream["kind"]) =>
    streams.find((c) => c.key === key) ??
    streams.find((c) => c.kind === kind && c.position === "head" && c.state === "LIVE") ??
    streams.find((c) => c.kind === kind && c.state === "LIVE") ?? null;

  const options = (
    <>
      <fieldset className="popts" disabled={!status?.active}>
        <legend className="popts__title">Display Options</legend>
        {PERCEPTION_FUNCTIONS.map((key) => {
          const f = fn(key);
          const busy = runtime.pending.has(key);
          return (
            <label key={key} className={`popts__item ${busy ? "popts__item--busy" : ""}`} title={`${f.label}: ${f.enabled ? "runs" : "does not run"} while ${f.enabled ? "checked" : "unchecked"}`}>
              <input type="checkbox" checked={f.enabled} disabled={busy} onChange={(e) => runtime.setFunction(key, e.target.checked)} />
              <span className="popts__box" aria-hidden>
                <svg viewBox="0 0 16 16" width="12" height="12">
                  <path d="M3 8.5l3.2 3L13 4.5" />
                </svg>
              </span>
              {OPTION_LABELS[key]}
            </label>
          );
        })}
      </fieldset>
      <label className="pview">
        <span className="popts__title">View</span>
        <select value={view} onChange={(e) => setView(e.target.value as View)}>
          {VIEWS.map((v) => (
            <option key={v.value} value={v.value}>
              {v.label}
            </option>
          ))}
        </select>
      </label>
    </>
  );

  return (
    <div className="page perception">
      <PageHeader
        title="Perception"
        className="perception__header"
        actionsClassName="perception__tools"
        subtitle="Visual perception with object detection, face recognition, pose estimation and obstacle detection"
        actions={options}
      />
      <CartPerceptionConsole physical={physicalNavigation ? physicalNavigation.landmarks ?? [] : undefined} />
      {robot && <OcrResults key={robot.id} robotId={robot.id} />}
      {(runtime.frozen || runtime.switchError || (status && !status.active)) && (
        <div className="perception__notice" role="status">
          {runtime.switchError ? `Switching failed: ${runtime.switchError}` : status && !status.active ? status.detail : runtime.frozen}
        </div>
      )}
      {!status ? (
        <EmptyState
          title={robot ? `No perception status for ${robot.name}` : "No active robot"}
          description={runtime.missing ?? "Reading the perception status…"}
        />
      ) : (
        <PerceptionBody
          status={status}
          view={view}
          fn={fn}
          color={findStream(status.color_source?.key, "color")}
          depth={findStream(status.depth_source?.key, "depth")}
          showObstacles={showObstacles}
          showZones={showZones}
          setShowObstacles={setShowObstacles}
          setShowZones={setShowZones}
        />
      )}
    </div>
  );
}

function CameraPreview({ stream, waiting }: { stream: CameraStream; waiting: string }) {
  const [error, setError] = useState<string | null>(null);
  return <div className="pstream__preview">
    <CameraImage stream={stream} onBroken={setError} />
    <span className="pstream__preview-status">{error ?? waiting}</span>
  </div>;
}

function PerceptionBody({
  status,
  view,
  fn,
  color,
  depth,
  showObstacles,
  showZones,
  setShowObstacles,
  setShowZones,
}: {
  status: PerceptionRuntimeStatus;
  view: View;
  fn: (key: PerceptionFunctionKey) => PerceptionFunctionStatus;
  color: CameraStream | null;
  depth: CameraStream | null;
  showObstacles: boolean;
  showZones: boolean;
  setShowObstacles: (on: boolean) => void;
  setShowZones: (on: boolean) => void;
}) {
  const results = status.results;
  const colorOn = COLOR_FUNCTIONS.filter((k) => fn(k).enabled);
  const obstacles = fn("obstacles");
  const colorName = color?.camera_label || status.color_source?.label || "Colour camera";
  const depthName = depth?.camera_label || status.depth_source?.label || "Depth camera";
  const colorWaiting = colorOn.length
    ? (colorOn.map(fn).find((f) => f.state !== "RUNNING")?.detail ?? "Waiting for the first processed frame…")
    : "No colour function is on: check Detections, Face Names or Pose Skeletons in Display Options to run them on this camera.";
  const depthWaiting = obstacles.enabled
    ? obstacles.state === "RUNNING"
      ? "Waiting for the first processed depth frame…"
      : obstacles.detail
    : "Obstacles is off: check “Obstacles” in Display Options to analyse the depth image.";
  const z = status.zones;

  return (
    <div className={`perception__body perception__body--${view}`}>
      {view !== "depth" && (
        <section className="pstream pstream--color" aria-label={`${colorName} - Merged AI Stream`}>
          <header className="pstream__head">
            <h2 className="pstream__title">{`${colorName} - Merged AI Stream`}</h2>
            <span className="pstream__chips">
              <span>{results?.color ? `${results.color.width} × ${results.color.height}` : "—"}</span>
              <span>{color?.fps == null ? "—" : `${fixed(color.fps, 0)} FPS`}</span>
              <span>{results ? `${fixed(results.total_ms, 0)} ms` : "—"}</span>
            </span>
          </header>
          <p className="pstream__sub">
            <Pill text={color?.state ?? "NONE"} tone={color ? STREAM_TONE[color.state] : "neutral"} title={color?.detail} />
            {colorOn.length ? `Camera image with ${colorOn.map((k) => fn(k).label).join(", ")}` : "Camera image: no colour function on"}
          </p>
          <div className="pstream__view">
            {results?.color || color?.state !== "LIVE"
              ? <ColorStream results={results} waiting={colorWaiting} label={`${colorName} with perception results`} />
              : <CameraPreview key={color.key} stream={color} waiting={colorWaiting} />}
          </div>
        </section>
      )}
      {view !== "color" && (
        <section className="pstream pstream--depth" aria-label={`${depthName} - Obstacle Detection`}>
          <header className="pstream__head">
            <h2 className="pstream__title">{`${depthName} - Obstacle Detection`}</h2>
            <span className="pstream__chips">
              <span>{results?.depth ? `${results.depth.width} × ${results.depth.height}` : "—"}</span>
              <span>{depth?.fps == null ? "—" : `${fixed(depth.fps, 0)} FPS`}</span>
              <span>{obstacles.avg_ms === null ? "—" : `${fixed(obstacles.avg_ms, 0)} ms`}</span>
            </span>
          </header>
          <p className="pstream__sub">
            <Pill text={depth?.state ?? "NONE"} tone={depth ? STREAM_TONE[depth.state] : "neutral"} title={depth?.detail} />
            Depth view with detected obstacles and safety zones
          </p>
          <div className="pstream__view pstream__view--depth">
            {results?.depth || depth?.state !== "LIVE"
              ? <DepthStream results={results} waiting={depthWaiting} label={`${depthName} depth with obstacles`} obstacles={showObstacles} zones={showZones} />
              : <CameraPreview key={depth.key} stream={depth} waiting={depthWaiting} />}
            <div className="pdepth__legend">
              <ul className="pdepth__layers" aria-label="Depth layers">
                <li>
                  <label className="pradio">
                    <input type="checkbox" checked readOnly disabled />
                    <span className="pradio__dot" aria-hidden />
                    Depth View
                  </label>
                </li>
                <li title="No point cloud is published to the dashboard">
                  <label className="pradio pradio--na">
                    <input type="checkbox" checked={false} readOnly disabled />
                    <span className="pradio__dot" aria-hidden />
                    Point Cloud
                  </label>
                </li>
                <li>
                  <label className="pradio">
                    <input type="checkbox" checked={showObstacles} onChange={(e) => setShowObstacles(e.target.checked)} />
                    <span className="pradio__dot" aria-hidden />
                    Obstacles
                  </label>
                </li>
                <li>
                  <label className="pradio">
                    <input type="checkbox" checked={showZones} onChange={(e) => setShowZones(e.target.checked)} />
                    <span className="pradio__dot" aria-hidden />
                    Safety Zones
                  </label>
                </li>
              </ul>
              <DepthScale zones={z} />
            </div>
            {showZones && results?.depth && (
              <div className="pdepth__zones" aria-label="Safety zones">
                <span className="pdepth__zone pdepth__zone--caution">{`CAUTION < ${fixed(z.warning_m, 1)} m`}</span>
                <span className="pdepth__zone pdepth__zone--slow">{`SLOW ZONE ${fixed(z.warning_m, 1)} - ${fixed(z.caution_m, 1)} m`}</span>
              </div>
            )}
          </div>
        </section>
      )}
      <div className="perception__side">
        <div className="perception__row perception__row--2">
          <CameraStatusCard title={`${colorName} Status`} stream={color} missing={status.color_source ? `${status.color_source.topic} is not in the camera list` : "No colour camera stream on the robot"} />
          <PipelineCard status={status} />
        </div>
        <div className="perception__row perception__row--3">
          <DetectionCard fn={fn("detections")} results={results} />
          <FaceCard fn={fn("faces")} results={results} galleryPeople={status.gallery_people} facesDir={status.faces_dir} />
          <PoseCard fn={fn("poses")} results={results} />
        </div>
        <div className="perception__row perception__row--3">
          <CameraStatusCard title={`${depthName} Status`} stream={depth} missing={status.depth_source ? `${status.depth_source.topic} is not in the camera list` : "No depth camera stream on the robot"} />
          <ObstacleCard fn={obstacles} summary={results?.obstacles ?? null} />
          <ObstacleTable fn={obstacles} summary={results?.obstacles ?? null} />
        </div>
      </div>
    </div>
  );
}
