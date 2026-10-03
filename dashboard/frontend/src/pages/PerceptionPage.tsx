import { useState } from "react";
import { Icon } from "@/components/Icon";
import {
  CameraStatusPanel,
  DetectedObstaclesPanel,
  DetectorPanel,
  ObstacleDetectionPanel,
  PipelineStatusPanel,
} from "@/components/perception/InfoPanels";
import { PAGE_NOTE } from "@/components/perception/perceptionStatus";
import { StreamPanel } from "@/components/perception/StreamPanel";
import { PageHeader } from "@/components/PageHeader";

const OPTIONS = [
  { key: "detections", label: "Detections" },
  { key: "faces", label: "Face Names" },
  { key: "poses", label: "Pose Skeletons" },
  { key: "obstacles", label: "Obstacles" },
] as const;
type OptionKey = (typeof OPTIONS)[number]["key"];

const VIEWS = [
  { key: "merged", label: "Merged View (All)", layers: ["detections", "faces", "poses"] },
  { key: "detections", label: "Detections Only", layers: ["detections"] },
  { key: "faces", label: "Faces Only", layers: ["faces"] },
  { key: "poses", label: "Poses Only", layers: ["poses"] },
  { key: "raw", label: "Raw Image", layers: [] },
] as const;
type ViewKey = (typeof VIEWS)[number]["key"];

const DEPTH_MODES = ["Depth View", "Point Cloud", "Obstacles", "Safety Zones"] as const;

/**
 * Camera streams and perception outputs. Nothing is integrated yet (no
 * stream, no pipeline), so every panel shows its empty state; display
 * options only choose which overlays will be drawn once data exists.
 */
export function PerceptionPage() {
  const [options, setOptions] = useState<Record<OptionKey, boolean>>({ detections: true, faces: true, poses: true, obstacles: true });
  const [view, setView] = useState<ViewKey>("merged");
  const [depthMode, setDepthMode] = useState<(typeof DEPTH_MODES)[number]>("Depth View");

  const label = (k: OptionKey) => OPTIONS.find((o) => o.key === k)!.label;
  const headLayers = (VIEWS.find((v) => v.key === view)!.layers as readonly OptionKey[]).filter((k) => options[k]).map(label);
  const depthLayers = [depthMode, ...(options.obstacles && depthMode !== "Obstacles" ? ["Obstacles"] : [])];

  return (
    <div className="page perception">
      <PageHeader
        title="Perception"
        subtitle="Visual perception with object detection, face recognition, pose estimation and obstacle detection"
        className="perception__header"
        actionsClassName="perception__tools"
        actions={
          <>
            <fieldset className="popts">
              <legend>Display Options</legend>
              {OPTIONS.map((o) => (
                <label key={o.key} className="popts__item">
                  <input type="checkbox" checked={options[o.key]} onChange={(e) => setOptions((s) => ({ ...s, [o.key]: e.target.checked }))} />
                  {o.label}
                </label>
              ))}
            </fieldset>
            <label className="pview">
              <span>View</span>
              <select value={view} onChange={(e) => setView(e.target.value as ViewKey)}>
                {VIEWS.map((v) => (
                  <option key={v.key} value={v.key}>
                    {v.label}
                  </option>
                ))}
              </select>
            </label>
          </>
        }
      />

      <p className="perception__note" role="note">
        <Icon name="info" size={16} /> {PAGE_NOTE}
      </p>

      <div className="perception__grid">
        <StreamPanel
          title="Head Stereo Camera - Merged AI Stream"
          subtitle="RGB image with object detection, face recognition and pose estimation"
          className="pa-head"
          layers={headLayers}
        />
        <div className="perception__side pa-headside">
          <div className="perception__row2">
            <CameraStatusPanel title="Head Stereo Camera Status" />
            <PipelineStatusPanel />
          </div>
          <div className="perception__row3">
            <DetectorPanel title="YOLO Detection" icon="detection" unit="objects" />
            <DetectorPanel title="Face Recognition" icon="face" unit="recognized" />
            <DetectorPanel title="Pose Estimation" icon="pose" unit="people tracked" />
          </div>
        </div>

        <StreamPanel
          title="Waist Depth Camera - Obstacle Detection"
          subtitle="Depth view with detected obstacles and safety zones"
          className="pa-depth"
          layers={depthLayers}
          overlay={
            <div className="pdepth" role="radiogroup" aria-label="Depth view mode">
              {DEPTH_MODES.map((m) => (
                <label key={m} className="pdepth__item">
                  <input type="radio" name="depth-mode" checked={depthMode === m} onChange={() => setDepthMode(m)} />
                  {m}
                </label>
              ))}
            </div>
          }
        />
        <div className="perception__row3 pa-depthside">
          <CameraStatusPanel title="Waist Depth Camera Status" depth />
          <ObstacleDetectionPanel />
          <DetectedObstaclesPanel />
        </div>
      </div>
    </div>
  );
}
