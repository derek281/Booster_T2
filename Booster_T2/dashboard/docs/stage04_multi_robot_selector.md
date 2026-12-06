# Shared dashboard — Stage 04: multi-robot selector

| | |
|---|---|
| Built on | Stages 01–03 ([architecture](stage01_dashboard_architecture.md), [design system](stage02_design_system.md), [shell](stage03_application_shell.md)) |
| Scope | robot list, active robot, selection, selector states, shell synchronisation |
| Out of scope | robot-aware pages and data (Stage 05+), Unitree runtime (Stage 09), commands |

## 1. Existing selector architecture (found)

| Piece | Before Stage 04 | After Stage 04 |
|---|---|---|
| Backend active robot | `RobotRegistry._active_robot_id` in the module-level `registry` (default `booster_t2`) | unchanged |
| Change endpoint | `POST /api/robots/active/{id}`: 404 unknown, 409 not selectable | unchanged |
| Selectable rule | `RobotAdapter.selectable` (`integration_state` ∈ {active, available}) | one rule in `RobotDescriptor.selectable` (computed field, also sent to the browser); the adapter delegates to it |
| Frontend service | `services/robots.ts`, raw `fetch` (no timeout, no `ApiError`) | removed; `api.robots.{list, active, select}` in the shared `apiClient` |
| Frontend state | local `useState` inside `RobotSelector`; `window.location.reload()` after a change | `stores/robotStore.ts` (one source of truth), no reload |
| Selector | not mounted; disabled only `integration_pending` | mounted in the top-bar robot area; disables every non-selectable robot and says why |
| Top-bar identity | `RobotIdentityArea` showed `/api/config` identity (Stage 03) | `RobotIdentityArea` holds the selector; selector and identity are the same element |

## 2. Robot API used

| Call | Use |
|---|---|
| `GET /api/robots` | registered robots: `id`, `name`, `manufacturer`, `model`, `integration_state`, `selectable`, `capabilities`, … |
| `GET /api/robots/active` | `{ robot }`: the active robot |
| `POST /api/robots/active/{id}` | change the active robot; returns `{ robot }` |

Backend change (additive): `RobotDescriptor` gains the computed field `selectable`. No new
endpoints.

**Active-state lifetime.** The registry keeps the active robot in backend process memory:

* it survives across requests and is shared by every browser tab;
* it resets to Booster T2 when the backend restarts;
* other open tabs see a change on their next load (no push yet; G21).

## 3. Active-robot state ownership

`stores/robotStore.ts` (Zustand, already the project's store library) is the only frontend copy.

| Field | Meaning |
|---|---|
| `robots` | registry list, in backend order |
| `active` | the active robot (an entry of `robots`), or `null` when not loaded / invalid |
| `status` | `idle → loading → ready \| error` |
| `error` | why the registry could not be loaded |
| `pending` | robot whose selection request is in flight |
| `selectError` | why the last selection failed |
| `load()`, `select(id)` | the only ways to change it |

Rules:

* Components read the store; no page or component keeps its own active-robot copy.
* The backend decides. The store sets `active` only from a backend response.
* `select()` does not send a request for a robot whose `selectable` is false. It shows the
  reason instead.

## 4. Selector lifecycle

1. `App` calls `load()` once at startup (guarded for StrictMode).
2. `load()` fetches the list and the active robot in parallel. It reports an error for:
   * a failed request;
   * an empty registry;
   * an active id that is not in the list.
3. The selector renders the list with the active robot selected.
4. On change, `select(id)` checks `selectable`, then sends `POST`. While it runs, the selector
   is disabled and shows "Switching…".
   * **Success:** the store sets `active` from the response, and the shell updates at once
     (no reload).
   * **Failure:** `active` is unchanged, and `selectError` is shown under the selector.

## 5. Top-bar integration

```
brand | ACTIVE ROBOT                | global status | clock
      | [Booster T2 ▾] [1 PENDING]  |
      | Booster Robotics · T2       |
```

* `RobotIdentityArea` (Stage 03 location) renders `RobotSelector`. There is one `<select>` in the
  app.
* The `1 PENDING` badge (tone `pending`) is visible while the list is closed. Its tooltip names
  each pending robot and why.
* The select's tooltip states that it changes the active robot only and that pages are not
  robot-aware yet.

## 6. Loading and error behaviour

| Situation | Shown |
|---|---|
| Loading | "ACTIVE ROBOT · Loading robots…" (no robot name) |
| Registry request failed | error text (`role="alert"`) + **Retry** |
| Empty registry | "No robots are registered in the backend" + Retry |
| Active robot not in list | "Backend reports active robot "x", which is not in the registered list" + Retry |
| Selection rejected or failed | "Could not select <robot>: <backend reason>" under the selector; the previous robot stays selected |
| Blocked robot chosen | the reason from `selectionBlockReason()`; no request is sent |

No state is invented: without a valid backend answer the selector shows no robot.

## 7. Booster T2 behaviour

* Booster is the default and only selectable robot (`integration_state: active`).
* Selecting it goes through `POST /api/robots/active/booster_t2`. That only sets the registry's
  active id. It starts no runtime, changes no service, and leaves command ownership unchanged.
* Every page keeps working exactly as before.

## 8. Unitree R1: integration pending

* Listed as "Unitree R1 (integration pending)", disabled in the list, with the tooltip
  "Unitree R1: integration pending. Registered, but the dashboard cannot use this robot yet.",
  and counted in the `PENDING` badge.
* The backend still rejects selection (409). Stage 04 keeps that rule and does not enable
  Unitree.
* Listing or selecting robots never calls `UnitreeR1Adapter.get_runtime()`.
  `tests/test_robot_selection.py` checks that after list, active, rejected select and Booster
  select:
  * the R1 runtime is not loaded and command execution is still disabled;
  * neither `unitree_r1.robot` nor any vendor SDK module is imported.

## 9. Why page bodies are still Booster-specific

> Superseded in part by Stage 05: the banner and page gating now use each payload's own
> `robot_id` ([stage05_robot_scoped_data_identity.md](stage05_robot_scoped_data_identity.md)).


All page data comes from one backend feed (`StatusService` → `DashboardSnapshot` over
`/ws/telemetry`), which is Booster/ROS-shaped and has no `robot_id` (Stage 01 G6). The teleop and
motion endpoints are Booster-only and do not consult the registry (G3, G4). Choosing a robot
therefore changes only the registry's active id and the top bar.

Today this cannot mislead: only Booster is selectable. For when a second robot becomes
selectable, the shell shows a warning banner whenever the active robot differs from the robot
the backend feed reports (`/api/config` → `identity.robot_model`):

> Active robot is Unitree R1, but page data and commands still come from Booster T2. Pages are
> not robot-aware yet.

## 10. What Stage 05 must solve

* A robot-neutral frontend data model keyed by `robot_id` (Stage 01 §8), so that pages read the
  active robot's data and capabilities, not "the" snapshot.
* Pages take the active robot from `useRobotStore`. Capability states come from
  `active.capabilities` and `CapabilityStateBadge`.
* Replace the mismatch banner's source (`config.identity.robot_model`) with the snapshot's
  `robot_id` once Stage 06 adds it.
* Decide how other tabs learn about a change (G21), e.g. an active-robot field in the WebSocket
  hello or snapshot.

## 11. Safety and runtime boundary

* Selection is metadata. No robot SDK call, no runtime construction, no DDS, no command, no
  physical execution.
* G1 (R1 runtime constructor / `network_interface` / DDS start) stays open and assigned to
  Stage 09.
* Not modified:
  * the Unitree runtime (`~/robot_project/unitree_r1`, read only);
  * `R1CommandManager`;
  * the Booster command layer, command routing and safety systems.
* The backend architecture guard (`test_architecture_rules.py`) still passes.
