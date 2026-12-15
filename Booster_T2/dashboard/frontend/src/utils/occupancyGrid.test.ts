import { describe, expect, it } from "vitest";
import type { OccupancyGrid } from "@/types/mapping";
import { gridFromResponse, gridToRgba, isFreeAt, knownBounds, parseColor, scaleStep, unionBounds, type MapPalette } from "./occupancyGrid";

const PALETTE: MapPalette = { free: [10, 20, 30, 255], occupied: [250, 240, 230, 255], unknown: [0, 0, 0, 0] };

/** 3 x 2 cells, row 0 at the origin: [free, occupied, unknown] / [50 %, unknown, free]. */
const GRID: OccupancyGrid = { width: 3, height: 2, resolution: 0.5, originX: -1, originY: 2, cells: new Uint8Array([0, 100, 255, 50, 255, 0]) };

const pixel = (rgba: Uint8ClampedArray, i: number) => [...rgba.slice(i * 4, i * 4 + 4)];

describe("occupancy grid drawing", () => {
  it("draws the grid's top row first, with the map colours", () => {
    const rgba = gridToRgba(GRID, PALETTE);
    expect(rgba).toHaveLength(3 * 2 * 4);
    // image row 0 = grid row 1 (y up in the map, down in the image)
    expect(pixel(rgba, 0)).toEqual([130, 130, 130, 255]); // 50 %: halfway between free and occupied
    expect(pixel(rgba, 1)).toEqual([0, 0, 0, 0]);
    expect(pixel(rgba, 2)).toEqual([10, 20, 30, 255]);
    expect(pixel(rgba, 3)).toEqual([10, 20, 30, 255]);
    expect(pixel(rgba, 4)).toEqual([250, 240, 230, 255]);
    expect(pixel(rgba, 5)).toEqual([0, 0, 0, 0]);
  });

  it("reads the colour tokens", () => {
    expect(parseColor("#33486b")).toEqual([0x33, 0x48, 0x6b, 255]);
    expect(parseColor(" #fff ")).toEqual([255, 255, 255, 255]);
    expect(parseColor("#0b132280")).toEqual([0x0b, 0x13, 0x22, 0x80]);
    expect(parseColor("rgba(255, 255, 255, 0.5)")).toEqual([255, 255, 255, 128]);
    expect(parseColor("rgb(1 2 3)")).toEqual([1, 2, 3, 255]);
    expect(parseColor("transparent")).toEqual([0, 0, 0, 0]);
    expect(parseColor("var(--x)")).toBeNull();
    expect(parseColor("#12345")).toBeNull();
  });
});

describe("occupancy grid responses", () => {
  const headers = (h: Record<string, string>) => new Headers({ "X-Map-Width": "3", "X-Map-Height": "2", "X-Map-Resolution": "0.050000", "X-Map-Origin-X": "-6.2", "X-Map-Origin-Y": "-4", ...h });

  it("takes the size and origin from the headers", () => {
    const grid = gridFromResponse(headers({}), new Uint8Array([0, 1, 2, 3, 4, 5]).buffer);
    expect(grid).toMatchObject({ width: 3, height: 2, resolution: 0.05, originX: -6.2, originY: -4 });
    expect([...grid!.cells]).toEqual([0, 1, 2, 3, 4, 5]);
  });

  it("refuses cells that do not match the headers", () => {
    expect(gridFromResponse(headers({}), new ArrayBuffer(5))).toBeNull();
    expect(gridFromResponse(headers({ "X-Map-Resolution": "0" }), new ArrayBuffer(6))).toBeNull();
    expect(gridFromResponse(headers({ "X-Map-Width": "1.5" }), new ArrayBuffer(6))).toBeNull();
    expect(gridFromResponse(new Headers(), new ArrayBuffer(0))).toBeNull();
  });
});

describe("map view", () => {
  it("fits the known cells, not the unknown margin", () => {
    expect(knownBounds(GRID)).toEqual({ minX: -1, maxX: 0.5, minY: 2, maxY: 3 });
    const margin: OccupancyGrid = { ...GRID, cells: new Uint8Array([255, 255, 255, 255, 0, 255]) };
    expect(knownBounds(margin)).toEqual({ minX: -0.5, maxX: 0, minY: 2.5, maxY: 3 });
    expect(knownBounds({ ...GRID, cells: new Uint8Array(6).fill(255) })).toBeNull();
  });

  it("grows the view with the trajectory and the robot", () => {
    expect(unionBounds([knownBounds(GRID)], [[4, -1]])).toEqual({ minX: -1, maxX: 4, minY: -1, maxY: 3 });
    expect(unionBounds([null], [])).toBeNull();
  });

  it("picks round scale-bar lengths", () => {
    expect([2, 8, 16, 40, 100, 800].map(scaleStep)).toEqual([0.5, 1, 2, 5, 20, 100]);
  });
});

describe("navigation target cells", () => {
  it("uses the map origin, resolution and upward y axis to identify free cells", () => {
    expect(isFreeAt(GRID, -0.75, 2.25)).toBe(true);
    expect(isFreeAt(GRID, 0.25, 2.75)).toBe(true);
    for (const [x, y] of [[-0.25, 2.25], [0.25, 2.25], [-0.75, 2.75], [-1.01, 2], [0.5, 2], [0, 3], [NaN, 2]] as const) {
      expect(isFreeAt(GRID, x, y)).toBe(false);
    }
  });
});
