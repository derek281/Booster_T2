import { useCallback, useEffect, useState } from "react";

/** Below this width the sidebar collapses to icons unless the user chose otherwise. */
export const AUTO_COLLAPSE_QUERY = "(max-width: 1099px)";
const KEY = "dashboard.sidebar.collapsed";

function storedChoice(): boolean | null {
  try {
    const stored = localStorage.getItem(KEY);
    return stored === null ? null : stored === "1";
  } catch {
    return null; // storage unavailable
  }
}

function narrowViewport(): boolean {
  return typeof window !== "undefined" && !!window.matchMedia?.(AUTO_COLLAPSE_QUERY).matches;
}

/**
 * Sidebar collapse state. Follows the viewport width until the user toggles
 * it; the toggle is then remembered in this browser.
 */
export function useSidebarCollapsed(): [collapsed: boolean, toggle: () => void] {
  const [choice, setChoice] = useState<boolean | null>(storedChoice);
  const [narrow, setNarrow] = useState(narrowViewport);

  useEffect(() => {
    const query = typeof window !== "undefined" ? window.matchMedia?.(AUTO_COLLAPSE_QUERY) : undefined;
    if (!query) return;
    const onChange = (e: MediaQueryListEvent) => setNarrow(e.matches);
    query.addEventListener("change", onChange);
    return () => query.removeEventListener("change", onChange);
  }, []);

  const collapsed = choice ?? narrow;
  const toggle = useCallback(() => {
    const next = !collapsed;
    setChoice(next);
    try {
      localStorage.setItem(KEY, next ? "1" : "0");
    } catch {
      /* storage unavailable: the choice lasts for this page only */
    }
  }, [collapsed]);

  return [collapsed, toggle];
}
