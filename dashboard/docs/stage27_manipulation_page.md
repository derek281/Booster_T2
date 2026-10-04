# Shared dashboard — Stage 27: Manipulation page and robot-neutral manipulation model

| | |
|---|---|
| Built on | Stage 26 (`7b32d3f`), [stage21](stage21_runtime_command_guard.md), [stage22](stage22_physical_execution_policy.md), [stage23](stage23_sensor_normalization.md), [stage25](stage25_perception_page.md) |
| Scope | manipulation capability and read model, the robot's own high-level action catalog, robot-scoped requests through the existing motion path (Stage 21 guard, Stage 22 policy), object targets from common perception outputs, Manipulation page |
| Result | **PASS** (software). Booster: SDK end-effector actions, dry run only. Unitree: integration pending. No low-level arm control exists |

## 1. Existing architecture (audit)

| Item | Finding |
|---|---|
| Page | `ManipulationPage` + `ManipPanels`: Booster mockup layout (camera slot, detections, Booster URDF renders, end-effector / arm-motion / grasp / sequence panels) |
| Data | the Booster-shaped telemetry snapshot (`useSensorView`, `robot_state.joints` in the SDK T2 layout, indices 2–8 / 9–15) and the Booster motion catalog by id (`hand_open_left`, `gripper_*`, `hand_ee_move`) |
| Commands | Open / Close / Custom grasp dry runs through the Motions client (`useMotions().dryRun`); everything else disabled placeholders (grasp presets, arm presets, Cartesian Δ, plan grasp, sequence) |
| Robot text | "Booster T2 rendered from URDF", "T2 SDK", "/low_state", "rt/booster_hand_data", "Control Source: SDK (Built-in)" |
| G14 | the page assumed a Booster: T2 joint indices, Booster action ids and images, shown for any robot |
| Booster | SDK end-effector calls (`ControlGripper`, `ControlDexterousHand`) supported on T2, **not approved in the Booster action port** (no simulation); arm Cartesian motion not supported on T2 (SDK 1.7.3); upper-body custom control excluded by policy; hand state (`rt/booster_hand_data`) not bridged to ROS 2 |
| Unitree | the R1 project (read-only audit) has an arm action service contract (`ExecuteAction(id)`, `ExecuteAction(name)`, `StopCustomAction`, `GetActionList`) reached only through its own C++ gates (commands disabled by default; direct `rt/arm_sdk` / LowCmd forbidden), an arm action state contract (`rt/arm/action/state`: holding, id, name; DDS type unresolved, subscriber not allowed yet) and file-based arm action event views. No arm path through `R1CommandManager`; its catalog file is a sample, not the robot's list |

## 2. Capability model

`ManipulationSnapshot.capability` (never inferred from the robot having arms), derived from the
adapter's declared support and whether its request path exists in this backend:

| State | Meaning | Today |
|---|---|---|
| `available` | the robot's manipulation actions can be requested in the modes they offer | Booster (dry run) |
| `test_later` | implemented against the robot's interface; hardware test later | — |
| `integration_pending` | the robot has a manipulation interface the dashboard does not use yet | Unitree (capability map changed from `unsupported`) |
| `unavailable` | supported, but its path is not reachable in this backend | Booster when its motion path is not attached |
| `unsupported` | no manipulation interface | default |

`supported` = available / test_later / unavailable; `available` = available / test_later.

## 3. Common model (`app/models/manipulation.py`)

`GET /api/robots/{robot_id}/manipulation` → `ManipulationSnapshot`: capability, supported,
available, origin, reason, `execution` (the motion path's facts), `arms[]` and `hands[]` (Stage 23
data groups with `side`; values only for LIVE / STALE; `arms_reason` / `hands_reason` when none),
`activity` (what the robot reports it is running), `targets` + `perception` (dependency),
`actions[]`, `commands` (supported + modes), `last_request` (the robot's own), `issues[]`.
Validators: no request modes without the capability, no action modes without commands, no command
mode that no action offers, no `last_request` of another robot.

Arm state: `ArmValues{side, joints: JointReading[] (names as the robot reports them, any count),
end_effector: Pose | None}`. Hand state: `HandValues{side, kind, closure 0..1, holding, action}`.
No robot joint names, counts or layouts in common code or UI.

## 4. Action catalog

`ManipulationAction{id, label, kind, effector, side, availability, availability_detail, modes,
mode_detail, param, requirement, hazard, protected, extensions}`; kinds: open, close, grasp,
release, reach_preset, carry_posture, arm_preset, cartesian, custom, stop, other. The catalog comes
only from the adapter: Booster maps its motion catalog's `gripper`, `dexterous_hand` and `arms`
entries (SDK call, support class in `extensions`); an unsupported entry is listed with its reason and
`modes: []`. Nothing is added: no grasp presets, arm presets, pick / place sequence or Cartesian
control the robot does not offer.

## 5. Request model and command guards

`POST /api/robots/{robot_id}/manipulation/request` `{action_id, mode, closure?, request_id?}`
(`extra` forbidden: no robot id, joints, pose or Cartesian target; `mode` required) →
`MotionRequestRecord`. `ManipulationService`:

1. explicit robot (`active` → 400 `EXPLICIT_ROBOT_REQUIRED`);
2. manipulation requests offered (`commands.supported`; else 501 `CAPABILITY_UNSUPPORTED`, or 503
   when `unavailable`);
3. action in that robot's manipulation catalog (else 404 `not_in_manipulation_catalog`: a posture
   action, an SDK method name or `LowCmd` never reaches a robot);
4. mode offered by the action (else 409 `mode_not_offered`); `physical` is left to step 6;
5. the common motion service (Stage 18 request identity);
6. the robot's motion path: Stage 21 command guard (target, lifecycle, link), Stage 22 physical
   policy (`physical_execution_disabled`), the robot's own validation (e.g. closure range).

No second guard: steps 5–6 are the Motions page's path. A result naming another robot is refused.

## 6. Execution modes

`dry_run` (validation), `simulate` (the robot's action authority in simulation), `physical`
(refused by the Stage 22 policy). No new taxonomy. The page offers only software modes (typed
`"dry_run" | "simulate"`) and only those the robot offers; Booster: dry run only.

## 7. Booster

Capability `available`. Actions: 4 gripper and 4 hand open / close, 2 custom grasp (closure) —
dry run; hand Cartesian / dual / stop and upper-body custom — listed, not requestable. Arms: left /
right from the Stage 23 joint group (T2 layout groups; no layout → no arms, with the reason); stale
`/low_state` → STALE. Hands and activity: NOT_REPORTED (`rt/booster_hand_data` not bridged). Issues:
end effector installed (gripper vs hand) not verified; no simulation offered.

## 8. Unitree

Capability `integration_pending`: no actions (`GetActionList` not read), no arms (joints are on
the Sensors page), activity INTEGRATION_PENDING (`rt/arm/action/state`), no requests (501). A read
loads no runtime, initializes no DDS and calls no arm action gate (tested with a factory that
fails if called). The Unitree project is not modified.

## 9. Perception dependency

Targets come from the robot's common perception snapshot (`PerceptionService`, Stage 25 model
only): each detection → `ObjectTarget{id (track id), label, source, confidence, bbox, timestamp}`;
no pose is invented for a 2D detection; detector fields (`class_id`) are not copied. No source →
targets NOT_REPORTED / UNSUPPORTED with the reason; stale frame → STALE targets. Manipulation code
imports no perception implementation (architecture test).

## 10. Cross-robot isolation

Backend: snapshots and records are robot-bound (validator, `_same_robot`); `last_request` is
taken from that robot's own motion log; a robot switch sends nothing. Frontend: robot-scoped store
(reset on switch), identity gate, page state remounted per robot, late results dropped, results
naming another robot refused.

## 11. Frontend

PageHeader → Manipulation Availability → Execution Mode → Arm & Hand State → High-Level Actions
→ Object Targets → Current / Last Request → Issues. Controls only for offered actions in the
selected mode. Removed: camera slot (`CameraSlotPanel`), Booster URDF renders, disabled
grasp / arm-preset / Cartesian / sequence placeholders, the "Control Source" and end-effector
selectors.

## 12. No-device test matrix

| Level | Covered by |
|---|---|
| A (pure software) | model validators, capability derivation, catalog mapping, request order, isolation, page rendering, architecture guards |
| B (contract, hardware absent) | Booster motion path with fake ROS feed (dry run, guard, policy), manipulation path double for simulate, Unitree adapter without runtime (spy factory), perception fixtures |
| C `[IMPLEMENTED — TEST LATER]` | Booster arm joint values and end-effector actions on a real T2 (and which end effector is installed) |

Backend `tests/test_manipulation.py` (35); frontend Manipulation page (11), manipulation requests
(4), architecture (4), isolation (4 rows).

## 13. Break checks (restored after each; all caught)

Joint command field in the request (backend) and in the client body (frontend); vendor SDK import
in common manipulation code; fake Unitree manipulation capability; physical silently downgraded;
late robot A result shown on B; identity gate removed (old robot state); arbitrary action id sent
to the robot path; perception implementation imported; buttons for unsupported actions; Booster
field (`sdk_call`) made common; Stage 21 guard removed from the motion path; implicit `active`
target; Stage 22 policy removed from the motion path; Unitree request dispatched while unsupported;
Unitree runtime built during a read.

## 14. Gaps

- **G14**: Manipulation robot-neutral (**manipulation part closed**); AI still Booster-shaped
  (Stage 28).
- New **G53**: R1 arm actions are integration pending (the R1 project's arm action gates and state
  topic; no dashboard path, catalog or state).
- Hand / gripper state of the T2 is not published (part of G53's Booster counterpart, noted in
  issues).

## 15. Stage 28 entry criteria

Manipulation exposes a common catalog and a robot-scoped request path that an AI task layer can
resolve against (no SDK names); the shared robot-scoped read hook and the common data-group rules
exist for every robot-neutral page; Stages 23–27 committed and green.
