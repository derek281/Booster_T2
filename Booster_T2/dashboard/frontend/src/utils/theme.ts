/**
 * Dashboard colour theme (browser preference only, stored per browser).
 * tokens.css swaps the palette on <html data-theme="light">.
 */
export type Theme = "dark" | "light";

const KEY = "booster-dashboard.theme";
export const DEFAULT_THEME: Theme = "dark";

export function loadTheme(): Theme {
  try {
    const v = localStorage.getItem(KEY);
    return v === "light" || v === "dark" ? v : DEFAULT_THEME;
  } catch {
    return DEFAULT_THEME;
  }
}

export function applyTheme(theme: Theme): void {
  if (typeof document === "undefined") return;
  document.documentElement.dataset.theme = theme;
  try {
    localStorage.setItem(KEY, theme);
  } catch {
    /* storage unavailable: the theme still applies for this page */
  }
}
