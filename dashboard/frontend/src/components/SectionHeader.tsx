import type { ReactNode } from "react";

export function SectionHeader({ title, meta }: { title: string; meta?: ReactNode }) {
  return (
    <div className="section-header">
      <h3 className="section-header__title">{title}</h3>
      {meta && <div className="section-header__meta">{meta}</div>}
    </div>
  );
}
