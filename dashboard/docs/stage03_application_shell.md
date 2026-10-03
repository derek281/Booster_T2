# Shared dashboard — Stage 03: application shell

| | |
|---|---|
| Built on | Stage 01 ([architecture](stage01_dashboard_architecture.md)), Stage 02 ([design system](stage02_design_system.md)) |
| Scope | shell structure only: frame, sidebar, top bar regions, content viewport, page title area. No robot integration |
| Pre-correction | Offline is muted grey (`neutral`), distinct from red Error (`ed54f43`) |

## 1. Shell layout

```
┌──────────────┬──────────────┬──────────────────────────────────────────┬────────┐
│ brand        │ active robot │ global status                             │ clock  │  top bar
│ Control      │ ACTIVE ROBOT │ [MOCK] Robot · ROS 2 · Backend │ App State │        │  (--topbar-height)
│ Center       │ Booster T2   │ Execution · Teleop · Mode │ Warnings/Errors│        │
├──────────────┼──────────────┴──────────────────────────────────────────┴────────┤
│ sidebar      │ link banners (backend link down / protocol error)                 │
│ 12 pages     ├───────────────────────────────────────────────────────────────────┤
│ (PAGES)      │ <main id="main-content" class="content">  ← the only scroll area   │
│              │   PageHeader (title · badges · subtitle | actions)                │
│ v… · mode  « │   page panels                                                      │
└──────────────┴───────────────────────────────────────────────────────────────────┘
```

| Part | File | Notes |
|---|---|---|
| Routes + page registry | `app/App.tsx`, `app/routes.tsx` | `PAGES` is the single registry (12 locked pages); unknown paths redirect to `/overview`; `pageForPath()`, `documentTitle()` |
| Frame | `layouts/DashboardLayout.tsx`, `styles/layout.css` (`.shell`) | CSS grid: top bar spans both columns; sidebar + content below |
| Sidebar | `layouts/Sidebar.tsx` | Generated from `PAGES`. Active page: accent fill + `aria-current="page"`. Collapsed: icons with title tooltips. Footer: version · mode, collapse toggle |
| Collapse behaviour | `layouts/useSidebarCollapsed.ts` | Follows the viewport (`max-width: 1099px` → collapsed) until the user toggles; the toggle is then remembered (`dashboard.sidebar.collapsed`) |
| Top bar | `layouts/TopStatusBar.tsx` | Four regions, in order: brand, active robot, global status, clock |
| Robot identity area | `layouts/RobotIdentityArea.tsx` | Shows `identity.robot_model` / `robot_variant` from `/api/config`, "Unknown" (faint) until loaded |
| Global status area | `<section aria-label="Global status">` in the top bar | Connection hops, state pills, warning/error counts (link to Logs) |
| Content viewport | `<main id="main-content" class="content">` | The only scroll container. Resets to the top and sets the tab title on each route change. A skip link jumps to it |
| Link banners | `DashboardLayout` | Backend link down (error tone) and protocol mismatch (warn tone), above the content |
| Page title area | `components/PageHeader.tsx` | Every page starts with it (§2) |
| Render errors | `ErrorBoundary scope="Page"` | A crashing page does not take the shell down |

## 2. Page title area

```tsx
<PageHeader
  title="Sensors"
  subtitle="View sensor data and status (read-only)"
  badges={<span className="source-badge tone-mock">MOCK</span>}
  actions={<>…page tools…</>}
  className="sensors__header"        // optional page hook
  actionsClassName="sensors__tools"  // optional page hook for tool rules
  stacked                            // optional: subtitle under the title row
/>
```

Rules:

* One `PageHeader` per page, first child of `.page`. No hand-written `<h1>`.
* `badges` hold page-level state next to the title: data source (MOCK), mode, dry-run. Robot
  identity is **not** repeated here; it lives in the top bar.
* `actions` hold page tools (view options, refresh, export). Robot commands do not go in the
  header.
* Page stylesheets may add rules on the `className` / `actionsClassName` hooks (gaps, control
  sizes) but not re-define the header layout.

All twelve routes now use it. Eight pages (Teleop, Motions, Sensors, Perception, Navigation,
Manipulation, AI, Settings) moved from hand-written headers, and eight copies of the same
header/title/tools CSS were removed. Overview's MOCK label moved from the right side to beside
the title, as on Teleop.

## 3. Robot identity and active robot

* The top bar always shows which robot the dashboard is serving (Stage 01 §10). The brand is now
  product-level ("Control Center · Humanoid robots"); the shell no longer hard-codes "Booster T2".
* Stage 03 reads the identity the backend already sends (`/api/config` → `identity`). That is
  still Booster-only on the backend, so the area currently shows "Booster T2 · T2 · 31 DoF".
* **Stage 04** replaced the contents of `RobotIdentityArea` with the robot registry selector
  (see [stage04_multi_robot_selector.md](stage04_multi_robot_selector.md)). The location stays;
  the not-yet-loaded state is now "Loading robots…".

## 4. Global status area

Unchanged content, now a named region. It shows Booster/ROS-specific hops and pills (Robot, ROS
2, App State, Execution, Teleop, Mode). Making them robot-neutral needs the common connection
and health models (Stages 10–11); until then they stay as they are.

## 5. Responsive behaviour

* Desktop-first. Below 1100 px the sidebar starts collapsed (icons only), unless the user chose
  otherwise.
* ≤ 1500 px: tighter top-bar spacing; the robot variant line is hidden.
* The global status region scrolls horizontally if it does not fit; the brand, robot and clock
  regions keep their size.
* ≤ 720 px: smaller content padding.

## 6. Not changed

* Sidebar entries, order and icons (Stage 01 §10). No capability badges in the sidebar yet.
* The content of the global status area (Stages 10–11) and the selector behaviour (Stage 04).
* Page bodies. Page subtitles still mention Booster T2 in places (Stage 01 G14, per page).

## 7. Stage 04 entry criteria

* Frontend vitest (incl. `layouts/Shell.test.tsx`, `app/routes.test.ts`), `tsc -b` and
  `npm run build` pass.
* Stage 04 works inside `RobotIdentityArea` and the robot registry services. It does not change
  the shell frame, the page title area or the sidebar.
