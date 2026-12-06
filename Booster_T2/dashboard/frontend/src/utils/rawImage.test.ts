import { describe, expect, it } from "vitest";
import { isDepthEncoding, rawLayoutFromHeaders, rawToRgba } from "./rawImage";

function u16(values: number[], step: number, width: number): ArrayBuffer {
  const height = values.length / width;
  const buf = new ArrayBuffer(step * height);
  const view = new DataView(buf);
  values.forEach((v, i) => view.setUint16(Math.floor(i / width) * step + (i % width) * 2, v, true));
  return buf;
}

describe("rawToRgba", () => {
  it("draws depth near = bright, far = dark, no data = black, and reports the range", () => {
    // 1 m, 3 m, no data, 2 m (16UC1, millimetres)
    const img = rawToRgba(u16([1000, 3000, 0, 2000], 8, 4), { width: 4, height: 1, encoding: "16uc1", step: 8, bigEndian: false });
    const grey = [0, 1, 2, 3].map((i) => img.rgba[i * 4]!);
    expect(grey[0]).toBe(255);
    expect(grey[1]).toBe(55);
    expect(grey[2]).toBe(0);
    expect(grey[0]! > grey[3]! && grey[3]! > grey[1]!).toBe(true);
    expect(img.depthRangeM).toEqual([1, 3]);
  });

  it("skips row padding", () => {
    // 2x2 depth, step 6 (2 bytes of padding per row)
    const img = rawToRgba(u16([500, 500, 1500, 1500], 6, 2), { width: 2, height: 2, encoding: "16UC1", step: 6, bigEndian: false });
    expect(img.depthRangeM).toEqual([0.5, 1.5]);
    expect(img.rgba[0]).toBe(255);
    expect(img.rgba[8]).toBe(55);
  });

  it("keeps colour channel order for rgb8 and bgr8", () => {
    const red = new Uint8Array([255, 0, 0]).buffer;
    expect(Array.from(rawToRgba(red, { width: 1, height: 1, encoding: "rgb8", step: 3, bigEndian: false }).rgba)).toEqual([255, 0, 0, 255]);
    const blueAsBgr = new Uint8Array([255, 0, 0]).buffer;
    expect(Array.from(rawToRgba(blueAsBgr, { width: 1, height: 1, encoding: "bgr8", step: 3, bigEndian: false }).rgba)).toEqual([0, 0, 255, 255]);
  });

  it("rejects unknown encodings and short data", () => {
    expect(() => rawToRgba(new ArrayBuffer(12), { width: 2, height: 2, encoding: "8uc3", step: 6, bigEndian: false })).toThrow("unsupported");
    expect(() => rawToRgba(new ArrayBuffer(2), { width: 2, height: 2, encoding: "mono8", step: 2, bigEndian: false })).toThrow("too short");
  });
});

describe("rawLayoutFromHeaders", () => {
  it("reads the frame headers", () => {
    const h = new Headers({ "x-image-width": "640", "x-image-height": "480", "x-image-step": "1280", "x-image-encoding": "16UC1", "x-image-big-endian": "0" });
    expect(rawLayoutFromHeaders(h)).toEqual({ width: 640, height: 480, step: 1280, encoding: "16uc1", bigEndian: false });
    expect(rawLayoutFromHeaders(new Headers())).toBeNull();
    expect(isDepthEncoding("32FC1")).toBe(true);
  });
});
