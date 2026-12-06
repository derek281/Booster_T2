import type { ReactNode } from "react";

interface EmptyStateProps {
  title: string;
  description?: ReactNode;
  tone?: "neutral" | "error" | "warn";
}

export function EmptyState({ title, description, tone = "neutral" }: EmptyStateProps) {
  return (
    <div className={`empty tone-${tone}`}>
      <p className="empty__title">{title}</p>
      {description && <div className="empty__description">{description}</div>}
    </div>
  );
}
