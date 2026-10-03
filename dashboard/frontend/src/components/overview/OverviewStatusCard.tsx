import { useId, type ReactNode } from "react";
import { Icon, type IconName } from "@/components/Icon";
import { StatusBadge } from "@/components/StatusBadge";
import type { Tone } from "@/utils/status";

interface OverviewStatusCardProps {
  title: string;
  icon: IconName;
  /** State string; colour comes from toneFor() unless `tone` is given. */
  state: string;
  /** Text shown in the badge (defaults to the humanized state). */
  label?: string;
  tone?: Tone;
  detail: ReactNode;
  /** Secondary line: age, timestamp, counts. */
  meta?: ReactNode;
  /** When the shown status is not current: the badge says STALE and why. */
  stale?: string | null;
}

/** One high-level status card on the Overview (Stage 12): state + detail + age. */
export function OverviewStatusCard({ title, icon, state, label, tone, detail, meta, stale }: OverviewStatusCardProps) {
  const id = useId();
  return (
    <section className={`ov-card ${stale ? "ov-card--stale" : ""}`} aria-labelledby={id}>
      <header className="ov-card__head">
        <span className="ov-card__icon" aria-hidden>
          <Icon name={icon} size={18} />
        </span>
        <h3 className="ov-card__title" id={id}>
          {title}
        </h3>
      </header>
      <StatusBadge
        state={stale ? "STALE" : state}
        tone={stale ? undefined : tone}
        label={stale ? "STALE" : (label ?? state.replace(/_/g, " ")).toUpperCase()}
        variant="solid"
        size="sm"
        title={stale ?? undefined}
      />
      <p className="ov-card__detail">{detail}</p>
      {(meta || stale) && <p className="ov-card__meta">{stale ? `${stale}. Last known: ${label ?? state.replace(/_/g, " ").toLowerCase()}` : meta}</p>}
    </section>
  );
}
