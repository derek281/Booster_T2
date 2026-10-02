import type { ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { StatusBadge } from "@/components/StatusBadge";
import { StatusDot } from "@/components/StatusDot";
import { EMPTY } from "@/utils/format";
import { NO_PIPELINE, NO_STREAM, SDK_VISION_NOTE } from "./perceptionStatus";

function Card({ title, icon, className = "", badge, children }: { title: string; icon: IconName; className?: string; badge?: ReactNode; children: ReactNode }) {
  return (
    <section className={`panel pcard ${className}`} aria-label={title}>
      <header className="pcard__header">
        <Icon name={icon} size={20} />
        <h2 className="pcard__title">{title}</h2>
      </header>
      {badge && <div className="pcard__badge">{badge}</div>}
      <div className="pcard__body">{children}</div>
    </section>
  );
}

const notIntegrated = <StatusBadge state="NOT_CONFIGURED" label="NOT INTEGRATED" size="sm" />;

function Rows({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="prows">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  );
}

const na = (title = NO_STREAM) => <StatusDot state={null} tone="neutral" label="N/A" title={title} />;

/** Stream properties of one camera. Unknown until a stream exists. */
export function CameraStatusPanel({ title, className, depth = false }: { title: string; className?: string; depth?: boolean }) {
  return (
    <Card title={title} icon="camera" className={className} badge={<StatusDot state={null} tone="neutral" label="NO SIGNAL" strong />}>
      <Rows
        rows={[
          ["Resolution", EMPTY],
          ["Frame Rate", EMPTY],
          ["Latency", EMPTY],
          ...(depth ? ([["Depth Range", EMPTY]] as [string, string][]) : []),
          ["Stream Format", EMPTY],
          ["Status", na()],
        ]}
      />
    </Card>
  );
}

const STAGES = ["YOLO Detection", "Face Recognition", "Pose Estimation", "Merging & Render"];

/** Pipeline stages from the mockup; none exists yet. */
export function PipelineStatusPanel({ className }: { className?: string }) {
  return (
    <Card title="Perception Pipeline Status" icon="pipeline" className={className} badge={notIntegrated}>
      <Rows
        rows={[
          ...STAGES.map((s): [string, ReactNode] => [
            s,
            <span key={s} className="prows__pair">
              {na(NO_PIPELINE)}
              <span className="mono muted">{EMPTY}</span>
            </span>,
          ]),
          ["Total Latency", EMPTY],
        ]}
      />
      <p className="pcard__note muted">{SDK_VISION_NOTE}</p>
    </Card>
  );
}

interface DetectorPanelProps {
  title: string;
  icon: IconName;
  unit: string;
  className?: string;
}

/** One detector (objects / faces / poses): counts and confidence stay empty. */
export function DetectorPanel({ title, icon, unit, className }: DetectorPanelProps) {
  return (
    <section className={`panel pdet ${className ?? ""}`} aria-label={title}>
      <header className="pdet__header">
        <Icon name={icon} size={30} strokeWidth={1.5} />
        <div>
          <h2 className="pcard__title">{title}</h2>
          <p>
            <strong className="pdet__count">{EMPTY}</strong> <span className="muted">{unit}</span>
          </p>
        </div>
      </header>
      <p className="pdet__empty muted">No results: {NO_PIPELINE.toLowerCase()}.</p>
      <div className="pdet__conf">
        <span>Avg Confidence</span>
        <span className="mono">{EMPTY}</span>
      </div>
      <span className="bar" aria-hidden>
        <span className="bar__fill" style={{ width: 0 }} />
      </span>
    </section>
  );
}

/** Obstacle counts by zone; no depth pipeline yet. */
export function ObstacleDetectionPanel({ className }: { className?: string }) {
  return (
    <Card title="Obstacle Detection" icon="obstacle" className={className} badge={notIntegrated}>
      <Rows
        rows={[
          ["Detected Obstacles", EMPTY],
          ["In Warning Zone", EMPTY],
          ["In Caution Zone", EMPTY],
          ["Safe", EMPTY],
          ["Closest Distance", EMPTY],
          ["Status", na(NO_PIPELINE)],
        ]}
      />
    </Card>
  );
}

/** Obstacle list; empty until a depth pipeline exists. */
export function DetectedObstaclesPanel({ className }: { className?: string }) {
  return (
    <Card title="Detected Obstacles" icon="list" className={className}>
      <div className="table-wrap">
        <table className="data-table data-table--dense">
          <thead>
            <tr>
              <th>ID</th>
              <th>Type</th>
              <th>Distance (m)</th>
              <th>Zone</th>
              <th>Size (m)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td colSpan={5} className="pobs__empty muted">
                No obstacles: {NO_PIPELINE.toLowerCase()}.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </Card>
  );
}
