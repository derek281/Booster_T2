import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";

/** Camera slot states. Only NO_SOURCE occurs today: no stream is integrated (Perception stage). */
export type CameraState = "LIVE" | "LOADING" | "STALE" | "OFFLINE" | "UNAVAILABLE" | "NO_SOURCE";

const TEXT: Record<CameraState, { badge: string; frame: string; hint: string }> = {
  LIVE: { badge: "LIVE", frame: "", hint: "" },
  LOADING: { badge: "LOADING", frame: "Connecting to the camera stream…", hint: "" },
  STALE: { badge: "STALE", frame: "Camera image is old", hint: "Showing the last frame" },
  OFFLINE: { badge: "OFFLINE", frame: "Camera offline", hint: "The robot is not reachable" },
  UNAVAILABLE: { badge: "UNAVAILABLE", frame: "Camera unavailable", hint: "" },
  NO_SOURCE: { badge: "NO SOURCE", frame: "No camera stream in the dashboard yet", hint: "Planned with the Perception module" },
};

/**
 * Camera view slot. It never shows a fake feed: with no stream it says so.
 * When a stream exists, this component takes its URL and state.
 */
export function CameraPanel({ title, className = "", state = "NO_SOURCE" }: { title: string; className?: string; state?: CameraState }) {
  const text = TEXT[state];
  return (
    <Panel title={title} meta={<StatusBadge state={state === "NO_SOURCE" ? "NOT_CONFIGURED" : state} label={text.badge} size="sm" />} className={`cam ${className}`}>
      <div className="cam__frame" role="img" aria-label={`${title}: ${text.frame}`}>
        <span className="cam__badge cam__badge--off">
          <span className="cam__dot" aria-hidden /> {text.badge}
        </span>
        <div className="cam__empty">
          <Icon name="camera_off" size={34} strokeWidth={1.4} />
          <span>{text.frame}</span>
          {text.hint && <span className="cam__hint">{text.hint}</span>}
        </div>
      </div>
    </Panel>
  );
}
