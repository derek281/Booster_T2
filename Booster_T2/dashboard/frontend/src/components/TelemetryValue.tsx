import type { ReactNode } from "react";
import { Icon, type IconName } from "./Icon";

interface TelemetryValueProps {
  label: string;
  /** null/undefined renders as an N/A pill, never as a fake value. */
  value: ReactNode | null | undefined;
  icon?: IconName;
  unit?: string;
  hint?: string;
  stale?: boolean;
  mono?: boolean;
}

/** One icon/label/value row in a key-value list. */
export function TelemetryValue({ label, value, icon, unit, hint, stale, mono = false }: TelemetryValueProps) {
  const missing = value === null || value === undefined || value === "";
  return (
    <div className={`tv ${stale ? "tv--stale" : ""}`} title={hint}>
      {icon && (
        <span className="tv__icon">
          <Icon name={icon} size={17} />
        </span>
      )}
      <span className="tv__label">{label}</span>
      <span className={`tv__value ${mono ? "mono" : ""}`}>
        {missing ? (
          <span className="badge badge--solid badge--sm tone-neutral" title={hint ?? "Not published yet"}>
            N/A
          </span>
        ) : (
          <>
            {value}
            {unit && <span className="tv__unit">{unit}</span>}
          </>
        )}
      </span>
    </div>
  );
}
