# Shared dashboard — Stage 26: Navigation page and navigation state / command integration

| | |
|---|---|
| Built on | Stage 25 (`a6cfe01`), [stage21](stage21_runtime_command_guard.md), [stage22](stage22_physical_execution_policy.md), [stage23](stage23_sensor_normalization.md) |
| Scope | robot-neutral navigation read model, robot-scoped goal / cancel commands through the Stage 21 / 22 guards, capability-aware navigation stop (G14), Navigation page |
| Result | **PASS** (software). Neither robot has a navigation interface; both refuse navigation commands |

## 1. Existing architecture (audit)

| Item | Finding |
|---|---|
| Pose | Booster-shaped WebSocket snapshot: `robot_state.odometry` from `/odometer_state`, freshness of the `odometer` topic |
| Map | `OdometryMapPanel`: top-down trail of fresh odometry (telemetry store), zoom / grid / clear view tools |
| Goal, modes, planner, obstacle settings | disabled buttons and empty fields (no navigation stack) |
| Cameras / point cloud | placeholder panels |
| STOP | **G14**: the Navigation "Stop" called `api.teleop(robotId).stop()`: the teleop STOP, sent regardless of any navigation capability |
| Routes | none for navigation |
| Capability | Booster `navigation: unsupported`, Unitree `unsupported` |
| Booster | no map server, localization, planner or goal / cancel interface in this project (no navigation ROS action or topic) |
| Unitree | none in the R1 runtime |

## 2. Common model (`app/models/navigation.py`)

`GET /api/robots/{robot_id}/navigation` → `NavigationSnapshot`: `capability`, `supported`,
`available`, `state` (`UNSUPPORTED`, `UNAVAILABLE`, `IDLE`, `ACTIVE`, `SUCCEEDED`, `CANCELED`,
`FAILED`, `UNKNOWN`), `origin`, `reason`; sections `map`, `localization`, `pose`, `path` (Stage 23
data groups: state, freshness, source, reason, values only for LIVE / STALE); `goal`; `commands`
(`goal`: supported + offered modes, `cancel`: supported); `sources`.

## 3. Pose and goal model

`Pose{frame, x, y, z?, yaw? (rad)}`, finite values, any frame name (no ROS names required).
`NavigationGoalRequest{pose, mode (dry_run | simulate | physical), request_id}` (extra fields
forbidden; the robot is the URL). `NavigationGoalRecord{robot_id, goal_id, request_id, mode, pose,
state, requested_at, updated_at, detail, backend}`: bound to the robot that handled it.

## 4. Robot-scoped command flow (`NavigationService`)

`POST /api/robots/{robot_id}/navigation/goal` and `/cancel`:
1. explicit robot only (`active` → 400 `EXPLICIT_ROBOT_REQUIRED`);
2. the robot's navigation path (`RobotPaths.navigation`, `PathKey` "navigation"); none → 501
   `CAPABILITY_UNSUPPORTED`;
3. Stage 21 guard: goal kind by mode (dry run / simulate = software, physical = movement); cancel =
   stop kind;
4. physical goal → Stage 22 `PhysicalExecutionService.require` (denied: 409 `COMMAND_DISABLED`,
   `physical_execution_disabled`);
5. the modes the robot's navigation offers (`mode_not_offered`): simulation only where the robot
   has a software navigation path;
6. the path; a record naming another robot is refused (503).

## 5. Booster

Navigation unsupported, every command refused (501). The odometry pose is shown (frame `odom`,
`/odometer_state`, Stage 11 freshness), labelled "Odometry pose (frame odom); not localization";
map, localization, path: UNSUPPORTED. No ROS navigation command is invented.

## 6. Unitree

Navigation unsupported, every section UNSUPPORTED, every command refused; a read builds nothing.

## 7. STOP semantics (G14)

Navigation stop = the robot's navigation **cancel** (`commands.cancel`). A robot without one refuses
it (501) and the page shows "Navigation stop: not supported … The teleop STOP (Teleop page) is not
a navigation stop and is not sent from here." The Navigation page no longer calls the teleop client
(architecture-tested: only the keyboard teleop does). Switching robots sends no implicit cancel.
Teleop STOP itself is unchanged (Stage 21).

## 8. Guard integration (tested with a navigation path double)

No robot has a navigation interface, so `tests/navigation_fakes.FakeNavigationPath` (an adapter
double, software only, plans nothing) proves the flow: offline robot → physical goal 503
`robot_offline`, dry run allowed, cancel allowed (stop kind); live robot → physical goal 409 by the
physical policy, path never called; simulate refused when not offered; cancel refused without a
cancel interface (path never called, no teleop publish); goal for a non-active robot → 409 target
mismatch; foreign result → 503.

## 9. Cross-robot isolation

Backend: robot A's pose / goal never in B's snapshot; a goal stays bound to its robot; a switch
cancels nothing. Frontend: navigation store and map trail reset on switch; the trail also restarts
when the pose frame changes; late command results for the previous robot are dropped; a result
naming another robot is refused; identity gate on the snapshot.

## 10. Map UI

Kept (zoom, fit, grid, clear trail: view-only). Now fed by the robot-neutral pose (trail of live
poses only, `navigationStore`), titled with the pose frame; the goal is drawn when the robot reports
one in the same frame; planned-path geometry and map images are not published (legend "N/A" with the
reason). The telemetry-store odometry trail is removed (the map was its only user).

## 11. Frontend

Page: PageHeader → Navigation Availability (state, offered commands) → 2D Map → Localization &
Pose → Goal (record; goal form and navigation stop **only when offered**) → Navigation State & Path
→ Warnings. Removed: disabled mode buttons, camera / point-cloud / planner / obstacle placeholder
panels, the teleop Stop. The Manipulation page's camera slot moved to `components/CameraSlotPanel`.

## 12. Tests

Backend `tests/test_navigation.py` (23) and route / path-key updates (status lists the navigation
path as unsupported; route inventory classifies the two new POST routes: 501 before the guard when
no path exists). Frontend: Navigation page (9), navigation commands (4), architecture (3), isolation
and trail tests updated. Backend 1022, package 114, frontend 340 passed; `tsc -b`, build, pyflakes
clean.

## 13. Hardware-test-later items

`[IMPLEMENTED — TEST LATER]`: the odometry pose from a real T2. Navigation itself cannot be tested
later on hardware either until a robot-side navigation interface exists (G52).

## 14. Break checks (restored after each)

All caught: navigation STOP falling through to teleop STOP (backend route; page), implicit active
target, offline movement goal accepted, physical navigation bypassing Stage 22, fake Unitree
navigation support, old robot trail after a switch, navigation bypassing the Stage 21 guard, robot
A's navigation result shown as B (backend; page).

Visual validation: **NOT PERFORMED** (no browser). G42 open.

## 15. Gaps

- **G14**: navigation STOP is capability-aware and never the teleop STOP (**navigation part
  closed**); Sensors, Safety, Perception and Navigation are robot-neutral; Manipulation and AI still
  read Booster-shaped data (reduced, not closed).
- New **G52**: no robot has a navigation interface (map, localization, planner, goal / cancel); the
  common flow is ready and tested with a double.

## 16. Stage 27 criteria

Stage 27 may start when Stages 23–26 are committed and green: the shared robot-scoped read hook
and the common data-group rules exist for every robot-neutral page; navigation commands, when a
robot gains an interface, plug into `RobotPaths.navigation` without changes to the guards.
