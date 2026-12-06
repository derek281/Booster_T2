/**
 * Stage 02 design-system guard (docs/stage02_design_system.md).
 * Reads the stylesheets as text, so it catches undefined variables, theme
 * drift and raw colours before they reach a page.
 */
import { readdirSync, readFileSync } from "node:fs";
import { join, relative } from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import { toneFor, type Tone } from "@/utils/status";

// Vitest stubs CSS imports, so read the files from disk.
const SRC = fileURLToPath(new URL("..", import.meta.url));

function read(ext: string): Record<string, string> {
  const files = readdirSync(SRC, { recursive: true, encoding: "utf8" }).filter((f) => f.endsWith(ext));
  return Object.fromEntries(files.map((f) => [relative(SRC, join(SRC, f)), readFileSync(join(SRC, f), "utf8")]));
}

const css = read(".css");
const tsx = read(".tsx");
const tokens = css[join("styles", "tokens.css")] ?? "";

function block(selector: string): string {
  const start = tokens.indexOf(selector);
  expect(start, `${selector} block`).toBeGreaterThanOrEqual(0);
  return tokens.slice(start, tokens.indexOf("}", start));
}

const names = (text: string) => new Set([...text.matchAll(/(--[\w-]+)\s*:/g)].map((m) => m[1] ?? ""));

describe("design tokens", () => {
  it("defines every CSS variable that a stylesheet or component uses", () => {
    const defined = new Set<string>();
    for (const text of Object.values(css)) names(text).forEach((n) => defined.add(n));
    // Variables a component sets inline, e.g. style={{ ["--series" as string]: color }}.
    for (const text of Object.values(tsx)) {
      for (const m of text.matchAll(/["'](--[\w-]+)["']/g)) if (m[1]) defined.add(m[1]);
    }
    const missing: string[] = [];
    for (const [file, text] of [...Object.entries(css), ...Object.entries(tsx)]) {
      for (const m of text.matchAll(/var\((--[\w-]+)/g)) {
        if (m[1] && !defined.has(m[1])) missing.push(`${file}: ${m[1]}`);
      }
    }
    expect(missing).toEqual([]);
  });

  it("gives the dark and light themes the same set of tokens", () => {
    expect([...names(block('[data-theme="light"]'))].sort()).toEqual([...names(block('[data-theme="dark"]'))].sort());
  });

  it("keeps raw colours and variable fallbacks inside tokens.css only", () => {
    const offenders: string[] = [];
    for (const [file, text] of Object.entries(css)) {
      if (file === join("styles", "tokens.css")) continue;
      const body = text.replace(/\/\*[\s\S]*?\*\//g, "");
      for (const m of body.matchAll(/#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|var\(--[\w-]+\s*,/g)) offenders.push(`${file}: ${m[0]}`);
    }
    expect(offenders).toEqual([]);
  });

  it("has a .tone-* class for every tone", () => {
    const tones: Tone[] = ["ok", "info", "warn", "error", "stale", "mock", "dryrun", "active", "neutral", "pending"];
    for (const tone of tones) expect(tokens).toContain(`.tone-${tone} {`);
  });

  it("maps every --state-* token to the same tone as toneFor()", () => {
    const states = [...tokens.matchAll(/--state-([\w-]+):\s*var\(--tone-(\w+)\)/g)];
    expect(states.length).toBeGreaterThanOrEqual(13);
    for (const [, state = "", tone] of states) {
      const key = state.toUpperCase().replace(/-/g, "_");
      expect(`${key} -> ${toneFor(key)}`).toBe(`${key} -> ${tone}`);
    }
  });
});
