export const EMPTY = "—";

export function formatNumber(value: number | null | undefined, digits = 3): string {
  if (value === null || value === undefined || !Number.isFinite(value)) return EMPTY;
  const fixed = value.toFixed(digits);
  // Avoid "-0.000".
  return /^-0\.?0*$/.test(fixed) ? fixed.slice(1) : value >= 0 ? `+${fixed}` : fixed;
}

/** Plain fixed-point number without a "+" sign; never shows "-0.00". */
export function fixed(value: number | null | undefined, digits = 2): string {
  if (value === null || value === undefined || !Number.isFinite(value)) return EMPTY;
  const out = value.toFixed(digits);
  return /^-0\.?0*$/.test(out) ? out.slice(1) : out;
}

export function formatAge(ms: number | null | undefined): string {
  if (ms === null || ms === undefined || !Number.isFinite(ms)) return EMPTY;
  if (ms < 1000) return `${Math.round(ms)} ms`;
  if (ms < 60_000) return `${(ms / 1000).toFixed(1)} s`;
  if (ms < 3_600_000) return `${Math.floor(ms / 60_000)} m ${Math.floor((ms % 60_000) / 1000)} s`;
  return `${Math.floor(ms / 3_600_000)} h ${Math.floor((ms % 3_600_000) / 60_000)} m`;
}

export function formatDuration(seconds: number | null | undefined): string {
  if (seconds === null || seconds === undefined || !Number.isFinite(seconds)) return EMPTY;
  const s = Math.floor(seconds);
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = s % 60;
  const pad = (n: number) => String(n).padStart(2, "0");
  return `${pad(h)}:${pad(m)}:${pad(sec)}`;
}

export function formatClock(date: Date): string {
  return date.toLocaleTimeString(undefined, { hour12: false });
}

export function formatTimestamp(epochMs: number | null | undefined): string {
  if (epochMs === null || epochMs === undefined) return EMPTY;
  const d = new Date(epochMs);
  const ms = String(d.getMilliseconds()).padStart(3, "0");
  return `${d.toLocaleTimeString(undefined, { hour12: false })}.${ms}`;
}

export function formatBool(
  value: boolean | null | undefined,
  yes = "YES",
  no = "NO",
): string {
  if (value === null || value === undefined) return EMPTY;
  return value ? yes : no;
}

export function formatDegrees(radians: number | null | undefined, digits = 1): string {
  if (radians === null || radians === undefined || !Number.isFinite(radians)) return EMPTY;
  return `${((radians * 180) / Math.PI).toFixed(digits)}°`;
}
