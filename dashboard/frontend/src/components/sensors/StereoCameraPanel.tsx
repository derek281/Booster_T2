import { useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { EMPTY } from "@/utils/format";

type View = "left" | "right" | "stereo";
const VIEWS: { key: View; label: string }[] = [
  { key: "left", label: "Left" },
  { key: "right", label: "Right" },
  { key: "stereo", label: "Stereo" },
];

/**
 * Stereo camera slot. No camera stream is integrated yet, so each eye shows
 * an explicit NO SIGNAL frame; resolution and frame rate are unknown. It
 * never shows a fake feed.
 */
export function StereoCameraPanel({ title, className = "" }: { title: string; className?: string }) {
  const [view, setView] = useState<View>("stereo");
  const eyes = view === "stereo" ? (["left", "right"] as const) : ([view] as const);
  return (
    <Panel title={title} className={`scam ${className}`} meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" />}>
      <div className={`scam__frames scam__frames--${eyes.length}`}>
        {eyes.map((eye) => (
          <div key={eye} className="scam__frame" role="img" aria-label={`${title} ${eye} image: no signal`}>
            <span className="cam__badge cam__badge--off">
              <span className="cam__dot" aria-hidden /> NO SIGNAL
            </span>
            <div className="scam__empty">
              <Icon name="camera_off" size={30} strokeWidth={1.4} />
              <span>Camera stream not integrated yet</span>
            </div>
            <span className="scam__eye">{eye === "left" ? "Left Image" : "Right Image"}</span>
          </div>
        ))}
      </div>
      <div className="scam__bar">
        <span className="scam__label">View:</span>
        <div className="segs" role="group" aria-label={`${title} view`}>
          {VIEWS.map((v) => (
            <button key={v.key} type="button" className={`seg ${view === v.key ? "seg--on" : ""}`} aria-pressed={view === v.key} onClick={() => setView(v.key)}>
              {v.label}
            </button>
          ))}
        </div>
        <span className="scam__label">Resolution:</span>
        <span className="scam__value mono" title="Unknown until a stream is integrated">
          {EMPTY}
        </span>
        <span className="scam__label">Frame Rate:</span>
        <span className="scam__value mono" title="Unknown until a stream is integrated">
          {EMPTY}
        </span>
      </div>
    </Panel>
  );
}
