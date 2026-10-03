# Shared dashboard — Stage 22: physical execution policy and hardware-absent acceptance

| | |
|---|---|
| Built on | Stage 21 (`1377935`), [stage17](stage17_booster_action_interface.md)–[stage21](stage21_runtime_command_guard.md) |
| Scope | one explicit physical-execution gate, hardware acceptance state, backend configuration state, status, bypass prevention, acceptance harness and checklist |
| Result | **PASS** (software). Nothing executes physically; hardware acceptance `[IMPLEMENTED — TEST LATER]` |

## 1. Goal

Make physical execution depend on many explicit prerequisites, deny it by default, and make it
impossible to enable by accident — while proving the software side of a future enable path works.

## 2. Current physical policy

`app/services/physical_policy.py`: `PRODUCTION_POLICY` — hardware acceptance `NOT_ACCEPTED` for
Booster T2 and Unitree R1, project switch `policy_enabled = False`. **Physical execution is denied
for every robot in every state**, including connected, running and healthy.

## 3. Prerequisite model

| Key | Met when |
|---|---|
| `physical_requested` | the request's mode is `physical` |
| `supports_physical` | the robot has a hardware adapter for its action authority |
| `backend_configured` | that adapter is configured (Booster: RPC service; Unitree: interface + DDS owned) |
| `policy_enabled` | the project switch (false) |
| `target_active` | the robot is the active robot |
| `not_switching` | no switch in progress |
| `runtime_ready` | runtime RUNNING |
| `link_connected` | command path CONNECTED (not connecting / reconnecting / offline / error / degraded) |
| `telemetry_fresh` | not STALE |
| `capability_available` | the motions path is available |
| `robot_prerequisites_met` | every robot-specific prerequisite met (unknown = not met) |
| `hardware_accepted` | hardware acceptance `ACCEPTED` |

`decide()` is pure: allowed only if all twelve are met (4096-combination truth table: exactly one
passes). The lifecycle keys come from the Stage 21 command policy for the movement kind.

## 4. Hardware acceptance state

`HardwareAcceptance` = `NOT_ACCEPTED` | `ACCEPTED`, per robot, in code (`PRODUCTION_ACCEPTANCE`).
Not toggleable from the dashboard, the API or the environment. Malformed data (non-enum values,
non-bool switch) is refused at construction, never read as accepted.

## 5. Backend configuration state

Booster: `RosRpcActionBackend` installed, unconfigured (no RPC service name / host node; G47).
Unitree: configured only with an interface and `DASHBOARD_UNITREE_R1_INITIALIZE_DDS` (DDS owned);
these declare a transport, they never enable commands.

## 6. Booster rules

Robot-specific prerequisites: action interface loaded; the action port's own physical switch
(`physical_enabled`, built false). Order of a physical request: command guard (movement) → catalog →
physical policy → Booster validation → port (its own physical gate) → RPC backend.

## 7. Unitree rules

Robot-specific prerequisites: commands enabled (adapter `command_execution_enabled`, false in the
registry), runtime loaded, initialized and armed (from an already loaded runtime's
`get_command_status()`; unknown otherwise — never faked), DDS owned. Status never builds `R1Robot`.
Order: guard → catalog → physical policy → protection → `UnitreeR1Adapter.execute_command`
(refuses while commands are disabled) → `R1CommandManager` gate.

## 8. Default deny

Production: `create_app()` without a policy → `PRODUCTION_POLICY`. Separate facts are reported —
`software_execution_ready`, `physical_backend_configured`, `hardware_acceptance`,
`physical_policy_enabled`, `physical_execution_allowed` — never collapsed.

## 9. Test-only injection

`create_app(..., physical_policy=PhysicalExecutionPolicy(acceptance={...: "ACCEPTED"},
policy_enabled=True))`: tests only (architecture test: production code constructs no other policy,
`main.py` calls `create_app()`). Used to prove an accepted robot still needs every other gate: with
the Booster port's physical switch off it is refused (`robot_prerequisites_met`); an accepted Unitree
that is not armed is refused.

## 10. Future enable path

With an accepting policy, a configured fake RPC transport and a port built with its physical switch
on, a connected Booster request reaches the (fake) RPC: `ACKNOWLEDGED`, backend `hardware`,
`physical: true` — and is still refused when the robot goes offline, for protected actions, and by
validation. Production state still denies. No real hardware is used.

## 11. Frontend

Motions → Execution Control → "Physical Execution": DISABLED badge, "ACCEPTANCE NOT ACCEPTED", the
unmet reasons in operator words ("Hardware backend not configured", "Physical execution disabled
by project policy", "Hardware acceptance pending (NOT_ACCEPTED)", …), robot-specific prerequisites
(Booster port switch NOT MET; R1 enabled NOT MET, initialized / armed UNKNOWN). No enable control
anywhere (tested); simulation stays usable.

## 12. API / status

`GET /api/robots/{robot_id}/motions/status` → `physical` (`PhysicalExecutionStatus`); the catalog's
`execution.physical_execution` = policy allowed ∧ the robot's own physical switch. Refusal: 409
`COMMAND_DISABLED`, `details: {reason: physical_execution_disabled, missing, hardware_acceptance,
physical_backend_configured}` (after any 503 from the command guard).

## 13. Bypass prevention (tested)

Extra request fields (`physical`, `hardware_acceptance`, `policy_enabled`), mode `physical`, the
legacy `/api/motions/*` route, the `active` alias (400), a direct `MotionRequests` call, repeated
reads (no cached decision), switching, malformed acceptance data, every plausible environment
variable (`ENABLE_REAL_ROBOT`, `DASHBOARD_PHYSICAL_EXECUTION`, …: the backend reads no such name —
AST audit of every environment read).

## 14. Physical acceptance checklist (later, on real hardware)

**Booster T2** — each `[IMPLEMENTED — TEST LATER]` where software exists:
network reachability; RPC service name and host node (G47); built-in action catalog against the real
robot; a known-safe action (e.g. head center, wave) acknowledged; command refusal when disconnected;
STOP behaviour (teleop core); RPC timeout (100 → UNCONFIRMED); link loss during an action; completion
status (not reported by the SDK; `GetStatus` polling not implemented); physical limits; restart
recovery; then set acceptance and policy in code, under review.

**Unitree R1**: Ethernet / DDS connection with ownership; `R1Robot` construction; state reader;
`initialize` and `arm` (not reachable from the dashboard, G2); a safe high-level action (stance from
damp) acknowledged; StopMove (`stop_motion`); link loss; completion status (not reported); restart
limitations; DDS no-shutdown behaviour (G18); then acceptance and policy in code.

## 15. `[IMPLEMENTED — TEST LATER]`

Booster RPC hardware backend; Unitree `R1Robot.command` physical dispatch; physical prerequisite
facts from real runtimes (Unitree initialized / armed); every item of §14.

## 16. Tests and Stage 23 entry criteria

`tests/test_physical_policy.py` (37): truth table, single unmet prerequisites, production deny,
malformed data, Booster / Unitree status (no runtime built), acceptance alone, complete enable path
with fake RPC, accepted Unitree not armed, bypasses, switching, environment audit, override leak,
lifecycle prerequisites at policy level, Unitree prerequisite keys. Frontend +5. Backend 903,
package 114, frontend 286 passed; build, `tsc -b`, pyflakes clean. Break checks (restored), all
caught: acceptance check removed, backend-configured check removed, offline / stale / runtime
prerequisite removed, Unitree arm check removed, a physical-enable button, physical through the
legacy route, acceptance leaking into production, an environment variable enabling the policy.

Visual validation: **NOT PERFORMED** (no browser).

Stage 23 may start when this stage is committed and green; physical execution stays denied until a
hardware-acceptance stage, on real robots, completes §14 and changes the policy in code.
