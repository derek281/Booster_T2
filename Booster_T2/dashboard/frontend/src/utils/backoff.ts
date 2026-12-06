/** Exponential reconnect delay with jitter: 1 s, 2 s, 4 s ... capped at 15 s. */
export const BACKOFF_BASE_MS = 1000;
export const BACKOFF_MAX_MS = 15000;

export function backoffDelay(attempt: number, random: () => number = Math.random): number {
  const exp = Math.min(BACKOFF_MAX_MS, BACKOFF_BASE_MS * 2 ** Math.max(0, attempt - 1));
  // +/-20% jitter so several open tabs do not reconnect in lockstep.
  const jitter = 0.8 + 0.4 * random();
  return Math.round(Math.min(BACKOFF_MAX_MS, exp * jitter));
}
