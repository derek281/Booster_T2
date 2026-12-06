import { useEffect, useRef, useState } from "react";
import { fetchMapGrid } from "@/services/apiClient";
import type { OccupancyGrid } from "@/types/mapping";
import { gridFromResponse, gridToRgba, parseColor, type MapPalette, type Rgba } from "@/utils/occupancyGrid";
import { useActiveRobotId } from "./useRobotIdentity";

export interface OccupancyGridView {
  grid: OccupancyGrid | null;
  /** The grid drawn as a PNG data URL (browser only). */
  image: string | null;
  error: string | null;
}

const FALLBACK: Rgba = [0, 0, 0, 0];

/** The map colours from the design tokens (--map-free, --map-occupied, --map-unknown). */
function palette(): MapPalette {
  const style = getComputedStyle(document.documentElement);
  const token = (name: string) => parseColor(style.getPropertyValue(name)) ?? FALLBACK;
  return { free: token("--map-free"), occupied: token("--map-occupied"), unknown: token("--map-unknown") };
}

function draw(grid: OccupancyGrid): string | null {
  const canvas = document.createElement("canvas");
  canvas.width = grid.width;
  canvas.height = grid.height;
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  ctx.putImageData(new ImageData(gridToRgba(grid, palette()), grid.width, grid.height), 0, 0);
  return canvas.toDataURL("image/png");
}

/**
 * The grid at `url` (a mapping status `grid.url`, or a saved map's `grid_url`), fetched when the
 * URL changes. The previous grid stays until the new one arrives; a grid of another robot
 * (X-Robot-Id) is never shown.
 */
export function useOccupancyGrid(url: string | null): OccupancyGridView {
  const activeId = useActiveRobotId();
  const [view, setView] = useState<OccupancyGridView>({ grid: null, image: null, error: null });
  const latest = useRef(url);
  latest.current = url;

  useEffect(() => {
    setView({ grid: null, image: null, error: null });
  }, [activeId]);

  useEffect(() => {
    if (!url) {
      setView({ grid: null, image: null, error: null });
      return;
    }
    let cancelled = false;
    fetchMapGrid(url)
      .then((found) => {
        if (cancelled || latest.current !== url) return;
        if (!found) return setView((v) => ({ ...v, error: "The map is not available" }));
        if (found.headers.get("X-Robot-Id") !== activeId) return;
        const grid = gridFromResponse(found.headers, found.data);
        if (!grid) return setView((v) => ({ ...v, error: "The map data is malformed" }));
        setView({ grid, image: draw(grid), error: null });
      })
      .catch(() => {
        if (!cancelled) setView((v) => ({ ...v, error: "Backend unreachable" }));
      });
    return () => {
      cancelled = true;
    };
  }, [url, activeId]);

  return view;
}
