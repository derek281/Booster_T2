# Shared dashboard — Stage 28: AI page and robot-neutral AI / task orchestration boundary

| | |
|---|---|
| Built on | Stage 27 (`b504cdd`), [stage21](stage21_runtime_command_guard.md), [stage22](stage22_physical_execution_policy.md), [stage26](stage26_navigation_page.md), [stage27](stage27_manipulation_page.md) |
| Scope | robot-neutral AI context, task / plan-step model, allowlisted action resolution, deterministic mock planner, task orchestration through the common services, robot-scoped AI routes, AI page |
| Result | **PASS** (software). The AI layer proposes and orchestrates; it has no robot authority, cannot reach an SDK, cannot enable physical execution and cannot run protected actions |

## 1. Existing AI architecture (audit)

| Item | Finding |
|---|---|
| Backend | `GET /api/ai/state`: the attached robot's AI conversation (Booster `/ai_subtitle`), from the feed robot, no robot-scoped form (G27) |
| Frontend | `useAiState` (legacy route + identity gate); panels: Booster head-camera slot, voice controls (disabled), conversation, task planning (disabled "no planner"), memory cards, LLM / VLM settings (disabled), "Local LLM / Cloud LLM" selector (disabled) |
| Planner / LLM | none; no provider; no task model; no command hooks |
| G14 (AI part) | subtitle "for Booster T2", Booster camera, Booster topic names; nothing robot-neutral |

## 2. Boundary

```
AI planner (MockPlanner; provider-independent TaskPlanner protocol)
  → AiContext (common snapshots of ONE robot: health, sensors, safety, perception,
               navigation, manipulation, motion catalog, Stage 21 permissions, Stage 22 status)
  → raw proposal (JSON) → PlanProposal (strict schema)
  → allowlisted resolution against that robot's own catalogs and policies
  → run: MotionRequests / ManipulationService / NavigationService of the task's robot
  → RobotAdapter → robot path (Stage 21 guard, Stage 22 policy, the robot's validation)
```

AI modules (`models/ai_tasks.py`, `services/ai_planner.py`, `services/task_service.py`) import no
vendor SDK, ROS, DDS, robot package or runtime (`app.robots.*`), call no `getattr` / `eval` /
`import_module`, and never touch the physical policy or acceptance (architecture tests).

## 3. Common AI context (`GET /api/robots/{robot_id}/ai/context`)

`AiContext{robot_id, name, selected, capabilities, health, software / movement command permission
(the Stage 21 policy's answer and refusal code), simulation availability, sections (health,
sensors, safety, perception, navigation, manipulation: state + detail), actions (domain motion /
manipulation / navigation, id, label, offered software modes, protected, hazard), physical
execution allowed + reasons (Stage 22), issues, current task}`. No vendor fields (tested: no
`sdk_call`, `fsm_id`, `api_id`, topic names). A read builds no runtime (Unitree tested with a factory
that fails if called).

## 4. Task model and state machine

`Task{task_id, robot_id (fixed), intent, mode, status, reason, detail, planner, summary, steps,
current_step, created_at, updated_at, context_time}`.

| Status | Meaning |
|---|---|
| PROPOSED | the planner's output, not checked |
| VALIDATED | every step resolved; the robot is not the active robot (cannot run here yet) |
| READY | validated and the robot is active |
| RUNNING | a step's request is in progress on the robot's path (never without one: model rule) |
| WAITING | stopped before a step: robot switched, a wait condition, or a finished step awaiting the next run |
| COMPLETED | every step done (model rule) |
| FAILED | a step failed (rest skipped) |
| REJECTED | the plan cannot run (invalid, unsupported, protected, physical, mode not offered) |
| CANCELLED | the operator stopped orchestration |

A physical task can only be PROPOSED or REJECTED (model rule). Runs are cooperative and
deterministic: a run dispatches steps until one is in progress; reads only observe; the next run
continues. One started task per robot (`task_conflict`). Tasks live in process memory (20 per robot).

## 5. Plan-step model

`ProposedStep{kind: inspect_state | motion | manipulation | navigate | wait | report, description,
action_id (catalog id pattern), target (fixed set of common reads), pose (navigation), closure,
condition (fixed set: no_active_motion)}`, `extra` forbidden, fields must fit the kind, at most 12
steps. There is no field for an SDK method, code, joints, a robot id or a provider call.
`PlanStep` adds index, status, reason, detail, `request_id` (`{task_id}-s{n}`: correlates the step
with the motion / manipulation / navigation record) and the request state.

## 6. Allowlisted action resolution

Every step is checked against the task robot's fresh context (at proposal and again at run):
physical mode → `physical_execution_disabled`; command step action not in the robot's catalog for
its domain → `invalid_plan` (or `unsupported_capability` when the robot has none); protected →
`action_protected`; mode not offered → `mode_not_offered` (or `runtime_unavailable` when the motion
path's simulation is down); the Stage 21 policy refuses software commands (other than "another robot
is selected") → `runtime_unavailable`. Refusals from the services at run map to the same reasons;
the guard's target mismatch → WAITING `robot_switched` (nothing sent). The orchestrator adds no
guard: it explains in advance what the guards and catalogs would refuse.

## 7. Booster / Unitree

Booster: motion catalog (approved actions simulate through the Booster action port), manipulation
end-effector actions (dry run), no navigation; `mode_damping` protected. Unitree: R1 motion catalog
(`zero_torque`, `damp`, `stand_to_lie` protected), manipulation integration pending, no navigation,
conversation integration pending (409). Plans adapt: the mock planner never substitutes a missing
action (it reports it), so an intent for a capability a robot lacks is not silently mapped.

## 8. Hazardous actions, confirmation, physical

Protected actions (Stage 19 / 24) always resolve to REJECTED `action_protected`, whatever the plan
says. No confirmation dialog was added (the final operator / command-protection policy is Stage 43,
G44). Physical tasks are rejected; the proposal body forbids extra fields (`physical_enabled`,
`hardware_acceptance`, `robot_id` → 422); the AI layer has no code path to the policy or acceptance.

## 9. Simulate mode

Software-only end to end: Booster simulate through its action port's simulation backend on a fake
clock in tests (RUNNING → reads observe → next run continues → COMPLETED), dry run through
validation. Failures (`reject` scenario, closure rejected by the robot), stale state (inspect of
stale sensors → FAILED `stale_context`, nothing dispatched), runtime unavailable (simulation backend
down) are tested.

## 10. Robot switching and task isolation

A task belongs to its robot: tasks are stored per robot; another robot's route never finds it (404);
selecting another robot does not cancel or move it; a run then WAITs `robot_switched` with nothing
sent; switching back and an explicit run continues. Frontend: AI context / tasks / conversation
stores reset on switch, identity gate, per-robot remount, late results dropped, results naming
another robot refused.

## 11. Mock planner

`MockPlanner` (production default, labelled "mock"): deterministic keyword rules over the context's
catalogs ("status" / "check", "wave", "open / close hand", "grasp", "go to X Y", "wait", "damp",
"zero torque", "lie down"). No LLM / VLM or model provider exists. Another planner plugs in through
`TaskPlanner.propose(intent, context) -> raw JSON`. Tests also use a `ScriptedPlanner` for malformed
output (SDK call strings, unknown kinds, extra fields, code, robot ids, joints, non-objects).

## 12. Frontend

PageHeader → Robot Context → AI Availability → Task Intent (software modes only; physical stated
unavailable) → Generated Plan (informational vs command steps, mode, status, reason, request id) →
Task Status (Run / Continue / Cancel only when applicable) → Issues → Recent Tasks → Robot AI
Conversation (robot-scoped). Removed: Booster camera slot, disabled voice / TTS / LLM / VLM
controls and settings, memory placeholders, the legacy `useAiState`.

Routes (all robot-scoped; commands explicit robot only): `GET ai/context`, `GET ai/conversation`,
`GET ai/tasks`, `GET ai/tasks/{id}`, `POST ai/tasks`, `POST ai/tasks/{id}/run`,
`POST ai/tasks/{id}/cancel`. The legacy `GET /api/ai/state` remains as before.

## 13. Tests

Backend `tests/test_ai_tasks.py` (45) plus route classification (identity contract) and the
cancel-route rule. Frontend: AI page (10), task commands (4), architecture (3), isolation (4 rows).

| Level | Covered by |
|---|---|
| A | models, validation, state machine, planner, page, architecture guards |
| B | Booster action port simulation on a fake clock, Unitree without runtime, robot switch through the real guard |
| C | none specific to AI (it reaches robots only through Stages 16–27 paths) |

## 14. Break checks (restored after each; all caught)

Booster SDK import in AI code; Unitree SDK import in AI code; SDK-method field in a plan step;
catalog-external action dispatched; physical mode accepted; frontend requesting physical; protected
action auto-approved; task A found and run through B; active robot's context used after a switch;
AI ignoring the guard's refusal; guard removed from the motion path; physical relabelled as software
(Stage 22 bypass); unsupported navigation dispatched; Unitree runtime built during an AI read; late
task result shown after a switch; AI context identity gate removed.

## 15. Gaps

- **G14**: AI robot-neutral (**AI part closed**). Overview (G41), Teleop, the Motions robot-model
  panel and Settings still read the Booster-shaped telemetry snapshot: reduced, not closed.
- **G27**: robot-scoped AI routes exist (**closed**); the legacy alias remains.
- New **G54**: no LLM / VLM planner or provider is integrated (deterministic mock only); AI tasks are
  in process memory; no operator confirmation step (Stage 43, G44).

## 16. Stage 29 entry criteria

Stages 23–28 committed and green; every robot-neutral page reads through the shared robot-scoped
hook; commands (motion, manipulation, navigation, AI tasks) are robot-scoped and guarded; a replay
stage can consume the common models (sensors, safety, perception, navigation, manipulation, tasks)
without robot-specific fields.
