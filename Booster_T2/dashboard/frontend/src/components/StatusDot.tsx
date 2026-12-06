import { titleLabel, toneFor, type Tone } from "@/utils/status";

interface StatusDotProps {
  state: string | null | undefined;
  tone?: Tone;
  /** Override the displayed text (defaults to a title-cased state). */
  label?: string;
  title?: string;
  strong?: boolean;
}

/** Coloured dot + status text ("● Connected"). */
export function StatusDot({ state, tone, label, title, strong }: StatusDotProps) {
  const t = tone ?? toneFor(state);
  return (
    <span className={`sdot tone-${t} ${strong ? "sdot--strong" : ""}`} title={title}>
      <span className="sdot__dot" aria-hidden />
      <span className="sdot__text">{label ?? titleLabel(state)}</span>
    </span>
  );
}
