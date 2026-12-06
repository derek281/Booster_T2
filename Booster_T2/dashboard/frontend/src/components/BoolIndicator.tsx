import type { Tone } from "@/utils/status";
import { StatusDot } from "./StatusDot";

interface BoolIndicatorProps {
  label: string;
  value: boolean | null | undefined;
  trueText?: string;
  falseText?: string;
  trueTone?: Tone;
  falseTone?: Tone;
  stale?: boolean;
  hint?: string;
  /** Secondary line under the value, e.g. "(120 ms)". */
  sub?: string;
}

/** Label + "● VALUE" row; null renders N/A, stale renders STALE. */
export function BoolIndicator({
  label,
  value,
  trueText = "YES",
  falseText = "NO",
  trueTone = "ok",
  falseTone = "neutral",
  stale,
  hint,
  sub,
}: BoolIndicatorProps) {
  let dot;
  if (value === null || value === undefined) dot = <StatusDot state="UNAVAILABLE" />;
  else if (stale) dot = <StatusDot state="STALE" label="STALE" />;
  else dot = <StatusDot state={null} tone={value ? trueTone : falseTone} label={value ? trueText : falseText} strong />;
  return (
    <div className="flag" title={hint}>
      <span className="flag__label">{label}</span>
      <span className="flag__value">
        {dot}
        {sub && <span className="flag__sub mono">{sub}</span>}
      </span>
    </div>
  );
}
