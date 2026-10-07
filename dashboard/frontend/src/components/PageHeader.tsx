import type { ReactNode } from "react";

interface PageHeaderProps {
  title: string;
  /** Optional glyph before the title. */
  icon?: ReactNode;
  subtitle?: ReactNode;
  /** Badges beside the title (mode, MOCK, dry run...). */
  badges?: ReactNode;
  /** Page tools and actions, right-aligned; wraps below the title on narrow screens. */
  actions?: ReactNode;
  /** Subtitle under the title row instead of beside it (long subtitles). */
  stacked?: boolean;
  /** Page hook for page-specific header rules, e.g. "teleop__header". */
  className?: string;
  /** Page hook for page-specific tool rules, e.g. "sensors__tools". */
  actionsClassName?: string;
}

/** The page title area: every page starts with this (Stage 03). */
export function PageHeader({ title, icon, subtitle, badges, actions, stacked, className, actionsClassName }: PageHeaderProps) {
  const classes = ["page-header", stacked && "page-header--stacked", className].filter(Boolean).join(" ");
  return (
    <header className={classes}>
      <div className="page-header__heading">
        <div className="page-header__title-row">
          <h1 className={icon ? "page-header__title page-header__title--icon" : "page-header__title"}>
            {icon}
            {title}
          </h1>
          {badges && <div className="page-header__badges">{badges}</div>}
        </div>
        {subtitle && <p className="page-header__subtitle">{subtitle}</p>}
      </div>
      {actions && <div className={["page-header__actions", actionsClassName].filter(Boolean).join(" ")}>{actions}</div>}
    </header>
  );
}
