import type { ReactNode } from "react";
import { Link } from "react-router-dom";
import { ErrorBoundary } from "./ErrorBoundary";
import { Icon, type IconName } from "./Icon";

interface PanelProps {
  title: string;
  /** Optional glyph before the title. */
  icon?: IconName;
  /** Right side of the header (badges, age indicators...). */
  meta?: ReactNode;
  /** Optional "View all →" style link in the header. */
  link?: { to: string; label: string };
  /** When set, content is dimmed and a banner explains why it is not live. */
  frozen?: string | null;
  className?: string;
  bodyClassName?: string;
  children: ReactNode;
}

/** Card with a header. Each panel isolates its own render errors. */
export function Panel({ title, icon, meta, link, frozen, className = "", bodyClassName = "", children }: PanelProps) {
  return (
    <section className={`panel ${frozen ? "panel--frozen" : ""} ${className}`} aria-label={title}>
      <header className="panel__header">
        <h2 className="panel__title">
          {icon && <Icon name={icon} size={17} />}
          {title}
        </h2>
        <div className="panel__meta">
          {meta}
          {link && (
            <Link className="panel__link" to={link.to}>
              {link.label} <Icon name="arrow_right" size={14} />
            </Link>
          )}
        </div>
      </header>
      {frozen && (
        <div className="panel__frozen" role="status">
          {frozen}
        </div>
      )}
      <div className={`panel__body ${bodyClassName}`}>
        <ErrorBoundary scope={title}>{children}</ErrorBoundary>
      </div>
    </section>
  );
}
