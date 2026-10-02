import { stateLabel, toneFor, type Tone } from "@/utils/status";

interface StatePillProps {
  label: string;
  state: string;
  tone?: Tone;
  detail?: string;
}

/** Top bar "label over solid pill" item (App State / Execution / ...). */
export function StatePill({ label, state, tone, detail }: StatePillProps) {
  const t = tone ?? toneFor(state);
  return (
    <div className="state-pill" title={detail ? `${label}: ${detail}` : label}>
      <span className="state-pill__label">{label}</span>
      <span className={`badge badge--solid badge--md tone-${t}`}>{stateLabel(state)}</span>
    </div>
  );
}
