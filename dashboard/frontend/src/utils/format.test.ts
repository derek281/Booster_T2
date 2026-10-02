import { describe, expect, it } from "vitest";
import { backoffDelay, BACKOFF_MAX_MS } from "./backoff";
import { EMPTY, formatAge, formatDuration, formatNumber } from "./format";

describe("formatNumber", () => {
  it("signs values and never prints -0", () => {
    expect(formatNumber(0.08)).toBe("+0.080");
    expect(formatNumber(-0.15)).toBe("-0.150");
    expect(formatNumber(-0.0001)).toBe("0.000");
  });
  it("renders missing or non-finite as empty", () => {
    expect(formatNumber(null)).toBe(EMPTY);
    expect(formatNumber(Number.NaN)).toBe(EMPTY);
  });
});

describe("formatAge / formatDuration", () => {
  it("formats", () => {
    expect(formatAge(120)).toBe("120 ms");
    expect(formatAge(3200)).toBe("3.2 s");
    expect(formatDuration(3725)).toBe("01:02:05");
    expect(formatDuration(null)).toBe(EMPTY);
  });
});

describe("backoffDelay", () => {
  it("grows exponentially and caps", () => {
    const mid = () => 0.5; // no jitter
    expect(backoffDelay(1, mid)).toBe(1000);
    expect(backoffDelay(2, mid)).toBe(2000);
    expect(backoffDelay(4, mid)).toBe(8000);
    expect(backoffDelay(10, mid)).toBe(BACKOFF_MAX_MS);
    expect(backoffDelay(10, () => 1)).toBeLessThanOrEqual(BACKOFF_MAX_MS);
  });
  it("never retries in a tight loop", () => {
    expect(backoffDelay(1, () => 0)).toBeGreaterThanOrEqual(800);
  });
});
