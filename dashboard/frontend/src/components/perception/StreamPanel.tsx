import type { ReactNode } from "react";
import { Icon } from "@/components/Icon";
import { StatusDot } from "@/components/StatusDot";
import { EMPTY } from "@/utils/format";
import { NO_STREAM } from "./perceptionStatus";

interface StreamPanelProps {
  title: string;
  subtitle: string;
  className?: string;
  /** Overlay layers the operator has enabled (listed on the frame). */
  layers: string[];
  /** Controls drawn over the frame (e.g. the depth view selector). */
  overlay?: ReactNode;
}

/**
 * Camera stream with perception overlays. No stream is integrated, so the
 * frame is an explicit NO SIGNAL placeholder; enabled layers are listed as
 * "waiting" rather than drawn, so nothing looks like a real detection.
 */
export function StreamPanel({ title, subtitle, className = "", layers, overlay }: StreamPanelProps) {
  return (
    <section className={`panel pstream ${className}`} aria-label={title}>
      <header className="pstream__header">
        <h2 className="panel__title">{title}</h2>
        <span className="pstream__meta mono" title="Unknown until a stream is integrated">
          {EMPTY} × {EMPTY} | {EMPTY} FPS | {EMPTY} ms
        </span>
      </header>
      <div className="pstream__sub">
        <StatusDot state={null} tone="neutral" label="NO SIGNAL" strong />
        <span className="muted">{subtitle}</span>
      </div>
      <div className="pstream__frame" role="img" aria-label={`${title}: no signal`}>
        <div className="pstream__empty">
          <Icon name="camera_off" size={40} strokeWidth={1.3} />
          <strong>{NO_STREAM}</strong>
          {layers.length > 0 ? (
            <span>Overlays waiting for data: {layers.join(", ")}</span>
          ) : (
            <span>All overlays hidden</span>
          )}
        </div>
        {overlay}
      </div>
    </section>
  );
}
