# Shared dashboard — Stage 02: frontend design system

| | |
|---|---|
| Built on | Stage 01 (`b36f10a`), [stage01_dashboard_architecture.md](stage01_dashboard_architecture.md) |
| Styling approach | plain CSS + CSS custom properties (unchanged); no CSS framework, no new theme system |
| Source of truth | `frontend/src/styles/tokens.css` (tokens) · `components.css` (shared classes) · `utils/status.ts` (state → tone) |
| Guard | `frontend/src/styles/designTokens.test.ts` |

Every page, panel and later stage uses this system. A page stylesheet holds **layout only**
(grid areas, sizes of page-specific parts). Colours, type, radii, shadows, buttons, inputs and
status display come from here.

## 1. Rules

1. **Raw colours only in `tokens.css`.** No hex, `rgb()`, `hsl()` or `var(--x, fallback)` in
   any other stylesheet. The guard test fails on them.
2. **Every `var(--x)` must be defined.** The guard test fails on undefined variables. That is
   how the Stage 01 gap G10 (`robot-selector.css`) went unnoticed.
3. **Both themes define the same tokens.** Add a colour to `[data-theme="dark"]` and
   `[data-theme="light"]` together (enforced by the guard test).
4. **State colour comes from `toneFor()`**, never from a hand-picked colour. Render states with
   `StatusBadge`, `StatusDot`, `StatePill`, `ConnectionIndicator` or `CapabilityStateBadge`.
5. **Colour is never the only signal.** Every state also has a text label; stale data also uses
   a dashed border or a striped notice.
6. **No decorative animation.** Transitions only for value changes (≤ 0.15 s), e.g. markers or
   switches.
7. Desktop-first. For new CSS, use the breakpoints `1500px`, `900px` and `720px`.

## 2. Tokens

### 2.1 Colour roles (theme-dependent)

| Role | Token |
|---|---|
| Page background | `--bg-app` |
| Sidebar / top bar | `--bg-sidebar`, `--bg-topbar` |
| Panel background | `--bg-panel` |
| Elevated surface (buttons, popovers) | `--bg-panel-raised` |
| Secondary surface (tiles, inputs, wells) | `--bg-inset` |
| Hover surface | `--bg-hover` |
| Border / stronger border | `--border` / `--border-strong` |
| Primary text (titles, values) | `--text-strong` |
| Secondary text (body) | `--text` |
| Muted text (labels, units) | `--text-muted` |
| Faint text (hints, axis) | `--text-faint` |
| Disabled text | `--text-disabled` (= faint) |
| Accent / accent hover / text on accent | `--accent` / `--accent-hover` / `--on-accent` |
| Focus ring | `--focus-ring`, `--focus-ring-width` (global `:focus-visible`) |
| Success / warning / error / info | `--success` / `--warning` / `--error` / `--info` (aliases of the tone palette) |
| Charts | `--series-vx`, `--series-vy`, `--series-vyaw`, `--chart-grid`, `--chart-axis` |
| Shadows | `--shadow-panel`, `--shadow-popover` |

Theme-independent:

| Role | Token |
|---|---|
| Overlay on camera / image / map areas | `--scrim`, `--scrim-strong` (zoom backdrop), text `--on-scrim` |
| Disabled controls | `--opacity-disabled` (0.5) |

Overlays use `--on-scrim` for text, because `--text` is dark in the light theme.

### 2.2 Tone palette

Each tone has a text/dot colour `--tone-*` and a solid fill `--pill-*`. The `.tone-*` class sets
`--tone`, `--pill` and `--pill-text` for the element and its children.

| Tone | Meaning |
|---|---|
| `ok` | healthy, connected, available |
| `info` | informational, transitional (connecting), test later |
| `warn` | needs attention (degraded, reconnecting) |
| `error` | fault, link down, real execution |
| `stale` | data too old to trust |
| `mock` | simulated data |
| `dryrun` | evaluated, not executed |
| `active` | operator intent to execute (deliberately loud) |
| `neutral` | unknown, unavailable, not configured, unsupported, offline |
| `pending` | integration pending (new in Stage 02) |

### 2.3 Robot / system state tokens

These are CSS counterparts of `toneFor()`. The guard test checks that the two agree.

| State (Stage 01) | Token | Tone |
|---|---|---|
| Connected | `--state-connected` | ok |
| Connecting | `--state-connecting` | info |
| Reconnecting | `--state-reconnecting` | warn |
| Degraded | `--state-degraded` | warn |
| Stale | `--state-stale` | stale |
| Offline | `--state-offline` | neutral |
| Error | `--state-error` | error |
| Available | `--state-available` | ok |
| Dry run | `--state-dry-run` | dryrun |
| Unavailable | `--state-unavailable` | neutral |
| Unsupported | `--state-unsupported` | neutral |
| Integration pending | `--state-integration-pending` | pending |
| Test later | `--state-test-later` | info |

Offline is muted grey and error is red (Stage 03 correction). Not being connected is not a fault
by itself; a failed connection reports `ERROR`. Offline, unavailable and unsupported share the
neutral grey, and the text label tells them apart. `DISCONNECTED` (backend socket and link enums)
still maps to error, because it means a link that was up has dropped.

### 2.4 Typography

| Token | Value | Use |
|---|---|---|
| `--font-ui` / `--font-mono` | Inter… / JetBrains Mono… | UI text / numbers (`.mono`, tabular figures) |
| `--fs-2xs` | 10.5px | compact tile status |
| `--fs-xs` | 11px | meta, captions, badges |
| `--fs-sm` | 12.5px | secondary text, tables, controls |
| `--fs-md` | 13.5px | body (default) |
| `--fs-lg` | 16px | panel titles |
| `--fs-value` | 22px | large numeric readouts |
| `--fs-xl` | 26px | page titles, metric values |
| `--fw-regular` / `--fw-medium` / `--fw-bold` | 400 / 600 / 700 | |
| `--lh` / `--lh-tight` | 1.4 / 1.1 | body / large numbers |

### 2.5 Spacing, radii, layout

| Token | Value |
|---|---|
| `--space-1` … `--space-7` | 4, 8, 12, 16, 20, 24, 32 px |
| `--radius-sm` | 4px: buttons, inputs, badges |
| `--radius-md` | 6px: small surfaces |
| `--radius` | 8px: panels, tiles |
| `--radius-lg` | 10px: large cards |
| `--radius-pill` | 999px: chips |
| `--sidebar-width`, `--sidebar-collapsed`, `--topbar-height` | shell geometry (Stage 03) |

## 3. Shared classes and components

| Need | Use |
|---|---|
| Page frame and title | `.page`, `PageHeader` (`.page-header__*`) |
| Card / panel | `Panel` (`.panel`, header, meta, body; `frozen` shows stale notice) |
| Section title inside a panel | `SectionHeader` (`.section-header`) |
| Status badge / chip | `StatusBadge` (`solid` or `soft`, `sm` or `md`), `.chip` for a rounded outline |
| Dot + text status | `StatusDot` |
| Capability state (Stage 01 §9) | `CapabilityStateBadge state="UNSUPPORTED"` (new). States and labels in `types/uiStates.ts` |
| Connection hop | `ConnectionIndicator` |
| Top-bar state | `StatePill` |
| Key/value rows | `TelemetryValue` (`.tv`), `.flag`, `BoolIndicator` |
| Metric with scale | `MetricCard` |
| Health / capability tiles | `.tile-grid`, `.tile`, `SubsystemCard`, `CapabilityCard` |
| Data age | `DataAgeIndicator` |
| Empty / error state | `EmptyState`, `.inline-error` |
| Buttons | `.btn` + `--accent` / `--primary` / `--danger` / `--ghost` / `--on` / `--sm` / `--block` |
| Inputs | `.input`, `.select` (+ `--sm`), `.range` |
| Tables | `.table-wrap` + `.data-table` (`--dense`) |
| Layout | `.stack` (column), `.cluster` (wrapping row), `.grid-auto` (auto-fill grid). Override `--stack-gap`, `--cluster-gap`, `--grid-min`, `--grid-gap` per use |

Button rules:

* At most one `.btn--primary` per view.
* `.btn--danger` is for STOP and other destructive actions. STOP is never hidden or disabled
  while a command path is connected (Stage 01 §7).
* Disabled buttons keep a `title` that says why.

`CapabilityStateBadge` and `types/uiStates.ts` (`ConnectionState`, `CapabilityUiState`) are not
used by pages yet. Stages 04 and later use them instead of new ad hoc labels.

## 4. What Stage 02 changed

* `tokens.css` gained:
  * the `pending` tone and pill;
  * `--state-*` tokens;
  * semantic aliases (`--success`, `--warning`, `--error`, `--info`, `--accent-hover`);
  * focus and disabled tokens;
  * scrim and `--on-scrim`;
  * `--shadow-popover` (theme-specific);
  * `--space-6/7`, `--radius-md/lg/pill`;
  * `--fs-2xs`, `--fs-value`, font weights, line heights.
* `components.css` now owns all shared button variants. `.btn:disabled` was duplicated in
  `motions.css` and `manipulation.css`, and `.btn--accent` lived in `motions.css`; all three
  moved here. It also adds `.btn--primary`, `.btn--danger`, `.btn--block`, form controls,
  `.chip` and the layout primitives.
* Page stylesheets now use tokens for:
  * their remaining raw colours and overlays;
  * the undefined `--space-6` fallback (`navigation.css`);
  * exact-value font sizes and radii.

  Camera, map and depth overlays now use `--on-scrim` text. In the light theme they used to show
  dark text on a dark scrim.
* Settings uses `.select` / `.range` instead of the page-local `.sselect` / `.srange`. Its theme
  select now has the standard border instead of an accent border.
* `RobotSelector`: styling only. It uses the shared `.select`; `robot-selector.css` has no
  undefined tokens or raw colours; the state label is coloured by `--state-*` per
  `data-state`. It is still not mounted (Stage 04). This resolves Stage 01 gap G10.
* Visual changes on existing pages are intentionally small:
  * overlay text in the light theme;
  * light-theme popover shadow;
  * the navigation pose gap (28 → 24 px);
  * manipulation disabled opacity (0.45 → 0.5);
  * no hover highlight on disabled buttons;
  * the Settings theme select border.

## 5. Not changed (tracked for Stage 44, UI harmonization)

* Page-local control families still exist and should move to `.btn` variants:
  * `.mbtn`, `.mtoggle__btn` (manipulation);
  * `.navctl__btn` (navigation; its STOP matches `.btn--danger`);
  * `.acard__btn`, `.model__zoom-btn` (motions);
  * `.aivoice__micbtn` (AI).
* `.imu__table` duplicates part of `.data-table`.
* Existing page breakpoints vary (1600/1500/1400/1250/1000/900/860/800/720 px).
* A few one-off font sizes in page and shell CSS (10, 15, 17, 19, 20, 24 px) are tied to
  specific layouts.
* Some non-disabled `opacity` values (0.4–0.85) dim placeholders or inactive parts; they are not
  disabled states.

## 6. Stage 03 entry criteria

* Frontend vitest, `tsc -b` and `npm run build` pass. The design guard is part of vitest.
* Stage 03 (application shell) builds on `--sidebar-width`, `--topbar-height`, `.page`,
  `Panel`, the tone and state tokens, and `CapabilityStateBadge` for unsupported or pending
  areas. It adds no new colours outside `tokens.css`.
