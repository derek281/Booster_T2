import { useEffect, useRef } from "react";
import { fetchCameraFrame } from "@/services/apiClient";
import { rawLayoutFromHeaders, rawToRgba } from "@/utils/rawImage";

/** Raw frames are fetched at most this often (the backend keeps at most 15 per second). */
const POLL_MS = 100;

/**
 * Draws a RAW camera stream (depth or raw colour) on a canvas: polls the
 * latest frame while mounted (every `intervalMs`) and redraws only when its sequence number
 * changes. `onDepthRange` reports the nearest / farthest depth of the drawn
 * frame (depth streams only).
 */
export function RawImageCanvas({
  url,
  className = "",
  intervalMs = POLL_MS,
  onDepthRange,
  onError,
}: {
  url: string;
  className?: string;
  /** Poll period; thumbnails read less often than the main view. */
  intervalMs?: number;
  onDepthRange?: (range: [number, number] | null) => void;
  onError?: (error: string | null) => void;
}) {
  const canvas = useRef<HTMLCanvasElement>(null);
  const callbacks = useRef({ onDepthRange, onError });
  callbacks.current = { onDepthRange, onError };

  useEffect(() => {
    let stopped = false;
    let lastSeq: string | null = null;
    let timer: ReturnType<typeof setTimeout> | undefined;

    const tick = async () => {
      try {
        const frame = await fetchCameraFrame(url);
        if (stopped) return;
        if (frame) {
          const seq = frame.headers.get("x-frame-seq");
          const layout = rawLayoutFromHeaders(frame.headers);
          if (seq !== lastSeq && layout && canvas.current) {
            const image = rawToRgba(frame.data, layout);
            const el = canvas.current;
            if (el.width !== image.width || el.height !== image.height) {
              el.width = image.width;
              el.height = image.height;
            }
            el.getContext("2d")?.putImageData(new ImageData(image.rgba, image.width, image.height), 0, 0);
            lastSeq = seq;
            callbacks.current.onDepthRange?.(image.depthRangeM);
          }
          callbacks.current.onError?.(null);
        }
      } catch (err) {
        if (!stopped) callbacks.current.onError?.(err instanceof Error ? err.message : String(err));
      }
      if (!stopped) timer = setTimeout(() => void tick(), intervalMs);
    };
    void tick();
    return () => {
      stopped = true;
      if (timer) clearTimeout(timer);
    };
  }, [url, intervalMs]);

  return <canvas ref={canvas} className={className} />;
}
