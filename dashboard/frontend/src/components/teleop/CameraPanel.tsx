import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";

/**
 * Camera view slot. No camera stream is integrated yet, so this renders an
 * explicit NO SIGNAL state instead of an image; it never shows a fake feed.
 * When a stream exists, this component takes its URL and status.
 */
export function CameraPanel({ title, className = "" }: { title: string; className?: string }) {
  return (
    <Panel title={title} meta={<StatusBadge state="NOT_CONFIGURED" size="sm" />} className={`cam ${className}`}>
      <div className="cam__frame" role="img" aria-label={`${title}: no signal`}>
        <span className="cam__badge cam__badge--off">
          <span className="cam__dot" aria-hidden /> NO SIGNAL
        </span>
        <span className="cam__meta mono">— × — · — FPS</span>
        <div className="cam__empty">
          <Icon name="camera_off" size={34} strokeWidth={1.4} />
          <span>Camera stream not integrated yet</span>
          <span className="cam__hint">Planned with the Perception module</span>
        </div>
      </div>
    </Panel>
  );
}
