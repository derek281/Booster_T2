import { useEffect, useState } from "react";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { RawImageCanvas } from "@/components/teleop/RawImageCanvas";
import type { CameraStream } from "@/types/cameras";
import type { Tone } from "@/utils/status";

/** Camera slot states: the backend stream states, plus NO_SOURCE (no stream reaches the dashboard). */
export type CameraState = "LIVE" | "STALE" | "WAITING" | "ERROR" | "NO_SOURCE";

const TEXT: Record<CameraState, { badge: string; frame: string; tone: Tone }> = {
  LIVE: { badge: "LIVE", frame: "", tone: "ok" },
  STALE: { badge: "STALE", frame: "Camera image is old", tone: "stale" },
  WAITING: { badge: "WAITING", frame: "Waiting for camera frames…", tone: "info" },
  ERROR: { badge: "ERROR", frame: "Camera images cannot be shown", tone: "error" },
  NO_SOURCE: { badge: "NO SOURCE", frame: "No camera stream in the dashboard yet", tone: "neutral" },
};

function metaText(stream: CameraStream, depthRange: [number, number] | null): string {
  const parts: string[] = [];
  if (stream.width && stream.height) parts.push(`${stream.width}×${stream.height}`);
  if (stream.fps !== null) parts.push(`${stream.fps.toFixed(0)} fps`);
  if (depthRange) parts.push(`${depthRange[0].toFixed(2)}–${depthRange[1].toFixed(2)} m`);
  return parts.join(" · ");
}

const KIND_LABEL: Record<string, string> = { color: "Color", depth: "Depth" };

/**
 * Camera view slot: one camera (head, waist, ...) with a Color / Depth switch
 * when it has both streams. It never shows a fake feed: the image is the
 * robot's own stream, relayed by the backend (MJPEG for JPEG / PNG streams, a
 * canvas for raw and depth images), and appears only once the backend reports
 * frames; otherwise the panel says why there is none.
 */
export function CameraPanel({
  title,
  className = "",
  streams = [],
  noSource = "",
}: {
  title: string;
  className?: string;
  /** This camera's streams (colour first); empty = no stream reaches the dashboard. */
  streams?: CameraStream[];
  /** Why there is no stream (NO_SOURCE). */
  noSource?: string;
}) {
  const [kind, setKind] = useState<string | null>(null);
  const stream = streams.find((s) => s.kind === kind) ?? streams[0] ?? null;
  const state: CameraState = stream ? stream.state : "NO_SOURCE";
  const text = TEXT[state];
  const hasImage = stream !== null && (state === "LIVE" || state === "STALE");
  const [broken, setBroken] = useState<string | null>(null);
  const [depthRange, setDepthRange] = useState<[number, number] | null>(null);
  // A lost image connection (backend restart) is retried when the stream state changes.
  useEffect(() => setBroken(null), [stream?.stream_url, stream?.frame_url, state]);
  const showImage = hasImage && broken === null;
  const meta = stream && showImage ? metaText(stream, stream.kind === "depth" ? depthRange : null) : "";

  return (
    <Panel
      title={stream ? stream.camera_label || stream.label : title}
      meta={
        <span className="cam__head">
          {streams.length > 1 && (
            <span className="segs cam__views" role="group" aria-label={`${title}: image`}>
              {streams.map((s) => (
                <button
                  key={s.key}
                  type="button"
                  className={`seg ${s.key === stream?.key ? "seg--on" : ""}`}
                  aria-pressed={s.key === stream?.key}
                  title={s.topic}
                  onClick={() => setKind(s.kind)}
                >
                  {KIND_LABEL[s.kind] ?? s.kind}
                </button>
              ))}
            </span>
          )}
          <StatusBadge state={state} tone={text.tone} label={text.badge} size="sm" title={stream?.topic} />
        </span>
      }
      className={`cam ${className}`}
    >
      <div className="cam__frame" role="img" aria-label={`${title}: ${showImage ? `live image from ${stream?.topic}` : text.frame}`}>
        {hasImage && stream.media === "COMPRESSED" && stream.stream_url && (
          <img
            className={`cam__image ${state === "STALE" ? "cam__image--stale" : ""}`}
            src={stream.stream_url}
            alt=""
            hidden={broken !== null}
            onError={() => setBroken("Camera stream connection lost")}
          />
        )}
        {hasImage && stream.media === "RAW" && (
          <RawImageCanvas
            url={stream.frame_url}
            className={`cam__image ${state === "STALE" ? "cam__image--stale" : ""}`}
            onDepthRange={setDepthRange}
            onError={setBroken}
          />
        )}
        <span className={`cam__badge ${state === "LIVE" ? "cam__badge--live" : "cam__badge--off"}`}>
          <span className="cam__dot" aria-hidden /> {text.badge}
        </span>
        {meta && <span className="cam__meta">{meta}</span>}
        {!showImage && (
          <div className="cam__empty">
            <Icon name="camera_off" size={34} strokeWidth={1.4} />
            <span>{broken ?? text.frame}</span>
            {(stream?.detail ?? noSource) && <span className="cam__hint">{stream ? stream.detail : noSource}</span>}
          </div>
        )}
      </div>
    </Panel>
  );
}
