import { stateLabel, toneFor, type Tone } from "@/utils/status";

interface StatusBadgeProps {
  state: string | null | undefined;
  /** Override the tone derived from `state`. */
  tone?: Tone;
  /** Override the displayed text (defaults to the humanized state). */
  label?: string;
  /** solid = filled pill (state pills), soft = tinted outline (tags). */
  variant?: "solid" | "soft";
  size?: "sm" | "md";
  title?: string;
}

export function StatusBadge({ state, tone, label, variant = "soft", size = "md", title }: StatusBadgeProps) {
  const t = tone ?? toneFor(state);
  return (
    <span className={`badge badge--${variant} badge--${size} tone-${t}`} title={title}>
      {label ?? stateLabel(state)}
    </span>
  );
}
