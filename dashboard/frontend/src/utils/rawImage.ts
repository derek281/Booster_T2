/**
 * Draws a relayed sensor_msgs/Image (Teleop camera panels): the backend sends
 * the robot's pixel bytes unchanged and this converts them to RGBA for a
 * canvas. Depth (16UC1 mm, 32FC1 m) becomes a greyscale preview: near =
 * bright, far = dark, no data = black.
 */

export interface RawImageLayout {
  width: number;
  height: number;
  /** Lower-case ROS encoding, e.g. "rgb8", "16uc1". */
  encoding: string;
  /** Bytes per row (may include padding). */
  step: number;
  bigEndian: boolean;
}

export interface RgbaImage {
  width: number;
  height: number;
  rgba: Uint8ClampedArray<ArrayBuffer>;
  /** Depth only: nearest / farthest valid depth, metres; null when no pixel has depth. */
  depthRangeM: [number, number] | null;
}

const DEPTH_ENCODINGS = new Set(["16uc1", "mono16", "32fc1"]);

export function isDepthEncoding(encoding: string): boolean {
  return DEPTH_ENCODINGS.has(encoding.toLowerCase());
}

/** Header values of `GET .../cameras/{key}/frame` for a RAW frame; null when absent or invalid. */
export function rawLayoutFromHeaders(headers: Headers): RawImageLayout | null {
  const width = Number(headers.get("x-image-width"));
  const height = Number(headers.get("x-image-height"));
  const step = Number(headers.get("x-image-step"));
  const encoding = (headers.get("x-image-encoding") ?? "").toLowerCase();
  if (!(width > 0 && height > 0 && step > 0 && encoding)) return null;
  return { width, height, step, encoding, bigEndian: headers.get("x-image-big-endian") === "1" };
}

export function rawToRgba(data: ArrayBuffer, layout: RawImageLayout): RgbaImage {
  const { width, height, step, bigEndian } = layout;
  const encoding = layout.encoding.toLowerCase();
  if (data.byteLength < step * height) throw new Error(`image data too short for ${width}x${height}`);
  const bytes = new Uint8Array(data);
  const view = new DataView(data);
  const rgba = new Uint8ClampedArray(width * height * 4);

  if (isDepthEncoding(encoding)) {
    // Depth in metres; 0 / non-finite = no data.
    const metres = new Float32Array(width * height);
    const float = encoding === "32fc1";
    let lo = Infinity;
    let hi = -Infinity;
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const at = y * step + x * (float ? 4 : 2);
        const raw = float ? view.getFloat32(at, !bigEndian) : view.getUint16(at, !bigEndian) * 0.001;
        const m = Number.isFinite(raw) && raw > 0 ? raw : 0;
        metres[y * width + x] = m;
        if (m > 0) {
          if (m < lo) lo = m;
          if (m > hi) hi = m;
        }
      }
    }
    const span = Math.max(hi - lo, 1e-6);
    for (let i = 0; i < metres.length; i++) {
      const m = metres[i]!;
      const v = m > 0 ? 255 - (200 * (m - lo)) / span : 0;
      rgba[i * 4] = rgba[i * 4 + 1] = rgba[i * 4 + 2] = v;
      rgba[i * 4 + 3] = 255;
    }
    return { width, height, rgba, depthRangeM: hi >= lo ? [lo, hi] : null };
  }

  const channels: Record<string, number> = { rgb8: 3, bgr8: 3, rgba8: 4, bgra8: 4, mono8: 1, "8uc1": 1 };
  const n = channels[encoding];
  if (n === undefined) throw new Error(`unsupported image encoding ${layout.encoding}`);
  const bgr = encoding.startsWith("bgr");
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const at = y * step + x * n;
      const o = (y * width + x) * 4;
      if (n === 1) {
        rgba[o] = rgba[o + 1] = rgba[o + 2] = bytes[at]!;
      } else {
        rgba[o] = bytes[at + (bgr ? 2 : 0)]!;
        rgba[o + 1] = bytes[at + 1]!;
        rgba[o + 2] = bytes[at + (bgr ? 0 : 2)]!;
      }
      rgba[o + 3] = 255;
    }
  }
  return { width, height, rgba, depthRangeM: null };
}
