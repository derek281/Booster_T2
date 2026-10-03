import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { StatusBadge } from "@/components/StatusBadge";
import { EMPTY } from "@/utils/format";

const NO_STREAM = "Camera stream not integrated yet";

/** Camera slot without a stream (Manipulation). Never shows a fake feed; image transport is Stage 40. */
export function CameraSlotPanel({ title, className }: { title: string; className?: string }) {
  return (
    <Panel title={title} className={`navcam ${className ?? ""}`} meta={<StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" />}>
      <div className="navcam__frame" role="img" aria-label={`${title}: no signal`}>
        <span className="cam__badge cam__badge--off">
          <span className="cam__dot" aria-hidden /> NO SIGNAL
        </span>
        <span className="cam__meta mono">
          {EMPTY} × {EMPTY} · {EMPTY} FPS
        </span>
        <div className="scam__empty">
          <Icon name="camera_off" size={32} strokeWidth={1.4} />
          <span>{NO_STREAM}</span>
        </div>
      </div>
    </Panel>
  );
}
