import type { DataAge } from "@/hooks/useLiveView";
import { formatAge } from "@/utils/format";

/** Compact freshness tag: "● 120 ms", "STALE 3.2 s", "NO DATA". */
export function DataAgeIndicator({ age, label }: { age: DataAge; label?: string }) {
  if (!age.received) {
    return (
      <span className="age tone-neutral" title="No message received on this source yet">
        {label && <span className="age__label">{label}</span>}NO DATA
      </span>
    );
  }
  const tone = age.stale ? "tone-stale" : "tone-ok";
  return (
    <span className={`age ${tone}`} title={age.stale ? "Data is older than its stale threshold" : "Live data"}>
      {label && <span className="age__label">{label}</span>}
      {age.stale ? "STALE " : <span className="age__dot" aria-hidden />}
      <span className="mono">{formatAge(age.ageMs)}</span>
    </span>
  );
}
