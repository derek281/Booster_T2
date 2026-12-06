# Shared dashboard — Stage 20: motion lifecycle, idempotency, failure and recovery

| | |
|---|---|
| Built on | Stage 19 (`2697f7c`), [stage17](stage17_booster_action_interface.md), [stage18](stage18_booster_motion_execution.md), [stage19](stage19_unitree_motion_integration.md) |
| Scope | final common state machine, record consistency, request identity, timeouts, reconnect, restart, robot switch, cancel, audit, failure injection, frontend reconciliation, acceptance matrix |
| Result | **PASS** (software). Hardware-only items are `[IMPLEMENTED — TEST LATER]` (§13) |

## 1. Final common state machine

| State | Kind | Produced by |
|---|---|---|
| `VALIDATED` | terminal | dry run passed (both robots) |
| `REJECTED` | terminal | validation, policy, the robot / gate refused |
| `ACCEPTED` | active | an action authority took the request (reported by backends; not seen yet in practice) |
| `RUNNING` | active | Booster simulation |
| `COMPLETED` | terminal | Booster simulation |
| `ACKNOWLEDGED` | terminal | an RPC accepted the request; no completion is reported (Booster hardware RPC, Unitree R1) |
| `FAILED` | terminal | execution failure / RPC error code |
| `TIMED_OUT` | terminal | a RUNNING request passed its execution deadline |
| `UNCONFIRMED` | terminal | outcome unknown: no RPC response, contact lost, impossible report, backend error |

Excluded because no backend can produce them: `VALIDATING` (validation is synchronous),
`CANCELLING` / `CANCELLED` (neither robot has an action cancel).

## 2. Transition table

Initial: any state except `TIMED_OUT`. Allowed changes: `ACCEPTED → RUNNING | COMPLETED | FAILED |
TIMED_OUT | UNCONFIRMED`; `RUNNING → COMPLETED | FAILED | TIMED_OUT | UNCONFIRMED`; nothing leaves a
terminal state. `check_motion_transition` enforces it; every `MotionRequestRecord` is validated as a
walk of the machine (first state initial, each step allowed, last event = state, `finished_at` set
exactly for terminal states, `physical` only from the hardware backend). The Booster action port uses
the same table (tested). All 81 pairs are tested.

## 3. Request identity / idempotency (G30)

Key: robot + client `request_id` (ids are robot-scoped; the same id on two robots names two requests).
Same action, mode and parameters → the existing request (current state), nothing dispatched; anything
else → 409 `REQUEST_ID_CONFLICT`. Check and dispatch are one step under a per-robot lock (concurrent
duplicates dispatch once — tested with 8 threads). A request refused before it was recorded (guard,
policy, 503) leaves nothing, so a retry with the same id is a new attempt. Window: the path's history
(200 per robot) within one process. The frontend creates one id per operator action and reuses it on
its retry. **G30 closed for motions**; teleop ids stay echo-only by design (streamed setpoints).

## 4. Timeout policy

* HTTP / client timeout (frontend 5 s, or no response): **not** proof of failure. The page retries
  once with the same request id; if still no answer it says the request may have run and reloads
  status and log.
* Execution timeout (per action, Booster port): a RUNNING request past `started_at + timeout_s`
  becomes `TIMED_OUT`; reports and deadlines are applied in time order, so a late result never beats
  the deadline (and an earlier one does), even across a clock jump.
* RPC timeout (Booster status 100, Unitree 3104): `UNCONFIRMED`, never `FAILED` or `COMPLETED`.
* Stale status: a failed status read keeps the last known status visible, marked "Status not current
  … last known state shown"; it is cleared by the next successful read.

## 5. Lost connection / reconnect

Simulation does not depend on the robot link (it never touches the robot). The hardware backends
acknowledge synchronously, so no hardware request is ever left running: a lost response is
`UNCONFIRMED`; `CONTACT_LOST` (simulated) ends `UNCONFIRMED`. Nothing fabricates completion.

## 6. Backend restart

Request history and identity live in process memory: after a restart status has no active or last
request, the log is empty, and a reused id is a new request (tested). The robot's own report
(`/robot_states` actions for Booster) is read again; nothing is invented.

## 7. Robot switch

A → B: B never shows A's request; A's request is not cancelled, stopped or transferred; requests for
A are refused (409) while B is active; switching back shows A's request with its current state
(tested). A late response for A never updates B's view (frontend).

## 8. Cancellation

Unsupported for both robots (`execution.cancel` false, no route, Stop Action disabled "Not
supported"). Teleop STOP is not used as a cancel.

## 9. Audit

Every record: robot_id, request_id, action_id, mode, requested / started / updated / finished times,
events (state, time, reason), final state and message, backend, source, execution_mode, physical.
Logs: one line per lifecycle state reached, `"<robot> <mode> <label> (<request id>): <STATE>"`,
including the terminal state of simulated actions; no raw objects, no secrets.

## 10. Failure injection (deterministic)

Validation reject, runtime unavailable, connection transitional, adapter exception (common error,
no internals), backend exception, timeout, malformed report, stale / foreign report, duplicate
result, late completion, contact lost, robot-switch race (switching refused), backend restart,
request-id collision, concurrent duplicates, client retry after a lost response, RPC error / timeout
/ exception (Unitree real chain). Cancellation race: not applicable (no cancel).

## 11. Table tests

All 81 state pairs; every `RuntimeState` × `ConnectionState` against the real Stage 10 guard for a
simulated request; all lifecycle states in the frontend display; both robot ids; every mode.
Finding: with a RUNNING runtime the Stage 10 guard refuses only CONNECTING / RECONNECTING, so
OFFLINE / STALE / DEGRADED / ERROR still accept commands — harmless for simulation, to be tightened
before physical execution (**G49**, Stage 43).

## 12. Software test matrix

**Level A — pure software (PASS now):** schemas and record consistency; state machine; routing
and identity; idempotency and concurrency; timeouts and ordering; restart; robot switch; failure
injection; Stage 10 guard table; frontend lifecycle display, retry, stale status, isolation.

**Level B — SDK contract / hardware absent (PASS now):** Booster: LocoApiId, bodies, enum values,
RPC codes and `RpcService` shape against the vendored headers; RPC transport with fakes; no ROS /
SDK at import. Unitree: real `R1CommandManager.execute` names and arguments, FSM / task catalogs,
gate and RPC messages, `R1Robot.start` body; the real chain in a fresh interpreter with DDS and
`R1Robot` construction forbidden; catalog and dry runs load nothing.

## 13. Level C — physical hardware `[IMPLEMENTED — TEST LATER]`

* Booster: RPC service name and host node configuration (G47); each approved action's real status
  code and timing (ChangeMode, GetUp, GetUpWithMode, WaveHand, Handshake, HandOnChestGreeting,
  WholeBodyDance, RotateHead); refusals (501 / 502) from real states; physical execution policy and
  protection (Stage 43); completion observation (`GetStatus`) if ever added.
* Unitree: real `R1Robot` with an interface and DDS ownership; initialize / arm (G2); each
  command's RPC on a real R1 (stance, start, lie_to_stand, wave, shake); posture policy against real
  postures; RPC timing and timeouts; a Unitree-owned backend process (G48).
* Both: network loss during real motion; real stop behaviour; operator protection for hazardous
  commands (G17, Stage 43); tightening the lifecycle guard (G49).

## 14. Tests and results

New: backend `test_motion_lifecycle_recovery.py` (state machine, consistency, identity, restart,
switch, failure injection, guard table, audit), Booster package time-ordering tests, Unitree
vendor-name refusal; frontend `services/motionRecovery.test.ts` (ids, retry, stale status,
lifecycle display) and panel lifecycle tests. Results: backend 506, package 114, frontend 277
passed; `tsc -b`, build, pyflakes clean. Consolidated break checks (15 required + 4): all caught.

Visual validation: **NOT PERFORMED** (no browser).

## 15. Gaps

G30 **closed** (motions). New **G49**. Open: G13 hardware part (G47), G2, G17 (protection),
G42, G44, G48.
