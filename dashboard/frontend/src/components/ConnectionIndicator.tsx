import { titleLabel, toneFor, type Tone } from "@/utils/status";
import { Icon, type IconName } from "./Icon";

interface ConnectionIndicatorProps {
  label: string;
  icon: IconName;
  state: string;
  detail?: string;
  tone?: Tone;
}

/** Top bar link item: icon, label and "● State". */
export function ConnectionIndicator({ label, icon, state, detail, tone }: ConnectionIndicatorProps) {
  const t = tone ?? toneFor(state);
  return (
    <div className={`conn tone-${t}`} title={detail ? `${label}: ${detail}` : label}>
      <span className="conn__icon">
        <Icon name={icon} size={24} strokeWidth={1.6} />
      </span>
      <span className="conn__text">
        <span className="conn__label">{label}</span>
        <span className="conn__value">
          <span className="conn__dot" aria-hidden />
          {titleLabel(state)}
        </span>
      </span>
    </div>
  );
}
