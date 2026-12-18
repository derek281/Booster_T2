import { usePerceptionRuntime } from "@/hooks/usePerceptionRuntime";
import { ColorStream } from "@/components/perception/PerceptionStreams";
import { useEffect, useRef, useState } from "react";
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

const KIND_LABEL: Record<string, string> = { color: "Color", depth: "Depth" };
const kindLabel = (kind: string) => KIND_LABEL[kind] ?? kind;
const capitalize = (text: string) => (text ? `${text[0]!.toUpperCase()}${text.slice(1)}` : text);

/** "Head camera (Color)": the main view's name for a stream. */
export function streamTitle(stream: CameraStream): string {
  return `${stream.camera_label || stream.label} (${kindLabel(stream.kind)})`;
}

/** "Head Color": the thumbnail name for a stream. */
function thumbTitle(stream: CameraStream): string {
  return `${capitalize(stream.camera || stream.position)} ${kindLabel(stream.kind)}`;
}

const stateOf = (stream: CameraStream | null): CameraState => (stream ? stream.state : "NO_SOURCE");
const hasImage = (stream: CameraStream | null): stream is CameraStream =>
  stream !== null && (stream.state === "LIVE" || stream.state === "STALE");

/**
 * The robot's own image for one stream (MJPEG for JPEG / PNG streams, a
 * canvas for raw and depth images), only while the backend reports frames.
 */
export function CameraImage({
  stream,
  rawIntervalMs,
  onDepthRange,
  onBroken,
}: {
  stream: CameraStream;
  rawIntervalMs?: number;
  onDepthRange?: (range: [number, number] | null) => void;
  onBroken: (reason: string | null) => void;
}) {
  const className = `cam__image ${stream.state === "STALE" ? "cam__image--stale" : ""}`;
  if (stream.media === "COMPRESSED" && stream.stream_url) {
    return <img className={className} src={stream.stream_url} alt="" onError={() => onBroken("Camera stream connection lost")} />;
  }
  if (stream.media === "RAW") {
    return <RawImageCanvas url={stream.frame_url} className={className} intervalMs={rawIntervalMs} onDepthRange={onDepthRange} onError={onBroken} />;
  }
  return null;
}

function CameraWithDetections({ stream, onBroken }: {
  stream: CameraStream; onBroken: (reason: string | null) => void;
}) {
  const { snapshot, frozen } = usePerceptionRuntime();
  const results = snapshot?.results ?? null;
  const detections = snapshot?.functions.some((fn) => fn.key === "detections" && fn.enabled) ? results?.detections : null;
  const faces = snapshot?.functions.some((fn) => fn.key === "faces" && fn.enabled) ? results?.faces : null;
  const overlay = !frozen && results?.color?.stream === stream.key && (detections || faces);
  return overlay && results
    ? <ColorStream results={{ ...results, detections: detections ?? null, faces: faces ?? null }} label="Cart camera with detections" waiting="Loading processed camera frame…" />
    : <CameraImage stream={stream} onBroken={onBroken} />;
}

/** Saves the frame on screen as a PNG in the browser (nothing is sent anywhere). */
function saveSnapshot(frame: HTMLElement | null, name: string) {
  const processed = frame?.querySelector(".pviz image")?.getAttribute("href");
  if (processed) {
    const link = document.createElement("a");
    link.href = processed;
    link.download = `${name}-${new Date().toISOString().replace(/[:.]/g, "-")}.jpg`;
    link.click();
    return;
  }
  const el = frame?.querySelector<HTMLImageElement | HTMLCanvasElement>(".cam__image");
  if (!el) return;
  let canvas: HTMLCanvasElement;
  if (el instanceof HTMLCanvasElement) {
    canvas = el;
  } else {
    canvas = document.createElement("canvas");
    canvas.width = el.naturalWidth;
    canvas.height = el.naturalHeight;
    canvas.getContext("2d")?.drawImage(el, 0, 0);
  }
  const link = document.createElement("a");
  link.href = canvas.toDataURL("image/png");
  link.download = `${name}-${new Date().toISOString().replace(/[:.]/g, "-")}.png`;
  link.click();
}

/**
 * Main camera view: one stream of the robot's cameras, chosen in the title
 * menu or from the thumbnails. It never shows a fake feed: the image appears
 * only once the backend reports frames; otherwise the panel says why there is
 * none.
 */
export function CameraPanel({
  title,
  className = "",
  streams = [],
  selected,
  onSelect,
  noSource = "",
  showTools = true,
  showDetections = false,
}: {
  /** Panel title until the backend names a stream. */
  title: string;
  className?: string;
  /** All of the robot's streams (head first, colour first); empty = none reaches the dashboard. */
  streams?: CameraStream[];
  /** Key of the stream shown; the first stream when unset or gone. */
  selected?: string | null;
  onSelect?: (key: string) => void;
  /** Why there is no stream (NO_SOURCE). */
  noSource?: string;
  showTools?: boolean;
  showDetections?: boolean;
}) {
  const stream = streams.find((s) => s.key === selected) ?? streams[0] ?? null;
  const state = stateOf(stream);
  const text = TEXT[state];
  const [broken, setBroken] = useState<string | null>(null);
  const [depthRange, setDepthRange] = useState<[number, number] | null>(null);
  const [grid, setGrid] = useState(false);
  const frame = useRef<HTMLDivElement>(null);
  // A lost image connection (backend restart) is retried when the stream state changes.
  useEffect(() => setBroken(null), [stream?.stream_url, stream?.frame_url, state]);
  const showImage = hasImage(stream) && broken === null;
  const chips =
    stream && showImage
      ? [
          stream.width && stream.height ? `${stream.width}×${stream.height}` : null,
          stream.fps !== null ? `${stream.fps.toFixed(0)} FPS` : null,
          stream.encoding ? stream.encoding.toUpperCase() : null,
          stream.kind === "depth" && depthRange ? `${depthRange[0].toFixed(2)}–${depthRange[1].toFixed(2)} m` : null,
        ].filter((c): c is string => c !== null)
      : [];
  const name = stream ? streamTitle(stream) : title;

  return (
    <Panel
      title={name}
      icon="camera"
      className={`cam ${className}`}
      meta={
        <span className="cam__head">
          {streams.length > 1 && (
            <span className="cam__pick">
              <select
                className="cam__select"
                aria-label="Camera stream"
                value={stream?.key}
                onChange={(e) => onSelect?.(e.target.value)}
              >
                {streams.map((s) => (
                  <option key={s.key} value={s.key} title={s.topic}>
                    {streamTitle(s)}
                  </option>
                ))}
              </select>
              <Icon name="chevron_down" size={16} />
            </span>
          )}
          <StatusBadge state={state} tone={text.tone} label={text.badge} size="sm" title={stream?.topic} />
          {chips.map((c) => (
            <span key={c} className="cam__chip mono">
              {c}
            </span>
          ))}
          {showTools && <span className="cam__tools">
            <button
              type="button"
              className="cam__tool"
              disabled={!showImage}
              onClick={() => saveSnapshot(frame.current, stream?.key ?? "camera")}
              title="Save the frame on screen (PNG)"
              aria-label="Save snapshot"
            >
              <Icon name="snapshot" size={16} />
            </button>
            <button
              type="button"
              className={`cam__tool ${grid ? "cam__tool--on" : ""}`}
              aria-pressed={grid}
              onClick={() => setGrid(!grid)}
              title="Show a framing grid over the image"
              aria-label="Framing grid"
            >
              <Icon name="grid" size={16} />
            </button>
            <button
              type="button"
              className="cam__tool"
              onClick={() => void frame.current?.requestFullscreen?.()}
              title="Full screen"
              aria-label="Full screen"
            >
              <Icon name="maximize" size={16} />
            </button>
          </span>}
        </span>
      }
    >
      <div
        ref={frame}
        className={`cam__frame ${grid ? "cam__frame--grid" : ""}`}
        role="img"
        aria-label={`${name}: ${showImage ? `live image from ${stream?.topic}` : text.frame}`}
      >
        {hasImage(stream) && broken === null && (
          showDetections && stream.kind === "color"
            ? <CameraWithDetections stream={stream} onBroken={setBroken} />
            : <CameraImage stream={stream} onDepthRange={setDepthRange} onBroken={setBroken} />
        )}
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

/** One thumbnail: a smaller copy of a stream (raw frames read less often). */
function CameraThumb({ stream, active, onSelect }: { stream: CameraStream; active: boolean; onSelect: () => void }) {
  const state = stateOf(stream);
  const [broken, setBroken] = useState<string | null>(null);
  useEffect(() => setBroken(null), [stream.stream_url, stream.frame_url, state]);
  const show = hasImage(stream) && broken === null;
  return (
    <button
      type="button"
      className={`cam-thumb ${active ? "cam-thumb--active" : ""}`}
      aria-pressed={active}
      onClick={onSelect}
      title={`${streamTitle(stream)} · ${stream.topic}`}
    >
      <span className="cam-thumb__label">{thumbTitle(stream)}</span>
      <span className="cam-thumb__frame">
        {show && <CameraImage stream={stream} rawIntervalMs={500} onBroken={setBroken} />}
        {!show && <Icon name="camera_off" size={22} strokeWidth={1.4} />}
        <span className={`cam-thumb__state tone-${TEXT[state].tone}`}>{broken ? "ERROR" : TEXT[state].badge}</span>
      </span>
    </button>
  );
}

/**
 * Every stream of the robot as a thumbnail; choosing one shows it in the main
 * view. Without streams, the robot's camera slots are listed as NO SOURCE.
 */
export function CameraThumbsPanel({
  streams,
  slots,
  selected,
  onSelect,
  noSource,
  className = "",
}: {
  streams: CameraStream[];
  /** The robot's camera names, shown while no stream reaches the dashboard. */
  slots: string[];
  selected: string | null;
  onSelect: (key: string) => void;
  noSource: string;
  className?: string;
}) {
  const current = streams.find((s) => s.key === selected) ?? streams[0] ?? null;
  return (
    <Panel title="Additional Cameras" icon="cameras" className={`cam-thumbs ${className}`}>
      <div className="cam-thumbs__row">
        {streams.length > 0
          ? streams.map((s) => <CameraThumb key={s.key} stream={s} active={s.key === current?.key} onSelect={() => onSelect(s.key)} />)
          : slots.map((slot) => (
              <div key={slot} className="cam-thumb cam-thumb--empty" title={noSource}>
                <span className="cam-thumb__label">{slot}</span>
                <span className="cam-thumb__frame">
                  <Icon name="camera_off" size={22} strokeWidth={1.4} />
                  <span className="cam-thumb__state tone-neutral">{TEXT.NO_SOURCE.badge}</span>
                </span>
              </div>
            ))}
      </div>
    </Panel>
  );
}
