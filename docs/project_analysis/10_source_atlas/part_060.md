# Source atlas · Part 60

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_059.md) · [Next part](part_061.md)

<a id="f-483c77df613367"></a>

#### 10.637 Booster_T2/dashboard/frontend/src/styles/tokens.css

- Package and format — · css · browser / Node.js build. 281 lines.
- Role tokens — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Design tokens: the only place raw colours, shadows and scale values live.
    3   * Dark navy control-station theme is the default; [data-theme="light"] on
    4   * <html> swaps the palette. Status colours are shared by every component via
    5   * .tone-* classes (mapped from state strings in utils/status.ts).
    6   * Reference and usage rules: docs/stage02_design_system.md.
    7   */
    8  :root,
    9  [data-theme="dark"] {
   10    color-scheme: dark;
   11  
   12    --bg-app: #0a1120;
   13    --bg-sidebar: #0c1424;
   14    --bg-topbar: #0c1424;
   15    --bg-panel: #0f1828;
   16    --bg-panel-raised: #142036;
   17    --bg-inset: #131e32;
   18    --bg-hover: #17243b;
   19    --border: #1d2a42;
   20    --border-strong: #2a3a57;
   21  
   22    --text: #d5deec;
   23    --text-strong: #f4f7fc;
   24    --text-muted: #8d9ab0;
   25    --text-faint: #5f6d85;
   26  
   27    --accent: #2f7bf5;
   28    --accent-strong: #3d86ff;
   29    --on-accent: #ffffff;
   30  
   31    --tone-ok: #22c55e;
   32    --tone-info: #3d86ff;
   33    --tone-warn: #f5b400;
   34    --tone-error: #f04444;
   35    --tone-stale: #c99a4a;
   36    --tone-mock: #c26bd6;
   37    --tone-dryrun: #f5c518;
   38    --tone-active: #ff7b2e;
   39    --tone-neutral: #7c879a;
   40    --tone-pending: #8b93ff;
   41  
   42    /* Solid pill fills (top bar / state pills) and their text colour. */
   43    --pill-ok: #16a34a;
   44    --pill-info: #2f7bf5;
   45    --pill-warn: #f5b400;
   46    --pill-error: #dc2626;
   47    --pill-stale: #8a6a35;
   48    --pill-mock: #9b4fb0;
   49    --pill-dryrun: #f5c518;
   50    --pill-active: #ff7b2e;
   51    --pill-neutral: #2a3549;
   52    --pill-pending: #5b5fd6;
   53    --pill-text-dark: #10151f;
   54    --pill-text-light: #f4f7fc;
   55  
   56    /* Live telemetry series (validated: dark surface #0f1828, all pairs). */
   57    --series-vx: #199e70;
   58    --series-vy: #3987e5;
   59    --series-vyaw: #d95926;
   60    --chart-grid: #1d2a42;
   61    --chart-axis: #5f6d85;
   62  
   63    --shadow-panel: 0 1px 0 rgba(255, 255, 255, 0.02) inset, 0 6px 18px rgba(0, 0, 0, 0.18);
   64    --shadow-popover: 0 6px 16px rgba(0, 0, 0, 0.3);
   65    --shadow-raised: 0 12px 32px rgba(0, 0, 0, 0.34);
   66  
   67    /* Surface finish: ambient page light, panel sheen, frosted top bar. */
   68    --bg-ambient-1: rgba(47, 123, 245, 0.16);
   69    --bg-ambient-2: rgba(25, 195, 177, 0.09);
   70    --bg-ambient-3: rgba(139, 92, 246, 0.10);
   71    --panel-sheen: rgba(255, 255, 255, 0.035);
   72    --topbar-glass: rgba(10, 17, 32, 0.72);
   73    --panel-glass: rgba(15, 24, 40, 0.72);
   74    --sidebar-glass: rgba(12, 20, 36, 0.70);
   75    --glass-edge: rgba(255, 255, 255, 0.07);
   76    --border-subtle: #18243a;
   77    --accent-glow: rgba(61, 134, 255, 0.34);
   78  
   79    /* Robot identity accents, assigned by registry order (never by robot name). */
   80    --robot-accent-1: #3d86ff;
   81    --robot-accent-2: #19c3b1;
   82    --robot-accent-3: #f472b6;
   83  }
   84  
   85  [data-theme="light"] {
   86    color-scheme: light;
   87  
   88    --bg-app: #eef2f7;
   89    --bg-sidebar: #ffffff;
   90    --bg-topbar: #ffffff;
   91    --bg-panel: #ffffff;
   92    --bg-panel-raised: #f5f7fb;
   93    --bg-inset: #f4f6fa;
   94    --bg-hover: #e9eef6;
   95    --border: #dbe2ec;
   96    --border-strong: #c4cfdd;
   97  
   98    --text: #253041;
   99    --text-strong: #0f1722;
  100    --text-muted: #5b6778;
  101    --text-faint: #8a95a5;
  102  
  103    --accent: #1f6fe5;
  104    --accent-strong: #155bc4;
  105    --on-accent: #ffffff;
  106  
  107    --tone-ok: #15803d;
  108    --tone-info: #1f6fe5;
  109    --tone-warn: #a16207;
  110    --tone-error: #c81e1e;
  111    --tone-stale: #8a6a2f;
  112    --tone-mock: #9333a8;
  113    --tone-dryrun: #a16207;
  114    --tone-active: #c2410c;
  115    --tone-neutral: #646d78; /* ≥ 4.5:1 on panel, inset and page */
  116    --tone-pending: #4f46e5;
  117  
  118    --pill-ok: #16a34a;
  119    --pill-info: #1f6fe5;
  120    --pill-warn: #f5b400;
  121    --pill-error: #dc2626;
  122    --pill-stale: #b08a4a;
  123    --pill-mock: #9b4fb0;
  124    --pill-dryrun: #f5c518;
  125    --pill-active: #ea580c;
  126    --pill-neutral: #e3e8f0;
  127    --pill-pending: #4f46e5;
  128    --pill-text-dark: #10151f;
  129    --pill-text-light: #ffffff;
  130  
  131    /* Light steps of the same hues (aqua < 3:1: charts carry visible labels). */
  132    --series-vx: #1baf7a;
  133    --series-vy: #2a78d6;
  134    --series-vyaw: #eb6834;
  135    --chart-grid: #e3e8f0;
  136    --chart-axis: #8a95a5;
  137  
  138    --shadow-panel: 0 1px 2px rgba(15, 23, 34, 0.06);
  139    --shadow-popover: 0 6px 16px rgba(15, 23, 34, 0.14);
  140    --shadow-raised: 0 10px 26px rgba(15, 23, 34, 0.12);
  141  
  142    --bg-ambient-1: rgba(31, 111, 229, 0.12);
  143    --bg-ambient-2: rgba(13, 148, 136, 0.08);
  144    --bg-ambient-3: rgba(124, 58, 237, 0.07);
  145    --panel-sheen: rgba(255, 255, 255, 0.6);
  146    --topbar-glass: rgba(255, 255, 255, 0.72);
  147    --panel-glass: rgba(255, 255, 255, 0.74);
  148    --sidebar-glass: rgba(255, 255, 255, 0.70);
  149    --glass-edge: rgba(255, 255, 255, 0.9);
  150    --border-subtle: #e4e9f1;
  151    --accent-glow: rgba(31, 111, 229, 0.26);
  152  
  153    --robot-accent-1: #1f6fe5;
  154    --robot-accent-2: #0d9488;
  155    --robot-accent-3: #db2777;
  156  }
  157  
  158  :root {
  159    --font-ui: "Inter Variable", "Inter", "Segoe UI", system-ui, -apple-system, Roboto, "Ubuntu", sans-serif;
  160    --font-mono: "JetBrains Mono Variable", "JetBrains Mono", ui-monospace, "SFMono-Regular", "Cascadia Mono", "Ubuntu Mono", Menlo, Consolas, monospace;
  161  
  162    --sidebar-width: 216px;
  163    --sidebar-collapsed: 64px;
  164    --topbar-height: 64px;
  165  
  166    --space-1: 4px;
  167    --space-2: 8px;
  168    --space-3: 12px;
  169    --space-4: 16px;
  170    --space-5: 20px;
  171    --space-6: 24px;
  172    --space-7: 32px;
  173  
  174    --radius-sm: 6px;
  175    --radius-md: 10px;
  176    --radius: 12px;
  177    --radius-lg: 18px;
  178    --radius-pill: 999px;
  179  
  180    --fs-2xs: 10.5px;
  181    --fs-xs: 11px;
  182    --fs-sm: 12.5px;
  183    --fs-md: 13.5px;
  184    --fs-lg: 16px;
  185    --fs-value: 22px; /* large numeric readouts */
  186    --fs-xl: 26px;
  187  
  188    --fw-regular: 400;
  189    --fw-medium: 600;
  190    --fw-bold: 700;
  191    --lh-tight: 1.1;
  192    --lh: 1.4;
  193  
  194    /* Interaction */
  195    --ease: cubic-bezier(0.2, 0.7, 0.2, 1);
  196    --dur-fast: 140ms;
  197    --dur: 220ms;
  198    --accent-hover: var(--accent-strong);
  199    --focus-ring: var(--accent);
  200    --focus-ring-width: 2px;
  201    --opacity-disabled: 0.5;
  202    --text-disabled: var(--text-faint);
  203  
  204    /* Overlays on camera / image / map areas (dark in both themes). */
  205    --scrim: rgba(8, 12, 20, 0.75);
  206    --scrim-strong: rgba(4, 8, 16, 0.85);
  207    --on-scrim: #e6ecf5;
  208    --framing-line: rgba(255, 255, 255, 0.45); /* camera framing grid */
  209    --mask-opaque: #000; /* mask-image stop: fully shown */
  210    /* Perception overlays: one colour per class / track, drawn on camera images (both themes). */
  211    --viz-1: #b44dff;
  212    --viz-2: #2f8bff;
  213    --viz-3: #ff3b3b;
  214    --viz-4: #ffd60a;
  215    --viz-5: #3ddc4b;
  216    --viz-6: #22d3ee;
  217    --viz-7: #ff4fd8;
  218    --viz-8: #ff9f1c;
  219    --viz-label-text: #0a0f18;
  220    --viz-zone-caution: rgba(255, 59, 59, 0.22);
  221    --viz-zone-slow: rgba(255, 214, 10, 0.14);
  222    /* Occupancy maps (Navigation): drawn on a dark area in both themes. */
  223    --map-bg: #0b1322;
  224    --map-free: #33486b;
  225    --map-occupied: #f2f6fc;
  226    --map-unknown: transparent;
  227    --map-grid-line: rgba(255, 255, 255, 0.07);
  228    --map-axis: rgba(255, 255, 255, 0.22);
  229    --map-path: #3ddc4b;
  230    --map-start: #ffd60a;
  231    --map-robot: #2f8bff;
  232    --map-robot-edge: #ffffff;
  233  
  234    /* Semantic feedback colours (aliases of the tone palette). */
  235    --success: var(--tone-ok);
  236    --warning: var(--tone-warn);
  237    --error: var(--tone-error);
  238    --info: var(--tone-info);
  239  
  240    /*
  241     * Robot / system state colours (Stage 01 sections 9 and 11). Components
  242     * get these through toneFor(); styles/designTokens.test.ts checks they
  243     * agree. OFFLINE is muted grey, distinct from ERROR (red); the text label
  244     * always names the state.
  245     */
  246    --state-connected: var(--tone-ok);
  247    --state-connecting: var(--tone-info);
  248    --state-reconnecting: var(--tone-warn);
  249    --state-degraded: var(--tone-warn);
  250    --state-stale: var(--tone-stale);
  251    --state-offline: var(--tone-neutral);
  252    --state-error: var(--tone-error);
  253    --state-available: var(--tone-ok);
  254    --state-dry-run: var(--tone-dryrun);
  255    --state-unavailable: var(--tone-neutral);
  256    --state-unsupported: var(--tone-neutral);
  257    --state-integration-pending: var(--tone-pending);
  258    --state-test-later: var(--tone-info);
  259  }
  260  
  261  /*
  262   * Active robot accent (identity only: the top-bar robot area, the selected
  263   * sidebar entry, page titles). The shell sets data-robot-accent from the
  264   * robot's position in the registry, so no robot is named here.
  265   */
  266  :root,
  267  [data-robot-accent="1"] { --robot-accent: var(--robot-accent-1); }
  268  [data-robot-accent="2"] { --robot-accent: var(--robot-accent-2); }
  269  [data-robot-accent="3"] { --robot-accent: var(--robot-accent-3); }
  270  
  271  /* Tone helpers: set --tone (text/dot colour) and --pill (solid fill). */
  272  .tone-ok { --tone: var(--tone-ok); --pill: var(--pill-ok); --pill-text: var(--pill-text-light); }
  273  .tone-info { --tone: var(--tone-info); --pill: var(--pill-info); --pill-text: var(--pill-text-light); }
  274  .tone-warn { --tone: var(--tone-warn); --pill: var(--pill-warn); --pill-text: var(--pill-text-dark); }
  275  .tone-error { --tone: var(--tone-error); --pill: var(--pill-error); --pill-text: var(--pill-text-light); }
  276  .tone-stale { --tone: var(--tone-stale); --pill: var(--pill-stale); --pill-text: var(--pill-text-light); }
  277  .tone-mock { --tone: var(--tone-mock); --pill: var(--pill-mock); --pill-text: var(--pill-text-light); }
  278  .tone-dryrun { --tone: var(--tone-dryrun); --pill: var(--pill-dryrun); --pill-text: var(--pill-text-dark); }
  279  .tone-active { --tone: var(--tone-active); --pill: var(--pill-active); --pill-text: var(--pill-text-dark); }
  280  .tone-neutral { --tone: var(--tone-neutral); --pill: var(--pill-neutral); --pill-text: var(--text); }
  281  .tone-pending { --tone: var(--tone-pending); --pill: var(--pill-pending); --pill-text: var(--pill-text-light); }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Design tokens: the only place raw colours, shadows and scale values live. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Dark navy control-station theme is the default; [data-theme="light"] on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * &lt;html&gt; swaps the palette. Status colours are shared by every component via | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * .tone-* classes (mapped from state strings in utils/status.ts). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * Reference and usage rules: docs/stage02_design_system.md. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | :root, | Statement / continuation | Contributes :root, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | [data-theme="dark"] { | Statement / continuation | Contributes [data-theme="dark"] { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | color-scheme: dark; | Statement / continuation | Contributes color-scheme: dark; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | --bg-app: #0a1120; | Statement / continuation | Contributes --bg-app: #0a1120; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | --bg-sidebar: #0c1424; | Statement / continuation | Contributes --bg-sidebar: #0c1424; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | --bg-topbar: #0c1424; | Statement / continuation | Contributes --bg-topbar: #0c1424; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | --bg-panel: #0f1828; | Statement / continuation | Contributes --bg-panel: #0f1828; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | --bg-panel-raised: #142036; | Statement / continuation | Contributes --bg-panel-raised: #142036; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | --bg-inset: #131e32; | Statement / continuation | Contributes --bg-inset: #131e32; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | --bg-hover: #17243b; | Statement / continuation | Contributes --bg-hover: #17243b; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | --border: #1d2a42; | Statement / continuation | Contributes --border: #1d2a42; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | --border-strong: #2a3a57; | Statement / continuation | Contributes --border-strong: #2a3a57; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | --text: #d5deec; | Statement / continuation | Contributes --text: #d5deec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | --text-strong: #f4f7fc; | Statement / continuation | Contributes --text-strong: #f4f7fc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | --text-muted: #8d9ab0; | Statement / continuation | Contributes --text-muted: #8d9ab0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | --text-faint: #5f6d85; | Statement / continuation | Contributes --text-faint: #5f6d85; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | --accent: #2f7bf5; | Statement / continuation | Contributes --accent: #2f7bf5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | --accent-strong: #3d86ff; | Statement / continuation | Contributes --accent-strong: #3d86ff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | --on-accent: #ffffff; | Statement / continuation | Contributes --on-accent: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | --tone-ok: #22c55e; | Statement / continuation | Contributes --tone-ok: #22c55e; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | --tone-info: #3d86ff; | Statement / continuation | Contributes --tone-info: #3d86ff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | --tone-warn: #f5b400; | Statement / continuation | Contributes --tone-warn: #f5b400; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | --tone-error: #f04444; | Statement / continuation | Contributes --tone-error: #f04444; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | --tone-stale: #c99a4a; | Statement / continuation | Contributes --tone-stale: #c99a4a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | --tone-mock: #c26bd6; | Statement / continuation | Contributes --tone-mock: #c26bd6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | --tone-dryrun: #f5c518; | Statement / continuation | Contributes --tone-dryrun: #f5c518; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | --tone-active: #ff7b2e; | Statement / continuation | Contributes --tone-active: #ff7b2e; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | --tone-neutral: #7c879a; | Statement / continuation | Contributes --tone-neutral: #7c879a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | --tone-pending: #8b93ff; | Statement / continuation | Contributes --tone-pending: #8b93ff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | /* Solid pill fills (top bar / state pills) and their text colour. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | --pill-ok: #16a34a; | Statement / continuation | Contributes --pill-ok: #16a34a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | --pill-info: #2f7bf5; | Statement / continuation | Contributes --pill-info: #2f7bf5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | --pill-warn: #f5b400; | Statement / continuation | Contributes --pill-warn: #f5b400; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | --pill-error: #dc2626; | Statement / continuation | Contributes --pill-error: #dc2626; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | --pill-stale: #8a6a35; | Statement / continuation | Contributes --pill-stale: #8a6a35; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | --pill-mock: #9b4fb0; | Statement / continuation | Contributes --pill-mock: #9b4fb0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | --pill-dryrun: #f5c518; | Statement / continuation | Contributes --pill-dryrun: #f5c518; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | --pill-active: #ff7b2e; | Statement / continuation | Contributes --pill-active: #ff7b2e; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | --pill-neutral: #2a3549; | Statement / continuation | Contributes --pill-neutral: #2a3549; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | --pill-pending: #5b5fd6; | Statement / continuation | Contributes --pill-pending: #5b5fd6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | --pill-text-dark: #10151f; | Statement / continuation | Contributes --pill-text-dark: #10151f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | --pill-text-light: #f4f7fc; | Statement / continuation | Contributes --pill-text-light: #f4f7fc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | /* Live telemetry series (validated: dark surface #0f1828, all pairs). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | --series-vx: #199e70; | Statement / continuation | Contributes --series-vx: #199e70; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | --series-vy: #3987e5; | Statement / continuation | Contributes --series-vy: #3987e5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | --series-vyaw: #d95926; | Statement / continuation | Contributes --series-vyaw: #d95926; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | --chart-grid: #1d2a42; | Statement / continuation | Contributes --chart-grid: #1d2a42; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | --chart-axis: #5f6d85; | Statement / continuation | Contributes --chart-axis: #5f6d85; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | --shadow-panel: 0 1px 0 rgba(255, 255, 255, 0.02) inset, 0 6px 18px rgba(0, 0, 0, 0.18); | Statement / continuation | Contributes --shadow-panel: 0 1px 0 rgba(255, 255, 255, 0.02) inset, 0 6px 18px rgba(0, 0, 0, 0.18); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | --shadow-popover: 0 6px 16px rgba(0, 0, 0, 0.3); | Statement / continuation | Contributes --shadow-popover: 0 6px 16px rgba(0, 0, 0, 0.3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | --shadow-raised: 0 12px 32px rgba(0, 0, 0, 0.34); | Statement / continuation | Contributes --shadow-raised: 0 12px 32px rgba(0, 0, 0, 0.34); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | /* Surface finish: ambient page light, panel sheen, frosted top bar. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | --bg-ambient-1: rgba(47, 123, 245, 0.16); | Statement / continuation | Contributes --bg-ambient-1: rgba(47, 123, 245, 0.16); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | --bg-ambient-2: rgba(25, 195, 177, 0.09); | Statement / continuation | Contributes --bg-ambient-2: rgba(25, 195, 177, 0.09); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | --bg-ambient-3: rgba(139, 92, 246, 0.10); | Statement / continuation | Contributes --bg-ambient-3: rgba(139, 92, 246, 0.10); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | --panel-sheen: rgba(255, 255, 255, 0.035); | Statement / continuation | Contributes --panel-sheen: rgba(255, 255, 255, 0.035); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | --topbar-glass: rgba(10, 17, 32, 0.72); | Statement / continuation | Contributes --topbar-glass: rgba(10, 17, 32, 0.72); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | --panel-glass: rgba(15, 24, 40, 0.72); | Statement / continuation | Contributes --panel-glass: rgba(15, 24, 40, 0.72); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | --sidebar-glass: rgba(12, 20, 36, 0.70); | Statement / continuation | Contributes --sidebar-glass: rgba(12, 20, 36, 0.70); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | --glass-edge: rgba(255, 255, 255, 0.07); | Statement / continuation | Contributes --glass-edge: rgba(255, 255, 255, 0.07); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | --border-subtle: #18243a; | Statement / continuation | Contributes --border-subtle: #18243a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | --accent-glow: rgba(61, 134, 255, 0.34); | Statement / continuation | Contributes --accent-glow: rgba(61, 134, 255, 0.34); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | /* Robot identity accents, assigned by registry order (never by robot name). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | --robot-accent-1: #3d86ff; | Statement / continuation | Contributes --robot-accent-1: #3d86ff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | --robot-accent-2: #19c3b1; | Statement / continuation | Contributes --robot-accent-2: #19c3b1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | --robot-accent-3: #f472b6; | Statement / continuation | Contributes --robot-accent-3: #f472b6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | [data-theme="light"] { | Statement / continuation | Contributes [data-theme="light"] { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | color-scheme: light; | Statement / continuation | Contributes color-scheme: light; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | --bg-app: #eef2f7; | Statement / continuation | Contributes --bg-app: #eef2f7; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | --bg-sidebar: #ffffff; | Statement / continuation | Contributes --bg-sidebar: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | --bg-topbar: #ffffff; | Statement / continuation | Contributes --bg-topbar: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | --bg-panel: #ffffff; | Statement / continuation | Contributes --bg-panel: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | --bg-panel-raised: #f5f7fb; | Statement / continuation | Contributes --bg-panel-raised: #f5f7fb; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | --bg-inset: #f4f6fa; | Statement / continuation | Contributes --bg-inset: #f4f6fa; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | --bg-hover: #e9eef6; | Statement / continuation | Contributes --bg-hover: #e9eef6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | --border: #dbe2ec; | Statement / continuation | Contributes --border: #dbe2ec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | --border-strong: #c4cfdd; | Statement / continuation | Contributes --border-strong: #c4cfdd; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | --text: #253041; | Statement / continuation | Contributes --text: #253041; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | --text-strong: #0f1722; | Statement / continuation | Contributes --text-strong: #0f1722; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | --text-muted: #5b6778; | Statement / continuation | Contributes --text-muted: #5b6778; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | --text-faint: #8a95a5; | Statement / continuation | Contributes --text-faint: #8a95a5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | --accent: #1f6fe5; | Statement / continuation | Contributes --accent: #1f6fe5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | --accent-strong: #155bc4; | Statement / continuation | Contributes --accent-strong: #155bc4; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | --on-accent: #ffffff; | Statement / continuation | Contributes --on-accent: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | --tone-ok: #15803d; | Statement / continuation | Contributes --tone-ok: #15803d; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | --tone-info: #1f6fe5; | Statement / continuation | Contributes --tone-info: #1f6fe5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | --tone-warn: #a16207; | Statement / continuation | Contributes --tone-warn: #a16207; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | --tone-error: #c81e1e; | Statement / continuation | Contributes --tone-error: #c81e1e; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | --tone-stale: #8a6a2f; | Statement / continuation | Contributes --tone-stale: #8a6a2f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | --tone-mock: #9333a8; | Statement / continuation | Contributes --tone-mock: #9333a8; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | --tone-dryrun: #a16207; | Statement / continuation | Contributes --tone-dryrun: #a16207; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | --tone-active: #c2410c; | Statement / continuation | Contributes --tone-active: #c2410c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | --tone-neutral: #646d78; /* ≥ 4.5:1 on panel, inset and page */ | Statement / continuation | Contributes --tone-neutral: #646d78; /* ≥ 4.5:1 on panel, inset and page */ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | --tone-pending: #4f46e5; | Statement / continuation | Contributes --tone-pending: #4f46e5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | --pill-ok: #16a34a; | Statement / continuation | Contributes --pill-ok: #16a34a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | --pill-info: #1f6fe5; | Statement / continuation | Contributes --pill-info: #1f6fe5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | --pill-warn: #f5b400; | Statement / continuation | Contributes --pill-warn: #f5b400; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | --pill-error: #dc2626; | Statement / continuation | Contributes --pill-error: #dc2626; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | --pill-stale: #b08a4a; | Statement / continuation | Contributes --pill-stale: #b08a4a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | --pill-mock: #9b4fb0; | Statement / continuation | Contributes --pill-mock: #9b4fb0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | --pill-dryrun: #f5c518; | Statement / continuation | Contributes --pill-dryrun: #f5c518; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | --pill-active: #ea580c; | Statement / continuation | Contributes --pill-active: #ea580c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | --pill-neutral: #e3e8f0; | Statement / continuation | Contributes --pill-neutral: #e3e8f0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | --pill-pending: #4f46e5; | Statement / continuation | Contributes --pill-pending: #4f46e5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | --pill-text-dark: #10151f; | Statement / continuation | Contributes --pill-text-dark: #10151f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | --pill-text-light: #ffffff; | Statement / continuation | Contributes --pill-text-light: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | /* Light steps of the same hues (aqua &lt; 3:1: charts carry visible labels). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | --series-vx: #1baf7a; | Statement / continuation | Contributes --series-vx: #1baf7a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | --series-vy: #2a78d6; | Statement / continuation | Contributes --series-vy: #2a78d6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | --series-vyaw: #eb6834; | Statement / continuation | Contributes --series-vyaw: #eb6834; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | --chart-grid: #e3e8f0; | Statement / continuation | Contributes --chart-grid: #e3e8f0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | --chart-axis: #8a95a5; | Statement / continuation | Contributes --chart-axis: #8a95a5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | --shadow-panel: 0 1px 2px rgba(15, 23, 34, 0.06); | Statement / continuation | Contributes --shadow-panel: 0 1px 2px rgba(15, 23, 34, 0.06); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | --shadow-popover: 0 6px 16px rgba(15, 23, 34, 0.14); | Statement / continuation | Contributes --shadow-popover: 0 6px 16px rgba(15, 23, 34, 0.14); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | --shadow-raised: 0 10px 26px rgba(15, 23, 34, 0.12); | Statement / continuation | Contributes --shadow-raised: 0 10px 26px rgba(15, 23, 34, 0.12); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | --bg-ambient-1: rgba(31, 111, 229, 0.12); | Statement / continuation | Contributes --bg-ambient-1: rgba(31, 111, 229, 0.12); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | --bg-ambient-2: rgba(13, 148, 136, 0.08); | Statement / continuation | Contributes --bg-ambient-2: rgba(13, 148, 136, 0.08); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | --bg-ambient-3: rgba(124, 58, 237, 0.07); | Statement / continuation | Contributes --bg-ambient-3: rgba(124, 58, 237, 0.07); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | --panel-sheen: rgba(255, 255, 255, 0.6); | Statement / continuation | Contributes --panel-sheen: rgba(255, 255, 255, 0.6); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | --topbar-glass: rgba(255, 255, 255, 0.72); | Statement / continuation | Contributes --topbar-glass: rgba(255, 255, 255, 0.72); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | --panel-glass: rgba(255, 255, 255, 0.74); | Statement / continuation | Contributes --panel-glass: rgba(255, 255, 255, 0.74); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | --sidebar-glass: rgba(255, 255, 255, 0.70); | Statement / continuation | Contributes --sidebar-glass: rgba(255, 255, 255, 0.70); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | --glass-edge: rgba(255, 255, 255, 0.9); | Statement / continuation | Contributes --glass-edge: rgba(255, 255, 255, 0.9); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | --border-subtle: #e4e9f1; | Statement / continuation | Contributes --border-subtle: #e4e9f1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | --accent-glow: rgba(31, 111, 229, 0.26); | Statement / continuation | Contributes --accent-glow: rgba(31, 111, 229, 0.26); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | --robot-accent-1: #1f6fe5; | Statement / continuation | Contributes --robot-accent-1: #1f6fe5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | --robot-accent-2: #0d9488; | Statement / continuation | Contributes --robot-accent-2: #0d9488; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | --robot-accent-3: #db2777; | Statement / continuation | Contributes --robot-accent-3: #db2777; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | :root { | Statement / continuation | Contributes :root { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | --font-ui: "Inter Variable", "Inter", "Segoe UI", system-ui, -apple-system, Roboto, "Ubuntu", sans-serif; | Statement / continuation | Contributes --font-ui: "Inter Variable", "Inter", "Segoe UI", system-ui, -apple-system, Roboto, "Ubuntu", sans-serif; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | --font-mono: "JetBrains Mono Variable", "JetBrains Mono", ui-monospace, "SFMono-Regular", "Cascadia Mono", "Ubuntu Mono", Menlo, Consolas, monospace; | Statement / continuation | Contributes --font-mono: "JetBrains Mono Variable", "JetBrains Mono", ui-monospace, "SFMono-Regular", "Cascadia Mono", "Ubuntu Mono", Menlo, Consolas, monospace; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | --sidebar-width: 216px; | Statement / continuation | Contributes --sidebar-width: 216px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | --sidebar-collapsed: 64px; | Statement / continuation | Contributes --sidebar-collapsed: 64px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | --topbar-height: 64px; | Statement / continuation | Contributes --topbar-height: 64px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | --space-1: 4px; | Statement / continuation | Contributes --space-1: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | --space-2: 8px; | Statement / continuation | Contributes --space-2: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | --space-3: 12px; | Statement / continuation | Contributes --space-3: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | --space-4: 16px; | Statement / continuation | Contributes --space-4: 16px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | --space-5: 20px; | Statement / continuation | Contributes --space-5: 20px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | --space-6: 24px; | Statement / continuation | Contributes --space-6: 24px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | --space-7: 32px; | Statement / continuation | Contributes --space-7: 32px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | --radius-sm: 6px; | Statement / continuation | Contributes --radius-sm: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | --radius-md: 10px; | Statement / continuation | Contributes --radius-md: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | --radius: 12px; | Statement / continuation | Contributes --radius: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | --radius-lg: 18px; | Statement / continuation | Contributes --radius-lg: 18px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | --radius-pill: 999px; | Statement / continuation | Contributes --radius-pill: 999px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | --fs-2xs: 10.5px; | Statement / continuation | Contributes --fs-2xs: 10.5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | --fs-xs: 11px; | Statement / continuation | Contributes --fs-xs: 11px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | --fs-sm: 12.5px; | Statement / continuation | Contributes --fs-sm: 12.5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | --fs-md: 13.5px; | Statement / continuation | Contributes --fs-md: 13.5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | --fs-lg: 16px; | Statement / continuation | Contributes --fs-lg: 16px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | --fs-value: 22px; /* large numeric readouts */ | Statement / continuation | Contributes --fs-value: 22px; /* large numeric readouts */ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | --fs-xl: 26px; | Statement / continuation | Contributes --fs-xl: 26px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | --fw-regular: 400; | Statement / continuation | Contributes --fw-regular: 400; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | --fw-medium: 600; | Statement / continuation | Contributes --fw-medium: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | --fw-bold: 700; | Statement / continuation | Contributes --fw-bold: 700; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | --lh-tight: 1.1; | Statement / continuation | Contributes --lh-tight: 1.1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | --lh: 1.4; | Statement / continuation | Contributes --lh: 1.4; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | /* Interaction */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 | --ease: cubic-bezier(0.2, 0.7, 0.2, 1); | Statement / continuation | Contributes --ease: cubic-bezier(0.2, 0.7, 0.2, 1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | --dur-fast: 140ms; | Statement / continuation | Contributes --dur-fast: 140ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | --dur: 220ms; | Statement / continuation | Contributes --dur: 220ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | --accent-hover: var(--accent-strong); | Statement / continuation | Contributes --accent-hover: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | --focus-ring: var(--accent); | Statement / continuation | Contributes --focus-ring: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | --focus-ring-width: 2px; | Statement / continuation | Contributes --focus-ring-width: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | --opacity-disabled: 0.5; | Statement / continuation | Contributes --opacity-disabled: 0.5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | --text-disabled: var(--text-faint); | Statement / continuation | Contributes --text-disabled: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | /* Overlays on camera / image / map areas (dark in both themes). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | --scrim: rgba(8, 12, 20, 0.75); | Statement / continuation | Contributes --scrim: rgba(8, 12, 20, 0.75); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | --scrim-strong: rgba(4, 8, 16, 0.85); | Statement / continuation | Contributes --scrim-strong: rgba(4, 8, 16, 0.85); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | --on-scrim: #e6ecf5; | Statement / continuation | Contributes --on-scrim: #e6ecf5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | --framing-line: rgba(255, 255, 255, 0.45); /* camera framing grid */ | Statement / continuation | Contributes --framing-line: rgba(255, 255, 255, 0.45); /* camera framing grid */ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | --mask-opaque: #000; /* mask-image stop: fully shown */ | Statement / continuation | Contributes --mask-opaque: #000; /* mask-image stop: fully shown */ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | /* Perception overlays: one colour per class / track, drawn on camera images (both themes). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | --viz-1: #b44dff; | Statement / continuation | Contributes --viz-1: #b44dff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | --viz-2: #2f8bff; | Statement / continuation | Contributes --viz-2: #2f8bff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | --viz-3: #ff3b3b; | Statement / continuation | Contributes --viz-3: #ff3b3b; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | --viz-4: #ffd60a; | Statement / continuation | Contributes --viz-4: #ffd60a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | --viz-5: #3ddc4b; | Statement / continuation | Contributes --viz-5: #3ddc4b; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | --viz-6: #22d3ee; | Statement / continuation | Contributes --viz-6: #22d3ee; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | --viz-7: #ff4fd8; | Statement / continuation | Contributes --viz-7: #ff4fd8; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | --viz-8: #ff9f1c; | Statement / continuation | Contributes --viz-8: #ff9f1c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | --viz-label-text: #0a0f18; | Statement / continuation | Contributes --viz-label-text: #0a0f18; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | --viz-zone-caution: rgba(255, 59, 59, 0.22); | Statement / continuation | Contributes --viz-zone-caution: rgba(255, 59, 59, 0.22); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | --viz-zone-slow: rgba(255, 214, 10, 0.14); | Statement / continuation | Contributes --viz-zone-slow: rgba(255, 214, 10, 0.14); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | /* Occupancy maps (Navigation): drawn on a dark area in both themes. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | --map-bg: #0b1322; | Statement / continuation | Contributes --map-bg: #0b1322; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | --map-free: #33486b; | Statement / continuation | Contributes --map-free: #33486b; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | --map-occupied: #f2f6fc; | Statement / continuation | Contributes --map-occupied: #f2f6fc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | --map-unknown: transparent; | Statement / continuation | Contributes --map-unknown: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | --map-grid-line: rgba(255, 255, 255, 0.07); | Statement / continuation | Contributes --map-grid-line: rgba(255, 255, 255, 0.07); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | --map-axis: rgba(255, 255, 255, 0.22); | Statement / continuation | Contributes --map-axis: rgba(255, 255, 255, 0.22); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | --map-path: #3ddc4b; | Statement / continuation | Contributes --map-path: #3ddc4b; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | --map-start: #ffd60a; | Statement / continuation | Contributes --map-start: #ffd60a; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | --map-robot: #2f8bff; | Statement / continuation | Contributes --map-robot: #2f8bff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | --map-robot-edge: #ffffff; | Statement / continuation | Contributes --map-robot-edge: #ffffff; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /* Semantic feedback colours (aliases of the tone palette). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | --success: var(--tone-ok); | Statement / continuation | Contributes --success: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | --warning: var(--tone-warn); | Statement / continuation | Contributes --warning: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | --error: var(--tone-error); | Statement / continuation | Contributes --error: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | --info: var(--tone-info); | Statement / continuation | Contributes --info: var(--tone-info); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | * Robot / system state colours (Stage 01 sections 9 and 11). Components | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 242 | * get these through toneFor(); styles/designTokens.test.ts checks they | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 243 | * agree. OFFLINE is muted grey, distinct from ERROR (red); the text label | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 | * always names the state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 245 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 246 | --state-connected: var(--tone-ok); | Statement / continuation | Contributes --state-connected: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | --state-connecting: var(--tone-info); | Statement / continuation | Contributes --state-connecting: var(--tone-info); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | --state-reconnecting: var(--tone-warn); | Statement / continuation | Contributes --state-reconnecting: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | --state-degraded: var(--tone-warn); | Statement / continuation | Contributes --state-degraded: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | --state-stale: var(--tone-stale); | Statement / continuation | Contributes --state-stale: var(--tone-stale); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | --state-offline: var(--tone-neutral); | Statement / continuation | Contributes --state-offline: var(--tone-neutral); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | --state-error: var(--tone-error); | Statement / continuation | Contributes --state-error: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | --state-available: var(--tone-ok); | Statement / continuation | Contributes --state-available: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | --state-dry-run: var(--tone-dryrun); | Statement / continuation | Contributes --state-dry-run: var(--tone-dryrun); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | --state-unavailable: var(--tone-neutral); | Statement / continuation | Contributes --state-unavailable: var(--tone-neutral); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | --state-unsupported: var(--tone-neutral); | Statement / continuation | Contributes --state-unsupported: var(--tone-neutral); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | --state-integration-pending: var(--tone-pending); | Statement / continuation | Contributes --state-integration-pending: var(--tone-pending); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | --state-test-later: var(--tone-info); | Statement / continuation | Contributes --state-test-later: var(--tone-info); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | * Active robot accent (identity only: the top-bar robot area, the selected | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | * sidebar entry, page titles). The shell sets data-robot-accent from the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 264 | * robot's position in the registry, so no robot is named here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 266 | :root, | Statement / continuation | Contributes :root, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | [data-robot-accent="1"] { --robot-accent: var(--robot-accent-1); } | Statement / continuation | Contributes [data-robot-accent="1"] { --robot-accent: var(--robot-accent-1); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | [data-robot-accent="2"] { --robot-accent: var(--robot-accent-2); } | Statement / continuation | Contributes [data-robot-accent="2"] { --robot-accent: var(--robot-accent-2); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | [data-robot-accent="3"] { --robot-accent: var(--robot-accent-3); } | Statement / continuation | Contributes [data-robot-accent="3"] { --robot-accent: var(--robot-accent-3); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | /* Tone helpers: set --tone (text/dot colour) and --pill (solid fill). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | .tone-ok { --tone: var(--tone-ok); --pill: var(--pill-ok); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-ok { --tone: var(--tone-ok); --pill: var(--pill-ok); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | .tone-info { --tone: var(--tone-info); --pill: var(--pill-info); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-info { --tone: var(--tone-info); --pill: var(--pill-info); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | .tone-warn { --tone: var(--tone-warn); --pill: var(--pill-warn); --pill-text: var(--pill-text-dark); } | Statement / continuation | Contributes .tone-warn { --tone: var(--tone-warn); --pill: var(--pill-warn); --pill-text: var(--pill-text-dark); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | .tone-error { --tone: var(--tone-error); --pill: var(--pill-error); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-error { --tone: var(--tone-error); --pill: var(--pill-error); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | .tone-stale { --tone: var(--tone-stale); --pill: var(--pill-stale); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-stale { --tone: var(--tone-stale); --pill: var(--pill-stale); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | .tone-mock { --tone: var(--tone-mock); --pill: var(--pill-mock); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-mock { --tone: var(--tone-mock); --pill: var(--pill-mock); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | .tone-dryrun { --tone: var(--tone-dryrun); --pill: var(--pill-dryrun); --pill-text: var(--pill-text-dark); } | Statement / continuation | Contributes .tone-dryrun { --tone: var(--tone-dryrun); --pill: var(--pill-dryrun); --pill-text: var(--pill-text-dark); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | .tone-active { --tone: var(--tone-active); --pill: var(--pill-active); --pill-text: var(--pill-text-dark); } | Statement / continuation | Contributes .tone-active { --tone: var(--tone-active); --pill: var(--pill-active); --pill-text: var(--pill-text-dark); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | .tone-neutral { --tone: var(--tone-neutral); --pill: var(--pill-neutral); --pill-text: var(--text); } | Statement / continuation | Contributes .tone-neutral { --tone: var(--tone-neutral); --pill: var(--pill-neutral); --pill-text: var(--text); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | .tone-pending { --tone: var(--tone-pending); --pill: var(--pill-pending); --pill-text: var(--pill-text-light); } | Statement / continuation | Contributes .tone-pending { --tone: var(--tone-pending); --pill: var(--pill-pending); --pill-text: var(--pill-text-light); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-38b14ac42223ce"></a>

#### 10.638 Booster_T2/dashboard/frontend/src/test/fixtures/ai_context_booster.json

- Package and format — · json · test/development. 469 lines.
- Role ai context booster — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "name": "Booster T2",
    5    "selected": true,
    6    "capabilities": {
    7      "telemetry": "supported",
    8      "teleop": "supported",
    9      "motions": "supported",
   10      "sensors": "supported",
   11      "perception": "unsupported",
   12      "navigation": "unsupported",
   13      "manipulation": "supported",
   14      "audio": "unsupported",
   15      "ai": "unsupported"
   16    },
   17    "health": {
   18      "key": "health",
   19      "state": "CONNECTED",
   20      "available": true,
   21      "detail": "ROS 2: test"
   22    },
   23    "software_commands_allowed": true,
   24    "software_commands_reason": null,
   25    "software_commands_code": null,
   26    "movement_commands_allowed": true,
   27    "simulation_available": true,
   28    "simulation_detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none.",
   29    "sections": [
   30      {
   31        "key": "health",
   32        "state": "CONNECTED",
   33        "available": true,
   34        "detail": "ROS 2: test"
   35      },
   36      {
   37        "key": "sensors",
   38        "state": "LIVE",
   39        "available": true,
   40        "detail": "5 of 12 sensor groups with data; joints live"
   41      },
   42      {
   43        "key": "safety",
   44        "state": "OBSERVED",
   45        "available": true,
   46        "detail": "Policy and robot facts (observation only)"
   47      },
   48      {
   49        "key": "perception",
   50        "state": "NOT_REPORTED",
   51        "available": false,
   52        "detail": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
   53      },
   54      {
   55        "key": "navigation",
   56        "state": "UNSUPPORTED",
   57        "available": false,
   58        "detail": "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)"
   59      },
   60      {
   61        "key": "manipulation",
   62        "state": "available",
   63        "available": true,
   64        "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run"
   65      }
   66    ],
   67    "actions": [
   68      {
   69        "domain": "motion",
   70        "action_id": "mode_prepare",
   71        "label": "Prepare (Stand)",
   72        "modes": [
   73          "dry_run",
   74          "simulate"
   75        ],
   76        "protected": false,
   77        "hazard": null
   78      },
   79      {
   80        "domain": "motion",
   81        "action_id": "mode_walking",
   82        "label": "Walking Mode",
   83        "modes": [
   84          "dry_run",
   85          "simulate"
   86        ],
   87        "protected": false,
   88        "hazard": null
   89      },
   90      {
   91        "domain": "motion",
   92        "action_id": "mode_damping",
   93        "label": "Damping",
   94        "modes": [
   95          "dry_run"
   96        ],
   97        "protected": true,
   98        "hazard": "Motors go limp: the robot may fall unless supported"
   99      },
  100      {
  101        "domain": "motion",
  102        "action_id": "get_up",
  103        "label": "Get Up",
  104        "modes": [
  105          "dry_run",
  106          "simulate"
  107        ],
  108        "protected": false,
  109        "hazard": null
  110      },
  111      {
  112        "domain": "motion",
  113        "action_id": "get_up_walking",
  114        "label": "Get Up \u2192 Walking",
  115        "modes": [
  116          "dry_run",
  117          "simulate"
  118        ],
  119        "protected": false,
  120        "hazard": null
  121      },
  122      {
  123        "domain": "motion",
  124        "action_id": "lie_down",
  125        "label": "Lie Down",
  126        "modes": [
  127          "dry_run"
  128        ],
  129        "protected": true,
  130        "hazard": null
  131      },
  132      {
  133        "domain": "motion",
  134        "action_id": "get_up_soccer",
  135        "label": "Get Up \u2192 Soccer",
  136        "modes": [],
  137        "protected": false,
  138        "hazard": null
  139      },
  140      {
  141        "domain": "motion",
  142        "action_id": "wave_hand",
  143        "label": "Wave Hand",
  144        "modes": [
  145          "dry_run",
  146          "simulate"
  147        ],
  148        "protected": false,
  149        "hazard": null
  150      },
  151      {
  152        "domain": "motion",
  153        "action_id": "handshake",
  154        "label": "Handshake",
  155        "modes": [
  156          "dry_run",
  157          "simulate"
  158        ],
  159        "protected": false,
  160        "hazard": null
  161      },
  162      {
  163        "domain": "motion",
  164        "action_id": "hand_on_chest",
  165        "label": "Hand on Chest Greeting",
  166        "modes": [
  167          "dry_run",
  168          "simulate"
  169        ],
  170        "protected": false,
  171        "hazard": null
  172      },
  173      {
  174        "domain": "motion",
  175        "action_id": "dance_bow_and_arrow",
  176        "label": "Bow and Arrow",
  177        "modes": [
  178          "dry_run",
  179          "simulate"
  180        ],
  181        "protected": false,
  182        "hazard": "Whole-body motion: clear space around the robot"
  183      },
  184      {
  185        "domain": "motion",
  186        "action_id": "dance_charleston",
  187        "label": "Charleston",
  188        "modes": [
  189          "dry_run",
  190          "simulate"
  191        ],
  192        "protected": false,
  193        "hazard": "Whole-body motion: clear space around the robot"
  194      },
  195      {
  196        "domain": "motion",
  197        "action_id": "dance",
  198        "label": "Dance (gesture set)",
  199        "modes": [],
  200        "protected": false,
  201        "hazard": null
  202      },
  203      {
  204        "domain": "motion",
  205        "action_id": "lion_dance",
  206        "label": "Lion Dance",
  207        "modes": [],
  208        "protected": false,
  209        "hazard": null
  210      },
  211      {
  212        "domain": "motion",
  213        "action_id": "shoot",
  214        "label": "Shoot",
  215        "modes": [
  216          "dry_run"
  217        ],
  218        "protected": false,
  219        "hazard": null
  220      },
  221      {
  222        "domain": "motion",
  223        "action_id": "visual_kick",
  224        "label": "Visual Kick",
  225        "modes": [
  226          "dry_run"
  227        ],
  228        "protected": false,
  229        "hazard": null
  230      },
  231      {
  232        "domain": "motion",
  233        "action_id": "wbc_gait_enter",
  234        "label": "Enter WBC Gait",
  235        "modes": [
  236          "dry_run"
  237        ],
  238        "protected": false,
  239        "hazard": null
  240      },
  241      {
  242        "domain": "motion",
  243        "action_id": "wbc_gait_exit",
  244        "label": "Exit WBC Gait",
  245        "modes": [
  246          "dry_run"
  247        ],
  248        "protected": false,
  249        "hazard": null
  250      },
  251      {
  252        "domain": "motion",
  253        "action_id": "head_center",
  254        "label": "Center",
  255        "modes": [
  256          "dry_run",
  257          "simulate"
  258        ],
  259        "protected": false,
  260        "hazard": null
  261      },
  262      {
  263        "domain": "motion",
  264        "action_id": "head_yaw_pos",
  265        "label": "Yaw +0.30",
  266        "modes": [
  267          "dry_run",
  268          "simulate"
  269        ],
  270        "protected": false,
  271        "hazard": null
  272      },
  273      {
  274        "domain": "motion",
  275        "action_id": "head_yaw_neg",
  276        "label": "Yaw \u22120.30",
  277        "modes": [
  278          "dry_run",
  279          "simulate"
  280        ],
  281        "protected": false,
  282        "hazard": null
  283      },
  284      {
  285        "domain": "motion",
  286        "action_id": "head_pitch_pos",
  287        "label": "Pitch +0.30",
  288        "modes": [
  289          "dry_run",
  290          "simulate"
  291        ],
  292        "protected": false,
  293        "hazard": null
  294      },
  295      {
  296        "domain": "motion",
  297        "action_id": "head_pitch_neg",
  298        "label": "Pitch \u22120.30",
  299        "modes": [
  300          "dry_run",
  301          "simulate"
  302        ],
  303        "protected": false,
  304        "hazard": null
  305      },
  306      {
  307        "domain": "motion",
  308        "action_id": "traj_load",
  309        "label": "Load Trajectory",
  310        "modes": [],
  311        "protected": false,
  312        "hazard": null
  313      },
  314      {
  315        "domain": "motion",
  316        "action_id": "traj_activate",
  317        "label": "Activate Trajectory",
  318        "modes": [],
  319        "protected": false,
  320        "hazard": null
  321      },
  322      {
  323        "domain": "motion",
  324        "action_id": "traj_unload",
  325        "label": "Unload Trajectory",
  326        "modes": [],
  327        "protected": false,
  328        "hazard": null
  329      },
  330      {
  331        "domain": "motion",
  332        "action_id": "traj_status",
  333        "label": "Trajectory Status",
  334        "modes": [
  335          "dry_run"
  336        ],
  337        "protected": false,
  338        "hazard": null
  339      },
  340      {
  341        "domain": "motion",
  342        "action_id": "traj_record",
  343        "label": "Record Trajectory",
  344        "modes": [],
  345        "protected": false,
  346        "hazard": null
  347      },
  348      {
  349        "domain": "motion",
  350        "action_id": "traj_replay",
  351        "label": "Replay Trajectory",
  352        "modes": [],
  353        "protected": false,
  354        "hazard": null
  355      },
  356      {
  357        "domain": "manipulation",
  358        "action_id": "gripper_open_left",
  359        "label": "Open Left",
  360        "modes": [
  361          "dry_run"
  362        ],
  363        "protected": false,
  364        "hazard": null
  365      },
  366      {
  367        "domain": "manipulation",
  368        "action_id": "gripper_close_left",
  369        "label": "Close Left",
  370        "modes": [
  371          "dry_run"
  372        ],
  373        "protected": false,
  374        "hazard": null
  375      },
  376      {
  377        "domain": "manipulation",
  378        "action_id": "gripper_open_right",
  379        "label": "Open Right",
  380        "modes": [
  381          "dry_run"
  382        ],
  383        "protected": false,
  384        "hazard": null
  385      },
  386      {
  387        "domain": "manipulation",
  388        "action_id": "gripper_close_right",
  389        "label": "Close Right",
  390        "modes": [
  391          "dry_run"
  392        ],
  393        "protected": false,
  394        "hazard": null
  395      },
  396      {
  397        "domain": "manipulation",
  398        "action_id": "hand_open_left",
  399        "label": "Open Left Hand",
  400        "modes": [
  401          "dry_run"
  402        ],
  403        "protected": false,
  404        "hazard": null
  405      },
  406      {
  407        "domain": "manipulation",
  408        "action_id": "hand_close_left",
  409        "label": "Close Left Hand",
  410        "modes": [
  411          "dry_run"
  412        ],
  413        "protected": false,
  414        "hazard": null
  415      },
  416      {
  417        "domain": "manipulation",
  418        "action_id": "hand_open_right",
  419        "label": "Open Right Hand",
  420        "modes": [
  421          "dry_run"
  422        ],
  423        "protected": false,
  424        "hazard": null
  425      },
  426      {
  427        "domain": "manipulation",
  428        "action_id": "hand_close_right",
  429        "label": "Close Right Hand",
  430        "modes": [
  431          "dry_run"
  432        ],
  433        "protected": false,
  434        "hazard": null
  435      },
  436      {
  437        "domain": "manipulation",
  438        "action_id": "hand_grasp_left",
  439        "label": "Custom Grasp Left Hand",
  440        "modes": [
  441          "dry_run"
  442        ],
  443        "protected": false,
  444        "hazard": null
  445      },
  446      {
  447        "domain": "manipulation",
  448        "action_id": "hand_grasp_right",
  449        "label": "Custom Grasp Right Hand",
  450        "modes": [
  451          "dry_run"
  452        ],
  453        "protected": false,
  454        "hazard": null
  455      }
  456    ],
  457    "physical_execution_allowed": false,
  458    "physical_reasons": [
  459      "backend_configured",
  460      "policy_enabled",
  461      "robot_prerequisites_met",
  462      "hardware_accepted"
  463    ],
  464    "issues": [
  465      "No bridge status received",
  466      "No teleop status received"
  467    ],
  468    "current_task": null
  469  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Booster T2", | Configuration field | Sets name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "selected": true, | Configuration field | Sets selected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "capabilities": { | Configuration field | Sets capabilities to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "telemetry": "supported", | Configuration field | Sets telemetry to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "teleop": "supported", | Configuration field | Sets teleop to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "motions": "supported", | Configuration field | Sets motions to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "sensors": "supported", | Configuration field | Sets sensors to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "perception": "unsupported", | Configuration field | Sets perception to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "navigation": "unsupported", | Configuration field | Sets navigation to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "manipulation": "supported", | Configuration field | Sets manipulation to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "audio": "unsupported", | Configuration field | Sets audio to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "ai": "unsupported" | Configuration field | Sets ai to "unsupported". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "health": { | Configuration field | Sets health to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "key": "health", | Configuration field | Sets key to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "detail": "ROS 2: test" | Configuration field | Sets detail to "ROS 2: test". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | "software_commands_allowed": true, | Configuration field | Sets software_commands_allowed to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "software_commands_reason": null, | Configuration field | Sets software_commands_reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "software_commands_code": null, | Configuration field | Sets software_commands_code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "movement_commands_allowed": true, | Configuration field | Sets movement_commands_allowed to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "simulation_available": true, | Configuration field | Sets simulation_available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "simulation_detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none.", | Configuration field | Sets simulation_detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "sections": [ | Configuration field | Sets sections to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | "key": "health", | Configuration field | Sets key to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "detail": "ROS 2: test" | Configuration field | Sets detail to "ROS 2: test". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "detail": "5 of 12 sensor groups with data; joints live" | Configuration field | Sets detail to "5 of 12 sensor groups with data; joints live". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "key": "safety", | Configuration field | Sets key to "safety",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "state": "OBSERVED", | Configuration field | Sets state to "OBSERVED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "detail": "Policy and robot facts (observation only)" | Configuration field | Sets detail to "Policy and robot facts (observation only)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "detail": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets detail to "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a projec…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "state": "UNSUPPORTED", | Configuration field | Sets state to "UNSUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "detail": "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)" | Configuration field | Sets detail to "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | "key": "manipulation", | Configuration field | Sets key to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "state": "available", | Configuration field | Sets state to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run" | Configuration field | Sets detail to "Booster SDK end-effector actions through the Booster motion path: dry_run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "action_id": "mode_prepare", | Configuration field | Sets action_id to "mode_prepare",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Prepare (Stand)", | Configuration field | Sets label to "Prepare (Stand)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "action_id": "mode_walking", | Configuration field | Sets action_id to "mode_walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "label": "Walking Mode", | Configuration field | Sets label to "Walking Mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "label": "Damping", | Configuration field | Sets label to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "hazard": "Motors go limp: the robot may fall unless supported" | Configuration field | Sets hazard to "Motors go limp: the robot may fall unless supported". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "action_id": "get_up", | Configuration field | Sets action_id to "get_up",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "label": "Get Up", | Configuration field | Sets label to "Get Up",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "action_id": "get_up_walking", | Configuration field | Sets action_id to "get_up_walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "label": "Get Up \\u2192 Walking", | Configuration field | Sets label to "Get Up \\u2192 Walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "action_id": "lie_down", | Configuration field | Sets action_id to "lie_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "label": "Lie Down", | Configuration field | Sets label to "Lie Down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "action_id": "get_up_soccer", | Configuration field | Sets action_id to "get_up_soccer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "label": "Get Up \\u2192 Soccer", | Configuration field | Sets label to "Get Up \\u2192 Soccer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "label": "Wave Hand", | Configuration field | Sets label to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "action_id": "handshake", | Configuration field | Sets action_id to "handshake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "label": "Handshake", | Configuration field | Sets label to "Handshake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "action_id": "hand_on_chest", | Configuration field | Sets action_id to "hand_on_chest",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "label": "Hand on Chest Greeting", | Configuration field | Sets label to "Hand on Chest Greeting",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "action_id": "dance_bow_and_arrow", | Configuration field | Sets action_id to "dance_bow_and_arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "label": "Bow and Arrow", | Configuration field | Sets label to "Bow and Arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "hazard": "Whole-body motion: clear space around the robot" | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "action_id": "dance_charleston", | Configuration field | Sets action_id to "dance_charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "label": "Charleston", | Configuration field | Sets label to "Charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "hazard": "Whole-body motion: clear space around the robot" | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "action_id": "dance", | Configuration field | Sets action_id to "dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "label": "Dance (gesture set)", | Configuration field | Sets label to "Dance (gesture set)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "action_id": "lion_dance", | Configuration field | Sets action_id to "lion_dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "label": "Lion Dance", | Configuration field | Sets label to "Lion Dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "action_id": "shoot", | Configuration field | Sets action_id to "shoot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "label": "Shoot", | Configuration field | Sets label to "Shoot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "action_id": "visual_kick", | Configuration field | Sets action_id to "visual_kick",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "label": "Visual Kick", | Configuration field | Sets label to "Visual Kick",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "action_id": "wbc_gait_enter", | Configuration field | Sets action_id to "wbc_gait_enter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "label": "Enter WBC Gait", | Configuration field | Sets label to "Enter WBC Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "action_id": "wbc_gait_exit", | Configuration field | Sets action_id to "wbc_gait_exit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "label": "Exit WBC Gait", | Configuration field | Sets label to "Exit WBC Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "action_id": "head_center", | Configuration field | Sets action_id to "head_center",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "label": "Center", | Configuration field | Sets label to "Center",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "action_id": "head_yaw_pos", | Configuration field | Sets action_id to "head_yaw_pos",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "label": "Yaw +0.30", | Configuration field | Sets label to "Yaw +0.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "action_id": "head_yaw_neg", | Configuration field | Sets action_id to "head_yaw_neg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "Yaw \\u22120.30", | Configuration field | Sets label to "Yaw \\u22120.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "action_id": "head_pitch_pos", | Configuration field | Sets action_id to "head_pitch_pos",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "label": "Pitch +0.30", | Configuration field | Sets label to "Pitch +0.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "action_id": "head_pitch_neg", | Configuration field | Sets action_id to "head_pitch_neg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "label": "Pitch \\u22120.30", | Configuration field | Sets label to "Pitch \\u22120.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | "action_id": "traj_load", | Configuration field | Sets action_id to "traj_load",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "label": "Load Trajectory", | Configuration field | Sets label to "Load Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "action_id": "traj_activate", | Configuration field | Sets action_id to "traj_activate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "label": "Activate Trajectory", | Configuration field | Sets label to "Activate Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "action_id": "traj_unload", | Configuration field | Sets action_id to "traj_unload",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "label": "Unload Trajectory", | Configuration field | Sets label to "Unload Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "action_id": "traj_status", | Configuration field | Sets action_id to "traj_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "label": "Trajectory Status", | Configuration field | Sets label to "Trajectory Status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "action_id": "traj_record", | Configuration field | Sets action_id to "traj_record",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "label": "Record Trajectory", | Configuration field | Sets label to "Record Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "action_id": "traj_replay", | Configuration field | Sets action_id to "traj_replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "label": "Replay Trajectory", | Configuration field | Sets label to "Replay Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "action_id": "gripper_open_left", | Configuration field | Sets action_id to "gripper_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "label": "Open Left", | Configuration field | Sets label to "Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "action_id": "gripper_close_left", | Configuration field | Sets action_id to "gripper_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "label": "Close Left", | Configuration field | Sets label to "Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "action_id": "gripper_open_right", | Configuration field | Sets action_id to "gripper_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "label": "Open Right", | Configuration field | Sets label to "Open Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "action_id": "gripper_close_right", | Configuration field | Sets action_id to "gripper_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "label": "Close Right", | Configuration field | Sets label to "Close Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 397 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "action_id": "hand_open_left", | Configuration field | Sets action_id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "label": "Open Left Hand", | Configuration field | Sets label to "Open Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 403 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "action_id": "hand_close_left", | Configuration field | Sets action_id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "label": "Close Left Hand", | Configuration field | Sets label to "Close Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 417 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "action_id": "hand_open_right", | Configuration field | Sets action_id to "hand_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "label": "Open Right Hand", | Configuration field | Sets label to "Open Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 426 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "action_id": "hand_close_right", | Configuration field | Sets action_id to "hand_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "label": "Close Right Hand", | Configuration field | Sets label to "Close Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 433 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 436 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 437 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "action_id": "hand_grasp_left", | Configuration field | Sets action_id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "label": "Custom Grasp Left Hand", | Configuration field | Sets label to "Custom Grasp Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 446 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 447 | "domain": "manipulation", | Configuration field | Sets domain to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "action_id": "hand_grasp_right", | Configuration field | Sets action_id to "hand_grasp_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "label": "Custom Grasp Right Hand", | Configuration field | Sets label to "Custom Grasp Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 453 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | "physical_reasons": [ | Configuration field | Sets physical_reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 461 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 464 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | "No bridge status received", | Statement / continuation | Contributes "No bridge status received", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 466 | "No teleop status received" | Statement / continuation | Contributes "No teleop status received" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 468 | "current_task": null | Configuration field | Sets current_task to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6be5e14ca346ca"></a>

#### 10.639 Booster_T2/dashboard/frontend/src/test/fixtures/ai_context_unitree.json

- Package and format — · json · test/development. 192 lines.
- Role ai context unitree — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1790000000000.0,
    4    "name": "Unitree R1",
    5    "selected": false,
    6    "capabilities": {
    7      "telemetry": "integration_pending",
    8      "teleop": "integration_pending",
    9      "motions": "test_later",
   10      "sensors": "test_later",
   11      "perception": "unsupported",
   12      "navigation": "unsupported",
   13      "manipulation": "integration_pending",
   14      "audio": "unsupported",
   15      "ai": "unsupported"
   16    },
   17    "health": {
   18      "key": "health",
   19      "state": "OFFLINE",
   20      "available": false,
   21      "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)"
   22    },
   23    "software_commands_allowed": false,
   24    "software_commands_reason": "Unitree R1 is not the active robot; its commands are refused",
   25    "software_commands_code": "ROBOT_COMMAND_TARGET_MISMATCH",
   26    "movement_commands_allowed": false,
   27    "simulation_available": true,
   28    "simulation_detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none.",
   29    "sections": [
   30      {
   31        "key": "health",
   32        "state": "OFFLINE",
   33        "available": false,
   34        "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)"
   35      },
   36      {
   37        "key": "sensors",
   38        "state": "UNAVAILABLE",
   39        "available": false,
   40        "detail": "0 of 12 sensor groups with data; joints unavailable"
   41      },
   42      {
   43        "key": "safety",
   44        "state": "OBSERVED",
   45        "available": true,
   46        "detail": "Policy and robot facts (observation only)"
   47      },
   48      {
   49        "key": "perception",
   50        "state": "UNSUPPORTED",
   51        "available": false,
   52        "detail": "Unitree R1 has no perception capability in the dashboard"
   53      },
   54      {
   55        "key": "navigation",
   56        "state": "UNSUPPORTED",
   57        "available": false,
   58        "detail": "Unitree R1 has no navigation interface in the dashboard"
   59      },
   60      {
   61        "key": "manipulation",
   62        "state": "integration_pending",
   63        "available": false,
   64        "detail": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending"
   65      }
   66    ],
   67    "actions": [
   68      {
   69        "domain": "motion",
   70        "action_id": "zero_torque",
   71        "label": "Zero Torque",
   72        "modes": [
   73          "dry_run"
   74        ],
   75        "protected": true,
   76        "hazard": "No motor torque: the robot falls unless supported"
   77      },
   78      {
   79        "domain": "motion",
   80        "action_id": "damp",
   81        "label": "Damp",
   82        "modes": [
   83          "dry_run"
   84        ],
   85        "protected": true,
   86        "hazard": "Damped joints: the robot may sag or fall"
   87      },
   88      {
   89        "domain": "motion",
   90        "action_id": "stance",
   91        "label": "Stance",
   92        "modes": [
   93          "dry_run",
   94          "simulate"
   95        ],
   96        "protected": false,
   97        "hazard": "Whole-body motion: clear space around the robot"
   98      },
   99      {
  100        "domain": "motion",
  101        "action_id": "start",
  102        "label": "Start",
  103        "modes": [
  104          "dry_run",
  105          "simulate"
  106        ],
  107        "protected": false,
  108        "hazard": "Whole-body motion: clear space around the robot"
  109      },
  110      {
  111        "domain": "motion",
  112        "action_id": "lie_to_stand",
  113        "label": "Lie to Stand",
  114        "modes": [
  115          "dry_run",
  116          "simulate"
  117        ],
  118        "protected": false,
  119        "hazard": "Whole-body motion: clear space around the robot"
  120      },
  121      {
  122        "domain": "motion",
  123        "action_id": "stand_to_lie",
  124        "label": "Stand to Lie",
  125        "modes": [
  126          "dry_run"
  127        ],
  128        "protected": true,
  129        "hazard": "The robot lowers itself to the ground"
  130      },
  131      {
  132        "domain": "motion",
  133        "action_id": "wave_hand_continuous",
  134        "label": "Wave Hand (continuous)",
  135        "modes": [
  136          "dry_run",
  137          "simulate"
  138        ],
  139        "protected": false,
  140        "hazard": null
  141      },
  142      {
  143        "domain": "motion",
  144        "action_id": "wave_hand_stop",
  145        "label": "Wave Hand Stop",
  146        "modes": [
  147          "dry_run",
  148          "simulate"
  149        ],
  150        "protected": false,
  151        "hazard": null
  152      },
  153      {
  154        "domain": "motion",
  155        "action_id": "shake_hand_stage_2",
  156        "label": "Shake Hand (stage 2)",
  157        "modes": [
  158          "dry_run",
  159          "simulate"
  160        ],
  161        "protected": false,
  162        "hazard": null
  163      },
  164      {
  165        "domain": "motion",
  166        "action_id": "shake_hand_stage_3",
  167        "label": "Shake Hand (stage 3)",
  168        "modes": [
  169          "dry_run",
  170          "simulate"
  171        ],
  172        "protected": false,
  173        "hazard": null
  174      }
  175    ],
  176    "physical_execution_allowed": false,
  177    "physical_reasons": [
  178      "backend_configured",
  179      "policy_enabled",
  180      "target_active",
  181      "runtime_ready",
  182      "robot_prerequisites_met",
  183      "hardware_accepted"
  184    ],
  185    "issues": [
  186      "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  187      "R1Robot runtime not loaded in this backend process",
  188      "Not integrated in the dashboard yet: telemetry, teleop, manipulation",
  189      "Implemented, hardware test later: motions, sensors"
  190    ],
  191    "current_task": null
  192  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Unitree R1", | Configuration field | Sets name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "selected": false, | Configuration field | Sets selected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "capabilities": { | Configuration field | Sets capabilities to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "telemetry": "integration_pending", | Configuration field | Sets telemetry to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "teleop": "integration_pending", | Configuration field | Sets teleop to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "motions": "test_later", | Configuration field | Sets motions to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "sensors": "test_later", | Configuration field | Sets sensors to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "perception": "unsupported", | Configuration field | Sets perception to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "navigation": "unsupported", | Configuration field | Sets navigation to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "manipulation": "integration_pending", | Configuration field | Sets manipulation to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "audio": "unsupported", | Configuration field | Sets audio to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "ai": "unsupported" | Configuration field | Sets ai to "unsupported". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "health": { | Configuration field | Sets health to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "key": "health", | Configuration field | Sets key to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)" | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | "software_commands_allowed": false, | Configuration field | Sets software_commands_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "software_commands_reason": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets software_commands_reason to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "software_commands_code": "ROBOT_COMMAND_TARGET_MISMATCH", | Configuration field | Sets software_commands_code to "ROBOT_COMMAND_TARGET_MISMATCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "movement_commands_allowed": false, | Configuration field | Sets movement_commands_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "simulation_available": true, | Configuration field | Sets simulation_available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "simulation_detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none.", | Configuration field | Sets simulation_detail to "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "sections": [ | Configuration field | Sets sections to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | "key": "health", | Configuration field | Sets key to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)" | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "detail": "0 of 12 sensor groups with data; joints unavailable" | Configuration field | Sets detail to "0 of 12 sensor groups with data; joints unavailable". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "key": "safety", | Configuration field | Sets key to "safety",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "state": "OBSERVED", | Configuration field | Sets state to "OBSERVED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "detail": "Policy and robot facts (observation only)" | Configuration field | Sets detail to "Policy and robot facts (observation only)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "state": "UNSUPPORTED", | Configuration field | Sets state to "UNSUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "detail": "Unitree R1 has no perception capability in the dashboard" | Configuration field | Sets detail to "Unitree R1 has no perception capability in the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "state": "UNSUPPORTED", | Configuration field | Sets state to "UNSUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "detail": "Unitree R1 has no navigation interface in the dashboard" | Configuration field | Sets detail to "Unitree R1 has no navigation interface in the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | "key": "manipulation", | Configuration field | Sets key to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "state": "integration_pending", | Configuration field | Sets state to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "detail": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending" | Configuration field | Sets detail to "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration p…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "action_id": "zero_torque", | Configuration field | Sets action_id to "zero_torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Zero Torque", | Configuration field | Sets label to "Zero Torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "hazard": "No motor torque: the robot falls unless supported" | Configuration field | Sets hazard to "No motor torque: the robot falls unless supported". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "action_id": "damp", | Configuration field | Sets action_id to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Damp", | Configuration field | Sets label to "Damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "hazard": "Damped joints: the robot may sag or fall" | Configuration field | Sets hazard to "Damped joints: the robot may sag or fall". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "action_id": "stance", | Configuration field | Sets action_id to "stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "label": "Stance", | Configuration field | Sets label to "Stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "hazard": "Whole-body motion: clear space around the robot" | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "action_id": "start", | Configuration field | Sets action_id to "start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "label": "Start", | Configuration field | Sets label to "Start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "hazard": "Whole-body motion: clear space around the robot" | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "action_id": "lie_to_stand", | Configuration field | Sets action_id to "lie_to_stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "label": "Lie to Stand", | Configuration field | Sets label to "Lie to Stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "hazard": "Whole-body motion: clear space around the robot" | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "action_id": "stand_to_lie", | Configuration field | Sets action_id to "stand_to_lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "label": "Stand to Lie", | Configuration field | Sets label to "Stand to Lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "hazard": "The robot lowers itself to the ground" | Configuration field | Sets hazard to "The robot lowers itself to the ground". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "action_id": "wave_hand_continuous", | Configuration field | Sets action_id to "wave_hand_continuous",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "label": "Wave Hand (continuous)", | Configuration field | Sets label to "Wave Hand (continuous)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "action_id": "wave_hand_stop", | Configuration field | Sets action_id to "wave_hand_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "label": "Wave Hand Stop", | Configuration field | Sets label to "Wave Hand Stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "action_id": "shake_hand_stage_2", | Configuration field | Sets action_id to "shake_hand_stage_2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "label": "Shake Hand (stage 2)", | Configuration field | Sets label to "Shake Hand (stage 2)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | "domain": "motion", | Configuration field | Sets domain to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "action_id": "shake_hand_stage_3", | Configuration field | Sets action_id to "shake_hand_stage_3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "label": "Shake Hand (stage 3)", | Configuration field | Sets label to "Shake Hand (stage 3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "hazard": null | Configuration field | Sets hazard to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "physical_reasons": [ | Configuration field | Sets physical_reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | "target_active", | Statement / continuation | Contributes "target_active", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | "runtime_ready", | Statement / continuation | Contributes "runtime_ready", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Statement / continuation | Contributes "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | "R1Robot runtime not loaded in this backend process", | Statement / continuation | Contributes "R1Robot runtime not loaded in this backend process", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | "Not integrated in the dashboard yet: telemetry, teleop, manipulation", | Statement / continuation | Contributes "Not integrated in the dashboard yet: telemetry, teleop, manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | "Implemented, hardware test later: motions, sensors" | Statement / continuation | Contributes "Implemented, hardware test later: motions, sensors" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | "current_task": null | Configuration field | Sets current_task to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-92ab52c4d136ad"></a>

#### 10.640 Booster_T2/dashboard/frontend/src/test/fixtures/ai_conversation_booster.json

- Package and format — · json · test/development. 10 lines.
- Role ai conversation booster — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "source": "ROS",
    4    "subtitle_topic": "/ai_subtitle",
    5    "messages": 0,
    6    "last_message_age_s": null,
    7    "entries": [],
    8    "control_available": false,
    9    "control_detail": "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles."
   10  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "source": "ROS", | Configuration field | Sets source to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "subtitle_topic": "/ai_subtitle", | Configuration field | Sets subtitle_topic to "/ai_subtitle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "messages": 0, | Configuration field | Sets messages to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "last_message_age_s": null, | Configuration field | Sets last_message_age_s to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "entries": [], | Configuration field | Sets entries to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "control_available": false, | Configuration field | Sets control_available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "control_detail": "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. The ROS bridge exposes no interface for it, so the dashboard only reads its subtitles." | Configuration field | Sets control_detail to "The Booster AI service (SDK AiClient: StartAiChat / Speak, ASR, TTS) runs on the robot. The ROS bridge exposes no interface for it, so the…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-24dffa4fd3c84c"></a>

#### 10.641 Booster_T2/dashboard/frontend/src/test/fixtures/ai_tasks_booster.json

- Package and format — · json · test/development. 271 lines.
- Role ai tasks booster — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "planner": "mock",
    5    "planner_detail": "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated",
    6    "tasks": [
    7      {
    8        "task_id": "booster_t2-task-4",
    9        "robot_id": "booster_t2",
   10        "intent": "wave",
   11        "mode": "simulate",
   12        "status": "RUNNING",
   13        "reason": null,
   14        "detail": "Step 2 in progress on the robot's path",
   15        "planner": "mock",
   16        "summary": "3 step(s) for: wave",
   17        "steps": [
   18          {
   19            "kind": "inspect_state",
   20            "description": "Read robot health",
   21            "action_id": null,
   22            "target": "health",
   23            "pose": null,
   24            "closure": null,
   25            "condition": null,
   26            "index": 0,
   27            "status": "DONE",
   28            "reason": null,
   29            "detail": "health: CONNECTED (ROS 2: test)",
   30            "request_id": null,
   31            "request_state": null
   32          },
   33          {
   34            "kind": "motion",
   35            "description": "Wave Hand",
   36            "action_id": "wave_hand",
   37            "target": null,
   38            "pose": null,
   39            "closure": null,
   40            "condition": null,
   41            "index": 1,
   42            "status": "RUNNING",
   43            "reason": null,
   44            "detail": "Wave Hand: RUNNING (simulated Wave Hand running)",
   45            "request_id": "booster_t2-task-4-s2",
   46            "request_state": "RUNNING"
   47          },
   48          {
   49            "kind": "report",
   50            "description": "Report the result",
   51            "action_id": null,
   52            "target": null,
   53            "pose": null,
   54            "closure": null,
   55            "condition": null,
   56            "index": 2,
   57            "status": "VALID",
   58            "reason": null,
   59            "detail": "Report the result",
   60            "request_id": null,
   61            "request_state": null
   62          }
   63        ],
   64        "current_step": 1,
   65        "created_at": 1790000003000.0,
   66        "updated_at": 1790000003000.0,
   67        "context_time": 1790000003000.0
   68      },
   69      {
   70        "task_id": "booster_t2-task-3",
   71        "robot_id": "booster_t2",
   72        "intent": "wave",
   73        "mode": "physical",
   74        "status": "REJECTED",
   75        "reason": "physical_execution_disabled",
   76        "detail": "Step 1: Physical execution is disabled by policy; the AI layer cannot enable it",
   77        "planner": "mock",
   78        "summary": "3 step(s) for: wave",
   79        "steps": [
   80          {
   81            "kind": "inspect_state",
   82            "description": "Read robot health",
   83            "action_id": null,
   84            "target": "health",
   85            "pose": null,
   86            "closure": null,
   87            "condition": null,
   88            "index": 0,
   89            "status": "BLOCKED",
   90            "reason": "physical_execution_disabled",
   91            "detail": "Physical execution is disabled by policy; the AI layer cannot enable it",
   92            "request_id": null,
   93            "request_state": null
   94          },
   95          {
   96            "kind": "motion",
   97            "description": "Wave Hand",
   98            "action_id": "wave_hand",
   99            "target": null,
  100            "pose": null,
  101            "closure": null,
  102            "condition": null,
  103            "index": 1,
  104            "status": "BLOCKED",
  105            "reason": "physical_execution_disabled",
  106            "detail": "Physical execution is disabled by policy; the AI layer cannot enable it",
  107            "request_id": null,
  108            "request_state": null
  109          },
  110          {
  111            "kind": "report",
  112            "description": "Report the result",
  113            "action_id": null,
  114            "target": null,
  115            "pose": null,
  116            "closure": null,
  117            "condition": null,
  118            "index": 2,
  119            "status": "BLOCKED",
  120            "reason": "physical_execution_disabled",
  121            "detail": "Physical execution is disabled by policy; the AI layer cannot enable it",
  122            "request_id": null,
  123            "request_state": null
  124          }
  125        ],
  126        "current_step": null,
  127        "created_at": 1790000002000.0,
  128        "updated_at": 1790000002000.0,
  129        "context_time": 1790000002000.0
  130      },
  131      {
  132        "task_id": "booster_t2-task-2",
  133        "robot_id": "booster_t2",
  134        "intent": "damp the motors",
  135        "mode": "dry_run",
  136        "status": "REJECTED",
  137        "reason": "action_protected",
  138        "detail": "Step 1: Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically",
  139        "planner": "mock",
  140        "summary": "2 step(s) for: damp the motors",
  141        "steps": [
  142          {
  143            "kind": "motion",
  144            "description": "Damping",
  145            "action_id": "mode_damping",
  146            "target": null,
  147            "pose": null,
  148            "closure": null,
  149            "condition": null,
  150            "index": 0,
  151            "status": "BLOCKED",
  152            "reason": "action_protected",
  153            "detail": "Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically",
  154            "request_id": null,
  155            "request_state": null
  156          },
  157          {
  158            "kind": "report",
  159            "description": "Report the result",
  160            "action_id": null,
  161            "target": null,
  162            "pose": null,
  163            "closure": null,
  164            "condition": null,
  165            "index": 1,
  166            "status": "VALID",
  167            "reason": null,
  168            "detail": "Report the result",
  169            "request_id": null,
  170            "request_state": null
  171          }
  172        ],
  173        "current_step": null,
  174        "created_at": 1790000001000.0,
  175        "updated_at": 1790000001000.0,
  176        "context_time": 1790000001000.0
  177      },
  178      {
  179        "task_id": "booster_t2-task-1",
  180        "robot_id": "booster_t2",
  181        "intent": "check status and wave",
  182        "mode": "dry_run",
  183        "status": "COMPLETED",
  184        "reason": null,
  185        "detail": "Every step done",
  186        "planner": "mock",
  187        "summary": "5 step(s) for: check status and wave",
  188        "steps": [
  189          {
  190            "kind": "inspect_state",
  191            "description": "Read robot health",
  192            "action_id": null,
  193            "target": "health",
  194            "pose": null,
  195            "closure": null,
  196            "condition": null,
  197            "index": 0,
  198            "status": "DONE",
  199            "reason": null,
  200            "detail": "health: CONNECTED (ROS 2: test)",
  201            "request_id": null,
  202            "request_state": null
  203          },
  204          {
  205            "kind": "inspect_state",
  206            "description": "Read sensor state",
  207            "action_id": null,
  208            "target": "sensors",
  209            "pose": null,
  210            "closure": null,
  211            "condition": null,
  212            "index": 1,
  213            "status": "DONE",
  214            "reason": null,
  215            "detail": "sensors: LIVE (5 of 12 sensor groups with data; joints live)",
  216            "request_id": null,
  217            "request_state": null
  218          },
  219          {
  220            "kind": "inspect_state",
  221            "description": "Read robot health",
  222            "action_id": null,
  223            "target": "health",
  224            "pose": null,
  225            "closure": null,
  226            "condition": null,
  227            "index": 2,
  228            "status": "DONE",
  229            "reason": null,
  230            "detail": "health: CONNECTED (ROS 2: test)",
  231            "request_id": null,
  232            "request_state": null
  233          },
  234          {
  235            "kind": "motion",
  236            "description": "Wave Hand",
  237            "action_id": "wave_hand",
  238            "target": null,
  239            "pose": null,
  240            "closure": null,
  241            "condition": null,
  242            "index": 3,
  243            "status": "DONE",
  244            "reason": null,
  245            "detail": "Wave Hand: VALIDATED (Validated only. Nothing was sent to the robot.)",
  246            "request_id": "booster_t2-task-1-s4",
  247            "request_state": "VALIDATED"
  248          },
  249          {
  250            "kind": "report",
  251            "description": "Report the result",
  252            "action_id": null,
  253            "target": null,
  254            "pose": null,
  255            "closure": null,
  256            "condition": null,
  257            "index": 4,
  258            "status": "DONE",
  259            "reason": null,
  260            "detail": "Report the result (0 step(s) done)",
  261            "request_id": null,
  262            "request_state": null
  263          }
  264        ],
  265        "current_step": null,
  266        "created_at": 1790000000000.0,
  267        "updated_at": 1790000000000.0,
  268        "context_time": 1790000000000.0
  269      }
  270    ]
  271  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "planner": "mock", | Configuration field | Sets planner to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "planner_detail": "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated", | Configuration field | Sets planner_detail to "Deterministic rule-based mock planner over the robot's own catalogs; no LLM / VLM or model provider is integrated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "tasks": [ | Configuration field | Sets tasks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | "task_id": "booster_t2-task-4", | Configuration field | Sets task_id to "booster_t2-task-4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "intent": "wave", | Configuration field | Sets intent to "wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "mode": "simulate", | Configuration field | Sets mode to "simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "status": "RUNNING", | Configuration field | Sets status to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "detail": "Step 2 in progress on the robot's path", | Configuration field | Sets detail to "Step 2 in progress on the robot's path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "planner": "mock", | Configuration field | Sets planner to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "summary": "3 step(s) for: wave", | Configuration field | Sets summary to "3 step(s) for: wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "steps": [ | Configuration field | Sets steps to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | "kind": "inspect_state", | Configuration field | Sets kind to "inspect_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "description": "Read robot health", | Configuration field | Sets description to "Read robot health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "target": "health", | Configuration field | Sets target to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "detail": "health: CONNECTED (ROS 2: test)", | Configuration field | Sets detail to "health: CONNECTED (ROS 2: test)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | "kind": "motion", | Configuration field | Sets kind to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "description": "Wave Hand", | Configuration field | Sets description to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "status": "RUNNING", | Configuration field | Sets status to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "detail": "Wave Hand: RUNNING (simulated Wave Hand running)", | Configuration field | Sets detail to "Wave Hand: RUNNING (simulated Wave Hand running)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "request_id": "booster_t2-task-4-s2", | Configuration field | Sets request_id to "booster_t2-task-4-s2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "request_state": "RUNNING" | Configuration field | Sets request_state to "RUNNING". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | "kind": "report", | Configuration field | Sets kind to "report",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "description": "Report the result", | Configuration field | Sets description to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "status": "VALID", | Configuration field | Sets status to "VALID",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "detail": "Report the result", | Configuration field | Sets detail to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | "current_step": 1, | Configuration field | Sets current_step to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "created_at": 1790000003000.0, | Configuration field | Sets created_at to 1790000003000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "updated_at": 1790000003000.0, | Configuration field | Sets updated_at to 1790000003000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "context_time": 1790000003000.0 | Configuration field | Sets context_time to 1790000003000.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "task_id": "booster_t2-task-3", | Configuration field | Sets task_id to "booster_t2-task-3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "intent": "wave", | Configuration field | Sets intent to "wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "mode": "physical", | Configuration field | Sets mode to "physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "status": "REJECTED", | Configuration field | Sets status to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "reason": "physical_execution_disabled", | Configuration field | Sets reason to "physical_execution_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "detail": "Step 1: Physical execution is disabled by policy; the AI layer cannot enable it", | Configuration field | Sets detail to "Step 1: Physical execution is disabled by policy; the AI layer cannot enable it",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "planner": "mock", | Configuration field | Sets planner to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "summary": "3 step(s) for: wave", | Configuration field | Sets summary to "3 step(s) for: wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "steps": [ | Configuration field | Sets steps to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | "kind": "inspect_state", | Configuration field | Sets kind to "inspect_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "description": "Read robot health", | Configuration field | Sets description to "Read robot health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "target": "health", | Configuration field | Sets target to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "status": "BLOCKED", | Configuration field | Sets status to "BLOCKED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "reason": "physical_execution_disabled", | Configuration field | Sets reason to "physical_execution_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "detail": "Physical execution is disabled by policy; the AI layer cannot enable it", | Configuration field | Sets detail to "Physical execution is disabled by policy; the AI layer cannot enable it",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | "kind": "motion", | Configuration field | Sets kind to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "description": "Wave Hand", | Configuration field | Sets description to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "status": "BLOCKED", | Configuration field | Sets status to "BLOCKED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "reason": "physical_execution_disabled", | Configuration field | Sets reason to "physical_execution_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "detail": "Physical execution is disabled by policy; the AI layer cannot enable it", | Configuration field | Sets detail to "Physical execution is disabled by policy; the AI layer cannot enable it",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | "kind": "report", | Configuration field | Sets kind to "report",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "description": "Report the result", | Configuration field | Sets description to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "status": "BLOCKED", | Configuration field | Sets status to "BLOCKED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "reason": "physical_execution_disabled", | Configuration field | Sets reason to "physical_execution_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "detail": "Physical execution is disabled by policy; the AI layer cannot enable it", | Configuration field | Sets detail to "Physical execution is disabled by policy; the AI layer cannot enable it",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | "current_step": null, | Configuration field | Sets current_step to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "created_at": 1790000002000.0, | Configuration field | Sets created_at to 1790000002000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "updated_at": 1790000002000.0, | Configuration field | Sets updated_at to 1790000002000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "context_time": 1790000002000.0 | Configuration field | Sets context_time to 1790000002000.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "task_id": "booster_t2-task-2", | Configuration field | Sets task_id to "booster_t2-task-2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "intent": "damp the motors", | Configuration field | Sets intent to "damp the motors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "mode": "dry_run", | Configuration field | Sets mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "status": "REJECTED", | Configuration field | Sets status to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "reason": "action_protected", | Configuration field | Sets reason to "action_protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "detail": "Step 1: Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically", | Configuration field | Sets detail to "Step 1: Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "planner": "mock", | Configuration field | Sets planner to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "summary": "2 step(s) for: damp the motors", | Configuration field | Sets summary to "2 step(s) for: damp the motors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "steps": [ | Configuration field | Sets steps to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | "kind": "motion", | Configuration field | Sets kind to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "description": "Damping", | Configuration field | Sets description to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "status": "BLOCKED", | Configuration field | Sets status to "BLOCKED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "reason": "action_protected", | Configuration field | Sets reason to "action_protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "detail": "Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically", | Configuration field | Sets detail to "Damping is protected (Motors go limp: the robot may fall unless supported): never planned automatically",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | "kind": "report", | Configuration field | Sets kind to "report",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "description": "Report the result", | Configuration field | Sets description to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "status": "VALID", | Configuration field | Sets status to "VALID",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "detail": "Report the result", | Configuration field | Sets detail to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | "current_step": null, | Configuration field | Sets current_step to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "created_at": 1790000001000.0, | Configuration field | Sets created_at to 1790000001000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "updated_at": 1790000001000.0, | Configuration field | Sets updated_at to 1790000001000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "context_time": 1790000001000.0 | Configuration field | Sets context_time to 1790000001000.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | "task_id": "booster_t2-task-1", | Configuration field | Sets task_id to "booster_t2-task-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "intent": "check status and wave", | Configuration field | Sets intent to "check status and wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "mode": "dry_run", | Configuration field | Sets mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "status": "COMPLETED", | Configuration field | Sets status to "COMPLETED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "detail": "Every step done", | Configuration field | Sets detail to "Every step done",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "planner": "mock", | Configuration field | Sets planner to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "summary": "5 step(s) for: check status and wave", | Configuration field | Sets summary to "5 step(s) for: check status and wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "steps": [ | Configuration field | Sets steps to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | "kind": "inspect_state", | Configuration field | Sets kind to "inspect_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "description": "Read robot health", | Configuration field | Sets description to "Read robot health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "target": "health", | Configuration field | Sets target to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "detail": "health: CONNECTED (ROS 2: test)", | Configuration field | Sets detail to "health: CONNECTED (ROS 2: test)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | "kind": "inspect_state", | Configuration field | Sets kind to "inspect_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "description": "Read sensor state", | Configuration field | Sets description to "Read sensor state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "target": "sensors", | Configuration field | Sets target to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "detail": "sensors: LIVE (5 of 12 sensor groups with data; joints live)", | Configuration field | Sets detail to "sensors: LIVE (5 of 12 sensor groups with data; joints live)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | "kind": "inspect_state", | Configuration field | Sets kind to "inspect_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "description": "Read robot health", | Configuration field | Sets description to "Read robot health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "target": "health", | Configuration field | Sets target to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "detail": "health: CONNECTED (ROS 2: test)", | Configuration field | Sets detail to "health: CONNECTED (ROS 2: test)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | "kind": "motion", | Configuration field | Sets kind to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "description": "Wave Hand", | Configuration field | Sets description to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "detail": "Wave Hand: VALIDATED (Validated only. Nothing was sent to the robot.)", | Configuration field | Sets detail to "Wave Hand: VALIDATED (Validated only. Nothing was sent to the robot.)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "request_id": "booster_t2-task-1-s4", | Configuration field | Sets request_id to "booster_t2-task-1-s4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "request_state": "VALIDATED" | Configuration field | Sets request_state to "VALIDATED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | "kind": "report", | Configuration field | Sets kind to "report",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "description": "Report the result", | Configuration field | Sets description to "Report the result",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "action_id": null, | Configuration field | Sets action_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "target": null, | Configuration field | Sets target to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "condition": null, | Configuration field | Sets condition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "status": "DONE", | Configuration field | Sets status to "DONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "detail": "Report the result (0 step(s) done)", | Configuration field | Sets detail to "Report the result (0 step(s) done)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "request_state": null | Configuration field | Sets request_state to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | "current_step": null, | Configuration field | Sets current_step to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "updated_at": 1790000000000.0, | Configuration field | Sets updated_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "context_time": 1790000000000.0 | Configuration field | Sets context_time to 1790000000000.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8ea7a58f07c53c"></a>

#### 10.642 Booster_T2/dashboard/frontend/src/test/fixtures/config.ts

- Package and format — · typescript · test/development. 31 lines.
- Role config — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** A complete /api/config body for page tests (Booster feed). */
    2  import type { DashboardConfig } from "@/types/api";
    3  
    4  export const CONFIG: DashboardConfig = {
    5    version: "0.1.0",
    6    feed_robot_id: "booster_t2",
    7    identity: { robot_model: "Booster T2", robot_variant: "T2 · 31 DoF", sdk: "Booster Robotics", ros_distro: "ROS 2 Humble", workstation: "ws" },
    8    mode: "ROS",
    9    mock_scenario: null,
   10    telemetry_hz: 5,
   11    ros_domain_id: 20,
   12    ros_namespace: "",
   13    topics: {
   14      bridge_status: "/b/s",
   15      bridge_capabilities: "/b/c",
   16      teleop_status: "/t/s",
   17      teleop_cmd_vel: "/t/c",
   18      teleop_deadman: "/t/d",
   19      teleop_execute_enable: "/t/e",
   20    },
   21    limits: { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 },
   22    teleop_defaults: { vx: 0.80, vy: 0.30, vyaw: 0.50 },
   23    teleop_watchdog_ms: 500,
   24    deadman_lease_ms: 1000,
   25    stale_thresholds_ms: { robot_state: 1000, robot_states: 3000 },
   26    log_buffer_size: 2000,
   27    robot_topics: { low_state: "/low_state", robot_states: "/robot_states", odometer: "/odometer_state", fall_down: "/fall_down", ai_subtitle: "/ai_subtitle" },
   28    robot_summary_hz: 10,
   29    network: { host: "127.0.0.1", port: 8000, local_only: true, rmw_implementation: "rmw_cyclonedds_cpp" },
   30    execution: { physical_execution_enabled: false, motion_execution_path: false, detail: "dry-run only" },
   31  };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** A complete /api/config body for page tests (Booster feed). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import type { DashboardConfig } from "@/types/api"; | Statement / continuation | Contributes import type { DashboardConfig } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | export const CONFIG: DashboardConfig = { | Assignment / declaration | Sets or initializes state with export const CONFIG: DashboardConfig = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 5 | version: "0.1.0", | Statement / continuation | Contributes version: "0.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | feed_robot_id: "booster_t2", | Statement / continuation | Contributes feed_robot_id: "booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | identity: { robot_model: "Booster T2", robot_variant: "T2 · 31 DoF", sdk: "Booster Robotics", ros_distro: "ROS 2 Humble", workstation: "ws" }, | Statement / continuation | Contributes identity: { robot_model: "Booster T2", robot_variant: "T2 · 31 DoF", sdk: "Booster Robotics", ros_distro: "ROS 2 Humble", workstation: "ws" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | mode: "ROS", | Statement / continuation | Contributes mode: "ROS", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | mock_scenario: null, | Statement / continuation | Contributes mock_scenario: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | telemetry_hz: 5, | Statement / continuation | Contributes telemetry_hz: 5, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ros_domain_id: 20, | Statement / continuation | Contributes ros_domain_id: 20, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ros_namespace: "", | Statement / continuation | Contributes ros_namespace: "", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | topics: { | Statement / continuation | Contributes topics: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | bridge_status: "/b/s", | Statement / continuation | Contributes bridge_status: "/b/s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | bridge_capabilities: "/b/c", | Statement / continuation | Contributes bridge_capabilities: "/b/c", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | teleop_status: "/t/s", | Statement / continuation | Contributes teleop_status: "/t/s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | teleop_cmd_vel: "/t/c", | Statement / continuation | Contributes teleop_cmd_vel: "/t/c", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | teleop_deadman: "/t/d", | Statement / continuation | Contributes teleop_deadman: "/t/d", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | teleop_execute_enable: "/t/e", | Statement / continuation | Contributes teleop_execute_enable: "/t/e", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | limits: { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 }, | Statement / continuation | Contributes limits: { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | teleop_defaults: { vx: 0.80, vy: 0.30, vyaw: 0.50 }, | Statement / continuation | Contributes teleop_defaults: { vx: 0.80, vy: 0.30, vyaw: 0.50 }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | teleop_watchdog_ms: 500, | Statement / continuation | Contributes teleop_watchdog_ms: 500, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | deadman_lease_ms: 1000, | Statement / continuation | Contributes deadman_lease_ms: 1000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | stale_thresholds_ms: { robot_state: 1000, robot_states: 3000 }, | Statement / continuation | Contributes stale_thresholds_ms: { robot_state: 1000, robot_states: 3000 }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | log_buffer_size: 2000, | Statement / continuation | Contributes log_buffer_size: 2000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | robot_topics: { low_state: "/low_state", robot_states: "/robot_states", odometer: "/odometer_state", fall_down: "/fall_down", ai_subtitle: "/ai_subtitle" }, | Statement / continuation | Contributes robot_topics: { low_state: "/low_state", robot_states: "/robot_states", odometer: "/odometer_state", fall_down: "/fall_down", ai_subtitle: "/ai_subti… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | robot_summary_hz: 10, | Statement / continuation | Contributes robot_summary_hz: 10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | network: { host: "127.0.0.1", port: 8000, local_only: true, rmw_implementation: "rmw_cyclonedds_cpp" }, | Statement / continuation | Contributes network: { host: "127.0.0.1", port: 8000, local_only: true, rmw_implementation: "rmw_cyclonedds_cpp" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | execution: { physical_execution_enabled: false, motion_execution_path: false, detail: "dry-run only" }, | Statement / continuation | Contributes execution: { physical_execution_enabled: false, motion_execution_path: false, detail: "dry-run only" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-83a06113595fca"></a>

#### 10.643 Booster_T2/dashboard/frontend/src/test/fixtures/config_import_preview.json

- Package and format — · json · test/development. 23 lines.
- Role config import preview — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "schema_version": 1,
    3    "migrated_from": null,
    4    "changes": [
    5      {
    6        "key": "dashboard.telemetry_hz",
    7        "current": 5.0,
    8        "new": 6.0,
    9        "restart_required": false,
   10        "environment_overridden": false
   11      },
   12      {
   13        "key": "booster_t2.stale.robot_state_ms",
   14        "current": 1000,
   15        "new": 1500,
   16        "restart_required": true,
   17        "environment_overridden": false
   18      }
   19    ],
   20    "unchanged": [],
   21    "rejected": [],
   22    "can_apply": true
   23  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "migrated_from": null, | Configuration field | Sets migrated_from to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "changes": [ | Configuration field | Sets changes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 | "key": "dashboard.telemetry_hz", | Configuration field | Sets key to "dashboard.telemetry_hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "current": 5.0, | Configuration field | Sets current to 5.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "new": 6.0, | Configuration field | Sets new to 6.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "environment_overridden": false | Configuration field | Sets environment_overridden to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "key": "booster_t2.stale.robot_state_ms", | Configuration field | Sets key to "booster_t2.stale.robot_state_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "current": 1000, | Configuration field | Sets current to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "new": 1500, | Configuration field | Sets new to 1500,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "environment_overridden": false | Configuration field | Sets environment_overridden to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "unchanged": [], | Configuration field | Sets unchanged to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "rejected": [], | Configuration field | Sets rejected to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "can_apply": true | Configuration field | Sets can_apply to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bf197cbdafc67b"></a>

#### 10.644 Booster_T2/dashboard/frontend/src/test/fixtures/config_import_rejected.json

- Package and format — · json · test/development. 22 lines.
- Role config import rejected — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "schema_version": 1,
    3    "migrated_from": null,
    4    "changes": [
    5      {
    6        "key": "dashboard.telemetry_hz",
    7        "current": 5.0,
    8        "new": 6.0,
    9        "restart_required": false,
   10        "environment_overridden": false
   11      }
   12    ],
   13    "unchanged": [],
   14    "rejected": [
   15      {
   16        "key": "protected.booster_t2.hardware_acceptance",
   17        "reason": "protected",
   18        "detail": "Runtime and safety facts cannot be configured"
   19      }
   20    ],
   21    "can_apply": false
   22  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "migrated_from": null, | Configuration field | Sets migrated_from to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "changes": [ | Configuration field | Sets changes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 | "key": "dashboard.telemetry_hz", | Configuration field | Sets key to "dashboard.telemetry_hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "current": 5.0, | Configuration field | Sets current to 5.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "new": 6.0, | Configuration field | Sets new to 6.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "environment_overridden": false | Configuration field | Sets environment_overridden to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "unchanged": [], | Configuration field | Sets unchanged to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "rejected": [ | Configuration field | Sets rejected to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "key": "protected.booster_t2.hardware_acceptance", | Configuration field | Sets key to "protected.booster_t2.hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "reason": "protected", | Configuration field | Sets reason to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "detail": "Runtime and safety facts cannot be configured" | Configuration field | Sets detail to "Runtime and safety facts cannot be configured". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "can_apply": false | Configuration field | Sets can_apply to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d5f93e0f9c8395"></a>

#### 10.645 Booster_T2/dashboard/frontend/src/test/fixtures/config_rejected.json

- Package and format — · json · test/development. 22 lines.
- Role config rejected — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "detail": {
    3      "code": "INVALID_REQUEST",
    4      "message": "Configuration change refused: nothing was applied",
    5      "robot_id": null,
    6      "retryable": false,
    7      "details": {
    8        "rejected": [
    9          {
   10            "key": "booster_t2.limits.vx_max",
   11            "reason": "read_only",
   12            "detail": "Safety-relevant: changed only in code review, never from the browser"
   13          },
   14          {
   15            "key": "protected.booster_t2.hardware_acceptance",
   16            "reason": "protected",
   17            "detail": "Runtime and safety facts cannot be configured"
   18          }
   19        ]
   20      }
   21    }
   22  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "detail": { | Configuration field | Sets detail to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "code": "INVALID_REQUEST", | Configuration field | Sets code to "INVALID_REQUEST",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "message": "Configuration change refused: nothing was applied", | Configuration field | Sets message to "Configuration change refused: nothing was applied",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "rejected": [ | Configuration field | Sets rejected to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | "key": "booster_t2.limits.vx_max", | Configuration field | Sets key to "booster_t2.limits.vx_max",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "reason": "read_only", | Configuration field | Sets reason to "read_only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "detail": "Safety-relevant: changed only in code review, never from the browser" | Configuration field | Sets detail to "Safety-relevant: changed only in code review, never from the browser". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | "key": "protected.booster_t2.hardware_acceptance", | Configuration field | Sets key to "protected.booster_t2.hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "reason": "protected", | Configuration field | Sets reason to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "detail": "Runtime and safety facts cannot be configured" | Configuration field | Sets detail to "Runtime and safety facts cannot be configured". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

