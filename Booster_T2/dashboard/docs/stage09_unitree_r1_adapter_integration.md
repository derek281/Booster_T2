# Shared dashboard — Stage 09: Unitree R1 adapter / runtime integration

| | |
|---|---|
| Built on | Stages 01–08 ([architecture](stage01_dashboard_architecture.md), [common API](stage06_common_backend_api.md), [adapter framework](stage07_robot_adapter_framework.md), [Booster integration](stage08_booster_t2_adapter_integration.md)) |
| Baseline | `38987a0` (Stage 08): backend 239 passed, frontend 153 passed (26 files) |
| Unitree project | `~/robot_project/unitree_r1` at `c9479a5`: read only, unchanged |
| Goal | resolve G1: build the real `R1Robot` correctly, lazily and traceably behind `UnitreeR1Adapter` |
| Out of scope | Unitree data/command paths and pages, making R1 selectable, connection lifecycle (10), command protection (43), physical execution |

Code: `app/robots/unitree_r1/` (`adapter.py`, `runtime.py`, `__init__.py`). Tests:
`tests/test_unitree_r1_adapter.py`, `tests/unitree_contract.py`.

## 1. Real Unitree runtime (audit, read from source)

| Item | Verified fact (file) |
|---|---|
| Constructor | `R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True)` (`robot.py`). `network_interface` is required |
| DDS at construction | `R1StateReader(network_interface, initialize_dds)` calls the process-global `ChannelFactoryInitialize(0, network_interface)` in its constructor when `initialize_dds` (`state_reader.py`). The command client is built with `initialize_dds=False` |
| Command authority | `self.command = R1CommandManager(command_client=self.command_client)`, attribute **`command`** (confirmed). `self.command_client = R1AuditedLocoClient(...)`, `self.state = R1StateReader(...)` |
| Command chain | `R1CommandManager.execute(name, **kwargs)` (named dispatcher with aliases; `stop` → `stop_motion`) → `R1AuditedLocoClient(R1LocoClient)` (audit record per command) → `R1LocoClient` (`check_execution_gate`: enable_commands ∧ initialized ∧ armed; velocity, posture, stop, task policies) → `unitree_sdk2py.r1.loco.r1_loco_client.LocoClient` (created in `initialize()`) |
| Session commands | `initialize()`, `arm()`, `disarm()` are `R1CommandManager` methods, not `execute()` names (G2) |
| Lifecycle | **none**. `R1Robot.start()` is a robot command (`self.command.start()`, locomotion start). `start_state_reader()` creates the DDS subscribers (`rt/lowstate`, `rt/secondary_imu`). There is no `stop`, `close` or `shutdown` for the state reader or DDS |
| Construction side effect | `R1AuditedLocoClient.__init__` writes a `SESSION_CREATED` audit record under the Unitree project's `logs/` |
| Import side effect | importing `unitree_r1.robot` imports `unitree_sdk2py` (installed here) and reads `config/r1_joint_mapping.json`; it starts no DDS |
| Read APIs | `get_joint_states()`, `get_imu_state()`, `get_stream_health()`, `get_diagnostics()`, `get_snapshot()`, `get_command_status()`, `get_system_status()` (dicts) |
| Commands enable | only at construction (`enable_commands`); then `initialize()` and `arm()` are required before any RPC |
| Arm-action dashboard status | `arm_action_dashboard_adapter.load_dashboard_view(path=data/arm_action_events/consumer_latest.json)`: file based, no runtime needed; not used by the dashboard yet |
| Network interface source | no config file or environment variable in the Unitree project; its CLI takes `--interface <name>` (no default) and DDS init is an explicit `--initialize-dds` opt-in (`scripts/r1_cli.py`). The project's env convention is `UNITREE_R1_ROOT` (`config/unitree_r1_env.sh`) |

## 2. G1 (before Stage 09)

`UnitreeR1Adapter.get_runtime()` called `R1Robot(enable_commands=…)`: missing the required
`network_interface` (real call: `TypeError`), and with the default `initialize_dds=True` it
would have started DDS in the backend process. The adapter tests passed only because their
`FakeRuntime(*, enable_commands=False)` had a different constructor. The workspace path was an
absolute `/home/member1/...` literal (G12).

## 3. Network interface and DDS configuration

`app/robots/unitree_r1/runtime.py` `UnitreeR1RuntimeConfig.from_env()`:

| Setting | Source | Default | Meaning |
|---|---|---|---|
| network interface | `DASHBOARD_UNITREE_R1_INTERFACE` (new; the Unitree project has no config for it) | unset | unset/blank = runtime **unavailable**; never guessed, no placeholder |
| DDS ownership | `DASHBOARD_UNITREE_R1_INITIALIZE_DDS` (new; mirrors the CLI's `--initialize-dds`) | `false` | true = this backend calls `ChannelFactoryInitialize` for that interface |
| workspace | `UNITREE_R1_ROOT` (existing Unitree convention) | `~/robot_project/unitree_r1` | where `src/unitree_r1` is imported from |
| commands | adapter constructor only | disabled | **no** environment variable enables Unitree commands |
| audit | fixed | enabled | as the Unitree default |

With no physical R1 and no interface configured, the dashboard runs normally; the R1 status reads
"R1Robot runtime not loaded (lazy; no network interface configured
(DASHBOARD_UNITREE_R1_INTERFACE))" and `get_runtime()` raises `UnitreeRuntimeUnavailable`
cleanly (nothing built, nothing imported).

## 4. Runtime factory

`UnitreeR1RuntimeFactory` is the one place that constructs `R1Robot`:

```python
robot_class(network_interface=config.network_interface,   # required, from configuration
            enable_commands=enable_commands,               # from the adapter (False in the registry)
            initialize_dds=config.initialize_dds,          # explicit opt-in
            audit_enabled=config.audit_enabled)
```

* `robot_class_loader` (default `load_r1_robot_class`) imports `unitree_r1.robot` lazily from the
  configured workspace; it is injectable for tests.
* Without an interface it raises before loading anything.
* `UnitreeR1Adapter.get_runtime()` calls it at most once (lock; test with 8 concurrent callers).
* `config()` reads the environment per call when no config is injected, so status answers
  reflect the current configuration without building anything.

## 5. Real contract validation (no fake-only constructors)

`tests/unitree_contract.py` takes the contract from the real source:

* `real_r1robot_signature()` parses `R1Robot.__init__` from `robot.py` (AST: no import, no SDK,
  no DDS);
* `contract_robot_class()` is a stand-in whose constructor **binds its arguments against that
  real signature** (so a wrong or missing argument raises `TypeError`, as the real class would)
  and owns the **real** `R1CommandManager` (loaded from `command_manager.py`, which imports
  nothing) over a recording client;
* `test_imported_r1robot_matches_the_parsed_contract` imports the real `R1Robot` and
  `R1CommandManager` in a fresh interpreter (`-B`: no bytecode written into the Unitree project),
  constructs nothing, and checks `inspect.signature` equals the parsed contract (it runs here; it
  skips only where the Unitree runtime is not importable).

Break check run in this stage: re-introducing the old call (no `network_interface`) fails five
tests with the real `TypeError` ("missing a required argument: 'network_interface'").

## 6. Command-manager ownership and chain

* `execute_command(name, **kwargs)` → (refused with `PermissionError` unless the adapter was
  built with `command_execution_enabled=True`; the registry never does) → `get_runtime()` →
  `runtime.command.execute(name, **kwargs)`.
* One application-level authority: the real `R1CommandManager`. Test: with a test-only enabled
  adapter, `execute_command("stop")` reaches the real manager (`last_command == "stop"`), which
  calls `stop_motion("primary")` on its client.
* The dashboard contains no copy of `R1Robot`, `R1CommandManager`, `R1AuditedLocoClient`,
  `R1LocoClient` or `R1StateReader`, no Unitree command class, and no dispatch table of R1
  command names (AST tests). The adapter calls no runtime method itself besides `command.execute`
  and `get_system_status` (never `start`, `start_state_reader`, `move`, `arm`, …).

## 7. Adapter package and laziness

* `app/robots/unitree_r1.py` → `app/robots/unitree_r1/adapter.py` (`git mv`), plus `runtime.py`
  and `__init__.py` (re-exports; `from app.robots.unitree_r1 import UnitreeR1Adapter` unchanged).
  Same pattern as Booster (Stage 08); dashboard-side code only.
* Never builds the runtime (tests with a spy loader and a *configured* interface): robot list,
  descriptor, capabilities, availability, `runtime_status()`, `get_runtime_status()`,
  `/api/robots/unitree_r1/status`, refused Unitree data and command routes, app startup and
  lifespan, and `attach()`.
* A fresh interpreter that imports the package and answers descriptor, capabilities and both
  status forms (with `DASHBOARD_UNITREE_R1_INTERFACE` and `…_INITIALIZE_DDS=true` set) imports
  no `unitree_r1`, `unitree_sdk2py` or `cyclonedds` module.
* `R1Robot` is never a `RuntimeHandle`: its `start()` is a robot command and it has no shutdown,
  so the app lifespan must never drive it. `attach()` still refuses.

## 8. Integration state and behaviour

Unchanged on purpose:

* `integration_state: integration_pending`, not selectable; capability map unchanged
  (telemetry, teleop, motions, sensors `integration_pending`; rest `unsupported`).
* `attach()` refuses: Unitree has no dashboard telemetry or command paths yet, and a backend
  process attaches one robot runtime (G35). Its reason no longer cites G1.
* Every Unitree data/command route answers `409 ROBOT_INTEGRATION_PENDING`; nothing reaches
  Booster (Stage 05–08 isolation tests pass).
* `RobotRuntimeStatus` for Unitree: `loaded` = runtime built, `attached` false,
  `physical_commands_enabled` = adapter flag (false); the detail names the configured interface
  and DDS ownership, or the missing setting.

Nothing in the running dashboard builds `R1Robot` in Stage 09: the only callers of
`get_runtime()` are the gated `execute_command()` and tests.

## 9. Tests

`tests/test_unitree_r1_adapter.py` (24, rewritten; the old fake-constructor tests are gone):
real constructor, ownership, lifecycle and chain contracts (AST); real import signature
(subprocess); configuration from explicit environment variables; no hard-coded interface name or
`/home/` path; factory binds the real signature (DDS on/off); missing interface is unavailable
and builds nothing; the old G1 call fails the contract; descriptor and capabilities; metadata
and status never build the runtime; commands disabled; attach refuses; routing through the real
`R1CommandManager`; one runtime under concurrency; loaded status via the facade; no copied
runtime class or dispatcher; adapter calls no runtime motion/lifecycle method; package import
loads no Unitree module.

Also changed: Stage 07/08 tests use the new factory with a spy loader and a configured
interface; path expectations name the new package; a Stage 06 comparison test that compared
the mock's moving IMU/joint values exactly (1 failure in 6 runs) now compares those by shape and
everything else exactly (15/15 runs pass).

| Command | Result |
|---|---|
| backend `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest` (full) | **255 passed** (239 + 16), 0 skipped |
| Unitree, adapter, Booster, common API, identity, architecture, selection subset | 142 passed |
| `pyflakes app tests` | clean |
| frontend `vitest run` / `tsc -b` / `npm run build` | 153 passed (26 files) / clean / success |
| `git -C ~/robot_project/unitree_r1 status --short` | empty (HEAD `c9479a5`) |

## 10. Gap status

| Id | Status |
|---|---|
| G1 | **RESOLVED**: the factory builds `R1Robot` with its real signature, an explicit configured interface and explicit DDS ownership; contract tests use the real source; missing configuration is a clean unavailable state |
| G12 | **REDUCED**: the Unitree workspace follows `UNITREE_R1_ROOT` / home-relative default; the Booster descriptor still has an absolute workspace literal |
| G2 | **OPEN**: `initialize` / `arm` / `disarm` are not reachable through `execute()` and the adapter exposes only `execute_command()` (Stage 14) |
| G18 | **OPEN, confirmed**: no stop/close for the R1 state reader or DDS; `ChannelFactoryInitialize` is process-global, so hosting it beside Booster's rclpy needs the Stage 10/48 load/unload policy |
| G35 | **OPEN**: one attached runtime per process (Stage 10) |
| G36 (new) | Building `R1Robot` writes an audit record into the Unitree project's `logs/`; a dashboard-owned runtime will create one session per build (Stage 10 lifecycle) |
| G37 (new) | Unitree has no dashboard paths: telemetry mapping from `get_snapshot()` (G6, Stages 12+/40), teleop/motions through `R1CommandManager` (Stage 14); `arm_action_dashboard_adapter` view not wired |
| G17, G29 | unchanged (Stage 43) |

## 11. Stage 10 entry criteria

* Green baseline above; `~/robot_project/unitree_r1` untouched.
* The runtime boundary is ready: one factory, real signature, explicit interface and DDS
  ownership, lazy and single construction, contract tests against the real source.
* Stage 10 decides the lifecycle the runtime itself lacks: when to build `R1Robot` (and its
  audit session), when to call `start_state_reader()` (never `start()`), how to coexist with
  Booster's rclpy in one process or move R1 to its own process (G18/G35), and how a robot switch
  releases the previous robot's session (G29).
