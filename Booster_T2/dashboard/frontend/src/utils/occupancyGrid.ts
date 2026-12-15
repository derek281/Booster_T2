/**
 * Occupancy grids (Navigation page): cells from the backend's grid routes, drawn as an image.
 * Cells are one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 1-99 the
 * occupancy probability, 255 unknown.
 */
import type { OccupancyGrid } from "@/types/mapping";

export type Rgba = readonly [number, number, number, number];

export interface MapPalette {
  free: Rgba;
  occupied: Rgba;
  unknown: Rgba;
}

export const UNKNOWN = 255;

const mix = (a: Rgba, b: Rgba, t: number): Rgba => [0, 1, 2, 3].map((i) => Math.round(a[i]! + (b[i]! - a[i]!) * t)) as unknown as Rgba;

/** RGBA pixels for an ImageData of the grid: image row 0 is the grid's last (top) row. */
export function gridToRgba(grid: OccupancyGrid, palette: MapPalette): Uint8ClampedArray<ArrayBuffer> {
  const { width, height, cells } = grid;
  const lut = new Uint8ClampedArray(256 * 4);
  for (let v = 0; v < 256; v++) {
    const color = v > 100 ? palette.unknown : v === 0 ? palette.free : v === 100 ? palette.occupied : mix(palette.free, palette.occupied, v / 100);
    lut.set(color, v * 4);
  }
  const out = new Uint8ClampedArray(width * height * 4);
  for (let row = 0; row < height; row++) {
    const src = (height - 1 - row) * width;
    let dst = row * width * 4;
    for (let col = 0; col < width; col++, dst += 4) {
      const at = cells[src + col]! * 4;
      out[dst] = lut[at]!;
      out[dst + 1] = lut[at + 1]!;
      out[dst + 2] = lut[at + 2]!;
      out[dst + 3] = lut[at + 3]!;
    }
  }
  return out;
}

/** A CSS colour value (#rgb, #rrggbb, #rrggbbaa, rgb(), rgba(), transparent) as RGBA 0-255. */
export function parseColor(text: string): Rgba | null {
  const value = text.trim().toLowerCase();
  if (value === "transparent") return [0, 0, 0, 0];
  const hex = /^#([0-9a-f]{3,8})$/.exec(value)?.[1];
  if (hex && [3, 6, 8].includes(hex.length)) {
    const full = hex.length === 3 ? [...hex].map((c) => c + c).join("") : hex;
    const n = (i: number) => parseInt(full.slice(i, i + 2), 16);
    return [n(0), n(2), n(4), full.length === 8 ? n(6) : 255];
  }
  const fn = /^rgba?\(([^)]+)\)$/.exec(value)?.[1];
  if (fn) {
    const parts = fn.split(/[\s,/]+/).filter(Boolean).map(Number);
    if (parts.length >= 3 && parts.every((p) => Number.isFinite(p))) {
      const alpha = parts.length > 3 ? Math.round(Math.min(1, Math.max(0, parts[3]!)) * 255) : 255;
      return [parts[0]!, parts[1]!, parts[2]!, alpha];
    }
  }
  return null;
}

/** The grid in a grid route's response (cells + X-Map-* headers), or null when they disagree. */
export function gridFromResponse(headers: Headers, data: ArrayBuffer): OccupancyGrid | null {
  const num = (name: string) => Number(headers.get(name));
  const grid: OccupancyGrid = {
    width: num("X-Map-Width"),
    height: num("X-Map-Height"),
    resolution: num("X-Map-Resolution"),
    originX: num("X-Map-Origin-X"),
    originY: num("X-Map-Origin-Y"),
    cells: new Uint8Array(data),
  };
  const valid =
    Number.isInteger(grid.width) &&
    Number.isInteger(grid.height) &&
    grid.width > 0 &&
    grid.height > 0 &&
    grid.resolution > 0 &&
    Number.isFinite(grid.originX) &&
    Number.isFinite(grid.originY) &&
    grid.cells.length === grid.width * grid.height;
  return valid ? grid : null;
}

export interface Bounds {
  minX: number;
  minY: number;
  maxX: number;
  maxY: number;
}

/** World bounds (metres) of the cells that are known (free or occupied); null for an all-unknown grid. */
export function knownBounds(grid: OccupancyGrid): Bounds | null {
  let [minCol, maxCol, minRow, maxRow] = [Infinity, -Infinity, Infinity, -Infinity];
  for (let row = 0; row < grid.height; row++) {
    const base = row * grid.width;
    for (let col = 0; col < grid.width; col++) {
      if (grid.cells[base + col] !== UNKNOWN) {
        if (col < minCol) minCol = col;
        if (col > maxCol) maxCol = col;
        if (row < minRow) minRow = row;
        if (row > maxRow) maxRow = row;
      }
    }
  }
  if (minCol === Infinity) return null;
  const r = grid.resolution;
  return { minX: grid.originX + minCol * r, maxX: grid.originX + (maxCol + 1) * r, minY: grid.originY + minRow * r, maxY: grid.originY + (maxRow + 1) * r };
}

/** The union of bounds and points (null entries ignored). */
export function unionBounds(bounds: (Bounds | null)[], points: (readonly [number, number])[]): Bounds | null {
  let out: Bounds | null = null;
  const grow = (b: Bounds) => {
    out = out ? { minX: Math.min(out.minX, b.minX), minY: Math.min(out.minY, b.minY), maxX: Math.max(out.maxX, b.maxX), maxY: Math.max(out.maxY, b.maxY) } : { ...b };
  };
  for (const b of bounds) if (b) grow(b);
  for (const [x, y] of points) grow({ minX: x, minY: y, maxX: x, maxY: y });
  return out;
}

/** A round length (1, 2, 5 × 10ⁿ m) for a scale bar about an eighth of `span` metres wide. */
export function scaleStep(span: number): number {
  const target = span / 8;
  const pow = 10 ** Math.floor(Math.log10(target));
  return [1, 2, 5, 10].map((m) => m * pow).find((s) => s >= target) ?? 10 * pow;
}

/** Whether a world point lands in an observed free occupancy cell. */
export function isFreeAt(grid: OccupancyGrid, x: number, y: number): boolean {
  if (!Number.isFinite(x) || !Number.isFinite(y)) return false;
  const col = Math.floor((x - grid.originX) / grid.resolution);
  const row = Math.floor((y - grid.originY) / grid.resolution);
  return col >= 0 && col < grid.width && row >= 0 && row < grid.height
    && grid.cells[row * grid.width + col] === 0;
}
