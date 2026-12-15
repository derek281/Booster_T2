# Source atlas · Part 37

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_036.md) · [Next part](part_038.md)

<a id="f-4448b6ac67adf6"></a>

#### 10.278 Booster_T2/dashboard/backend/app/models/runtime.py

- Package and format — · python · dashboard Python service. 163 lines.
- Role Runtime lifecycle and connection models (Stage 10)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/models/health.py](part_036.md#f-96006af9e9ff88), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py](part_038.md#f-e2d5c755ffb7b5), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions RuntimeState L28, ConnectionState L41, worst_connection L65, ConnectionHop L73, CommandPermission L84, RobotIssue L96, RuntimeEvidence L108, RobotRuntimeSnapshot L128.

**Original source with line numbers**

```python
    1  """Runtime lifecycle and connection models (Stage 10).
    2  
    3  Five different facts, kept apart on purpose:
    4  
    5  * runtime loaded         a runtime object for the robot exists in this process
    6  * transport initialized  its transport (ROS 2 context, DDS participant) was set up by this process
    7  * robot connected        evidence that the robot's data arrives (``ConnectionState``)
    8  * telemetry fresh        the newest robot data is younger than its threshold (``Freshness``)
    9  * commands enabled       the backend would accept a command for the robot now
   10  
   11  ``RuntimeState`` is the lifecycle owned by ``RobotRuntimeManager``;
   12  ``ConnectionState`` is the Stage 01 section 11 model, derived from the
   13  robot's own evidence (adapter) while its runtime runs.
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  from enum import Enum
   19  from typing import Any, Iterable, Optional
   20  
   21  from pydantic import BaseModel, Field
   22  
   23  from app.models.common import ErrorCode, ExecutionMode
   24  from app.models.robots import RobotId
   25  from app.models.status import DataSource, Freshness, Severity
   26  
   27  
   28  class RuntimeState(str, Enum):
   29      """Lifecycle of one robot's runtime in this backend process."""
   30  
   31      UNLOADED = "UNLOADED"  # no runtime object in this process
   32      LOADING = "LOADING"  # being constructed / attached
   33      LOADED = "LOADED"  # exists; transport / state reception not running
   34      STARTING = "STARTING"
   35      RUNNING = "RUNNING"  # transport / state reception started
   36      STOPPING = "STOPPING"
   37      UNAVAILABLE = "UNAVAILABLE"  # cannot be loaded here (configuration, policy)
   38      FAILED = "FAILED"  # load or start raised
   39  
   40  
   41  class ConnectionState(str, Enum):
   42      """Stage 01 section 11. MOCK is a data source, not a connection state."""
   43  
   44      OFFLINE = "OFFLINE"
   45      CONNECTING = "CONNECTING"
   46      CONNECTED = "CONNECTED"
   47      RECONNECTING = "RECONNECTING"
   48      DEGRADED = "DEGRADED"
   49      STALE = "STALE"
   50      ERROR = "ERROR"
   51  
   52  
   53  # Stage 01 section 11: a robot's state is its worst hop, by this precedence.
   54  CONNECTION_PRECEDENCE: tuple[ConnectionState, ...] = (
   55      ConnectionState.ERROR,
   56      ConnectionState.OFFLINE,
   57      ConnectionState.RECONNECTING,
   58      ConnectionState.CONNECTING,
   59      ConnectionState.STALE,
   60      ConnectionState.DEGRADED,
   61      ConnectionState.CONNECTED,
   62  )
   63  
   64  
   65  def worst_connection(states: Iterable[ConnectionState]) -> ConnectionState:
   66      """Worst of ``states`` by the Stage 01 precedence; OFFLINE when empty."""
   67      present = set(states)
   68      if not present:
   69          return ConnectionState.OFFLINE
   70      return next(s for s in CONNECTION_PRECEDENCE if s in present)
   71  
   72  
   73  class ConnectionHop(BaseModel):
   74      """One hop between the backend and the robot (Stage 01 section 11 hop table)."""
   75  
   76      key: str
   77      label: str
   78      state: ConnectionState
   79      detail: str = ""
   80      # Commands travel this hop (Stage 21): only command-path hops decide movement permission.
   81      command_path: bool = True
   82  
   83  
   84  class CommandPermission(BaseModel):
   85      """Whether the backend accepts one kind of command for this robot now (Stage 21)."""
   86  
   87      # "movement" | "stop" | "software" (app.services.command_policy.CommandKind)
   88      kind: str
   89      allowed: bool
   90      code: Optional[ErrorCode] = None
   91      # Structured reason (app.services.command_policy.CommandReason), None when allowed.
   92      reason: Optional[str] = None
   93      message: Optional[str] = None
   94  
   95  
   96  class RobotIssue(BaseModel):
   97      """One structured problem or note about a robot (never a raw exception)."""
   98  
   99      code: str
  100      severity: Severity
  101      message: str
  102      subsystem: str
  103      # The condition may clear without operator action (e.g. a link that comes back).
  104      retryable: bool = False
  105      timestamp: float = Field(description="Unix epoch milliseconds when observed")
  106  
  107  
  108  class RuntimeEvidence(BaseModel):
  109      """What a robot's adapter observes about its runtime now.
  110  
  111      Built from state the adapter already holds; producing it never creates a
  112      runtime, connects or opens a transport. Robot-specific detail goes in
  113      ``extensions`` (keyed by meaning, not by robot).
  114      """
  115  
  116      connection: ConnectionState
  117      detail: str
  118      hops: list[ConnectionHop] = Field(default_factory=list)
  119      # Freshness of the robot's primary state stream; None = no stream in this process.
  120      telemetry: Optional[Freshness] = None
  121      # None = not applicable (e.g. mock feed: no transport).
  122      transport_initialized: Optional[bool] = None
  123      state_reception_started: Optional[bool] = None
  124      issues: list[RobotIssue] = Field(default_factory=list)
  125      extensions: dict[str, Any] = Field(default_factory=dict)
  126  
  127  
  128  class RobotRuntimeSnapshot(BaseModel):
  129      """GET /api/robots/{robot_id}/runtime: lifecycle and connection of one robot.
  130  
  131      Fields the robot cannot know are None, never guessed.
  132      """
  133  
  134      robot_id: RobotId
  135      server_time: float = Field(description="Unix epoch milliseconds")
  136      # Operator selection only; not command authority.
  137      selected: bool
  138      # This process owns this robot's runtime (one runtime per process, Stage 10 policy).
  139      runtime_owner: bool
  140      adapter_attached: bool
  141      runtime_state: RuntimeState
  142      runtime_loaded: bool
  143      transport_initialized: Optional[bool]
  144      state_reception_started: Optional[bool]
  145      connection_state: ConnectionState
  146      hops: list[ConnectionHop]
  147      telemetry: Optional[Freshness]
  148      # Would the backend accept a movement command for this robot now? (paths, selection, lifecycle)
  149      commands_enabled: bool
  150      command_block_code: Optional[ErrorCode]
  151      command_block_reason: Optional[str]
  152      # Per command kind (movement, stop, software), from the one command policy (Stage 21).
  153      command_permissions: list[CommandPermission] = Field(default_factory=list)
  154      # Always False until Stage 43.
  155      physical_commands_enabled: bool
  156      data_source: Optional[DataSource]
  157      execution_mode: Optional[ExecutionMode]
  158      # Can this process give the runtime up (stop and unload) without exiting?
  159      releasable: bool
  160      release_detail: Optional[str]
  161      detail: str
  162      last_transition: Optional[float] = Field(description="Unix epoch milliseconds of the last lifecycle transition")
  163      error: Optional[str]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Runtime lifecycle and connection models (Stage 10). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Five different facts, kept apart on purpose: | Statement / continuation | Contributes Five different facts, kept apart on purpose: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * runtime loaded         a runtime object for the robot exists in this process | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * transport initialized  its transport (ROS 2 context, DDS participant) was set up by this process | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * robot connected        evidence that the robot's data arrives (``ConnectionState``) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * telemetry fresh        the newest robot data is younger than its threshold (``Freshness``) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | * commands enabled       the backend would accept a command for the robot now | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | ``RuntimeState`` is the lifecycle owned by ``RobotRuntimeManager``; | Statement / continuation | Contributes ``RuntimeState`` is the lifecycle owned by ``RobotRuntimeManager``; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ``ConnectionState`` is the Stage 01 section 11 model, derived from the | Statement / continuation | Contributes ``ConnectionState`` is the Stage 01 section 11 model, derived from the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | robot's own evidence (adapter) while its runtime runs. | Statement / continuation | Contributes robot's own evidence (adapter) while its runtime runs. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from typing import Any, Iterable, Optional | Python import | from typing import Any, Iterable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from app.models.common import ErrorCode, ExecutionMode | Python import | from app.models.common import ErrorCode, ExecutionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.models.status import DataSource, Freshness, Severity | Python import | from app.models.status import DataSource, Freshness, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | class RuntimeState(str, Enum): | Class definition | Binds RuntimeState with bases str, Enum. | Class body is evaluated when the definition is reached. | RuntimeState |
| 29 | """Lifecycle of one robot's runtime in this backend process.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | UNLOADED = "UNLOADED"  # no runtime object in this process | Assignment / annotation | Updates UNLOADED from 'UNLOADED'. | Evaluated in RuntimeState; state changes may affect later calls. | UNLOADED |
| 32 | LOADING = "LOADING"  # being constructed / attached | Assignment / annotation | Updates LOADING from 'LOADING'. | Evaluated in RuntimeState; state changes may affect later calls. | LOADING |
| 33 | LOADED = "LOADED"  # exists; transport / state reception not running | Assignment / annotation | Updates LOADED from 'LOADED'. | Evaluated in RuntimeState; state changes may affect later calls. | LOADED |
| 34 | STARTING = "STARTING" | Assignment / annotation | Updates STARTING from 'STARTING'. | Evaluated in RuntimeState; state changes may affect later calls. | STARTING |
| 35 | RUNNING = "RUNNING"  # transport / state reception started | Assignment / annotation | Updates RUNNING from 'RUNNING'. | Evaluated in RuntimeState; state changes may affect later calls. | RUNNING |
| 36 | STOPPING = "STOPPING" | Assignment / annotation | Updates STOPPING from 'STOPPING'. | Evaluated in RuntimeState; state changes may affect later calls. | STOPPING |
| 37 | UNAVAILABLE = "UNAVAILABLE"  # cannot be loaded here (configuration, policy) | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in RuntimeState; state changes may affect later calls. | UNAVAILABLE |
| 38 | FAILED = "FAILED"  # load or start raised | Assignment / annotation | Updates FAILED from 'FAILED'. | Evaluated in RuntimeState; state changes may affect later calls. | FAILED |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | class ConnectionState(str, Enum): | Class definition | Binds ConnectionState with bases str, Enum. | Class body is evaluated when the definition is reached. | ConnectionState |
| 42 | """Stage 01 section 11. MOCK is a data source, not a connection state.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | OFFLINE = "OFFLINE" | Assignment / annotation | Updates OFFLINE from 'OFFLINE'. | Evaluated in ConnectionState; state changes may affect later calls. | OFFLINE |
| 45 | CONNECTING = "CONNECTING" | Assignment / annotation | Updates CONNECTING from 'CONNECTING'. | Evaluated in ConnectionState; state changes may affect later calls. | CONNECTING |
| 46 | CONNECTED = "CONNECTED" | Assignment / annotation | Updates CONNECTED from 'CONNECTED'. | Evaluated in ConnectionState; state changes may affect later calls. | CONNECTED |
| 47 | RECONNECTING = "RECONNECTING" | Assignment / annotation | Updates RECONNECTING from 'RECONNECTING'. | Evaluated in ConnectionState; state changes may affect later calls. | RECONNECTING |
| 48 | DEGRADED = "DEGRADED" | Assignment / annotation | Updates DEGRADED from 'DEGRADED'. | Evaluated in ConnectionState; state changes may affect later calls. | DEGRADED |
| 49 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in ConnectionState; state changes may affect later calls. | STALE |
| 50 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in ConnectionState; state changes may affect later calls. | ERROR |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | # Stage 01 section 11: a robot's state is its worst hop, by this precedence. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | CONNECTION_PRECEDENCE: tuple[ConnectionState, ...] = ( | Assignment / annotation | Updates CONNECTION_PRECEDENCE from (ConnectionState.ERROR, ConnectionState.OFFLINE, ConnectionState.RECONNECTING, ConnectionState.CONNECTING, ConnectionState.STALE, ConnectionState.DEGRADED, Con…. | Evaluated in module / file scope; state changes may affect later calls. | CONNECTION_PRECEDENCE |
| 55 | ConnectionState.ERROR, | Statement / continuation | Contributes ConnectionState.ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ConnectionState.OFFLINE, | Statement / continuation | Contributes ConnectionState.OFFLINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ConnectionState.RECONNECTING, | Statement / continuation | Contributes ConnectionState.RECONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ConnectionState.CONNECTING, | Statement / continuation | Contributes ConnectionState.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ConnectionState.STALE, | Statement / continuation | Contributes ConnectionState.STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ConnectionState.DEGRADED, | Statement / continuation | Contributes ConnectionState.DEGRADED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ConnectionState.CONNECTED, | Statement / continuation | Contributes ConnectionState.CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def worst_connection(states: Iterable[ConnectionState]) -&gt; ConnectionState: | Function definition | Binds worst_connection with arguments states: Iterable[ConnectionState] . | Defines the callable during module or class initialization; body runs on invocation. | worst_connection |
| 66 | """Worst of ``states`` by the Stage 01 precedence; OFFLINE when empty.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 67 | present = set(states) | Assignment / annotation | Updates present from set(states). | Evaluated in worst_connection; state changes may affect later calls. | present |
| 68 | if not present: | Conditional | Checks not present. | Only the matching branch executes in worst_connection. | Branch body |
| 69 | return ConnectionState.OFFLINE | Return | Exits with ConnectionState.OFFLINE. | Control and any result return to the caller. | Caller |
| 70 | return next(s for s in CONNECTION_PRECEDENCE if s in present) | Return | Exits with next((s for s in CONNECTION_PRECEDENCE if s in present)). | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | class ConnectionHop(BaseModel): | Class definition | Binds ConnectionHop with bases BaseModel. | Class body is evaluated when the definition is reached. | ConnectionHop |
| 74 | """One hop between the backend and the robot (Stage 01 section 11 hop table).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in ConnectionHop; state changes may affect later calls. | key |
| 77 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in ConnectionHop; state changes may affect later calls. | label |
| 78 | state: ConnectionState | Assignment / annotation | Updates state from (annotation only). | Evaluated in ConnectionHop; state changes may affect later calls. | state |
| 79 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in ConnectionHop; state changes may affect later calls. | detail |
| 80 | # Commands travel this hop (Stage 21): only command-path hops decide movement permission. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | command_path: bool = True | Assignment / annotation | Updates command_path from True. | Evaluated in ConnectionHop; state changes may affect later calls. | command_path |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | class CommandPermission(BaseModel): | Class definition | Binds CommandPermission with bases BaseModel. | Class body is evaluated when the definition is reached. | CommandPermission |
| 85 | """Whether the backend accepts one kind of command for this robot now (Stage 21).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | # "movement" \| "stop" \| "software" (app.services.command_policy.CommandKind) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | kind: str | Assignment / annotation | Updates kind from (annotation only). | Evaluated in CommandPermission; state changes may affect later calls. | kind |
| 89 | allowed: bool | Assignment / annotation | Updates allowed from (annotation only). | Evaluated in CommandPermission; state changes may affect later calls. | allowed |
| 90 | code: Optional[ErrorCode] = None | Assignment / annotation | Updates code from None. | Evaluated in CommandPermission; state changes may affect later calls. | code |
| 91 | # Structured reason (app.services.command_policy.CommandReason), None when allowed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | reason: Optional[str] = None | Assignment / annotation | Updates reason from None. | Evaluated in CommandPermission; state changes may affect later calls. | reason |
| 93 | message: Optional[str] = None | Assignment / annotation | Updates message from None. | Evaluated in CommandPermission; state changes may affect later calls. | message |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | class RobotIssue(BaseModel): | Class definition | Binds RobotIssue with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotIssue |
| 97 | """One structured problem or note about a robot (never a raw exception).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | code: str | Assignment / annotation | Updates code from (annotation only). | Evaluated in RobotIssue; state changes may affect later calls. | code |
| 100 | severity: Severity | Assignment / annotation | Updates severity from (annotation only). | Evaluated in RobotIssue; state changes may affect later calls. | severity |
| 101 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in RobotIssue; state changes may affect later calls. | message |
| 102 | subsystem: str | Assignment / annotation | Updates subsystem from (annotation only). | Evaluated in RobotIssue; state changes may affect later calls. | subsystem |
| 103 | # The condition may clear without operator action (e.g. a link that comes back). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | retryable: bool = False | Assignment / annotation | Updates retryable from False. | Evaluated in RobotIssue; state changes may affect later calls. | retryable |
| 105 | timestamp: float = Field(description="Unix epoch milliseconds when observed") | Assignment / annotation | Updates timestamp from Field(description='Unix epoch milliseconds when observed'). | Evaluated in RobotIssue; state changes may affect later calls. | timestamp |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | class RuntimeEvidence(BaseModel): | Class definition | Binds RuntimeEvidence with bases BaseModel. | Class body is evaluated when the definition is reached. | RuntimeEvidence |
| 109 | """What a robot's adapter observes about its runtime now. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | Built from state the adapter already holds; producing it never creates a | Statement / continuation | Contributes Built from state the adapter already holds; producing it never creates a to the surrounding expression, declaration or configuration. | Interpreted in RuntimeEvidence; effects depend on adjacent lines. | Enclosing construct |
| 112 | runtime, connects or opens a transport. Robot-specific detail goes in | Statement / continuation | Contributes runtime, connects or opens a transport. Robot-specific detail goes in to the surrounding expression, declaration or configuration. | Interpreted in RuntimeEvidence; effects depend on adjacent lines. | Enclosing construct |
| 113 | ``extensions`` (keyed by meaning, not by robot). | Statement / continuation | Contributes ``extensions`` (keyed by meaning, not by robot). to the surrounding expression, declaration or configuration. | Interpreted in RuntimeEvidence; effects depend on adjacent lines. | Enclosing construct |
| 114 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RuntimeEvidence; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | connection: ConnectionState | Assignment / annotation | Updates connection from (annotation only). | Evaluated in RuntimeEvidence; state changes may affect later calls. | connection |
| 117 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RuntimeEvidence; state changes may affect later calls. | detail |
| 118 | hops: list[ConnectionHop] = Field(default_factory=list) | Assignment / annotation | Updates hops from Field(default_factory=list). | Evaluated in RuntimeEvidence; state changes may affect later calls. | hops |
| 119 | # Freshness of the robot's primary state stream; None = no stream in this process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | telemetry: Optional[Freshness] = None | Assignment / annotation | Updates telemetry from None. | Evaluated in RuntimeEvidence; state changes may affect later calls. | telemetry |
| 121 | # None = not applicable (e.g. mock feed: no transport). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | transport_initialized: Optional[bool] = None | Assignment / annotation | Updates transport_initialized from None. | Evaluated in RuntimeEvidence; state changes may affect later calls. | transport_initialized |
| 123 | state_reception_started: Optional[bool] = None | Assignment / annotation | Updates state_reception_started from None. | Evaluated in RuntimeEvidence; state changes may affect later calls. | state_reception_started |
| 124 | issues: list[RobotIssue] = Field(default_factory=list) | Assignment / annotation | Updates issues from Field(default_factory=list). | Evaluated in RuntimeEvidence; state changes may affect later calls. | issues |
| 125 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in RuntimeEvidence; state changes may affect later calls. | extensions |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | class RobotRuntimeSnapshot(BaseModel): | Class definition | Binds RobotRuntimeSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotRuntimeSnapshot |
| 129 | """GET /api/robots/{robot_id}/runtime: lifecycle and connection of one robot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | Fields the robot cannot know are None, never guessed. | Statement / continuation | Contributes Fields the robot cannot know are None, never guessed. to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeSnapshot; effects depend on adjacent lines. | Enclosing construct |
| 132 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotRuntimeSnapshot; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | robot_id |
| 135 | server_time: float = Field(description="Unix epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Unix epoch milliseconds'). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | server_time |
| 136 | # Operator selection only; not command authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | selected: bool | Assignment / annotation | Updates selected from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | selected |
| 138 | # This process owns this robot's runtime (one runtime per process, Stage 10 policy). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | runtime_owner: bool | Assignment / annotation | Updates runtime_owner from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | runtime_owner |
| 140 | adapter_attached: bool | Assignment / annotation | Updates adapter_attached from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | adapter_attached |
| 141 | runtime_state: RuntimeState | Assignment / annotation | Updates runtime_state from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | runtime_state |
| 142 | runtime_loaded: bool | Assignment / annotation | Updates runtime_loaded from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | runtime_loaded |
| 143 | transport_initialized: Optional[bool] | Assignment / annotation | Updates transport_initialized from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | transport_initialized |
| 144 | state_reception_started: Optional[bool] | Assignment / annotation | Updates state_reception_started from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | state_reception_started |
| 145 | connection_state: ConnectionState | Assignment / annotation | Updates connection_state from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | connection_state |
| 146 | hops: list[ConnectionHop] | Assignment / annotation | Updates hops from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | hops |
| 147 | telemetry: Optional[Freshness] | Assignment / annotation | Updates telemetry from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | telemetry |
| 148 | # Would the backend accept a movement command for this robot now? (paths, selection, lifecycle) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | commands_enabled: bool | Assignment / annotation | Updates commands_enabled from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | commands_enabled |
| 150 | command_block_code: Optional[ErrorCode] | Assignment / annotation | Updates command_block_code from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | command_block_code |
| 151 | command_block_reason: Optional[str] | Assignment / annotation | Updates command_block_reason from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | command_block_reason |
| 152 | # Per command kind (movement, stop, software), from the one command policy (Stage 21). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | command_permissions: list[CommandPermission] = Field(default_factory=list) | Assignment / annotation | Updates command_permissions from Field(default_factory=list). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | command_permissions |
| 154 | # Always False until Stage 43. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | physical_commands_enabled: bool | Assignment / annotation | Updates physical_commands_enabled from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | physical_commands_enabled |
| 156 | data_source: Optional[DataSource] | Assignment / annotation | Updates data_source from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | data_source |
| 157 | execution_mode: Optional[ExecutionMode] | Assignment / annotation | Updates execution_mode from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | execution_mode |
| 158 | # Can this process give the runtime up (stop and unload) without exiting? | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | releasable: bool | Assignment / annotation | Updates releasable from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | releasable |
| 160 | release_detail: Optional[str] | Assignment / annotation | Updates release_detail from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | release_detail |
| 161 | detail: str | Assignment / annotation | Updates detail from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | detail |
| 162 | last_transition: Optional[float] = Field(description="Unix epoch milliseconds of the last lifecycle transition") | Assignment / annotation | Updates last_transition from Field(description='Unix epoch milliseconds of the last lifecycle transition'). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | last_transition |
| 163 | error: Optional[str] | Assignment / annotation | Updates error from (annotation only). | Evaluated in RobotRuntimeSnapshot; state changes may affect later calls. | error |

<a id="f-916c41d8ee1cb6"></a>

#### 10.279 Booster_T2/dashboard/backend/app/models/safety.py

- Package and format — · python · dashboard Python service. 133 lines.
- Role Robot-neutral safety status (Stage 24): observation and policy presentation only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb).
- Definitions FactSource L24, FactStatus L31, SafetyFact L43, unknown_fact L64, HazardousAction L69, SafetyIssue L82, SafetySummary L90, SafetySnapshot L103, _unknown_is_unknown L56, facts L123.

**Original source with line numbers**

```python
    1  """Robot-neutral safety status (Stage 24): observation and policy presentation only.
    2  
    3  ``GET /api/robots/{robot_id}/safety`` reports what the dashboard's policies
    4  decide and what the backend and the robot report. It is read-only and decides
    5  nothing: the robot's own safety systems remain the authority, the command guard
    6  (Stage 21) and the physical execution policy (Stage 22) keep their own rules.
    7  
    8  Every fact names where it comes from (``FactSource``) and what it says
    9  (``FactStatus``); there is no combined safe / unsafe value anywhere. A fact
   10  nobody reports is ``UNKNOWN`` from source ``UNAVAILABLE``, never "OK".
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  from enum import Enum
   16  from typing import Literal, Optional
   17  
   18  from pydantic import BaseModel, Field, model_validator
   19  
   20  from app.models.robots import RobotId
   21  from app.models.status import Freshness, Severity
   22  
   23  
   24  class FactSource(str, Enum):
   25      POLICY = "POLICY"  # decided by the dashboard's own policy (command guard, physical policy, protection, acceptance)
   26      RUNTIME = "RUNTIME"  # observed by this backend (runtime lifecycle, connection, configuration, session state)
   27      ROBOT = "ROBOT"  # reported by the robot or its own application, not the dashboard
   28      UNAVAILABLE = "UNAVAILABLE"  # nobody reports it here: unknown
   29  
   30  
   31  class FactStatus(str, Enum):
   32      ALLOWED = "ALLOWED"  # a policy permits it
   33      DENIED = "DENIED"  # a policy refuses it
   34      MET = "MET"  # a prerequisite holds
   35      NOT_MET = "NOT_MET"  # a prerequisite does not hold
   36      OK = "OK"  # a reported condition is normal
   37      WARNING = "WARNING"  # a reported condition needs attention
   38      FAULT = "FAULT"  # a reported condition is a fault
   39      INFO = "INFO"  # descriptive, not a judgement
   40      UNKNOWN = "UNKNOWN"  # no current value: never read as safe, ready or met
   41  
   42  
   43  class SafetyFact(BaseModel):
   44      key: str
   45      label: str
   46      source: FactSource
   47      status: FactStatus
   48      # The fact's value in words (e.g. "CONNECTED", "NOT_ACCEPTED", "IS_READY"); None when unknown.
   49      value: Optional[str] = None
   50      detail: str = ""
   51      freshness: Optional[Freshness] = None
   52      # Reported by a simulation (e.g. Booster mock feed), not a robot.
   53      simulated: bool = False
   54  
   55      @model_validator(mode="after")
   56      def _unknown_is_unknown(self) -> "SafetyFact":
   57          if (self.source == FactSource.UNAVAILABLE) != (self.status == FactStatus.UNKNOWN):
   58              raise ValueError(f"{self.key}: an unavailable source is UNKNOWN, and only an unavailable source is")
   59          if self.status == FactStatus.UNKNOWN and self.value is not None:
   60              raise ValueError(f"{self.key}: an unknown fact has no value")
   61          return self
   62  
   63  
   64  def unknown_fact(key: str, label: str, detail: str) -> SafetyFact:
   65      """A fact nobody reports here: UNKNOWN, from no source, with no value."""
   66      return SafetyFact(key=key, label=label, source=FactSource.UNAVAILABLE, status=FactStatus.UNKNOWN, detail=detail)
   67  
   68  
   69  class HazardousAction(BaseModel):
   70      """An action the robot's catalog marks hazardous or protected (Stage 19 classification)."""
   71  
   72      action_id: str
   73      label: str
   74      hazard: Optional[str] = None
   75      # Protected: dry run only until operator protection exists; never enabled from the dashboard.
   76      protected: bool
   77      # Modes the robot's motion path offers for it now.
   78      modes: list[str]
   79      detail: str = ""
   80  
   81  
   82  class SafetyIssue(BaseModel):
   83      severity: Severity
   84      code: str
   85      message: str
   86      subsystem: str
   87      source: FactSource
   88  
   89  
   90  class SafetySummary(BaseModel):
   91      """Separate facts side by side; deliberately no overall "safe" value."""
   92  
   93      movement_commands: FactStatus
   94      stop_command: FactStatus
   95      physical_execution: FactStatus
   96      hardware_acceptance: str
   97      unknown_facts: int
   98      warnings: int
   99      faults: int
  100      statement: str
  101  
  102  
  103  class SafetySnapshot(BaseModel):
  104      # Robot these facts are about (source identity, never the active selection).
  105      robot_id: RobotId
  106      server_time: float = Field(description="Epoch milliseconds")
  107      name: str
  108      # The dashboard observes and presents; it is not a safety authority.
  109      observation_only: Literal[True] = True
  110      summary: SafetySummary
  111      command_permissions: list[SafetyFact]
  112      stop: SafetyFact
  113      connection: list[SafetyFact]
  114      physical_execution: SafetyFact
  115      physical_prerequisites: list[SafetyFact]
  116      hardware_acceptance: SafetyFact
  117      robot_prerequisites: list[SafetyFact]
  118      robot_reported: list[SafetyFact]
  119      hazardous_actions: list[HazardousAction]
  120      hazardous_actions_detail: str = ""
  121      issues: list[SafetyIssue]
  122  
  123      def facts(self) -> list[SafetyFact]:
  124          return [
  125              *self.command_permissions,
  126              self.stop,
  127              *self.connection,
  128              self.physical_execution,
  129              *self.physical_prerequisites,
  130              self.hardware_acceptance,
  131              *self.robot_prerequisites,
  132              *self.robot_reported,
  133          ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral safety status (Stage 24): observation and policy presentation only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``GET /api/robots/{robot_id}/safety`` reports what the dashboard's policies | Statement / continuation | Contributes ``GET /api/robots/{robot_id}/safety`` reports what the dashboard's policies to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | decide and what the backend and the robot report. It is read-only and decides | Statement / continuation | Contributes decide and what the backend and the robot report. It is read-only and decides to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | nothing: the robot's own safety systems remain the authority, the command guard | Statement / continuation | Contributes nothing: the robot's own safety systems remain the authority, the command guard to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | (Stage 21) and the physical execution policy (Stage 22) keep their own rules. | Statement / continuation | Contributes (Stage 21) and the physical execution policy (Stage 22) keep their own rules. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Every fact names where it comes from (``FactSource``) and what it says | Statement / continuation | Contributes Every fact names where it comes from (``FactSource``) and what it says to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | (``FactStatus``); there is no combined safe / unsafe value anywhere. A fact | Statement / continuation | Contributes (``FactStatus``); there is no combined safe / unsafe value anywhere. A fact to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | nobody reports is ``UNKNOWN`` from source ``UNAVAILABLE``, never "OK". | Statement / continuation | Contributes nobody reports is ``UNKNOWN`` from source ``UNAVAILABLE``, never "OK". to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from typing import Literal, Optional | Python import | from typing import Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.status import Freshness, Severity | Python import | from app.models.status import Freshness, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class FactSource(str, Enum): | Class definition | Binds FactSource with bases str, Enum. | Class body is evaluated when the definition is reached. | FactSource |
| 25 | POLICY = "POLICY"  # decided by the dashboard's own policy (command guard, physical policy, protection, acceptance) | Assignment / annotation | Updates POLICY from 'POLICY'. | Evaluated in FactSource; state changes may affect later calls. | POLICY |
| 26 | RUNTIME = "RUNTIME"  # observed by this backend (runtime lifecycle, connection, configuration, session state) | Assignment / annotation | Updates RUNTIME from 'RUNTIME'. | Evaluated in FactSource; state changes may affect later calls. | RUNTIME |
| 27 | ROBOT = "ROBOT"  # reported by the robot or its own application, not the dashboard | Assignment / annotation | Updates ROBOT from 'ROBOT'. | Evaluated in FactSource; state changes may affect later calls. | ROBOT |
| 28 | UNAVAILABLE = "UNAVAILABLE"  # nobody reports it here: unknown | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in FactSource; state changes may affect later calls. | UNAVAILABLE |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | class FactStatus(str, Enum): | Class definition | Binds FactStatus with bases str, Enum. | Class body is evaluated when the definition is reached. | FactStatus |
| 32 | ALLOWED = "ALLOWED"  # a policy permits it | Assignment / annotation | Updates ALLOWED from 'ALLOWED'. | Evaluated in FactStatus; state changes may affect later calls. | ALLOWED |
| 33 | DENIED = "DENIED"  # a policy refuses it | Assignment / annotation | Updates DENIED from 'DENIED'. | Evaluated in FactStatus; state changes may affect later calls. | DENIED |
| 34 | MET = "MET"  # a prerequisite holds | Assignment / annotation | Updates MET from 'MET'. | Evaluated in FactStatus; state changes may affect later calls. | MET |
| 35 | NOT_MET = "NOT_MET"  # a prerequisite does not hold | Assignment / annotation | Updates NOT_MET from 'NOT_MET'. | Evaluated in FactStatus; state changes may affect later calls. | NOT_MET |
| 36 | OK = "OK"  # a reported condition is normal | Assignment / annotation | Updates OK from 'OK'. | Evaluated in FactStatus; state changes may affect later calls. | OK |
| 37 | WARNING = "WARNING"  # a reported condition needs attention | Assignment / annotation | Updates WARNING from 'WARNING'. | Evaluated in FactStatus; state changes may affect later calls. | WARNING |
| 38 | FAULT = "FAULT"  # a reported condition is a fault | Assignment / annotation | Updates FAULT from 'FAULT'. | Evaluated in FactStatus; state changes may affect later calls. | FAULT |
| 39 | INFO = "INFO"  # descriptive, not a judgement | Assignment / annotation | Updates INFO from 'INFO'. | Evaluated in FactStatus; state changes may affect later calls. | INFO |
| 40 | UNKNOWN = "UNKNOWN"  # no current value: never read as safe, ready or met | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in FactStatus; state changes may affect later calls. | UNKNOWN |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | class SafetyFact(BaseModel): | Class definition | Binds SafetyFact with bases BaseModel. | Class body is evaluated when the definition is reached. | SafetyFact |
| 44 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in SafetyFact; state changes may affect later calls. | key |
| 45 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in SafetyFact; state changes may affect later calls. | label |
| 46 | source: FactSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in SafetyFact; state changes may affect later calls. | source |
| 47 | status: FactStatus | Assignment / annotation | Updates status from (annotation only). | Evaluated in SafetyFact; state changes may affect later calls. | status |
| 48 | # The fact's value in words (e.g. "CONNECTED", "NOT_ACCEPTED", "IS_READY"); None when unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | value: Optional[str] = None | Assignment / annotation | Updates value from None. | Evaluated in SafetyFact; state changes may affect later calls. | value |
| 50 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in SafetyFact; state changes may affect later calls. | detail |
| 51 | freshness: Optional[Freshness] = None | Assignment / annotation | Updates freshness from None. | Evaluated in SafetyFact; state changes may affect later calls. | freshness |
| 52 | # Reported by a simulation (e.g. Booster mock feed), not a robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | simulated: bool = False | Assignment / annotation | Updates simulated from False. | Evaluated in SafetyFact; state changes may affect later calls. | simulated |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when SafetyFact reaches the expression. | model_validator |
| 56 | def _unknown_is_unknown(self) -&gt; "SafetyFact": | Function definition | Binds _unknown_is_unknown with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _unknown_is_unknown |
| 57 | if (self.source == FactSource.UNAVAILABLE) != (self.status == FactStatus.UNKNOWN): | Conditional | Checks (self.source == FactSource.UNAVAILABLE) != (self.status == FactStatus.UNKNOWN). | Only the matching branch executes in SafetyFact._unknown_is_unknown. | Branch body |
| 58 | raise ValueError(f"{self.key}: an unavailable source is UNKNOWN, and only an unavailable source is") | Exception | Raises ValueError(f'{self.key}: an unavailable source is UNKNOWN, and only an unavailable source is'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 59 | if self.status == FactStatus.UNKNOWN and self.value is not None: | Conditional | Checks self.status == FactStatus.UNKNOWN and self.value is not None. | Only the matching branch executes in SafetyFact._unknown_is_unknown. | Branch body |
| 60 | raise ValueError(f"{self.key}: an unknown fact has no value") | Exception | Raises ValueError(f'{self.key}: an unknown fact has no value'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def unknown_fact(key: str, label: str, detail: str) -&gt; SafetyFact: | Function definition | Binds unknown_fact with arguments key: str, label: str, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | unknown_fact |
| 65 | """A fact nobody reports here: UNKNOWN, from no source, with no value.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 66 | return SafetyFact(key=key, label=label, source=FactSource.UNAVAILABLE, status=FactStatus.UNKNOWN, detail=detail) | Return | Exits with SafetyFact(key=key, label=label, source=FactSource.UNAVAILABLE, status=FactStatus.UNKNOWN, detail=detail). | Control and any result return to the caller. | Caller |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | class HazardousAction(BaseModel): | Class definition | Binds HazardousAction with bases BaseModel. | Class body is evaluated when the definition is reached. | HazardousAction |
| 70 | """An action the robot's catalog marks hazardous or protected (Stage 19 classification).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | action_id: str | Assignment / annotation | Updates action_id from (annotation only). | Evaluated in HazardousAction; state changes may affect later calls. | action_id |
| 73 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in HazardousAction; state changes may affect later calls. | label |
| 74 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in HazardousAction; state changes may affect later calls. | hazard |
| 75 | # Protected: dry run only until operator protection exists; never enabled from the dashboard. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | protected: bool | Assignment / annotation | Updates protected from (annotation only). | Evaluated in HazardousAction; state changes may affect later calls. | protected |
| 77 | # Modes the robot's motion path offers for it now. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | modes: list[str] | Assignment / annotation | Updates modes from (annotation only). | Evaluated in HazardousAction; state changes may affect later calls. | modes |
| 79 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in HazardousAction; state changes may affect later calls. | detail |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | class SafetyIssue(BaseModel): | Class definition | Binds SafetyIssue with bases BaseModel. | Class body is evaluated when the definition is reached. | SafetyIssue |
| 83 | severity: Severity | Assignment / annotation | Updates severity from (annotation only). | Evaluated in SafetyIssue; state changes may affect later calls. | severity |
| 84 | code: str | Assignment / annotation | Updates code from (annotation only). | Evaluated in SafetyIssue; state changes may affect later calls. | code |
| 85 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in SafetyIssue; state changes may affect later calls. | message |
| 86 | subsystem: str | Assignment / annotation | Updates subsystem from (annotation only). | Evaluated in SafetyIssue; state changes may affect later calls. | subsystem |
| 87 | source: FactSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in SafetyIssue; state changes may affect later calls. | source |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | class SafetySummary(BaseModel): | Class definition | Binds SafetySummary with bases BaseModel. | Class body is evaluated when the definition is reached. | SafetySummary |
| 91 | """Separate facts side by side; deliberately no overall "safe" value.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | movement_commands: FactStatus | Assignment / annotation | Updates movement_commands from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | movement_commands |
| 94 | stop_command: FactStatus | Assignment / annotation | Updates stop_command from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | stop_command |
| 95 | physical_execution: FactStatus | Assignment / annotation | Updates physical_execution from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | physical_execution |
| 96 | hardware_acceptance: str | Assignment / annotation | Updates hardware_acceptance from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | hardware_acceptance |
| 97 | unknown_facts: int | Assignment / annotation | Updates unknown_facts from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | unknown_facts |
| 98 | warnings: int | Assignment / annotation | Updates warnings from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | warnings |
| 99 | faults: int | Assignment / annotation | Updates faults from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | faults |
| 100 | statement: str | Assignment / annotation | Updates statement from (annotation only). | Evaluated in SafetySummary; state changes may affect later calls. | statement |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | class SafetySnapshot(BaseModel): | Class definition | Binds SafetySnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | SafetySnapshot |
| 104 | # Robot these facts are about (source identity, never the active selection). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | robot_id |
| 106 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in SafetySnapshot; state changes may affect later calls. | server_time |
| 107 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | name |
| 108 | # The dashboard observes and presents; it is not a safety authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | observation_only: Literal[True] = True | Assignment / annotation | Updates observation_only from True. | Evaluated in SafetySnapshot; state changes may affect later calls. | observation_only |
| 110 | summary: SafetySummary | Assignment / annotation | Updates summary from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | summary |
| 111 | command_permissions: list[SafetyFact] | Assignment / annotation | Updates command_permissions from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | command_permissions |
| 112 | stop: SafetyFact | Assignment / annotation | Updates stop from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | stop |
| 113 | connection: list[SafetyFact] | Assignment / annotation | Updates connection from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | connection |
| 114 | physical_execution: SafetyFact | Assignment / annotation | Updates physical_execution from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | physical_execution |
| 115 | physical_prerequisites: list[SafetyFact] | Assignment / annotation | Updates physical_prerequisites from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | physical_prerequisites |
| 116 | hardware_acceptance: SafetyFact | Assignment / annotation | Updates hardware_acceptance from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | hardware_acceptance |
| 117 | robot_prerequisites: list[SafetyFact] | Assignment / annotation | Updates robot_prerequisites from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | robot_prerequisites |
| 118 | robot_reported: list[SafetyFact] | Assignment / annotation | Updates robot_reported from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | robot_reported |
| 119 | hazardous_actions: list[HazardousAction] | Assignment / annotation | Updates hazardous_actions from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | hazardous_actions |
| 120 | hazardous_actions_detail: str = "" | Assignment / annotation | Updates hazardous_actions_detail from ''. | Evaluated in SafetySnapshot; state changes may affect later calls. | hazardous_actions_detail |
| 121 | issues: list[SafetyIssue] | Assignment / annotation | Updates issues from (annotation only). | Evaluated in SafetySnapshot; state changes may affect later calls. | issues |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def facts(self) -&gt; list[SafetyFact]: | Function definition | Binds facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | facts |
| 124 | return [ | Return | Exits with [*self.command_permissions, self.stop, *self.connection, self.physical_execution, *self.physical_prerequisites, self.hardware_acceptance, *self.…. | Control and any result return to the caller. | Caller |
| 125 | *self.command_permissions, | Statement / continuation | Contributes *self.command_permissions, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 126 | self.stop, | Statement / continuation | Contributes self.stop, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 127 | *self.connection, | Statement / continuation | Contributes *self.connection, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 128 | self.physical_execution, | Statement / continuation | Contributes self.physical_execution, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 129 | *self.physical_prerequisites, | Statement / continuation | Contributes *self.physical_prerequisites, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 130 | self.hardware_acceptance, | Statement / continuation | Contributes self.hardware_acceptance, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 131 | *self.robot_prerequisites, | Statement / continuation | Contributes *self.robot_prerequisites, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 132 | *self.robot_reported, | Statement / continuation | Contributes *self.robot_reported, to the surrounding expression, declaration or configuration. | Interpreted in SafetySnapshot.facts; effects depend on adjacent lines. | Enclosing construct |
| 133 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e08d624cba2869"></a>

#### 10.280 Booster_T2/dashboard/backend/app/models/sensors.py

- Package and format — · python · dashboard Python service. 361 lines.
- Role Robot-neutral sensor snapshot (Stage 23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](#f-fef84de63937ce).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/models/ai_tasks.py](part_036.md#f-16e891cef7e7ab), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions SensorState L36, SensorOrigin L53, SensorSource L76, Vector3 L90, Orientation L97, Quaternion L106, JointReading L113, JointValues L130, ImuValues L141, BatteryValues L149, TemperatureReading L157, TemperatureValues L165, ComputeValues L172, NetworkValues L190, OdometryValues L198, ContactValues L206, DeviceValues L210, DataGroup L219, SensorGroup L250, JointGroup L254, ImuGroup L258, BatteryGroup L262, TemperatureGroup L266, ComputeGroup L270, NetworkGroup L274, OdometryGroup L278, ContactGroup L282, DeviceGroup L286, RobotSensor L290, SensorSnapshot L334, _consistent L237, groups L360.

**Original source with line numbers**

```python
    1  """Robot-neutral sensor snapshot (Stage 23).
    2  
    3  One model for every robot's sensor data: ``GET /api/robots/{robot_id}/sensors``.
    4  Each robot's adapter translates its own data into it; nothing here knows a
    5  robot, a transport or a vendor message.
    6  
    7  Every group is always present and says what it is, so the frontend never has
    8  to infer support from missing fields:
    9  
   10      supported   the robot's dashboard integration has a source for this group
   11      available   values are present now (state LIVE or STALE)
   12      state       see ``SensorState``
   13      freshness   the source's Stage 11 freshness (None = no live source)
   14      timestamp   wall-clock epoch ms of the newest data (None = unknown)
   15      source      where the data comes from (topic, stream), None without one
   16      origin      ROBOT / MOCK / NONE: simulated data is always labelled
   17      reason      why the group is not LIVE, or a detail
   18      values      the group's typed values; None unless available
   19  
   20  Missing data is ``None`` (or a group state), never zero. Units are explicit
   21  in the value models. Robot-specific detail goes to ``extensions`` (per joint,
   22  per group, or ``SensorSnapshot.extensions[<robot_id>]``).
   23  """
   24  
   25  from __future__ import annotations
   26  
   27  from enum import Enum
   28  from typing import Any, Literal, Optional
   29  
   30  from pydantic import BaseModel, Field, model_validator
   31  
   32  from app.models.robots import CapabilitySupport, RobotId
   33  from app.models.status import Freshness
   34  
   35  
   36  class SensorState(str, Enum):
   37      LIVE = "LIVE"  # fresh data from the source
   38      STALE = "STALE"  # data received, older than the source's stale threshold (values kept, marked)
   39      NO_DATA = "NO_DATA"  # the source exists here, nothing usable received yet
   40      ERROR = "ERROR"  # the source reported an error or malformed data
   41      UNAVAILABLE = "UNAVAILABLE"  # supported, but no source in this backend now (runtime not loaded / not started)
   42      NOT_REPORTED = "NOT_REPORTED"  # no interface brings this data to the dashboard for this robot
   43      INTEGRATION_PENDING = "INTEGRATION_PENDING"  # the robot's sensors are not integrated yet
   44      UNSUPPORTED = "UNSUPPORTED"  # the robot has no sensors capability in the dashboard
   45  
   46  
   47  # States with values on screen.
   48  AVAILABLE_STATES = frozenset({SensorState.LIVE, SensorState.STALE})
   49  # States of a group the robot's integration has no source for.
   50  UNSUPPORTED_STATES = frozenset({SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED})
   51  
   52  
   53  class SensorOrigin(str, Enum):
   54      ROBOT = "ROBOT"  # read from the robot's own interface
   55      MOCK = "MOCK"  # simulated by the dashboard's mock feed
   56      DASHBOARD = "DASHBOARD"  # measured on the computer the dashboard runs on (not the robot)
   57      NONE = "NONE"  # no data source
   58  
   59  
   60  SensorGroupKey = Literal[
   61      "joints",
   62      "imu",
   63      "battery",
   64      "temperatures",
   65      "compute",
   66      "network",
   67      "odometry",
   68      "contact",
   69      "cameras",
   70      "depth",
   71      "lidar",
   72      "audio",
   73  ]
   74  
   75  
   76  class SensorSource(BaseModel):
   77      """One data source behind the groups (a topic or stream), with its own freshness."""
   78  
   79      key: str
   80      name: str
   81      state: SensorState
   82      rate_hz: Optional[float] = None
   83      freshness: Optional[Freshness] = None
   84      error: Optional[str] = None
   85  
   86  
   87  # ---- values ---------------------------------------------------------------------------------
   88  
   89  
   90  class Vector3(BaseModel):
   91      x: Optional[float] = None
   92      y: Optional[float] = None
   93      z: Optional[float] = None
   94      unit: str
   95  
   96  
   97  class Orientation(BaseModel):
   98      """Euler angles as the robot reports them."""
   99  
  100      roll: Optional[float] = None
  101      pitch: Optional[float] = None
  102      yaw: Optional[float] = None
  103      unit: Literal["rad"] = "rad"
  104  
  105  
  106  class Quaternion(BaseModel):
  107      w: Optional[float] = None
  108      x: Optional[float] = None
  109      y: Optional[float] = None
  110      z: Optional[float] = None
  111  
  112  
  113  class JointReading(BaseModel):
  114      """One joint as the robot reports it. Absent quantities are None."""
  115  
  116      name: str
  117      # The robot's own index for this joint (its layout), None if it has none.
  118      index: Optional[int] = None
  119      # Body part from the robot's own joint layout, None when the layout is unknown.
  120      group: Optional[str] = None
  121      # False: the robot's layout names this joint, but its data was not reported.
  122      reported: bool = True
  123      position: Optional[float] = None
  124      velocity: Optional[float] = None
  125      effort: Optional[float] = None
  126      temperature_c: Optional[float] = None
  127      extensions: dict[str, Any] = Field(default_factory=dict)
  128  
  129  
  130  class JointValues(BaseModel):
  131      joints: list[JointReading] = Field(default_factory=list)
  132      # Name of the robot's joint layout; None = unrecognised (names are generated from indices).
  133      layout: Optional[str] = None
  134      # Joints the robot's layout expects; None = unknown. Never assumed equal between robots.
  135      expected_count: Optional[int] = None
  136      units: dict[str, str] = Field(
  137          default_factory=lambda: {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"}
  138      )
  139  
  140  
  141  class ImuValues(BaseModel):
  142      orientation: Optional[Orientation] = None
  143      quaternion: Optional[Quaternion] = None
  144      angular_velocity: Optional[Vector3] = None  # rad/s
  145      linear_acceleration: Optional[Vector3] = None  # m/s²
  146      frame: Optional[str] = None
  147  
  148  
  149  class BatteryValues(BaseModel):
  150      percent: Optional[float] = None
  151      voltage_v: Optional[float] = None
  152      current_a: Optional[float] = None
  153      temperature_c: Optional[float] = None
  154      charging: Optional[bool] = None
  155  
  156  
  157  class TemperatureReading(BaseModel):
  158      name: str
  159      celsius: float
  160      # What is measured: motor, cpu, battery, ...
  161      kind: str
  162      group: Optional[str] = None
  163  
  164  
  165  class TemperatureValues(BaseModel):
  166      readings: list[TemperatureReading] = Field(default_factory=list)
  167      max_c: Optional[float] = None
  168      mean_c: Optional[float] = None
  169      hottest: Optional[str] = None
  170  
  171  
  172  class ComputeValues(BaseModel):
  173      # Whose load this is: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name.
  174      host: Optional[str] = None
  175      cpu_percent: Optional[float] = None
  176      cpu_cores: Optional[int] = None
  177      load_1m: Optional[float] = None
  178      memory_percent: Optional[float] = None
  179      memory_used_gb: Optional[float] = None
  180      memory_total_gb: Optional[float] = None
  181      cpu_temperature_c: Optional[float] = None
  182      gpu_name: Optional[str] = None
  183      gpu_percent: Optional[float] = None
  184      gpu_memory_percent: Optional[float] = None
  185      gpu_temperature_c: Optional[float] = None
  186      # The dashboard's perception worker, share of one core (100 = one core); None when it is not running.
  187      perception_cpu_percent: Optional[float] = None
  188  
  189  
  190  class NetworkValues(BaseModel):
  191      """Whether the robot's data reaches this backend over its transport."""
  192  
  193      transport: str
  194      link: str
  195      detail: str = ""
  196  
  197  
  198  class OdometryValues(BaseModel):
  199      x: Optional[float] = None
  200      y: Optional[float] = None
  201      yaw: Optional[float] = None
  202      frame: Optional[str] = None
  203      units: dict[str, str] = Field(default_factory=lambda: {"position": "m", "yaw": "rad"})
  204  
  205  
  206  class ContactValues(BaseModel):
  207      contacts: dict[str, Optional[bool]] = Field(default_factory=dict)
  208  
  209  
  210  class DeviceValues(BaseModel):
  211      """Cameras, depth, LiDAR, audio: a device inventory with per-device detail."""
  212  
  213      devices: list[dict[str, Any]] = Field(default_factory=list)
  214  
  215  
  216  # ---- groups -----------------------------------------------------------------------------------
  217  
  218  
  219  class DataGroup(BaseModel):
  220      """One group of robot data with its own state (Stage 23; perception sections reuse it in Stage 25)."""
  221  
  222      key: str
  223      label: str
  224      supported: bool
  225      available: bool = False
  226      state: SensorState
  227      freshness: Optional[Freshness] = None
  228      timestamp: Optional[float] = None
  229      source: Optional[str] = None
  230      origin: SensorOrigin = SensorOrigin.NONE
  231      reason: str = ""
  232      # Hardware the robot's integration knows about for this group (e.g. camera names), no data implied.
  233      devices: list[str] = Field(default_factory=list)
  234      extensions: dict[str, Any] = Field(default_factory=dict)
  235  
  236      @model_validator(mode="after")
  237      def _consistent(self) -> "DataGroup":
  238          """No values without data, no data without a source: a group cannot carry a made-up reading."""
  239          values = getattr(self, "values", None)
  240          has_data = self.state in AVAILABLE_STATES
  241          if has_data != (values is not None):
  242              raise ValueError(f"{self.key}: values are required for LIVE / STALE and forbidden for {self.state.value}")
  243          if self.available != has_data:
  244              raise ValueError(f"{self.key}: available must be true exactly when values are present")
  245          if self.supported == (self.state in UNSUPPORTED_STATES):
  246              raise ValueError(f"{self.key}: supported={self.supported} contradicts state {self.state.value}")
  247          return self
  248  
  249  
  250  class SensorGroup(DataGroup):
  251      key: SensorGroupKey
  252  
  253  
  254  class JointGroup(SensorGroup):
  255      values: Optional[JointValues] = None
  256  
  257  
  258  class ImuGroup(SensorGroup):
  259      values: Optional[ImuValues] = None
  260  
  261  
  262  class BatteryGroup(SensorGroup):
  263      values: Optional[BatteryValues] = None
  264  
  265  
  266  class TemperatureGroup(SensorGroup):
  267      values: Optional[TemperatureValues] = None
  268  
  269  
  270  class ComputeGroup(SensorGroup):
  271      values: Optional[ComputeValues] = None
  272  
  273  
  274  class NetworkGroup(SensorGroup):
  275      values: Optional[NetworkValues] = None
  276  
  277  
  278  class OdometryGroup(SensorGroup):
  279      values: Optional[OdometryValues] = None
  280  
  281  
  282  class ContactGroup(SensorGroup):
  283      values: Optional[ContactValues] = None
  284  
  285  
  286  class DeviceGroup(SensorGroup):
  287      values: Optional[DeviceValues] = None
  288  
  289  
  290  class RobotSensor(BaseModel):
  291      """A robot-specific sensor reading with no common group (e.g. a fall detector)."""
  292  
  293      key: str
  294      label: str
  295      state: SensorState
  296      value: Optional[str] = None
  297      detail: str = ""
  298      freshness: Optional[Freshness] = None
  299      source: Optional[str] = None
  300      origin: SensorOrigin = SensorOrigin.NONE
  301  
  302  
  303  GROUP_LABELS: dict[str, str] = {
  304      "joints": "Joints",
  305      "imu": "IMU",
  306      "battery": "Battery",
  307      "temperatures": "Temperatures",
  308      "compute": "Compute",
  309      "network": "Network",
  310      "odometry": "Odometry",
  311      "contact": "Contact",
  312      "cameras": "Cameras",
  313      "depth": "Depth",
  314      "lidar": "LiDAR",
  315      "audio": "Microphones / audio",
  316  }
  317  
  318  GROUP_MODELS: dict[str, type[SensorGroup]] = {
  319      "joints": JointGroup,
  320      "imu": ImuGroup,
  321      "battery": BatteryGroup,
  322      "temperatures": TemperatureGroup,
  323      "compute": ComputeGroup,
  324      "network": NetworkGroup,
  325      "odometry": OdometryGroup,
  326      "contact": ContactGroup,
  327      "cameras": DeviceGroup,
  328      "depth": DeviceGroup,
  329      "lidar": DeviceGroup,
  330      "audio": DeviceGroup,
  331  }
  332  
  333  
  334  class SensorSnapshot(BaseModel):
  335      # Robot whose sensors these are (source identity, never the active selection).
  336      robot_id: RobotId
  337      server_time: float = Field(description="Epoch milliseconds")
  338      # The robot's sensors capability (adapter support state).
  339      capability: CapabilitySupport
  340      # Where this snapshot's data comes from; MOCK is simulated.
  341      origin: SensorOrigin
  342      detail: str = ""
  343      joints: JointGroup
  344      imu: ImuGroup
  345      battery: BatteryGroup
  346      temperatures: TemperatureGroup
  347      compute: ComputeGroup
  348      network: NetworkGroup
  349      odometry: OdometryGroup
  350      contact: ContactGroup
  351      cameras: DeviceGroup
  352      depth: DeviceGroup
  353      lidar: DeviceGroup
  354      audio: DeviceGroup
  355      robot_specific: list[RobotSensor] = Field(default_factory=list)
  356      sources: list[SensorSource] = Field(default_factory=list)
  357      # Robot-specific detail, keyed by robot id (``extensions["booster_t2"]``).
  358      extensions: dict[str, Any] = Field(default_factory=dict)
  359  
  360      def groups(self) -> list[SensorGroup]:
  361          return [getattr(self, key) for key in GROUP_MODELS]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral sensor snapshot (Stage 23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | One model for every robot's sensor data: ``GET /api/robots/{robot_id}/sensors``. | Statement / continuation | Contributes One model for every robot's sensor data: ``GET /api/robots/{robot_id}/sensors``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Each robot's adapter translates its own data into it; nothing here knows a | Statement / continuation | Contributes Each robot's adapter translates its own data into it; nothing here knows a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | robot, a transport or a vendor message. | Statement / continuation | Contributes robot, a transport or a vendor message. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | Every group is always present and says what it is, so the frontend never has | Statement / continuation | Contributes Every group is always present and says what it is, so the frontend never has to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | to infer support from missing fields: | Statement / continuation | Contributes to infer support from missing fields: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | supported   the robot's dashboard integration has a source for this group | Statement / continuation | Contributes supported the robot's dashboard integration has a source for this group to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | available   values are present now (state LIVE or STALE) | Statement / continuation | Contributes available values are present now (state LIVE or STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | state       see ``SensorState`` | Statement / continuation | Contributes state see ``SensorState`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | freshness   the source's Stage 11 freshness (None = no live source) | Statement / continuation | Contributes freshness the source's Stage 11 freshness (None = no live source) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | timestamp   wall-clock epoch ms of the newest data (None = unknown) | Statement / continuation | Contributes timestamp wall-clock epoch ms of the newest data (None = unknown) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | source      where the data comes from (topic, stream), None without one | Statement / continuation | Contributes source where the data comes from (topic, stream), None without one to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | origin      ROBOT / MOCK / NONE: simulated data is always labelled | Statement / continuation | Contributes origin ROBOT / MOCK / NONE: simulated data is always labelled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | reason      why the group is not LIVE, or a detail | Statement / continuation | Contributes reason why the group is not LIVE, or a detail to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | values      the group's typed values; None unless available | Statement / continuation | Contributes values the group's typed values; None unless available to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | Missing data is ``None`` (or a group state), never zero. Units are explicit | Statement / continuation | Contributes Missing data is ``None`` (or a group state), never zero. Units are explicit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | in the value models. Robot-specific detail goes to ``extensions`` (per joint, | Statement / continuation | Contributes in the value models. Robot-specific detail goes to ``extensions`` (per joint, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | per group, or ``SensorSnapshot.extensions[&lt;robot_id&gt;]``). | Statement / continuation | Contributes per group, or ``SensorSnapshot.extensions[&lt;robot_id&gt;]``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from typing import Any, Literal, Optional | Python import | from typing import Any, Literal, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | from pydantic import BaseModel, Field, model_validator | Python import | from pydantic import BaseModel, Field, model_validator | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class SensorState(str, Enum): | Class definition | Binds SensorState with bases str, Enum. | Class body is evaluated when the definition is reached. | SensorState |
| 37 | LIVE = "LIVE"  # fresh data from the source | Assignment / annotation | Updates LIVE from 'LIVE'. | Evaluated in SensorState; state changes may affect later calls. | LIVE |
| 38 | STALE = "STALE"  # data received, older than the source's stale threshold (values kept, marked) | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in SensorState; state changes may affect later calls. | STALE |
| 39 | NO_DATA = "NO_DATA"  # the source exists here, nothing usable received yet | Assignment / annotation | Updates NO_DATA from 'NO_DATA'. | Evaluated in SensorState; state changes may affect later calls. | NO_DATA |
| 40 | ERROR = "ERROR"  # the source reported an error or malformed data | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in SensorState; state changes may affect later calls. | ERROR |
| 41 | UNAVAILABLE = "UNAVAILABLE"  # supported, but no source in this backend now (runtime not loaded / not started) | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in SensorState; state changes may affect later calls. | UNAVAILABLE |
| 42 | NOT_REPORTED = "NOT_REPORTED"  # no interface brings this data to the dashboard for this robot | Assignment / annotation | Updates NOT_REPORTED from 'NOT_REPORTED'. | Evaluated in SensorState; state changes may affect later calls. | NOT_REPORTED |
| 43 | INTEGRATION_PENDING = "INTEGRATION_PENDING"  # the robot's sensors are not integrated yet | Assignment / annotation | Updates INTEGRATION_PENDING from 'INTEGRATION_PENDING'. | Evaluated in SensorState; state changes may affect later calls. | INTEGRATION_PENDING |
| 44 | UNSUPPORTED = "UNSUPPORTED"  # the robot has no sensors capability in the dashboard | Assignment / annotation | Updates UNSUPPORTED from 'UNSUPPORTED'. | Evaluated in SensorState; state changes may affect later calls. | UNSUPPORTED |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | # States with values on screen. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | AVAILABLE_STATES = frozenset({SensorState.LIVE, SensorState.STALE}) | Assignment / annotation | Updates AVAILABLE_STATES from frozenset({SensorState.LIVE, SensorState.STALE}). | Evaluated in module / file scope; state changes may affect later calls. | AVAILABLE_STATES |
| 49 | # States of a group the robot's integration has no source for. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | UNSUPPORTED_STATES = frozenset({SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED}) | Assignment / annotation | Updates UNSUPPORTED_STATES from frozenset({SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED}). | Evaluated in module / file scope; state changes may affect later calls. | UNSUPPORTED_STATES |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | class SensorOrigin(str, Enum): | Class definition | Binds SensorOrigin with bases str, Enum. | Class body is evaluated when the definition is reached. | SensorOrigin |
| 54 | ROBOT = "ROBOT"  # read from the robot's own interface | Assignment / annotation | Updates ROBOT from 'ROBOT'. | Evaluated in SensorOrigin; state changes may affect later calls. | ROBOT |
| 55 | MOCK = "MOCK"  # simulated by the dashboard's mock feed | Assignment / annotation | Updates MOCK from 'MOCK'. | Evaluated in SensorOrigin; state changes may affect later calls. | MOCK |
| 56 | DASHBOARD = "DASHBOARD"  # measured on the computer the dashboard runs on (not the robot) | Assignment / annotation | Updates DASHBOARD from 'DASHBOARD'. | Evaluated in SensorOrigin; state changes may affect later calls. | DASHBOARD |
| 57 | NONE = "NONE"  # no data source | Assignment / annotation | Updates NONE from 'NONE'. | Evaluated in SensorOrigin; state changes may affect later calls. | NONE |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | SensorGroupKey = Literal[ | Assignment / annotation | Updates SensorGroupKey from Literal['joints', 'imu', 'battery', 'temperatures', 'compute', 'network', 'odometry', 'contact', 'cameras', 'depth', 'lidar', 'audio']. | Evaluated in module / file scope; state changes may affect later calls. | SensorGroupKey |
| 61 | "joints", | Statement / continuation | Contributes "joints", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "imu", | Statement / continuation | Contributes "imu", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "battery", | Statement / continuation | Contributes "battery", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "temperatures", | Statement / continuation | Contributes "temperatures", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "compute", | Statement / continuation | Contributes "compute", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "network", | Statement / continuation | Contributes "network", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "odometry", | Statement / continuation | Contributes "odometry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "contact", | Statement / continuation | Contributes "contact", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "cameras", | Statement / continuation | Contributes "cameras", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "depth", | Statement / continuation | Contributes "depth", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | "lidar", | Statement / continuation | Contributes "lidar", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "audio", | Statement / continuation | Contributes "audio", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | class SensorSource(BaseModel): | Class definition | Binds SensorSource with bases BaseModel. | Class body is evaluated when the definition is reached. | SensorSource |
| 77 | """One data source behind the groups (a topic or stream), with its own freshness.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in SensorSource; state changes may affect later calls. | key |
| 80 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in SensorSource; state changes may affect later calls. | name |
| 81 | state: SensorState | Assignment / annotation | Updates state from (annotation only). | Evaluated in SensorSource; state changes may affect later calls. | state |
| 82 | rate_hz: Optional[float] = None | Assignment / annotation | Updates rate_hz from None. | Evaluated in SensorSource; state changes may affect later calls. | rate_hz |
| 83 | freshness: Optional[Freshness] = None | Assignment / annotation | Updates freshness from None. | Evaluated in SensorSource; state changes may affect later calls. | freshness |
| 84 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in SensorSource; state changes may affect later calls. | error |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | # ---- values --------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | class Vector3(BaseModel): | Class definition | Binds Vector3 with bases BaseModel. | Class body is evaluated when the definition is reached. | Vector3 |
| 91 | x: Optional[float] = None | Assignment / annotation | Updates x from None. | Evaluated in Vector3; state changes may affect later calls. | x |
| 92 | y: Optional[float] = None | Assignment / annotation | Updates y from None. | Evaluated in Vector3; state changes may affect later calls. | y |
| 93 | z: Optional[float] = None | Assignment / annotation | Updates z from None. | Evaluated in Vector3; state changes may affect later calls. | z |
| 94 | unit: str | Assignment / annotation | Updates unit from (annotation only). | Evaluated in Vector3; state changes may affect later calls. | unit |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | class Orientation(BaseModel): | Class definition | Binds Orientation with bases BaseModel. | Class body is evaluated when the definition is reached. | Orientation |
| 98 | """Euler angles as the robot reports them.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | roll: Optional[float] = None | Assignment / annotation | Updates roll from None. | Evaluated in Orientation; state changes may affect later calls. | roll |
| 101 | pitch: Optional[float] = None | Assignment / annotation | Updates pitch from None. | Evaluated in Orientation; state changes may affect later calls. | pitch |
| 102 | yaw: Optional[float] = None | Assignment / annotation | Updates yaw from None. | Evaluated in Orientation; state changes may affect later calls. | yaw |
| 103 | unit: Literal["rad"] = "rad" | Assignment / annotation | Updates unit from 'rad'. | Evaluated in Orientation; state changes may affect later calls. | unit |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | class Quaternion(BaseModel): | Class definition | Binds Quaternion with bases BaseModel. | Class body is evaluated when the definition is reached. | Quaternion |
| 107 | w: Optional[float] = None | Assignment / annotation | Updates w from None. | Evaluated in Quaternion; state changes may affect later calls. | w |
| 108 | x: Optional[float] = None | Assignment / annotation | Updates x from None. | Evaluated in Quaternion; state changes may affect later calls. | x |
| 109 | y: Optional[float] = None | Assignment / annotation | Updates y from None. | Evaluated in Quaternion; state changes may affect later calls. | y |
| 110 | z: Optional[float] = None | Assignment / annotation | Updates z from None. | Evaluated in Quaternion; state changes may affect later calls. | z |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | class JointReading(BaseModel): | Class definition | Binds JointReading with bases BaseModel. | Class body is evaluated when the definition is reached. | JointReading |
| 114 | """One joint as the robot reports it. Absent quantities are None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in JointReading; state changes may affect later calls. | name |
| 117 | # The robot's own index for this joint (its layout), None if it has none. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | index: Optional[int] = None | Assignment / annotation | Updates index from None. | Evaluated in JointReading; state changes may affect later calls. | index |
| 119 | # Body part from the robot's own joint layout, None when the layout is unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | group: Optional[str] = None | Assignment / annotation | Updates group from None. | Evaluated in JointReading; state changes may affect later calls. | group |
| 121 | # False: the robot's layout names this joint, but its data was not reported. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | reported: bool = True | Assignment / annotation | Updates reported from True. | Evaluated in JointReading; state changes may affect later calls. | reported |
| 123 | position: Optional[float] = None | Assignment / annotation | Updates position from None. | Evaluated in JointReading; state changes may affect later calls. | position |
| 124 | velocity: Optional[float] = None | Assignment / annotation | Updates velocity from None. | Evaluated in JointReading; state changes may affect later calls. | velocity |
| 125 | effort: Optional[float] = None | Assignment / annotation | Updates effort from None. | Evaluated in JointReading; state changes may affect later calls. | effort |
| 126 | temperature_c: Optional[float] = None | Assignment / annotation | Updates temperature_c from None. | Evaluated in JointReading; state changes may affect later calls. | temperature_c |
| 127 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in JointReading; state changes may affect later calls. | extensions |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | class JointValues(BaseModel): | Class definition | Binds JointValues with bases BaseModel. | Class body is evaluated when the definition is reached. | JointValues |
| 131 | joints: list[JointReading] = Field(default_factory=list) | Assignment / annotation | Updates joints from Field(default_factory=list). | Evaluated in JointValues; state changes may affect later calls. | joints |
| 132 | # Name of the robot's joint layout; None = unrecognised (names are generated from indices). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | layout: Optional[str] = None | Assignment / annotation | Updates layout from None. | Evaluated in JointValues; state changes may affect later calls. | layout |
| 134 | # Joints the robot's layout expects; None = unknown. Never assumed equal between robots. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | expected_count: Optional[int] = None | Assignment / annotation | Updates expected_count from None. | Evaluated in JointValues; state changes may affect later calls. | expected_count |
| 136 | units: dict[str, str] = Field( | Assignment / annotation | Updates units from Field(default_factory=lambda: {'position': 'rad', 'velocity': 'rad/s', 'effort': 'N·m', 'temperature': '°C'}). | Evaluated in JointValues; state changes may affect later calls. | units |
| 137 | default_factory=lambda: {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"} | Statement / continuation | Contributes default_factory=lambda: {"position": "rad", "velocity": "rad/s", "effort": "N·m", "temperature": "°C"} to the surrounding expression, declaration or configuration. | Interpreted in JointValues; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | class ImuValues(BaseModel): | Class definition | Binds ImuValues with bases BaseModel. | Class body is evaluated when the definition is reached. | ImuValues |
| 142 | orientation: Optional[Orientation] = None | Assignment / annotation | Updates orientation from None. | Evaluated in ImuValues; state changes may affect later calls. | orientation |
| 143 | quaternion: Optional[Quaternion] = None | Assignment / annotation | Updates quaternion from None. | Evaluated in ImuValues; state changes may affect later calls. | quaternion |
| 144 | angular_velocity: Optional[Vector3] = None  # rad/s | Assignment / annotation | Updates angular_velocity from None. | Evaluated in ImuValues; state changes may affect later calls. | angular_velocity |
| 145 | linear_acceleration: Optional[Vector3] = None  # m/s² | Assignment / annotation | Updates linear_acceleration from None. | Evaluated in ImuValues; state changes may affect later calls. | linear_acceleration |
| 146 | frame: Optional[str] = None | Assignment / annotation | Updates frame from None. | Evaluated in ImuValues; state changes may affect later calls. | frame |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | class BatteryValues(BaseModel): | Class definition | Binds BatteryValues with bases BaseModel. | Class body is evaluated when the definition is reached. | BatteryValues |
| 150 | percent: Optional[float] = None | Assignment / annotation | Updates percent from None. | Evaluated in BatteryValues; state changes may affect later calls. | percent |
| 151 | voltage_v: Optional[float] = None | Assignment / annotation | Updates voltage_v from None. | Evaluated in BatteryValues; state changes may affect later calls. | voltage_v |
| 152 | current_a: Optional[float] = None | Assignment / annotation | Updates current_a from None. | Evaluated in BatteryValues; state changes may affect later calls. | current_a |
| 153 | temperature_c: Optional[float] = None | Assignment / annotation | Updates temperature_c from None. | Evaluated in BatteryValues; state changes may affect later calls. | temperature_c |
| 154 | charging: Optional[bool] = None | Assignment / annotation | Updates charging from None. | Evaluated in BatteryValues; state changes may affect later calls. | charging |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | class TemperatureReading(BaseModel): | Class definition | Binds TemperatureReading with bases BaseModel. | Class body is evaluated when the definition is reached. | TemperatureReading |
| 158 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in TemperatureReading; state changes may affect later calls. | name |
| 159 | celsius: float | Assignment / annotation | Updates celsius from (annotation only). | Evaluated in TemperatureReading; state changes may affect later calls. | celsius |
| 160 | # What is measured: motor, cpu, battery, ... | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | kind: str | Assignment / annotation | Updates kind from (annotation only). | Evaluated in TemperatureReading; state changes may affect later calls. | kind |
| 162 | group: Optional[str] = None | Assignment / annotation | Updates group from None. | Evaluated in TemperatureReading; state changes may affect later calls. | group |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | class TemperatureValues(BaseModel): | Class definition | Binds TemperatureValues with bases BaseModel. | Class body is evaluated when the definition is reached. | TemperatureValues |
| 166 | readings: list[TemperatureReading] = Field(default_factory=list) | Assignment / annotation | Updates readings from Field(default_factory=list). | Evaluated in TemperatureValues; state changes may affect later calls. | readings |
| 167 | max_c: Optional[float] = None | Assignment / annotation | Updates max_c from None. | Evaluated in TemperatureValues; state changes may affect later calls. | max_c |
| 168 | mean_c: Optional[float] = None | Assignment / annotation | Updates mean_c from None. | Evaluated in TemperatureValues; state changes may affect later calls. | mean_c |
| 169 | hottest: Optional[str] = None | Assignment / annotation | Updates hottest from None. | Evaluated in TemperatureValues; state changes may affect later calls. | hottest |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | class ComputeValues(BaseModel): | Class definition | Binds ComputeValues with bases BaseModel. | Class body is evaluated when the definition is reached. | ComputeValues |
| 173 | # Whose load this is: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | host: Optional[str] = None | Assignment / annotation | Updates host from None. | Evaluated in ComputeValues; state changes may affect later calls. | host |
| 175 | cpu_percent: Optional[float] = None | Assignment / annotation | Updates cpu_percent from None. | Evaluated in ComputeValues; state changes may affect later calls. | cpu_percent |
| 176 | cpu_cores: Optional[int] = None | Assignment / annotation | Updates cpu_cores from None. | Evaluated in ComputeValues; state changes may affect later calls. | cpu_cores |
| 177 | load_1m: Optional[float] = None | Assignment / annotation | Updates load_1m from None. | Evaluated in ComputeValues; state changes may affect later calls. | load_1m |
| 178 | memory_percent: Optional[float] = None | Assignment / annotation | Updates memory_percent from None. | Evaluated in ComputeValues; state changes may affect later calls. | memory_percent |
| 179 | memory_used_gb: Optional[float] = None | Assignment / annotation | Updates memory_used_gb from None. | Evaluated in ComputeValues; state changes may affect later calls. | memory_used_gb |
| 180 | memory_total_gb: Optional[float] = None | Assignment / annotation | Updates memory_total_gb from None. | Evaluated in ComputeValues; state changes may affect later calls. | memory_total_gb |
| 181 | cpu_temperature_c: Optional[float] = None | Assignment / annotation | Updates cpu_temperature_c from None. | Evaluated in ComputeValues; state changes may affect later calls. | cpu_temperature_c |
| 182 | gpu_name: Optional[str] = None | Assignment / annotation | Updates gpu_name from None. | Evaluated in ComputeValues; state changes may affect later calls. | gpu_name |
| 183 | gpu_percent: Optional[float] = None | Assignment / annotation | Updates gpu_percent from None. | Evaluated in ComputeValues; state changes may affect later calls. | gpu_percent |
| 184 | gpu_memory_percent: Optional[float] = None | Assignment / annotation | Updates gpu_memory_percent from None. | Evaluated in ComputeValues; state changes may affect later calls. | gpu_memory_percent |
| 185 | gpu_temperature_c: Optional[float] = None | Assignment / annotation | Updates gpu_temperature_c from None. | Evaluated in ComputeValues; state changes may affect later calls. | gpu_temperature_c |
| 186 | # The dashboard's perception worker, share of one core (100 = one core); None when it is not running. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | perception_cpu_percent: Optional[float] = None | Assignment / annotation | Updates perception_cpu_percent from None. | Evaluated in ComputeValues; state changes may affect later calls. | perception_cpu_percent |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | class NetworkValues(BaseModel): | Class definition | Binds NetworkValues with bases BaseModel. | Class body is evaluated when the definition is reached. | NetworkValues |
| 191 | """Whether the robot's data reaches this backend over its transport.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | transport: str | Assignment / annotation | Updates transport from (annotation only). | Evaluated in NetworkValues; state changes may affect later calls. | transport |
| 194 | link: str | Assignment / annotation | Updates link from (annotation only). | Evaluated in NetworkValues; state changes may affect later calls. | link |
| 195 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in NetworkValues; state changes may affect later calls. | detail |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | class OdometryValues(BaseModel): | Class definition | Binds OdometryValues with bases BaseModel. | Class body is evaluated when the definition is reached. | OdometryValues |
| 199 | x: Optional[float] = None | Assignment / annotation | Updates x from None. | Evaluated in OdometryValues; state changes may affect later calls. | x |
| 200 | y: Optional[float] = None | Assignment / annotation | Updates y from None. | Evaluated in OdometryValues; state changes may affect later calls. | y |
| 201 | yaw: Optional[float] = None | Assignment / annotation | Updates yaw from None. | Evaluated in OdometryValues; state changes may affect later calls. | yaw |
| 202 | frame: Optional[str] = None | Assignment / annotation | Updates frame from None. | Evaluated in OdometryValues; state changes may affect later calls. | frame |
| 203 | units: dict[str, str] = Field(default_factory=lambda: {"position": "m", "yaw": "rad"}) | Assignment / annotation | Updates units from Field(default_factory=lambda: {'position': 'm', 'yaw': 'rad'}). | Evaluated in OdometryValues; state changes may affect later calls. | units |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | class ContactValues(BaseModel): | Class definition | Binds ContactValues with bases BaseModel. | Class body is evaluated when the definition is reached. | ContactValues |
| 207 | contacts: dict[str, Optional[bool]] = Field(default_factory=dict) | Assignment / annotation | Updates contacts from Field(default_factory=dict). | Evaluated in ContactValues; state changes may affect later calls. | contacts |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | class DeviceValues(BaseModel): | Class definition | Binds DeviceValues with bases BaseModel. | Class body is evaluated when the definition is reached. | DeviceValues |
| 211 | """Cameras, depth, LiDAR, audio: a device inventory with per-device detail.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | devices: list[dict[str, Any]] = Field(default_factory=list) | Assignment / annotation | Updates devices from Field(default_factory=list). | Evaluated in DeviceValues; state changes may affect later calls. | devices |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | # ---- groups ----------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | class DataGroup(BaseModel): | Class definition | Binds DataGroup with bases BaseModel. | Class body is evaluated when the definition is reached. | DataGroup |
| 220 | """One group of robot data with its own state (Stage 23; perception sections reuse it in Stage 25).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in DataGroup; state changes may affect later calls. | key |
| 223 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in DataGroup; state changes may affect later calls. | label |
| 224 | supported: bool | Assignment / annotation | Updates supported from (annotation only). | Evaluated in DataGroup; state changes may affect later calls. | supported |
| 225 | available: bool = False | Assignment / annotation | Updates available from False. | Evaluated in DataGroup; state changes may affect later calls. | available |
| 226 | state: SensorState | Assignment / annotation | Updates state from (annotation only). | Evaluated in DataGroup; state changes may affect later calls. | state |
| 227 | freshness: Optional[Freshness] = None | Assignment / annotation | Updates freshness from None. | Evaluated in DataGroup; state changes may affect later calls. | freshness |
| 228 | timestamp: Optional[float] = None | Assignment / annotation | Updates timestamp from None. | Evaluated in DataGroup; state changes may affect later calls. | timestamp |
| 229 | source: Optional[str] = None | Assignment / annotation | Updates source from None. | Evaluated in DataGroup; state changes may affect later calls. | source |
| 230 | origin: SensorOrigin = SensorOrigin.NONE | Assignment / annotation | Updates origin from SensorOrigin.NONE. | Evaluated in DataGroup; state changes may affect later calls. | origin |
| 231 | reason: str = "" | Assignment / annotation | Updates reason from ''. | Evaluated in DataGroup; state changes may affect later calls. | reason |
| 232 | # Hardware the robot's integration knows about for this group (e.g. camera names), no data implied. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 233 | devices: list[str] = Field(default_factory=list) | Assignment / annotation | Updates devices from Field(default_factory=list). | Evaluated in DataGroup; state changes may affect later calls. | devices |
| 234 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in DataGroup; state changes may affect later calls. | extensions |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | @model_validator(mode="after") | Function or method call | Applies model_validator to the configured arguments. | Runs when DataGroup reaches the expression. | model_validator |
| 237 | def _consistent(self) -&gt; "DataGroup": | Function definition | Binds _consistent with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _consistent |
| 238 | """No values without data, no data without a source: a group cannot carry a made-up reading.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 239 | values = getattr(self, "values", None) | Assignment / annotation | Updates values from getattr(self, 'values', None). | Evaluated in DataGroup._consistent; state changes may affect later calls. | values |
| 240 | has_data = self.state in AVAILABLE_STATES | Assignment / annotation | Updates has_data from self.state in AVAILABLE_STATES. | Evaluated in DataGroup._consistent; state changes may affect later calls. | has_data |
| 241 | if has_data != (values is not None): | Conditional | Checks has_data != (values is not None). | Only the matching branch executes in DataGroup._consistent. | Branch body |
| 242 | raise ValueError(f"{self.key}: values are required for LIVE / STALE and forbidden for {self.state.value}") | Exception | Raises ValueError(f'{self.key}: values are required for LIVE / STALE and forbidden for {self.state.value}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 243 | if self.available != has_data: | Conditional | Checks self.available != has_data. | Only the matching branch executes in DataGroup._consistent. | Branch body |
| 244 | raise ValueError(f"{self.key}: available must be true exactly when values are present") | Exception | Raises ValueError(f'{self.key}: available must be true exactly when values are present'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 245 | if self.supported == (self.state in UNSUPPORTED_STATES): | Conditional | Checks self.supported == (self.state in UNSUPPORTED_STATES). | Only the matching branch executes in DataGroup._consistent. | Branch body |
| 246 | raise ValueError(f"{self.key}: supported={self.supported} contradicts state {self.state.value}") | Exception | Raises ValueError(f'{self.key}: supported={self.supported} contradicts state {self.state.value}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 247 | return self | Return | Exits with self. | Control and any result return to the caller. | Caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | class SensorGroup(DataGroup): | Class definition | Binds SensorGroup with bases DataGroup. | Class body is evaluated when the definition is reached. | SensorGroup |
| 251 | key: SensorGroupKey | Assignment / annotation | Updates key from (annotation only). | Evaluated in SensorGroup; state changes may affect later calls. | key |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | class JointGroup(SensorGroup): | Class definition | Binds JointGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | JointGroup |
| 255 | values: Optional[JointValues] = None | Assignment / annotation | Updates values from None. | Evaluated in JointGroup; state changes may affect later calls. | values |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | class ImuGroup(SensorGroup): | Class definition | Binds ImuGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | ImuGroup |
| 259 | values: Optional[ImuValues] = None | Assignment / annotation | Updates values from None. | Evaluated in ImuGroup; state changes may affect later calls. | values |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | class BatteryGroup(SensorGroup): | Class definition | Binds BatteryGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | BatteryGroup |
| 263 | values: Optional[BatteryValues] = None | Assignment / annotation | Updates values from None. | Evaluated in BatteryGroup; state changes may affect later calls. | values |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | class TemperatureGroup(SensorGroup): | Class definition | Binds TemperatureGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | TemperatureGroup |
| 267 | values: Optional[TemperatureValues] = None | Assignment / annotation | Updates values from None. | Evaluated in TemperatureGroup; state changes may affect later calls. | values |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | class ComputeGroup(SensorGroup): | Class definition | Binds ComputeGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | ComputeGroup |
| 271 | values: Optional[ComputeValues] = None | Assignment / annotation | Updates values from None. | Evaluated in ComputeGroup; state changes may affect later calls. | values |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | class NetworkGroup(SensorGroup): | Class definition | Binds NetworkGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | NetworkGroup |
| 275 | values: Optional[NetworkValues] = None | Assignment / annotation | Updates values from None. | Evaluated in NetworkGroup; state changes may affect later calls. | values |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | class OdometryGroup(SensorGroup): | Class definition | Binds OdometryGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | OdometryGroup |
| 279 | values: Optional[OdometryValues] = None | Assignment / annotation | Updates values from None. | Evaluated in OdometryGroup; state changes may affect later calls. | values |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | class ContactGroup(SensorGroup): | Class definition | Binds ContactGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | ContactGroup |
| 283 | values: Optional[ContactValues] = None | Assignment / annotation | Updates values from None. | Evaluated in ContactGroup; state changes may affect later calls. | values |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | class DeviceGroup(SensorGroup): | Class definition | Binds DeviceGroup with bases SensorGroup. | Class body is evaluated when the definition is reached. | DeviceGroup |
| 287 | values: Optional[DeviceValues] = None | Assignment / annotation | Updates values from None. | Evaluated in DeviceGroup; state changes may affect later calls. | values |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | class RobotSensor(BaseModel): | Class definition | Binds RobotSensor with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotSensor |
| 291 | """A robot-specific sensor reading with no common group (e.g. a fall detector).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in RobotSensor; state changes may affect later calls. | key |
| 294 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in RobotSensor; state changes may affect later calls. | label |
| 295 | state: SensorState | Assignment / annotation | Updates state from (annotation only). | Evaluated in RobotSensor; state changes may affect later calls. | state |
| 296 | value: Optional[str] = None | Assignment / annotation | Updates value from None. | Evaluated in RobotSensor; state changes may affect later calls. | value |
| 297 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in RobotSensor; state changes may affect later calls. | detail |
| 298 | freshness: Optional[Freshness] = None | Assignment / annotation | Updates freshness from None. | Evaluated in RobotSensor; state changes may affect later calls. | freshness |
| 299 | source: Optional[str] = None | Assignment / annotation | Updates source from None. | Evaluated in RobotSensor; state changes may affect later calls. | source |
| 300 | origin: SensorOrigin = SensorOrigin.NONE | Assignment / annotation | Updates origin from SensorOrigin.NONE. | Evaluated in RobotSensor; state changes may affect later calls. | origin |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | GROUP_LABELS: dict[str, str] = { | Assignment / annotation | Updates GROUP_LABELS from {'joints': 'Joints', 'imu': 'IMU', 'battery': 'Battery', 'temperatures': 'Temperatures', 'compute': 'Compute', 'network': 'Network', 'odometry': 'Odometry', 'c…. | Evaluated in module / file scope; state changes may affect later calls. | GROUP_LABELS |
| 304 | "joints": "Joints", | Statement / continuation | Contributes "joints": "Joints", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | "imu": "IMU", | Statement / continuation | Contributes "imu": "IMU", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | "battery": "Battery", | Statement / continuation | Contributes "battery": "Battery", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | "temperatures": "Temperatures", | Statement / continuation | Contributes "temperatures": "Temperatures", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | "compute": "Compute", | Statement / continuation | Contributes "compute": "Compute", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | "network": "Network", | Statement / continuation | Contributes "network": "Network", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | "odometry": "Odometry", | Statement / continuation | Contributes "odometry": "Odometry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | "contact": "Contact", | Statement / continuation | Contributes "contact": "Contact", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | "cameras": "Cameras", | Statement / continuation | Contributes "cameras": "Cameras", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | "depth": "Depth", | Statement / continuation | Contributes "depth": "Depth", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | "lidar": "LiDAR", | Statement / continuation | Contributes "lidar": "LiDAR", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | "audio": "Microphones / audio", | Statement / continuation | Contributes "audio": "Microphones / audio", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | GROUP_MODELS: dict[str, type[SensorGroup]] = { | Assignment / annotation | Updates GROUP_MODELS from {'joints': JointGroup, 'imu': ImuGroup, 'battery': BatteryGroup, 'temperatures': TemperatureGroup, 'compute': ComputeGroup, 'network': NetworkGroup, 'odometry'…. | Evaluated in module / file scope; state changes may affect later calls. | GROUP_MODELS |
| 319 | "joints": JointGroup, | Statement / continuation | Contributes "joints": JointGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | "imu": ImuGroup, | Statement / continuation | Contributes "imu": ImuGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | "battery": BatteryGroup, | Statement / continuation | Contributes "battery": BatteryGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | "temperatures": TemperatureGroup, | Statement / continuation | Contributes "temperatures": TemperatureGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | "compute": ComputeGroup, | Statement / continuation | Contributes "compute": ComputeGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | "network": NetworkGroup, | Statement / continuation | Contributes "network": NetworkGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | "odometry": OdometryGroup, | Statement / continuation | Contributes "odometry": OdometryGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | "contact": ContactGroup, | Statement / continuation | Contributes "contact": ContactGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | "cameras": DeviceGroup, | Statement / continuation | Contributes "cameras": DeviceGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | "depth": DeviceGroup, | Statement / continuation | Contributes "depth": DeviceGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | "lidar": DeviceGroup, | Statement / continuation | Contributes "lidar": DeviceGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | "audio": DeviceGroup, | Statement / continuation | Contributes "audio": DeviceGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | class SensorSnapshot(BaseModel): | Class definition | Binds SensorSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | SensorSnapshot |
| 335 | # Robot whose sensors these are (source identity, never the active selection). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | robot_id |
| 337 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in SensorSnapshot; state changes may affect later calls. | server_time |
| 338 | # The robot's sensors capability (adapter support state). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 339 | capability: CapabilitySupport | Assignment / annotation | Updates capability from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | capability |
| 340 | # Where this snapshot's data comes from; MOCK is simulated. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | origin: SensorOrigin | Assignment / annotation | Updates origin from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | origin |
| 342 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in SensorSnapshot; state changes may affect later calls. | detail |
| 343 | joints: JointGroup | Assignment / annotation | Updates joints from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | joints |
| 344 | imu: ImuGroup | Assignment / annotation | Updates imu from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | imu |
| 345 | battery: BatteryGroup | Assignment / annotation | Updates battery from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | battery |
| 346 | temperatures: TemperatureGroup | Assignment / annotation | Updates temperatures from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | temperatures |
| 347 | compute: ComputeGroup | Assignment / annotation | Updates compute from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | compute |
| 348 | network: NetworkGroup | Assignment / annotation | Updates network from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | network |
| 349 | odometry: OdometryGroup | Assignment / annotation | Updates odometry from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | odometry |
| 350 | contact: ContactGroup | Assignment / annotation | Updates contact from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | contact |
| 351 | cameras: DeviceGroup | Assignment / annotation | Updates cameras from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | cameras |
| 352 | depth: DeviceGroup | Assignment / annotation | Updates depth from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | depth |
| 353 | lidar: DeviceGroup | Assignment / annotation | Updates lidar from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | lidar |
| 354 | audio: DeviceGroup | Assignment / annotation | Updates audio from (annotation only). | Evaluated in SensorSnapshot; state changes may affect later calls. | audio |
| 355 | robot_specific: list[RobotSensor] = Field(default_factory=list) | Assignment / annotation | Updates robot_specific from Field(default_factory=list). | Evaluated in SensorSnapshot; state changes may affect later calls. | robot_specific |
| 356 | sources: list[SensorSource] = Field(default_factory=list) | Assignment / annotation | Updates sources from Field(default_factory=list). | Evaluated in SensorSnapshot; state changes may affect later calls. | sources |
| 357 | # Robot-specific detail, keyed by robot id (``extensions["booster_t2"]``). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 358 | extensions: dict[str, Any] = Field(default_factory=dict) | Assignment / annotation | Updates extensions from Field(default_factory=dict). | Evaluated in SensorSnapshot; state changes may affect later calls. | extensions |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | def groups(self) -&gt; list[SensorGroup]: | Function definition | Binds groups with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | groups |
| 361 | return [getattr(self, key) for key in GROUP_MODELS] | Return | Exits with [getattr(self, key) for key in GROUP_MODELS]. | Control and any result return to the caller. | Caller |

<a id="f-fef84de63937ce"></a>

#### 10.281 Booster_T2/dashboard/backend/app/models/status.py

- Package and format — · python · dashboard Python service. 324 lines.
- Role Stable frontend-facing status models..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7).
- Referenced by [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/models/ai.py](part_036.md#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/runtime.py](#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/safety.py](#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/sensors.py](#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py](part_038.md#f-e2d5c755ffb7b5), [Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py](part_038.md#f-c4b402bfd10788), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py](part_038.md#f-99938a1af5ec02), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](part_039.md#f-d55417454dfab9), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](part_040.md#f-f4d68c3a0cacf8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](part_040.md#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](part_040.md#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/app/services/faces_service.py](part_041.md#f-b0fda48646630d), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/dashboard/backend/app/websocket/telemetry.py](part_043.md#f-fadf506236a631), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_api.py](part_045.md#f-c341c5e24800af), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_robot_identity.py](part_048.md#f-ec6fc19ba8f277), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_translator.py](part_049.md#f-668bb12cd965f8).
- Definitions DataSource L21, LinkState L26, SubsystemState L37, CapabilityState L48, ApplicationState L59, ExecutionState L72, TeleopState L88, Severity L98, Freshness L106, Link L120, Connections L125, BackendInfo L131, Velocity L137, BridgeStatus L143, TeleopStatus L155, TeleopStatusResponse L173, CapabilityStatus L180, RobotCapabilityStatus L187, SystemHealth L194, RobotStatus L201, ImuSummary L217, OdometrySummary L227, BatterySummary L233, MotorSummary L242, JointState L250, RobotTopicStatus L262, RobotLiveState L270, Alert L296, LocomotionLimitsModel L302, DashboardSnapshot L308.

**Original source with line numbers**

```python
    1  """Stable frontend-facing status models.
    2  
    3  These models are the dashboard's public contract. ROS message formats are
    4  translated into them in ``app.robots.booster_t2.translator`` so the frontend never
    5  depends on raw ROS JSON. Bump ``SCHEMA_VERSION`` on breaking changes.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  from enum import Enum
   11  from typing import Optional
   12  
   13  from pydantic import BaseModel, Field
   14  
   15  from app.models.robots import RobotId
   16  
   17  # 2: robot-specific payloads carry the source robot_id (Stage 05).
   18  SCHEMA_VERSION = 2
   19  
   20  
   21  class DataSource(str, Enum):
   22      MOCK = "MOCK"
   23      ROS = "ROS"
   24  
   25  
   26  class LinkState(str, Enum):
   27      """State of one hop in the chain backend <-> ROS 2 <-> robot."""
   28  
   29      CONNECTED = "CONNECTED"
   30      DEGRADED = "DEGRADED"
   31      DISCONNECTED = "DISCONNECTED"
   32      UNKNOWN = "UNKNOWN"
   33      MOCK = "MOCK"
   34      ERROR = "ERROR"
   35  
   36  
   37  class SubsystemState(str, Enum):
   38      OK = "OK"
   39      DEGRADED = "DEGRADED"
   40      STALE = "STALE"
   41      ERROR = "ERROR"
   42      OFFLINE = "OFFLINE"
   43      UNKNOWN = "UNKNOWN"
   44      NOT_CONFIGURED = "NOT_CONFIGURED"
   45      MOCK = "MOCK"
   46  
   47  
   48  class CapabilityState(str, Enum):
   49      AVAILABLE = "AVAILABLE"
   50      UNAVAILABLE = "UNAVAILABLE"
   51      NOT_CONFIGURED = "NOT_CONFIGURED"
   52      DRY_RUN = "DRY_RUN"
   53      ACTIVE = "ACTIVE"
   54      STALE = "STALE"
   55      ERROR = "ERROR"
   56      TEST_LATER = "TEST_LATER"
   57  
   58  
   59  class ApplicationState(str, Enum):
   60      """Names from ApplicationStateMachine::StateName() in the C++ core."""
   61  
   62      STARTUP = "STARTUP"
   63      IDLE = "IDLE"
   64      READY = "READY"
   65      ACTIVE = "ACTIVE"
   66      PAUSED = "PAUSED"
   67      ERROR = "ERROR"
   68      SHUTDOWN = "SHUTDOWN"
   69      UNKNOWN = "UNKNOWN"
   70  
   71  
   72  class ExecutionState(str, Enum):
   73      """Physical execution as reported by the core, never decided here.
   74  
   75      DRY_RUN         commands are evaluated but never reach the robot
   76      EXEC_REQUESTED  operator requested execution; core still dry-run only
   77      EXECUTING       core reports execution enabled and not dry-run
   78      """
   79  
   80      DRY_RUN = "DRY_RUN"
   81      EXEC_REQUESTED = "EXEC_REQUESTED"
   82      EXECUTING = "EXECUTING"
   83      UNAVAILABLE = "UNAVAILABLE"
   84      STALE = "STALE"
   85      ERROR = "ERROR"
   86  
   87  
   88  class TeleopState(str, Enum):
   89      IDLE = "IDLE"
   90      DRY_RUN = "DRY_RUN"
   91      ACTIVE = "ACTIVE"
   92      STOP_REQUIRED = "STOP_REQUIRED"
   93      STALE = "STALE"
   94      UNAVAILABLE = "UNAVAILABLE"
   95      ERROR = "ERROR"
   96  
   97  
   98  class Severity(str, Enum):
   99      DEBUG = "DEBUG"
  100      INFO = "INFO"
  101      WARN = "WARN"
  102      ERROR = "ERROR"
  103      CRITICAL = "CRITICAL"
  104  
  105  
  106  class Freshness(BaseModel):
  107      """Age of the newest data for one live source.
  108  
  109      ``last_update`` is wall-clock epoch milliseconds for display; ``age_ms``
  110      is computed from a monotonic clock so it is immune to clock changes.
  111      """
  112  
  113      received: bool = False
  114      last_update: Optional[float] = None
  115      age_ms: Optional[int] = None
  116      stale: bool = True
  117      stale_after_ms: int
  118  
  119  
  120  class Link(BaseModel):
  121      state: LinkState
  122      detail: str = ""
  123  
  124  
  125  class Connections(BaseModel):
  126      # frontend <-> backend is measured by the browser itself.
  127      backend_ros: Link
  128      ros_robot: Link
  129  
  130  
  131  class BackendInfo(BaseModel):
  132      version: str
  133      uptime_s: float
  134      mode: DataSource
  135  
  136  
  137  class Velocity(BaseModel):
  138      vx: float = 0.0
  139      vy: float = 0.0
  140      vyaw: float = 0.0
  141  
  142  
  143  class BridgeStatus(BaseModel):
  144      """Translated /booster_t2/bridge/status."""
  145  
  146      initialized: Optional[bool] = None
  147      execution_enabled: Optional[bool] = None
  148      application_state: ApplicationState = ApplicationState.UNKNOWN
  149      backend_name: Optional[str] = None
  150      operation_count: Optional[int] = None
  151      error: Optional[str] = None
  152      freshness: Freshness
  153  
  154  
  155  class TeleopStatus(BaseModel):
  156      """Translated /booster_t2/teleop/status (RosTeleopCore decision)."""
  157  
  158      state: TeleopState
  159      valid: Optional[bool] = None
  160      deadman: Optional[bool] = None
  161      execute_requested: Optional[bool] = None
  162      watchdog_ok: Optional[bool] = None
  163      limits_ok: Optional[bool] = None
  164      finite: Optional[bool] = None
  165      stop_required: Optional[bool] = None
  166      dry_run_only: Optional[bool] = None
  167      command: Optional[Velocity] = None
  168      reason: Optional[str] = None
  169      error: Optional[str] = None
  170      freshness: Freshness
  171  
  172  
  173  class TeleopStatusResponse(TeleopStatus):
  174      """GET /api/teleop/status: the snapshot's teleop block plus its source robot."""
  175  
  176      # Source robot of this data (Stage 05), never the active selection.
  177      robot_id: RobotId
  178  
  179  
  180  class CapabilityStatus(BaseModel):
  181      key: str
  182      label: str
  183      state: CapabilityState
  184      detail: str = ""
  185  
  186  
  187  class RobotCapabilityStatus(CapabilityStatus):
  188      """GET /api/capabilities item: one capability of its source robot."""
  189  
  190      # Source robot of this data (Stage 05), never the active selection.
  191      robot_id: RobotId
  192  
  193  
  194  class SystemHealth(BaseModel):
  195      key: str
  196      label: str
  197      state: SubsystemState
  198      detail: str = ""
  199  
  200  
  201  class RobotStatus(BaseModel):
  202      """Robot-level summary.
  203  
  204      Fields the bridge does not publish yet stay ``None`` rather than being
  205      guessed; the UI renders them as UNAVAILABLE.
  206      """
  207  
  208      link: Link
  209      sdk: SubsystemState
  210      sdk_detail: str = ""
  211      application_state: ApplicationState
  212      robot_mode: Optional[str] = None
  213      execution: ExecutionState
  214      uptime_s: Optional[float] = None
  215  
  216  
  217  class ImuSummary(BaseModel):
  218      """IMU from /low_state (radians, rad/s, m/s^2 as published)."""
  219  
  220      roll: Optional[float] = None
  221      pitch: Optional[float] = None
  222      yaw: Optional[float] = None
  223      gyro: list[Optional[float]] = Field(default_factory=list)
  224      acc: list[Optional[float]] = Field(default_factory=list)
  225  
  226  
  227  class OdometrySummary(BaseModel):
  228      x: Optional[float] = None
  229      y: Optional[float] = None
  230      theta: Optional[float] = None
  231  
  232  
  233  class BatterySummary(BaseModel):
  234      percent: Optional[float] = None
  235      voltage_v: Optional[float] = None
  236      current_a: Optional[float] = None
  237      temperature_c: Optional[float] = None
  238      # None = the battery does not say (never inferred from the current).
  239      charging: Optional[bool] = None
  240  
  241  
  242  class MotorSummary(BaseModel):
  243      count: int = 0
  244      max_temp_c: Optional[float] = None
  245      mean_temp_c: Optional[float] = None
  246      hottest_index: Optional[int] = None
  247      lost_total: Optional[int] = None
  248  
  249  
  250  class JointState(BaseModel):
  251      """One motor from /low_state (rad, rad/s, Nm, degrees C as published)."""
  252  
  253      index: int
  254      name: Optional[str] = None
  255      q: Optional[float] = None
  256      dq: Optional[float] = None
  257      tau: Optional[float] = None
  258      temp_c: Optional[float] = None
  259      lost: Optional[int] = None
  260  
  261  
  262  class RobotTopicStatus(BaseModel):
  263      key: str
  264      topic: str
  265      rate_hz: Optional[float] = None
  266      error: Optional[str] = None
  267      freshness: Freshness
  268  
  269  
  270  class RobotLiveState(BaseModel):
  271      """Robot state read directly from the robot's own ROS 2 topics.
  272  
  273      Values are the last received; check each topic's freshness before
  274      presenting them as live. ``stale_after_ms == 0`` marks an event topic
  275      (published on change), which is never considered stale.
  276      """
  277  
  278      link: Link
  279      mode: Optional[str] = None
  280      mode_code: Optional[int] = None
  281      body_control: Optional[str] = None
  282      body_control_code: Optional[int] = None
  283      actions: list[str] = Field(default_factory=list)
  284      fall_state: Optional[str] = None
  285      recovery_available: Optional[bool] = None
  286      imu: Optional[ImuSummary] = None
  287      odometry: Optional[OdometrySummary] = None
  288      motors: Optional[MotorSummary] = None
  289      battery: Optional[BatterySummary] = None
  290      joints: list[JointState] = Field(default_factory=list)
  291      # Name of the joint layout used for ``joints[].name`` (None = unnamed).
  292      joint_layout: Optional[str] = None
  293      topics: list[RobotTopicStatus] = Field(default_factory=list)
  294  
  295  
  296  class Alert(BaseModel):
  297      severity: Severity
  298      subsystem: str
  299      message: str
  300  
  301  
  302  class LocomotionLimitsModel(BaseModel):
  303      vx_max: float
  304      vy_max: float
  305      vyaw_max: float
  306  
  307  
  308  class DashboardSnapshot(BaseModel):
  309      schema_version: int = SCHEMA_VERSION
  310      # Robot that produced this snapshot (the feed's robot), never the active
  311      # selection. Required: a snapshot without a source robot is not built.
  312      robot_id: RobotId
  313      source: DataSource
  314      server_time: float = Field(description="Epoch milliseconds")
  315      backend: BackendInfo
  316      connections: Connections
  317      robot: RobotStatus
  318      bridge: BridgeStatus
  319      teleop: TeleopStatus
  320      robot_state: RobotLiveState
  321      capabilities: list[CapabilityStatus]
  322      health: list[SystemHealth]
  323      alerts: list[Alert]
  324      limits: LocomotionLimitsModel
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Stable frontend-facing status models. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | These models are the dashboard's public contract. ROS message formats are | Statement / continuation | Contributes These models are the dashboard's public contract. ROS message formats are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | translated into them in ``app.robots.booster_t2.translator`` so the frontend never | Statement / continuation | Contributes translated into them in ``app.robots.booster_t2.translator`` so the frontend never to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | depends on raw ROS JSON. Bump ``SCHEMA_VERSION`` on breaking changes. | Statement / continuation | Contributes depends on raw ROS JSON. Bump ``SCHEMA_VERSION`` on breaking changes. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from pydantic import BaseModel, Field | Python import | from pydantic import BaseModel, Field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | # 2: robot-specific payloads carry the source robot_id (Stage 05). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | SCHEMA_VERSION = 2 | Assignment / annotation | Updates SCHEMA_VERSION from 2. | Evaluated in module / file scope; state changes may affect later calls. | SCHEMA_VERSION |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | class DataSource(str, Enum): | Class definition | Binds DataSource with bases str, Enum. | Class body is evaluated when the definition is reached. | DataSource |
| 22 | MOCK = "MOCK" | Assignment / annotation | Updates MOCK from 'MOCK'. | Evaluated in DataSource; state changes may affect later calls. | MOCK |
| 23 | ROS = "ROS" | Assignment / annotation | Updates ROS from 'ROS'. | Evaluated in DataSource; state changes may affect later calls. | ROS |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | class LinkState(str, Enum): | Class definition | Binds LinkState with bases str, Enum. | Class body is evaluated when the definition is reached. | LinkState |
| 27 | """State of one hop in the chain backend &lt;-&gt; ROS 2 &lt;-&gt; robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | CONNECTED = "CONNECTED" | Assignment / annotation | Updates CONNECTED from 'CONNECTED'. | Evaluated in LinkState; state changes may affect later calls. | CONNECTED |
| 30 | DEGRADED = "DEGRADED" | Assignment / annotation | Updates DEGRADED from 'DEGRADED'. | Evaluated in LinkState; state changes may affect later calls. | DEGRADED |
| 31 | DISCONNECTED = "DISCONNECTED" | Assignment / annotation | Updates DISCONNECTED from 'DISCONNECTED'. | Evaluated in LinkState; state changes may affect later calls. | DISCONNECTED |
| 32 | UNKNOWN = "UNKNOWN" | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in LinkState; state changes may affect later calls. | UNKNOWN |
| 33 | MOCK = "MOCK" | Assignment / annotation | Updates MOCK from 'MOCK'. | Evaluated in LinkState; state changes may affect later calls. | MOCK |
| 34 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in LinkState; state changes may affect later calls. | ERROR |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class SubsystemState(str, Enum): | Class definition | Binds SubsystemState with bases str, Enum. | Class body is evaluated when the definition is reached. | SubsystemState |
| 38 | OK = "OK" | Assignment / annotation | Updates OK from 'OK'. | Evaluated in SubsystemState; state changes may affect later calls. | OK |
| 39 | DEGRADED = "DEGRADED" | Assignment / annotation | Updates DEGRADED from 'DEGRADED'. | Evaluated in SubsystemState; state changes may affect later calls. | DEGRADED |
| 40 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in SubsystemState; state changes may affect later calls. | STALE |
| 41 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in SubsystemState; state changes may affect later calls. | ERROR |
| 42 | OFFLINE = "OFFLINE" | Assignment / annotation | Updates OFFLINE from 'OFFLINE'. | Evaluated in SubsystemState; state changes may affect later calls. | OFFLINE |
| 43 | UNKNOWN = "UNKNOWN" | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in SubsystemState; state changes may affect later calls. | UNKNOWN |
| 44 | NOT_CONFIGURED = "NOT_CONFIGURED" | Assignment / annotation | Updates NOT_CONFIGURED from 'NOT_CONFIGURED'. | Evaluated in SubsystemState; state changes may affect later calls. | NOT_CONFIGURED |
| 45 | MOCK = "MOCK" | Assignment / annotation | Updates MOCK from 'MOCK'. | Evaluated in SubsystemState; state changes may affect later calls. | MOCK |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | class CapabilityState(str, Enum): | Class definition | Binds CapabilityState with bases str, Enum. | Class body is evaluated when the definition is reached. | CapabilityState |
| 49 | AVAILABLE = "AVAILABLE" | Assignment / annotation | Updates AVAILABLE from 'AVAILABLE'. | Evaluated in CapabilityState; state changes may affect later calls. | AVAILABLE |
| 50 | UNAVAILABLE = "UNAVAILABLE" | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in CapabilityState; state changes may affect later calls. | UNAVAILABLE |
| 51 | NOT_CONFIGURED = "NOT_CONFIGURED" | Assignment / annotation | Updates NOT_CONFIGURED from 'NOT_CONFIGURED'. | Evaluated in CapabilityState; state changes may affect later calls. | NOT_CONFIGURED |
| 52 | DRY_RUN = "DRY_RUN" | Assignment / annotation | Updates DRY_RUN from 'DRY_RUN'. | Evaluated in CapabilityState; state changes may affect later calls. | DRY_RUN |
| 53 | ACTIVE = "ACTIVE" | Assignment / annotation | Updates ACTIVE from 'ACTIVE'. | Evaluated in CapabilityState; state changes may affect later calls. | ACTIVE |
| 54 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in CapabilityState; state changes may affect later calls. | STALE |
| 55 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in CapabilityState; state changes may affect later calls. | ERROR |
| 56 | TEST_LATER = "TEST_LATER" | Assignment / annotation | Updates TEST_LATER from 'TEST_LATER'. | Evaluated in CapabilityState; state changes may affect later calls. | TEST_LATER |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | class ApplicationState(str, Enum): | Class definition | Binds ApplicationState with bases str, Enum. | Class body is evaluated when the definition is reached. | ApplicationState |
| 60 | """Names from ApplicationStateMachine::StateName() in the C++ core.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | STARTUP = "STARTUP" | Assignment / annotation | Updates STARTUP from 'STARTUP'. | Evaluated in ApplicationState; state changes may affect later calls. | STARTUP |
| 63 | IDLE = "IDLE" | Assignment / annotation | Updates IDLE from 'IDLE'. | Evaluated in ApplicationState; state changes may affect later calls. | IDLE |
| 64 | READY = "READY" | Assignment / annotation | Updates READY from 'READY'. | Evaluated in ApplicationState; state changes may affect later calls. | READY |
| 65 | ACTIVE = "ACTIVE" | Assignment / annotation | Updates ACTIVE from 'ACTIVE'. | Evaluated in ApplicationState; state changes may affect later calls. | ACTIVE |
| 66 | PAUSED = "PAUSED" | Assignment / annotation | Updates PAUSED from 'PAUSED'. | Evaluated in ApplicationState; state changes may affect later calls. | PAUSED |
| 67 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in ApplicationState; state changes may affect later calls. | ERROR |
| 68 | SHUTDOWN = "SHUTDOWN" | Assignment / annotation | Updates SHUTDOWN from 'SHUTDOWN'. | Evaluated in ApplicationState; state changes may affect later calls. | SHUTDOWN |
| 69 | UNKNOWN = "UNKNOWN" | Assignment / annotation | Updates UNKNOWN from 'UNKNOWN'. | Evaluated in ApplicationState; state changes may affect later calls. | UNKNOWN |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | class ExecutionState(str, Enum): | Class definition | Binds ExecutionState with bases str, Enum. | Class body is evaluated when the definition is reached. | ExecutionState |
| 73 | """Physical execution as reported by the core, never decided here. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | DRY_RUN         commands are evaluated but never reach the robot | Statement / continuation | Contributes DRY_RUN commands are evaluated but never reach the robot to the surrounding expression, declaration or configuration. | Interpreted in ExecutionState; effects depend on adjacent lines. | Enclosing construct |
| 76 | EXEC_REQUESTED  operator requested execution; core still dry-run only | Statement / continuation | Contributes EXEC_REQUESTED operator requested execution; core still dry-run only to the surrounding expression, declaration or configuration. | Interpreted in ExecutionState; effects depend on adjacent lines. | Enclosing construct |
| 77 | EXECUTING       core reports execution enabled and not dry-run | Statement / continuation | Contributes EXECUTING core reports execution enabled and not dry-run to the surrounding expression, declaration or configuration. | Interpreted in ExecutionState; effects depend on adjacent lines. | Enclosing construct |
| 78 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ExecutionState; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | DRY_RUN = "DRY_RUN" | Assignment / annotation | Updates DRY_RUN from 'DRY_RUN'. | Evaluated in ExecutionState; state changes may affect later calls. | DRY_RUN |
| 81 | EXEC_REQUESTED = "EXEC_REQUESTED" | Assignment / annotation | Updates EXEC_REQUESTED from 'EXEC_REQUESTED'. | Evaluated in ExecutionState; state changes may affect later calls. | EXEC_REQUESTED |
| 82 | EXECUTING = "EXECUTING" | Assignment / annotation | Updates EXECUTING from 'EXECUTING'. | Evaluated in ExecutionState; state changes may affect later calls. | EXECUTING |
| 83 | UNAVAILABLE = "UNAVAILABLE" | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in ExecutionState; state changes may affect later calls. | UNAVAILABLE |
| 84 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in ExecutionState; state changes may affect later calls. | STALE |
| 85 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in ExecutionState; state changes may affect later calls. | ERROR |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | class TeleopState(str, Enum): | Class definition | Binds TeleopState with bases str, Enum. | Class body is evaluated when the definition is reached. | TeleopState |
| 89 | IDLE = "IDLE" | Assignment / annotation | Updates IDLE from 'IDLE'. | Evaluated in TeleopState; state changes may affect later calls. | IDLE |
| 90 | DRY_RUN = "DRY_RUN" | Assignment / annotation | Updates DRY_RUN from 'DRY_RUN'. | Evaluated in TeleopState; state changes may affect later calls. | DRY_RUN |
| 91 | ACTIVE = "ACTIVE" | Assignment / annotation | Updates ACTIVE from 'ACTIVE'. | Evaluated in TeleopState; state changes may affect later calls. | ACTIVE |
| 92 | STOP_REQUIRED = "STOP_REQUIRED" | Assignment / annotation | Updates STOP_REQUIRED from 'STOP_REQUIRED'. | Evaluated in TeleopState; state changes may affect later calls. | STOP_REQUIRED |
| 93 | STALE = "STALE" | Assignment / annotation | Updates STALE from 'STALE'. | Evaluated in TeleopState; state changes may affect later calls. | STALE |
| 94 | UNAVAILABLE = "UNAVAILABLE" | Assignment / annotation | Updates UNAVAILABLE from 'UNAVAILABLE'. | Evaluated in TeleopState; state changes may affect later calls. | UNAVAILABLE |
| 95 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in TeleopState; state changes may affect later calls. | ERROR |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | class Severity(str, Enum): | Class definition | Binds Severity with bases str, Enum. | Class body is evaluated when the definition is reached. | Severity |
| 99 | DEBUG = "DEBUG" | Assignment / annotation | Updates DEBUG from 'DEBUG'. | Evaluated in Severity; state changes may affect later calls. | DEBUG |
| 100 | INFO = "INFO" | Assignment / annotation | Updates INFO from 'INFO'. | Evaluated in Severity; state changes may affect later calls. | INFO |
| 101 | WARN = "WARN" | Assignment / annotation | Updates WARN from 'WARN'. | Evaluated in Severity; state changes may affect later calls. | WARN |
| 102 | ERROR = "ERROR" | Assignment / annotation | Updates ERROR from 'ERROR'. | Evaluated in Severity; state changes may affect later calls. | ERROR |
| 103 | CRITICAL = "CRITICAL" | Assignment / annotation | Updates CRITICAL from 'CRITICAL'. | Evaluated in Severity; state changes may affect later calls. | CRITICAL |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | class Freshness(BaseModel): | Class definition | Binds Freshness with bases BaseModel. | Class body is evaluated when the definition is reached. | Freshness |
| 107 | """Age of the newest data for one live source. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | ``last_update`` is wall-clock epoch milliseconds for display; ``age_ms`` | Statement / continuation | Contributes ``last_update`` is wall-clock epoch milliseconds for display; ``age_ms`` to the surrounding expression, declaration or configuration. | Interpreted in Freshness; effects depend on adjacent lines. | Enclosing construct |
| 110 | is computed from a monotonic clock so it is immune to clock changes. | Statement / continuation | Contributes is computed from a monotonic clock so it is immune to clock changes. to the surrounding expression, declaration or configuration. | Interpreted in Freshness; effects depend on adjacent lines. | Enclosing construct |
| 111 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in Freshness; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | received: bool = False | Assignment / annotation | Updates received from False. | Evaluated in Freshness; state changes may affect later calls. | received |
| 114 | last_update: Optional[float] = None | Assignment / annotation | Updates last_update from None. | Evaluated in Freshness; state changes may affect later calls. | last_update |
| 115 | age_ms: Optional[int] = None | Assignment / annotation | Updates age_ms from None. | Evaluated in Freshness; state changes may affect later calls. | age_ms |
| 116 | stale: bool = True | Assignment / annotation | Updates stale from True. | Evaluated in Freshness; state changes may affect later calls. | stale |
| 117 | stale_after_ms: int | Assignment / annotation | Updates stale_after_ms from (annotation only). | Evaluated in Freshness; state changes may affect later calls. | stale_after_ms |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | class Link(BaseModel): | Class definition | Binds Link with bases BaseModel. | Class body is evaluated when the definition is reached. | Link |
| 121 | state: LinkState | Assignment / annotation | Updates state from (annotation only). | Evaluated in Link; state changes may affect later calls. | state |
| 122 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in Link; state changes may affect later calls. | detail |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | class Connections(BaseModel): | Class definition | Binds Connections with bases BaseModel. | Class body is evaluated when the definition is reached. | Connections |
| 126 | # frontend &lt;-&gt; backend is measured by the browser itself. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | backend_ros: Link | Assignment / annotation | Updates backend_ros from (annotation only). | Evaluated in Connections; state changes may affect later calls. | backend_ros |
| 128 | ros_robot: Link | Assignment / annotation | Updates ros_robot from (annotation only). | Evaluated in Connections; state changes may affect later calls. | ros_robot |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | class BackendInfo(BaseModel): | Class definition | Binds BackendInfo with bases BaseModel. | Class body is evaluated when the definition is reached. | BackendInfo |
| 132 | version: str | Assignment / annotation | Updates version from (annotation only). | Evaluated in BackendInfo; state changes may affect later calls. | version |
| 133 | uptime_s: float | Assignment / annotation | Updates uptime_s from (annotation only). | Evaluated in BackendInfo; state changes may affect later calls. | uptime_s |
| 134 | mode: DataSource | Assignment / annotation | Updates mode from (annotation only). | Evaluated in BackendInfo; state changes may affect later calls. | mode |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | class Velocity(BaseModel): | Class definition | Binds Velocity with bases BaseModel. | Class body is evaluated when the definition is reached. | Velocity |
| 138 | vx: float = 0.0 | Assignment / annotation | Updates vx from 0.0. | Evaluated in Velocity; state changes may affect later calls. | vx |
| 139 | vy: float = 0.0 | Assignment / annotation | Updates vy from 0.0. | Evaluated in Velocity; state changes may affect later calls. | vy |
| 140 | vyaw: float = 0.0 | Assignment / annotation | Updates vyaw from 0.0. | Evaluated in Velocity; state changes may affect later calls. | vyaw |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | class BridgeStatus(BaseModel): | Class definition | Binds BridgeStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | BridgeStatus |
| 144 | """Translated /booster_t2/bridge/status.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | initialized: Optional[bool] = None | Assignment / annotation | Updates initialized from None. | Evaluated in BridgeStatus; state changes may affect later calls. | initialized |
| 147 | execution_enabled: Optional[bool] = None | Assignment / annotation | Updates execution_enabled from None. | Evaluated in BridgeStatus; state changes may affect later calls. | execution_enabled |
| 148 | application_state: ApplicationState = ApplicationState.UNKNOWN | Assignment / annotation | Updates application_state from ApplicationState.UNKNOWN. | Evaluated in BridgeStatus; state changes may affect later calls. | application_state |
| 149 | backend_name: Optional[str] = None | Assignment / annotation | Updates backend_name from None. | Evaluated in BridgeStatus; state changes may affect later calls. | backend_name |
| 150 | operation_count: Optional[int] = None | Assignment / annotation | Updates operation_count from None. | Evaluated in BridgeStatus; state changes may affect later calls. | operation_count |
| 151 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in BridgeStatus; state changes may affect later calls. | error |
| 152 | freshness: Freshness | Assignment / annotation | Updates freshness from (annotation only). | Evaluated in BridgeStatus; state changes may affect later calls. | freshness |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | class TeleopStatus(BaseModel): | Class definition | Binds TeleopStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | TeleopStatus |
| 156 | """Translated /booster_t2/teleop/status (RosTeleopCore decision).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | state: TeleopState | Assignment / annotation | Updates state from (annotation only). | Evaluated in TeleopStatus; state changes may affect later calls. | state |
| 159 | valid: Optional[bool] = None | Assignment / annotation | Updates valid from None. | Evaluated in TeleopStatus; state changes may affect later calls. | valid |
| 160 | deadman: Optional[bool] = None | Assignment / annotation | Updates deadman from None. | Evaluated in TeleopStatus; state changes may affect later calls. | deadman |
| 161 | execute_requested: Optional[bool] = None | Assignment / annotation | Updates execute_requested from None. | Evaluated in TeleopStatus; state changes may affect later calls. | execute_requested |
| 162 | watchdog_ok: Optional[bool] = None | Assignment / annotation | Updates watchdog_ok from None. | Evaluated in TeleopStatus; state changes may affect later calls. | watchdog_ok |
| 163 | limits_ok: Optional[bool] = None | Assignment / annotation | Updates limits_ok from None. | Evaluated in TeleopStatus; state changes may affect later calls. | limits_ok |
| 164 | finite: Optional[bool] = None | Assignment / annotation | Updates finite from None. | Evaluated in TeleopStatus; state changes may affect later calls. | finite |
| 165 | stop_required: Optional[bool] = None | Assignment / annotation | Updates stop_required from None. | Evaluated in TeleopStatus; state changes may affect later calls. | stop_required |
| 166 | dry_run_only: Optional[bool] = None | Assignment / annotation | Updates dry_run_only from None. | Evaluated in TeleopStatus; state changes may affect later calls. | dry_run_only |
| 167 | command: Optional[Velocity] = None | Assignment / annotation | Updates command from None. | Evaluated in TeleopStatus; state changes may affect later calls. | command |
| 168 | reason: Optional[str] = None | Assignment / annotation | Updates reason from None. | Evaluated in TeleopStatus; state changes may affect later calls. | reason |
| 169 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in TeleopStatus; state changes may affect later calls. | error |
| 170 | freshness: Freshness | Assignment / annotation | Updates freshness from (annotation only). | Evaluated in TeleopStatus; state changes may affect later calls. | freshness |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | class TeleopStatusResponse(TeleopStatus): | Class definition | Binds TeleopStatusResponse with bases TeleopStatus. | Class body is evaluated when the definition is reached. | TeleopStatusResponse |
| 174 | """GET /api/teleop/status: the snapshot's teleop block plus its source robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | # Source robot of this data (Stage 05), never the active selection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 177 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in TeleopStatusResponse; state changes may affect later calls. | robot_id |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | class CapabilityStatus(BaseModel): | Class definition | Binds CapabilityStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | CapabilityStatus |
| 181 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in CapabilityStatus; state changes may affect later calls. | key |
| 182 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in CapabilityStatus; state changes may affect later calls. | label |
| 183 | state: CapabilityState | Assignment / annotation | Updates state from (annotation only). | Evaluated in CapabilityStatus; state changes may affect later calls. | state |
| 184 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in CapabilityStatus; state changes may affect later calls. | detail |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | class RobotCapabilityStatus(CapabilityStatus): | Class definition | Binds RobotCapabilityStatus with bases CapabilityStatus. | Class body is evaluated when the definition is reached. | RobotCapabilityStatus |
| 188 | """GET /api/capabilities item: one capability of its source robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | # Source robot of this data (Stage 05), never the active selection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in RobotCapabilityStatus; state changes may affect later calls. | robot_id |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | class SystemHealth(BaseModel): | Class definition | Binds SystemHealth with bases BaseModel. | Class body is evaluated when the definition is reached. | SystemHealth |
| 195 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in SystemHealth; state changes may affect later calls. | key |
| 196 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in SystemHealth; state changes may affect later calls. | label |
| 197 | state: SubsystemState | Assignment / annotation | Updates state from (annotation only). | Evaluated in SystemHealth; state changes may affect later calls. | state |
| 198 | detail: str = "" | Assignment / annotation | Updates detail from ''. | Evaluated in SystemHealth; state changes may affect later calls. | detail |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | class RobotStatus(BaseModel): | Class definition | Binds RobotStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotStatus |
| 202 | """Robot-level summary. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | Fields the bridge does not publish yet stay ``None`` rather than being | Statement / continuation | Contributes Fields the bridge does not publish yet stay ``None`` rather than being to the surrounding expression, declaration or configuration. | Interpreted in RobotStatus; effects depend on adjacent lines. | Enclosing construct |
| 205 | guessed; the UI renders them as UNAVAILABLE. | Statement / continuation | Contributes guessed; the UI renders them as UNAVAILABLE. to the surrounding expression, declaration or configuration. | Interpreted in RobotStatus; effects depend on adjacent lines. | Enclosing construct |
| 206 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotStatus; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | link: Link | Assignment / annotation | Updates link from (annotation only). | Evaluated in RobotStatus; state changes may affect later calls. | link |
| 209 | sdk: SubsystemState | Assignment / annotation | Updates sdk from (annotation only). | Evaluated in RobotStatus; state changes may affect later calls. | sdk |
| 210 | sdk_detail: str = "" | Assignment / annotation | Updates sdk_detail from ''. | Evaluated in RobotStatus; state changes may affect later calls. | sdk_detail |
| 211 | application_state: ApplicationState | Assignment / annotation | Updates application_state from (annotation only). | Evaluated in RobotStatus; state changes may affect later calls. | application_state |
| 212 | robot_mode: Optional[str] = None | Assignment / annotation | Updates robot_mode from None. | Evaluated in RobotStatus; state changes may affect later calls. | robot_mode |
| 213 | execution: ExecutionState | Assignment / annotation | Updates execution from (annotation only). | Evaluated in RobotStatus; state changes may affect later calls. | execution |
| 214 | uptime_s: Optional[float] = None | Assignment / annotation | Updates uptime_s from None. | Evaluated in RobotStatus; state changes may affect later calls. | uptime_s |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | class ImuSummary(BaseModel): | Class definition | Binds ImuSummary with bases BaseModel. | Class body is evaluated when the definition is reached. | ImuSummary |
| 218 | """IMU from /low_state (radians, rad/s, m/s^2 as published).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | roll: Optional[float] = None | Assignment / annotation | Updates roll from None. | Evaluated in ImuSummary; state changes may affect later calls. | roll |
| 221 | pitch: Optional[float] = None | Assignment / annotation | Updates pitch from None. | Evaluated in ImuSummary; state changes may affect later calls. | pitch |
| 222 | yaw: Optional[float] = None | Assignment / annotation | Updates yaw from None. | Evaluated in ImuSummary; state changes may affect later calls. | yaw |
| 223 | gyro: list[Optional[float]] = Field(default_factory=list) | Assignment / annotation | Updates gyro from Field(default_factory=list). | Evaluated in ImuSummary; state changes may affect later calls. | gyro |
| 224 | acc: list[Optional[float]] = Field(default_factory=list) | Assignment / annotation | Updates acc from Field(default_factory=list). | Evaluated in ImuSummary; state changes may affect later calls. | acc |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | class OdometrySummary(BaseModel): | Class definition | Binds OdometrySummary with bases BaseModel. | Class body is evaluated when the definition is reached. | OdometrySummary |
| 228 | x: Optional[float] = None | Assignment / annotation | Updates x from None. | Evaluated in OdometrySummary; state changes may affect later calls. | x |
| 229 | y: Optional[float] = None | Assignment / annotation | Updates y from None. | Evaluated in OdometrySummary; state changes may affect later calls. | y |
| 230 | theta: Optional[float] = None | Assignment / annotation | Updates theta from None. | Evaluated in OdometrySummary; state changes may affect later calls. | theta |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | class BatterySummary(BaseModel): | Class definition | Binds BatterySummary with bases BaseModel. | Class body is evaluated when the definition is reached. | BatterySummary |
| 234 | percent: Optional[float] = None | Assignment / annotation | Updates percent from None. | Evaluated in BatterySummary; state changes may affect later calls. | percent |
| 235 | voltage_v: Optional[float] = None | Assignment / annotation | Updates voltage_v from None. | Evaluated in BatterySummary; state changes may affect later calls. | voltage_v |
| 236 | current_a: Optional[float] = None | Assignment / annotation | Updates current_a from None. | Evaluated in BatterySummary; state changes may affect later calls. | current_a |
| 237 | temperature_c: Optional[float] = None | Assignment / annotation | Updates temperature_c from None. | Evaluated in BatterySummary; state changes may affect later calls. | temperature_c |
| 238 | # None = the battery does not say (never inferred from the current). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | charging: Optional[bool] = None | Assignment / annotation | Updates charging from None. | Evaluated in BatterySummary; state changes may affect later calls. | charging |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | class MotorSummary(BaseModel): | Class definition | Binds MotorSummary with bases BaseModel. | Class body is evaluated when the definition is reached. | MotorSummary |
| 243 | count: int = 0 | Assignment / annotation | Updates count from 0. | Evaluated in MotorSummary; state changes may affect later calls. | count |
| 244 | max_temp_c: Optional[float] = None | Assignment / annotation | Updates max_temp_c from None. | Evaluated in MotorSummary; state changes may affect later calls. | max_temp_c |
| 245 | mean_temp_c: Optional[float] = None | Assignment / annotation | Updates mean_temp_c from None. | Evaluated in MotorSummary; state changes may affect later calls. | mean_temp_c |
| 246 | hottest_index: Optional[int] = None | Assignment / annotation | Updates hottest_index from None. | Evaluated in MotorSummary; state changes may affect later calls. | hottest_index |
| 247 | lost_total: Optional[int] = None | Assignment / annotation | Updates lost_total from None. | Evaluated in MotorSummary; state changes may affect later calls. | lost_total |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | class JointState(BaseModel): | Class definition | Binds JointState with bases BaseModel. | Class body is evaluated when the definition is reached. | JointState |
| 251 | """One motor from /low_state (rad, rad/s, Nm, degrees C as published).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | index: int | Assignment / annotation | Updates index from (annotation only). | Evaluated in JointState; state changes may affect later calls. | index |
| 254 | name: Optional[str] = None | Assignment / annotation | Updates name from None. | Evaluated in JointState; state changes may affect later calls. | name |
| 255 | q: Optional[float] = None | Assignment / annotation | Updates q from None. | Evaluated in JointState; state changes may affect later calls. | q |
| 256 | dq: Optional[float] = None | Assignment / annotation | Updates dq from None. | Evaluated in JointState; state changes may affect later calls. | dq |
| 257 | tau: Optional[float] = None | Assignment / annotation | Updates tau from None. | Evaluated in JointState; state changes may affect later calls. | tau |
| 258 | temp_c: Optional[float] = None | Assignment / annotation | Updates temp_c from None. | Evaluated in JointState; state changes may affect later calls. | temp_c |
| 259 | lost: Optional[int] = None | Assignment / annotation | Updates lost from None. | Evaluated in JointState; state changes may affect later calls. | lost |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | class RobotTopicStatus(BaseModel): | Class definition | Binds RobotTopicStatus with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotTopicStatus |
| 263 | key: str | Assignment / annotation | Updates key from (annotation only). | Evaluated in RobotTopicStatus; state changes may affect later calls. | key |
| 264 | topic: str | Assignment / annotation | Updates topic from (annotation only). | Evaluated in RobotTopicStatus; state changes may affect later calls. | topic |
| 265 | rate_hz: Optional[float] = None | Assignment / annotation | Updates rate_hz from None. | Evaluated in RobotTopicStatus; state changes may affect later calls. | rate_hz |
| 266 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in RobotTopicStatus; state changes may affect later calls. | error |
| 267 | freshness: Freshness | Assignment / annotation | Updates freshness from (annotation only). | Evaluated in RobotTopicStatus; state changes may affect later calls. | freshness |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | class RobotLiveState(BaseModel): | Class definition | Binds RobotLiveState with bases BaseModel. | Class body is evaluated when the definition is reached. | RobotLiveState |
| 271 | """Robot state read directly from the robot's own ROS 2 topics. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | Values are the last received; check each topic's freshness before | Statement / continuation | Contributes Values are the last received; check each topic's freshness before to the surrounding expression, declaration or configuration. | Interpreted in RobotLiveState; effects depend on adjacent lines. | Enclosing construct |
| 274 | presenting them as live. ``stale_after_ms == 0`` marks an event topic | Statement / continuation | Contributes presenting them as live. ``stale_after_ms == 0`` marks an event topic to the surrounding expression, declaration or configuration. | Interpreted in RobotLiveState; effects depend on adjacent lines. | Enclosing construct |
| 275 | (published on change), which is never considered stale. | Statement / continuation | Contributes (published on change), which is never considered stale. to the surrounding expression, declaration or configuration. | Interpreted in RobotLiveState; effects depend on adjacent lines. | Enclosing construct |
| 276 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotLiveState; effects depend on adjacent lines. | Enclosing construct |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | link: Link | Assignment / annotation | Updates link from (annotation only). | Evaluated in RobotLiveState; state changes may affect later calls. | link |
| 279 | mode: Optional[str] = None | Assignment / annotation | Updates mode from None. | Evaluated in RobotLiveState; state changes may affect later calls. | mode |
| 280 | mode_code: Optional[int] = None | Assignment / annotation | Updates mode_code from None. | Evaluated in RobotLiveState; state changes may affect later calls. | mode_code |
| 281 | body_control: Optional[str] = None | Assignment / annotation | Updates body_control from None. | Evaluated in RobotLiveState; state changes may affect later calls. | body_control |
| 282 | body_control_code: Optional[int] = None | Assignment / annotation | Updates body_control_code from None. | Evaluated in RobotLiveState; state changes may affect later calls. | body_control_code |
| 283 | actions: list[str] = Field(default_factory=list) | Assignment / annotation | Updates actions from Field(default_factory=list). | Evaluated in RobotLiveState; state changes may affect later calls. | actions |
| 284 | fall_state: Optional[str] = None | Assignment / annotation | Updates fall_state from None. | Evaluated in RobotLiveState; state changes may affect later calls. | fall_state |
| 285 | recovery_available: Optional[bool] = None | Assignment / annotation | Updates recovery_available from None. | Evaluated in RobotLiveState; state changes may affect later calls. | recovery_available |
| 286 | imu: Optional[ImuSummary] = None | Assignment / annotation | Updates imu from None. | Evaluated in RobotLiveState; state changes may affect later calls. | imu |
| 287 | odometry: Optional[OdometrySummary] = None | Assignment / annotation | Updates odometry from None. | Evaluated in RobotLiveState; state changes may affect later calls. | odometry |
| 288 | motors: Optional[MotorSummary] = None | Assignment / annotation | Updates motors from None. | Evaluated in RobotLiveState; state changes may affect later calls. | motors |
| 289 | battery: Optional[BatterySummary] = None | Assignment / annotation | Updates battery from None. | Evaluated in RobotLiveState; state changes may affect later calls. | battery |
| 290 | joints: list[JointState] = Field(default_factory=list) | Assignment / annotation | Updates joints from Field(default_factory=list). | Evaluated in RobotLiveState; state changes may affect later calls. | joints |
| 291 | # Name of the joint layout used for ``joints[].name`` (None = unnamed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 292 | joint_layout: Optional[str] = None | Assignment / annotation | Updates joint_layout from None. | Evaluated in RobotLiveState; state changes may affect later calls. | joint_layout |
| 293 | topics: list[RobotTopicStatus] = Field(default_factory=list) | Assignment / annotation | Updates topics from Field(default_factory=list). | Evaluated in RobotLiveState; state changes may affect later calls. | topics |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | class Alert(BaseModel): | Class definition | Binds Alert with bases BaseModel. | Class body is evaluated when the definition is reached. | Alert |
| 297 | severity: Severity | Assignment / annotation | Updates severity from (annotation only). | Evaluated in Alert; state changes may affect later calls. | severity |
| 298 | subsystem: str | Assignment / annotation | Updates subsystem from (annotation only). | Evaluated in Alert; state changes may affect later calls. | subsystem |
| 299 | message: str | Assignment / annotation | Updates message from (annotation only). | Evaluated in Alert; state changes may affect later calls. | message |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | class LocomotionLimitsModel(BaseModel): | Class definition | Binds LocomotionLimitsModel with bases BaseModel. | Class body is evaluated when the definition is reached. | LocomotionLimitsModel |
| 303 | vx_max: float | Assignment / annotation | Updates vx_max from (annotation only). | Evaluated in LocomotionLimitsModel; state changes may affect later calls. | vx_max |
| 304 | vy_max: float | Assignment / annotation | Updates vy_max from (annotation only). | Evaluated in LocomotionLimitsModel; state changes may affect later calls. | vy_max |
| 305 | vyaw_max: float | Assignment / annotation | Updates vyaw_max from (annotation only). | Evaluated in LocomotionLimitsModel; state changes may affect later calls. | vyaw_max |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | class DashboardSnapshot(BaseModel): | Class definition | Binds DashboardSnapshot with bases BaseModel. | Class body is evaluated when the definition is reached. | DashboardSnapshot |
| 309 | schema_version: int = SCHEMA_VERSION | Assignment / annotation | Updates schema_version from SCHEMA_VERSION. | Evaluated in DashboardSnapshot; state changes may affect later calls. | schema_version |
| 310 | # Robot that produced this snapshot (the feed's robot), never the active | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | # selection. Required: a snapshot without a source robot is not built. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 312 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | robot_id |
| 313 | source: DataSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | source |
| 314 | server_time: float = Field(description="Epoch milliseconds") | Assignment / annotation | Updates server_time from Field(description='Epoch milliseconds'). | Evaluated in DashboardSnapshot; state changes may affect later calls. | server_time |
| 315 | backend: BackendInfo | Assignment / annotation | Updates backend from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | backend |
| 316 | connections: Connections | Assignment / annotation | Updates connections from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | connections |
| 317 | robot: RobotStatus | Assignment / annotation | Updates robot from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | robot |
| 318 | bridge: BridgeStatus | Assignment / annotation | Updates bridge from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | bridge |
| 319 | teleop: TeleopStatus | Assignment / annotation | Updates teleop from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | teleop |
| 320 | robot_state: RobotLiveState | Assignment / annotation | Updates robot_state from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | robot_state |
| 321 | capabilities: list[CapabilityStatus] | Assignment / annotation | Updates capabilities from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | capabilities |
| 322 | health: list[SystemHealth] | Assignment / annotation | Updates health from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | health |
| 323 | alerts: list[Alert] | Assignment / annotation | Updates alerts from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | alerts |
| 324 | limits: LocomotionLimitsModel | Assignment / annotation | Updates limits from (annotation only). | Evaluated in DashboardSnapshot; state changes may affect later calls. | limits |

<a id="f-30dacf737b2888"></a>

#### 10.282 Booster_T2/dashboard/backend/app/replay/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role Recorded-session replay (Stage 29): sources, reading and validation. Data only; no command path..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """Recorded-session replay (Stage 29): sources, reading and validation. Data only; no command path."""
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recorded-session replay (Stage 29): sources, reading and validation. Data only; no command path.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |

<a id="f-6068ce11884110"></a>

#### 10.283 Booster_T2/dashboard/backend/app/replay/reader.py

- Package and format — · python · dashboard Python service. 197 lines.
- Role Reading and validating one replay session (Stage 29). Data only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/models/replay.py](part_036.md#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/replay/source.py](#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129).
- Referenced by [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions _no_constants L43, parse_json L47, dashboard_frame L51, LoadedSession L65, load_session L72, fail L89.

**Original source with line numbers**

```python
    1  """Reading and validating one replay session (Stage 29). Data only.
    2  
    3  Lines are parsed as strict JSON (no NaN / Infinity, nothing evaluated); each
    4  must be an object. Validation follows the Booster replay validator (Section
    5  31 ``ReplayValidator``): a non-empty session, positive timestamps, a source /
    6  stream name, an object payload, timestamps that never go back and sequences
    7  that strictly increase. A malformed line, a timestamp regression or a
    8  duplicate / decreasing sequence makes the whole session invalid (as the C++
    9  loader rejects the file): nothing is reordered or skipped silently. Sequence
   10  gaps (missing frames) and unknown optional streams are warnings.
   11  
   12  Dashboard format: a header line ``{"type": "replay_session", "schema_version",
   13  "session_id", "robot_id", ...}`` followed by frame lines ``{"sequence",
   14  "timestamp_ns", "stream", "payload"}``. A newer schema version than this
   15  backend reads is refused, never treated as current.
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  import json
   21  import re
   22  from dataclasses import dataclass, field
   23  from typing import Any, Iterable, Optional
   24  
   25  from app.models.replay import (
   26      SESSION_ID_PATTERN,
   27      STREAM_PATTERN,
   28      SUPPORTED_SCHEMA_VERSIONS,
   29      ReplayFrame,
   30      ReplayIssue,
   31      ReplaySessionInfo,
   32      StreamInfo,
   33      stream_kind,
   34  )
   35  from app.replay.source import MAX_FRAMES, MAX_LINE_BYTES, FrameError, ReplaySource, unsigned
   36  
   37  _STREAM = re.compile(STREAM_PATTERN)
   38  _SESSION_ID = re.compile(SESSION_ID_PATTERN)
   39  HEADER_KEYS = {"type", "schema_version", "session_id", "robot_id", "robot_model", "notes", "created_at"}
   40  FRAME_KEYS = {"sequence", "timestamp_ns", "stream", "payload"}
   41  
   42  
   43  def _no_constants(name: str) -> Any:
   44      raise FrameError(f"{name} is not valid JSON data")
   45  
   46  
   47  def parse_json(text: str) -> Any:
   48      return json.loads(text, parse_constant=_no_constants)
   49  
   50  
   51  def dashboard_frame(obj: dict[str, Any]) -> tuple[int, int, str, dict[str, Any]]:
   52      extra = set(obj) - FRAME_KEYS
   53      if extra:
   54          raise FrameError(f"unknown frame fields {sorted(extra)}")
   55      stream = obj.get("stream")
   56      if not isinstance(stream, str):
   57          raise FrameError("stream must be a string")
   58      payload = obj.get("payload")
   59      if not isinstance(payload, dict):
   60          raise FrameError("payload must be an object")
   61      return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), stream, payload
   62  
   63  
   64  @dataclass
   65  class LoadedSession:
   66      info: ReplaySessionInfo
   67      frames: list[ReplayFrame] = field(default_factory=list)
   68      # Timestamps of ``frames`` (sorted, for seek).
   69      times: list[int] = field(default_factory=list)
   70  
   71  
   72  def load_session(
   73      lines: Iterable[bytes],
   74      source: ReplaySource,
   75      *,
   76      file_name: str,
   77      robots: dict[str, tuple[str, str]],
   78      created_at: Optional[float] = None,
   79  ) -> LoadedSession:
   80      """``robots``: registered robot id → (display name, model). Never raises for bad data: issues say why."""
   81      issues: list[ReplayIssue] = []
   82      frames: list[ReplayFrame] = []
   83      robot_id = source.robot_id
   84      session_id = f"{source.session_prefix}{file_name.split('.')[0]}"
   85      schema_version, notes, status = 1, None, "valid"
   86      header_seen = source.normalize is not None
   87      normalize = source.normalize or dashboard_frame
   88  
   89      def fail(code: str, message: str, line: Optional[int] = None) -> None:
   90          nonlocal status
   91          status = "invalid"
   92          issues.append(ReplayIssue(severity="error", code=code, message=message, line=line))
   93  
   94      previous: Optional[ReplayFrame] = None
   95      gaps = 0
   96      unknown: set[str] = set()
   97      for number, raw in enumerate(lines, start=1):
   98          if len(raw) > MAX_LINE_BYTES:
   99              fail("line_too_long", f"line longer than {MAX_LINE_BYTES} bytes", number)
  100              break
  101          text = raw.decode("utf-8", errors="strict").strip() if isinstance(raw, bytes) else raw.strip()
  102          if not text:
  103              continue
  104          try:
  105              obj = parse_json(text)
  106          except (ValueError, FrameError) as exc:
  107              fail("malformed_frame", f"not valid JSON: {str(exc)[:120]}", number)
  108              break
  109          if not isinstance(obj, dict):
  110              fail("malformed_frame", "a line must be a JSON object", number)
  111              break
  112          if not header_seen:
  113              header_seen = True
  114              if obj.get("type") != "replay_session":
  115                  fail("missing_header", "a dashboard replay file starts with a replay_session header", number)
  116                  break
  117              extra = set(obj) - HEADER_KEYS
  118              version = obj.get("schema_version")
  119              if isinstance(version, bool) or not isinstance(version, int):
  120                  fail("malformed_header", "schema_version must be an integer", number)
  121                  break
  122              schema_version = version
  123              if version not in SUPPORTED_SCHEMA_VERSIONS:
  124                  status = "unsupported_schema"
  125                  issues.append(ReplayIssue(severity="error", code="unsupported_schema",
  126                                            message=f"schema_version {version} is not supported (supported: {list(SUPPORTED_SCHEMA_VERSIONS)})", line=number))
  127                  break
  128              if extra:
  129                  fail("malformed_header", f"unknown header fields {sorted(extra)}", number)
  130                  break
  131              sid, rid = obj.get("session_id"), obj.get("robot_id")
  132              if not isinstance(sid, str) or not _SESSION_ID.match(sid):
  133                  fail("malformed_header", "session_id must be a short id (letters, digits, _ . : -)", number)
  134                  break
  135              if rid not in robots:
  136                  fail("unknown_robot", f"robot_id {rid!r} is not a registered robot", number)
  137                  break
  138              session_id, robot_id = sid, rid
  139              notes = obj.get("notes") if isinstance(obj.get("notes"), str) else None
  140              continue
  141          try:
  142              sequence, timestamp_ns, stream, payload = normalize(obj)
  143              if not _STREAM.match(stream):
  144                  raise FrameError(f"stream name {stream[:40]!r} is not a plain lower-case name")
  145          except FrameError as exc:
  146              fail("malformed_frame", str(exc), number)
  147              break
  148          if previous is not None:
  149              if timestamp_ns < previous.timestamp_ns:
  150                  fail("timestamp_regression", f"timestamp {timestamp_ns} is before {previous.timestamp_ns}", number)
  151                  break
  152              if sequence == previous.sequence:
  153                  fail("duplicate_sequence", f"sequence {sequence} repeats", number)
  154                  break
  155              if sequence < previous.sequence:
  156                  fail("sequence_order", f"sequence {sequence} after {previous.sequence}", number)
  157                  break
  158              if sequence > previous.sequence + 1:
  159                  gaps += 1
  160          kind = stream_kind(stream)
  161          if kind == "unknown":
  162              unknown.add(stream)
  163          if len(frames) >= MAX_FRAMES:
  164              fail("too_many_frames", f"more than {MAX_FRAMES} frames", number)
  165              break
  166          assert robot_id is not None  # set by the source (header-less) or the header, before any frame
  167          frame = ReplayFrame(sequence=sequence, timestamp_ns=timestamp_ns, robot_id=robot_id, stream=stream, kind=kind, payload=payload)
  168          frames.append(frame)
  169          previous = frame
  170  
  171      if robot_id is None and status == "valid":  # an empty dashboard file: no header, no owner
  172          fail("missing_header", "no replay_session header")
  173      if status == "valid" and gaps:
  174          issues.append(ReplayIssue(severity="warning", code="sequence_gap", message=f"{gaps} sequence gap(s): frames missing from the recording"))
  175      for name in sorted(unknown):
  176          issues.append(ReplayIssue(severity="warning", code="unknown_stream", message=f"stream {name!r} is not a known stream; shown as recorded"))
  177      if status == "valid" and not frames:
  178          status = "empty"
  179          issues.append(ReplayIssue(severity="info", code="empty_session", message="the session contains no frames"))
  180      if status != "valid":
  181          frames = []
  182      if frames:
  183          start = frames[0].timestamp_ns
  184          frames = [f.model_copy(update={"offset_ns": f.timestamp_ns - start}) for f in frames]
  185      counts: dict[str, int] = {}
  186      for f in frames:
  187          counts[f.stream] = counts.get(f.stream, 0) + 1
  188      name, model = robots.get(robot_id, (None, None)) if robot_id else (None, None)
  189      info = ReplaySessionInfo(
  190          session_id=session_id, robot_id=robot_id, robot_display_name=name, robot_model=model, schema_version=schema_version,
  191          source_type=source.source_type, file_name=file_name, status=status,
  192          started_at_ns=frames[0].timestamp_ns if frames else None, ended_at_ns=frames[-1].timestamp_ns if frames else None,
  193          duration_ns=frames[-1].timestamp_ns - frames[0].timestamp_ns if frames else None, frame_count=len(frames),
  194          available_streams=[StreamInfo(name=s, kind=stream_kind(s), frames=n) for s, n in sorted(counts.items())],
  195          created_at=created_at, notes=notes, issues=issues,
  196      )
  197      return LoadedSession(info=info, frames=frames, times=[f.timestamp_ns for f in frames])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Reading and validating one replay session (Stage 29). Data only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Lines are parsed as strict JSON (no NaN / Infinity, nothing evaluated); each | Statement / continuation | Contributes Lines are parsed as strict JSON (no NaN / Infinity, nothing evaluated); each to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | must be an object. Validation follows the Booster replay validator (Section | Statement / continuation | Contributes must be an object. Validation follows the Booster replay validator (Section to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | 31 ``ReplayValidator``): a non-empty session, positive timestamps, a source / | Statement / continuation | Contributes 31 ``ReplayValidator``): a non-empty session, positive timestamps, a source / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | stream name, an object payload, timestamps that never go back and sequences | Statement / continuation | Contributes stream name, an object payload, timestamps that never go back and sequences to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | that strictly increase. A malformed line, a timestamp regression or a | Statement / continuation | Contributes that strictly increase. A malformed line, a timestamp regression or a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | duplicate / decreasing sequence makes the whole session invalid (as the C++ | Statement / continuation | Contributes duplicate / decreasing sequence makes the whole session invalid (as the C++ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | loader rejects the file): nothing is reordered or skipped silently. Sequence | Statement / continuation | Contributes loader rejects the file): nothing is reordered or skipped silently. Sequence to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | gaps (missing frames) and unknown optional streams are warnings. | Statement / continuation | Contributes gaps (missing frames) and unknown optional streams are warnings. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Dashboard format: a header line ``{"type": "replay_session", "schema_version", | Statement / continuation | Contributes Dashboard format: a header line ``{"type": "replay_session", "schema_version", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | "session_id", "robot_id", ...}`` followed by frame lines ``{"sequence", | Statement / continuation | Contributes "session_id", "robot_id", ...}`` followed by frame lines ``{"sequence", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "timestamp_ns", "stream", "payload"}``. A newer schema version than this | Statement / continuation | Contributes "timestamp_ns", "stream", "payload"}``. A newer schema version than this to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | backend reads is refused, never treated as current. | Statement / continuation | Contributes backend reads is refused, never treated as current. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Any, Iterable, Optional | Python import | from typing import Any, Iterable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.replay import ( | Python import | from app.models.replay import SESSION_ID_PATTERN, STREAM_PATTERN, SUPPORTED_SCHEMA_VERSIONS, ReplayFrame, ReplayIssue, ReplaySessionInfo, StreamInfo, stream_kind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | SESSION_ID_PATTERN, | Statement / continuation | Contributes SESSION_ID_PATTERN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | STREAM_PATTERN, | Statement / continuation | Contributes STREAM_PATTERN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | SUPPORTED_SCHEMA_VERSIONS, | Statement / continuation | Contributes SUPPORTED_SCHEMA_VERSIONS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ReplayFrame, | Statement / continuation | Contributes ReplayFrame, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ReplayIssue, | Statement / continuation | Contributes ReplayIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ReplaySessionInfo, | Statement / continuation | Contributes ReplaySessionInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | StreamInfo, | Statement / continuation | Contributes StreamInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | stream_kind, | Statement / continuation | Contributes stream_kind, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | from app.replay.source import MAX_FRAMES, MAX_LINE_BYTES, FrameError, ReplaySource, unsigned | Python import | from app.replay.source import MAX_FRAMES, MAX_LINE_BYTES, FrameError, ReplaySource, unsigned | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | _STREAM = re.compile(STREAM_PATTERN) | Assignment / annotation | Updates _STREAM from re.compile(STREAM_PATTERN). | Evaluated in module / file scope; state changes may affect later calls. | _STREAM |
| 38 | _SESSION_ID = re.compile(SESSION_ID_PATTERN) | Assignment / annotation | Updates _SESSION_ID from re.compile(SESSION_ID_PATTERN). | Evaluated in module / file scope; state changes may affect later calls. | _SESSION_ID |
| 39 | HEADER_KEYS = {"type", "schema_version", "session_id", "robot_id", "robot_model", "notes", "created_at"} | Assignment / annotation | Updates HEADER_KEYS from {'type', 'schema_version', 'session_id', 'robot_id', 'robot_model', 'notes', 'created_at'}. | Evaluated in module / file scope; state changes may affect later calls. | HEADER_KEYS |
| 40 | FRAME_KEYS = {"sequence", "timestamp_ns", "stream", "payload"} | Assignment / annotation | Updates FRAME_KEYS from {'sequence', 'timestamp_ns', 'stream', 'payload'}. | Evaluated in module / file scope; state changes may affect later calls. | FRAME_KEYS |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def _no_constants(name: str) -&gt; Any: | Function definition | Binds _no_constants with arguments name: str . | Defines the callable during module or class initialization; body runs on invocation. | _no_constants |
| 44 | raise FrameError(f"{name} is not valid JSON data") | Exception | Raises FrameError(f'{name} is not valid JSON data'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def parse_json(text: str) -&gt; Any: | Function definition | Binds parse_json with arguments text: str . | Defines the callable during module or class initialization; body runs on invocation. | parse_json |
| 48 | return json.loads(text, parse_constant=_no_constants) | Return | Exits with json.loads(text, parse_constant=_no_constants). | Control and any result return to the caller. | Caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def dashboard_frame(obj: dict[str, Any]) -&gt; tuple[int, int, str, dict[str, Any]]: | Function definition | Binds dashboard_frame with arguments obj: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | dashboard_frame |
| 52 | extra = set(obj) - FRAME_KEYS | Assignment / annotation | Updates extra from set(obj) - FRAME_KEYS. | Evaluated in dashboard_frame; state changes may affect later calls. | extra |
| 53 | if extra: | Conditional | Checks extra. | Only the matching branch executes in dashboard_frame. | Branch body |
| 54 | raise FrameError(f"unknown frame fields {sorted(extra)}") | Exception | Raises FrameError(f'unknown frame fields {sorted(extra)}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 55 | stream = obj.get("stream") | Assignment / annotation | Updates stream from obj.get('stream'). | Evaluated in dashboard_frame; state changes may affect later calls. | stream |
| 56 | if not isinstance(stream, str): | Conditional | Checks not isinstance(stream, str). | Only the matching branch executes in dashboard_frame. | Branch body |
| 57 | raise FrameError("stream must be a string") | Exception | Raises FrameError('stream must be a string'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 58 | payload = obj.get("payload") | Assignment / annotation | Updates payload from obj.get('payload'). | Evaluated in dashboard_frame; state changes may affect later calls. | payload |
| 59 | if not isinstance(payload, dict): | Conditional | Checks not isinstance(payload, dict). | Only the matching branch executes in dashboard_frame. | Branch body |
| 60 | raise FrameError("payload must be an object") | Exception | Raises FrameError('payload must be an object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), stream, payload | Return | Exits with (unsigned(obj, 'sequence'), unsigned(obj, 'timestamp_ns', positive=True), stream, payload). | Control and any result return to the caller. | Caller |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | class LoadedSession: | Class definition | Binds LoadedSession with bases object. | Class body is evaluated when the definition is reached. | LoadedSession |
| 66 | info: ReplaySessionInfo | Assignment / annotation | Updates info from (annotation only). | Evaluated in LoadedSession; state changes may affect later calls. | info |
| 67 | frames: list[ReplayFrame] = field(default_factory=list) | Assignment / annotation | Updates frames from field(default_factory=list). | Evaluated in LoadedSession; state changes may affect later calls. | frames |
| 68 | # Timestamps of ``frames`` (sorted, for seek). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | times: list[int] = field(default_factory=list) | Assignment / annotation | Updates times from field(default_factory=list). | Evaluated in LoadedSession; state changes may affect later calls. | times |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def load_session( | Function definition | Binds load_session with arguments lines: Iterable[bytes], source: ReplaySource, *, file_name: str, robots: dict[str, tuple[str, str]], created_at: Optional[float]=… . | Defines the callable during module or class initialization; body runs on invocation. | load_session |
| 73 | lines: Iterable[bytes], | Statement / continuation | Contributes lines: Iterable[bytes], to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 74 | source: ReplaySource, | Statement / continuation | Contributes source: ReplaySource, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 75 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 76 | file_name: str, | Statement / continuation | Contributes file_name: str, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 77 | robots: dict[str, tuple[str, str]], | Statement / continuation | Contributes robots: dict[str, tuple[str, str]], to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 78 | created_at: Optional[float] = None, | Statement / continuation | Contributes created_at: Optional[float] = None, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) -&gt; LoadedSession: | Statement / continuation | Contributes ) -&gt; LoadedSession: to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 80 | """``robots``: registered robot id → (display name, model). Never raises for bad data: issues say why.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 81 | issues: list[ReplayIssue] = [] | Assignment / annotation | Updates issues from []. | Evaluated in load_session; state changes may affect later calls. | issues |
| 82 | frames: list[ReplayFrame] = [] | Assignment / annotation | Updates frames from []. | Evaluated in load_session; state changes may affect later calls. | frames |
| 83 | robot_id = source.robot_id | Assignment / annotation | Updates robot_id from source.robot_id. | Evaluated in load_session; state changes may affect later calls. | robot_id |
| 84 | session_id = f"{source.session_prefix}{file_name.split('.')[0]}" | Assignment / annotation | Updates session_id from f'{source.session_prefix}{file_name.split('.')[0]}'. | Evaluated in load_session; state changes may affect later calls. | session_id |
| 85 | schema_version, notes, status = 1, None, "valid" | Assignment / annotation | Updates (schema_version, notes, status) from (1, None, 'valid'). | Evaluated in load_session; state changes may affect later calls. | (schema_version, notes, status) |
| 86 | header_seen = source.normalize is not None | Assignment / annotation | Updates header_seen from source.normalize is not None. | Evaluated in load_session; state changes may affect later calls. | header_seen |
| 87 | normalize = source.normalize or dashboard_frame | Assignment / annotation | Updates normalize from source.normalize or dashboard_frame. | Evaluated in load_session; state changes may affect later calls. | normalize |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def fail(code: str, message: str, line: Optional[int] = None) -&gt; None: | Function definition | Binds fail with arguments code: str, message: str, line: Optional[int]=None . | Defines the callable during module or class initialization; body runs on invocation. | fail |
| 90 | nonlocal status | Statement / continuation | Contributes nonlocal status to the surrounding expression, declaration or configuration. | Interpreted in load_session.fail; effects depend on adjacent lines. | Enclosing construct |
| 91 | status = "invalid" | Assignment / annotation | Updates status from 'invalid'. | Evaluated in load_session.fail; state changes may affect later calls. | status |
| 92 | issues.append(ReplayIssue(severity="error", code=code, message=message, line=line)) | Function or method call | Applies issues.append to ReplayIssue(severity='error', code=code, message=message, line=line). | Runs when load_session.fail reaches the expression. | issues.append |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | previous: Optional[ReplayFrame] = None | Assignment / annotation | Updates previous from None. | Evaluated in load_session; state changes may affect later calls. | previous |
| 95 | gaps = 0 | Assignment / annotation | Updates gaps from 0. | Evaluated in load_session; state changes may affect later calls. | gaps |
| 96 | unknown: set[str] = set() | Assignment / annotation | Updates unknown from set(). | Evaluated in load_session; state changes may affect later calls. | unknown |
| 97 | for number, raw in enumerate(lines, start=1): | Iteration | Binds (number, raw) for members of enumerate(lines, start=1). | Repeats the enclosed operations in load_session. | Loop body |
| 98 | if len(raw) &gt; MAX_LINE_BYTES: | Conditional | Checks len(raw) &gt; MAX_LINE_BYTES. | Only the matching branch executes in load_session. | Branch body |
| 99 | fail("line_too_long", f"line longer than {MAX_LINE_BYTES} bytes", number) | Function or method call | Applies fail to 'line_too_long', f'line longer than {MAX_LINE_BYTES} bytes', number. | Runs when load_session reaches the expression. | fail |
| 100 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 101 | text = raw.decode("utf-8", errors="strict").strip() if isinstance(raw, bytes) else raw.strip() | Assignment / annotation | Updates text from raw.decode('utf-8', errors='strict').strip() if isinstance(raw, bytes) else raw.strip(). | Evaluated in load_session; state changes may affect later calls. | text |
| 102 | if not text: | Conditional | Checks not text. | Only the matching branch executes in load_session. | Branch body |
| 103 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 104 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 105 | obj = parse_json(text) | Assignment / annotation | Updates obj from parse_json(text). | Evaluated in load_session; state changes may affect later calls. | obj |
| 106 | except (ValueError, FrameError) as exc: | Statement / continuation | Contributes except (ValueError, FrameError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 107 | fail("malformed_frame", f"not valid JSON: {str(exc)[:120]}", number) | Function or method call | Applies fail to 'malformed_frame', f'not valid JSON: {str(exc)[:120]}', number. | Runs when load_session reaches the expression. | fail |
| 108 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 109 | if not isinstance(obj, dict): | Conditional | Checks not isinstance(obj, dict). | Only the matching branch executes in load_session. | Branch body |
| 110 | fail("malformed_frame", "a line must be a JSON object", number) | Function or method call | Applies fail to 'malformed_frame', 'a line must be a JSON object', number. | Runs when load_session reaches the expression. | fail |
| 111 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 112 | if not header_seen: | Conditional | Checks not header_seen. | Only the matching branch executes in load_session. | Branch body |
| 113 | header_seen = True | Assignment / annotation | Updates header_seen from True. | Evaluated in load_session; state changes may affect later calls. | header_seen |
| 114 | if obj.get("type") != "replay_session": | Conditional | Checks obj.get('type') != 'replay_session'. | Only the matching branch executes in load_session. | Branch body |
| 115 | fail("missing_header", "a dashboard replay file starts with a replay_session header", number) | Function or method call | Applies fail to 'missing_header', 'a dashboard replay file starts with a replay_session header', number. | Runs when load_session reaches the expression. | fail |
| 116 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 117 | extra = set(obj) - HEADER_KEYS | Assignment / annotation | Updates extra from set(obj) - HEADER_KEYS. | Evaluated in load_session; state changes may affect later calls. | extra |
| 118 | version = obj.get("schema_version") | Assignment / annotation | Updates version from obj.get('schema_version'). | Evaluated in load_session; state changes may affect later calls. | version |
| 119 | if isinstance(version, bool) or not isinstance(version, int): | Conditional | Checks isinstance(version, bool) or not isinstance(version, int). | Only the matching branch executes in load_session. | Branch body |
| 120 | fail("malformed_header", "schema_version must be an integer", number) | Function or method call | Applies fail to 'malformed_header', 'schema_version must be an integer', number. | Runs when load_session reaches the expression. | fail |
| 121 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 122 | schema_version = version | Assignment / annotation | Updates schema_version from version. | Evaluated in load_session; state changes may affect later calls. | schema_version |
| 123 | if version not in SUPPORTED_SCHEMA_VERSIONS: | Conditional | Checks version not in SUPPORTED_SCHEMA_VERSIONS. | Only the matching branch executes in load_session. | Branch body |
| 124 | status = "unsupported_schema" | Assignment / annotation | Updates status from 'unsupported_schema'. | Evaluated in load_session; state changes may affect later calls. | status |
| 125 | issues.append(ReplayIssue(severity="error", code="unsupported_schema", | Function or method call | Applies issues.append to ReplayIssue(severity='error', code='unsupported_schema', message=f'schema_version {version} is not supported (supported: {list(SUPPORTED_SCHEMA_…. | Runs when load_session reaches the expression. | issues.append |
| 126 | message=f"schema_version {version} is not supported (supported: {list(SUPPORTED_SCHEMA_VERSIONS)})", line=number)) | Function or method call | Applies list to SUPPORTED_SCHEMA_VERSIONS. | Runs when load_session reaches the expression. | list |
| 127 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 128 | if extra: | Conditional | Checks extra. | Only the matching branch executes in load_session. | Branch body |
| 129 | fail("malformed_header", f"unknown header fields {sorted(extra)}", number) | Function or method call | Applies fail to 'malformed_header', f'unknown header fields {sorted(extra)}', number. | Runs when load_session reaches the expression. | fail |
| 130 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 131 | sid, rid = obj.get("session_id"), obj.get("robot_id") | Assignment / annotation | Updates (sid, rid) from (obj.get('session_id'), obj.get('robot_id')). | Evaluated in load_session; state changes may affect later calls. | (sid, rid) |
| 132 | if not isinstance(sid, str) or not _SESSION_ID.match(sid): | Conditional | Checks not isinstance(sid, str) or not _SESSION_ID.match(sid). | Only the matching branch executes in load_session. | Branch body |
| 133 | fail("malformed_header", "session_id must be a short id (letters, digits, _ . : -)", number) | Function or method call | Applies fail to 'malformed_header', 'session_id must be a short id (letters, digits, _ . : -)', number. | Runs when load_session reaches the expression. | fail |
| 134 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 135 | if rid not in robots: | Conditional | Checks rid not in robots. | Only the matching branch executes in load_session. | Branch body |
| 136 | fail("unknown_robot", f"robot_id {rid!r} is not a registered robot", number) | Function or method call | Applies fail to 'unknown_robot', f'robot_id {rid!r} is not a registered robot', number. | Runs when load_session reaches the expression. | fail |
| 137 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 138 | session_id, robot_id = sid, rid | Assignment / annotation | Updates (session_id, robot_id) from (sid, rid). | Evaluated in load_session; state changes may affect later calls. | (session_id, robot_id) |
| 139 | notes = obj.get("notes") if isinstance(obj.get("notes"), str) else None | Assignment / annotation | Updates notes from obj.get('notes') if isinstance(obj.get('notes'), str) else None. | Evaluated in load_session; state changes may affect later calls. | notes |
| 140 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 141 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 142 | sequence, timestamp_ns, stream, payload = normalize(obj) | Assignment / annotation | Updates (sequence, timestamp_ns, stream, payload) from normalize(obj). | Evaluated in load_session; state changes may affect later calls. | (sequence, timestamp_ns, stream, payload) |
| 143 | if not _STREAM.match(stream): | Conditional | Checks not _STREAM.match(stream). | Only the matching branch executes in load_session. | Branch body |
| 144 | raise FrameError(f"stream name {stream[:40]!r} is not a plain lower-case name") | Exception | Raises FrameError(f'stream name {stream[:40]!r} is not a plain lower-case name'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 145 | except FrameError as exc: | Statement / continuation | Contributes except FrameError as exc: to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 146 | fail("malformed_frame", str(exc), number) | Function or method call | Applies fail to 'malformed_frame', str(exc), number. | Runs when load_session reaches the expression. | fail |
| 147 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 148 | if previous is not None: | Conditional | Checks previous is not None. | Only the matching branch executes in load_session. | Branch body |
| 149 | if timestamp_ns &lt; previous.timestamp_ns: | Conditional | Checks timestamp_ns &lt; previous.timestamp_ns. | Only the matching branch executes in load_session. | Branch body |
| 150 | fail("timestamp_regression", f"timestamp {timestamp_ns} is before {previous.timestamp_ns}", number) | Function or method call | Applies fail to 'timestamp_regression', f'timestamp {timestamp_ns} is before {previous.timestamp_ns}', number. | Runs when load_session reaches the expression. | fail |
| 151 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 152 | if sequence == previous.sequence: | Conditional | Checks sequence == previous.sequence. | Only the matching branch executes in load_session. | Branch body |
| 153 | fail("duplicate_sequence", f"sequence {sequence} repeats", number) | Function or method call | Applies fail to 'duplicate_sequence', f'sequence {sequence} repeats', number. | Runs when load_session reaches the expression. | fail |
| 154 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 155 | if sequence &lt; previous.sequence: | Conditional | Checks sequence &lt; previous.sequence. | Only the matching branch executes in load_session. | Branch body |
| 156 | fail("sequence_order", f"sequence {sequence} after {previous.sequence}", number) | Function or method call | Applies fail to 'sequence_order', f'sequence {sequence} after {previous.sequence}', number. | Runs when load_session reaches the expression. | fail |
| 157 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 158 | if sequence &gt; previous.sequence + 1: | Conditional | Checks sequence &gt; previous.sequence + 1. | Only the matching branch executes in load_session. | Branch body |
| 159 | gaps += 1 | Assignment / annotation | Updates gaps from 1. | Evaluated in load_session; state changes may affect later calls. | gaps |
| 160 | kind = stream_kind(stream) | Assignment / annotation | Updates kind from stream_kind(stream). | Evaluated in load_session; state changes may affect later calls. | kind |
| 161 | if kind == "unknown": | Conditional | Checks kind == 'unknown'. | Only the matching branch executes in load_session. | Branch body |
| 162 | unknown.add(stream) | Function or method call | Applies unknown.add to stream. | Runs when load_session reaches the expression. | unknown.add |
| 163 | if len(frames) &gt;= MAX_FRAMES: | Conditional | Checks len(frames) &gt;= MAX_FRAMES. | Only the matching branch executes in load_session. | Branch body |
| 164 | fail("too_many_frames", f"more than {MAX_FRAMES} frames", number) | Function or method call | Applies fail to 'too_many_frames', f'more than {MAX_FRAMES} frames', number. | Runs when load_session reaches the expression. | fail |
| 165 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 166 | assert robot_id is not None  # set by the source (header-less) or the header, before any frame | Assertion | Checks robot_id is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 167 | frame = ReplayFrame(sequence=sequence, timestamp_ns=timestamp_ns, robot_id=robot_id, stream=stream, kind=kind, payload=payload) | Assignment / annotation | Updates frame from ReplayFrame(sequence=sequence, timestamp_ns=timestamp_ns, robot_id=robot_id, stream=stream, kind=kind, payload=payload). | Evaluated in load_session; state changes may affect later calls. | frame |
| 168 | frames.append(frame) | Function or method call | Applies frames.append to frame. | Runs when load_session reaches the expression. | frames.append |
| 169 | previous = frame | Assignment / annotation | Updates previous from frame. | Evaluated in load_session; state changes may affect later calls. | previous |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | if robot_id is None and status == "valid":  # an empty dashboard file: no header, no owner | Conditional | Checks robot_id is None and status == 'valid'. | Only the matching branch executes in load_session. | Branch body |
| 172 | fail("missing_header", "no replay_session header") | Function or method call | Applies fail to 'missing_header', 'no replay_session header'. | Runs when load_session reaches the expression. | fail |
| 173 | if status == "valid" and gaps: | Conditional | Checks status == 'valid' and gaps. | Only the matching branch executes in load_session. | Branch body |
| 174 | issues.append(ReplayIssue(severity="warning", code="sequence_gap", message=f"{gaps} sequence gap(s): frames missing from the recording")) | Function or method call | Applies issues.append to ReplayIssue(severity='warning', code='sequence_gap', message=f'{gaps} sequence gap(s): frames missing from the recording'). | Runs when load_session reaches the expression. | issues.append |
| 175 | for name in sorted(unknown): | Iteration | Binds name for members of sorted(unknown). | Repeats the enclosed operations in load_session. | Loop body |
| 176 | issues.append(ReplayIssue(severity="warning", code="unknown_stream", message=f"stream {name!r} is not a known stream; shown as recorded")) | Function or method call | Applies issues.append to ReplayIssue(severity='warning', code='unknown_stream', message=f'stream {name!r} is not a known stream; shown as recorded'). | Runs when load_session reaches the expression. | issues.append |
| 177 | if status == "valid" and not frames: | Conditional | Checks status == 'valid' and (not frames). | Only the matching branch executes in load_session. | Branch body |
| 178 | status = "empty" | Assignment / annotation | Updates status from 'empty'. | Evaluated in load_session; state changes may affect later calls. | status |
| 179 | issues.append(ReplayIssue(severity="info", code="empty_session", message="the session contains no frames")) | Function or method call | Applies issues.append to ReplayIssue(severity='info', code='empty_session', message='the session contains no frames'). | Runs when load_session reaches the expression. | issues.append |
| 180 | if status != "valid": | Conditional | Checks status != 'valid'. | Only the matching branch executes in load_session. | Branch body |
| 181 | frames = [] | Assignment / annotation | Updates frames from []. | Evaluated in load_session; state changes may affect later calls. | frames |
| 182 | if frames: | Conditional | Checks frames. | Only the matching branch executes in load_session. | Branch body |
| 183 | start = frames[0].timestamp_ns | Assignment / annotation | Updates start from frames[0].timestamp_ns. | Evaluated in load_session; state changes may affect later calls. | start |
| 184 | frames = [f.model_copy(update={"offset_ns": f.timestamp_ns - start}) for f in frames] | Assignment / annotation | Updates frames from [f.model_copy(update={'offset_ns': f.timestamp_ns - start}) for f in frames]. | Evaluated in load_session; state changes may affect later calls. | frames |
| 185 | counts: dict[str, int] = {} | Assignment / annotation | Updates counts from {}. | Evaluated in load_session; state changes may affect later calls. | counts |
| 186 | for f in frames: | Iteration | Binds f for members of frames. | Repeats the enclosed operations in load_session. | Loop body |
| 187 | counts[f.stream] = counts.get(f.stream, 0) + 1 | Assignment / annotation | Updates counts[f.stream] from counts.get(f.stream, 0) + 1. | Evaluated in load_session; state changes may affect later calls. | counts[f.stream] |
| 188 | name, model = robots.get(robot_id, (None, None)) if robot_id else (None, None) | Assignment / annotation | Updates (name, model) from robots.get(robot_id, (None, None)) if robot_id else (None, None). | Evaluated in load_session; state changes may affect later calls. | (name, model) |
| 189 | info = ReplaySessionInfo( | Assignment / annotation | Updates info from ReplaySessionInfo(session_id=session_id, robot_id=robot_id, robot_display_name=name, robot_model=model, schema_version=schema_version, source_type=source.sourc…. | Evaluated in load_session; state changes may affect later calls. | info |
| 190 | session_id=session_id, robot_id=robot_id, robot_display_name=name, robot_model=model, schema_version=schema_version, | Statement / continuation | Contributes session_id=session_id, robot_id=robot_id, robot_display_name=name, robot_model=model, schema_version=schema_version, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 191 | source_type=source.source_type, file_name=file_name, status=status, | Statement / continuation | Contributes source_type=source.source_type, file_name=file_name, status=status, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 192 | started_at_ns=frames[0].timestamp_ns if frames else None, ended_at_ns=frames[-1].timestamp_ns if frames else None, | Statement / continuation | Contributes started_at_ns=frames[0].timestamp_ns if frames else None, ended_at_ns=frames[-1].timestamp_ns if frames else None, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 193 | duration_ns=frames[-1].timestamp_ns - frames[0].timestamp_ns if frames else None, frame_count=len(frames), | Function or method call | Applies len to frames. | Runs when load_session reaches the expression. | len |
| 194 | available_streams=[StreamInfo(name=s, kind=stream_kind(s), frames=n) for s, n in sorted(counts.items())], | Function or method call | Applies StreamInfo to the configured arguments. | Runs when load_session reaches the expression. | StreamInfo |
| 195 | created_at=created_at, notes=notes, issues=issues, | Statement / continuation | Contributes created_at=created_at, notes=notes, issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in load_session; effects depend on adjacent lines. | Enclosing construct |
| 196 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | return LoadedSession(info=info, frames=frames, times=[f.timestamp_ns for f in frames]) | Return | Exits with LoadedSession(info=info, frames=frames, times=[f.timestamp_ns for f in frames]). | Control and any result return to the caller. | Caller |

<a id="f-c9a7b69d8159ff"></a>

#### 10.284 Booster_T2/dashboard/backend/app/replay/source.py

- Package and format — · python · dashboard Python service. 52 lines.
- Role A replay source: one approved root directory and how its lines become common frames (Stage 29)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/models/replay.py](part_036.md#f-9fa64d75644311), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129).
- Referenced by [Booster_T2/dashboard/backend/app/replay/reader.py](#f-6068ce11884110), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730).
- Definitions FrameError L24, ReplaySource L33, unsigned L45.

**Original source with line numbers**

```python
    1  """A replay source: one approved root directory and how its lines become common frames (Stage 29).
    2  
    3  Roots are explicit (a robot adapter declares its own recording directory; the
    4  dashboard's own replay directory comes from settings). Nothing scans
    5  arbitrary filesystem locations: only regular files matching ``pattern``
    6  directly inside ``root`` are read, symlinks are skipped.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  from dataclasses import dataclass
   12  from pathlib import Path
   13  from typing import Any, Callable, Optional
   14  
   15  from app.models.replay import SourceType
   16  
   17  # Bounds that keep a read's memory and time limited.
   18  MAX_FILE_BYTES = 64 * 1024 * 1024
   19  MAX_LINE_BYTES = 1024 * 1024
   20  MAX_FRAMES = 200_000
   21  MAX_FILES_PER_ROOT = 200
   22  
   23  
   24  class FrameError(ValueError):
   25      """One line is not a valid frame (its reason is shown as a session issue)."""
   26  
   27  
   28  # (sequence, timestamp_ns, stream, payload) from one parsed JSON object of a line.
   29  LineNormalizer = Callable[[dict[str, Any]], tuple[int, int, str, dict[str, Any]]]
   30  
   31  
   32  @dataclass(frozen=True)
   33  class ReplaySource:
   34      name: str
   35      root: Path
   36      pattern: str
   37      source_type: SourceType
   38      # The robot every session in this root belongs to; None = each file names its robot (dashboard format).
   39      robot_id: Optional[str]
   40      # Header-less formats: how one line becomes a frame. None = the dashboard format (header + frames).
   41      normalize: Optional[LineNormalizer] = None
   42      session_prefix: str = ""
   43  
   44  
   45  def unsigned(obj: dict[str, Any], key: str, *, positive: bool = False) -> int:
   46      """An integer field (never a bool, float or string), as the C++ loader's unsigned extraction."""
   47      value = obj.get(key)
   48      if isinstance(value, bool) or not isinstance(value, int):
   49          raise FrameError(f"{key} must be an integer")
   50      if value < 0 or (positive and value == 0):
   51          raise FrameError(f"{key} must be {'positive' if positive else 'non-negative'}")
   52      return value
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """A replay source: one approved root directory and how its lines become common frames (Stage 29). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Roots are explicit (a robot adapter declares its own recording directory; the | Statement / continuation | Contributes Roots are explicit (a robot adapter declares its own recording directory; the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | dashboard's own replay directory comes from settings). Nothing scans | Statement / continuation | Contributes dashboard's own replay directory comes from settings). Nothing scans to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | arbitrary filesystem locations: only regular files matching ``pattern`` | Statement / continuation | Contributes arbitrary filesystem locations: only regular files matching ``pattern`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | directly inside ``root`` are read, symlinks are skipped. | Statement / continuation | Contributes directly inside ``root`` are read, symlinks are skipped. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.replay import SourceType | Python import | from app.models.replay import SourceType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | # Bounds that keep a read's memory and time limited. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | MAX_FILE_BYTES = 64 * 1024 * 1024 | Assignment / annotation | Updates MAX_FILE_BYTES from 64 * 1024 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FILE_BYTES |
| 19 | MAX_LINE_BYTES = 1024 * 1024 | Assignment / annotation | Updates MAX_LINE_BYTES from 1024 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_LINE_BYTES |
| 20 | MAX_FRAMES = 200_000 | Assignment / annotation | Updates MAX_FRAMES from 200000. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FRAMES |
| 21 | MAX_FILES_PER_ROOT = 200 | Assignment / annotation | Updates MAX_FILES_PER_ROOT from 200. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FILES_PER_ROOT |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class FrameError(ValueError): | Class definition | Binds FrameError with bases ValueError. | Class body is evaluated when the definition is reached. | FrameError |
| 25 | """One line is not a valid frame (its reason is shown as a session issue).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | # (sequence, timestamp_ns, stream, payload) from one parsed JSON object of a line. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | LineNormalizer = Callable[[dict[str, Any]], tuple[int, int, str, dict[str, Any]]] | Assignment / annotation | Updates LineNormalizer from Callable[[dict[str, Any]], tuple[int, int, str, dict[str, Any]]]. | Evaluated in module / file scope; state changes may affect later calls. | LineNormalizer |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 33 | class ReplaySource: | Class definition | Binds ReplaySource with bases object. | Class body is evaluated when the definition is reached. | ReplaySource |
| 34 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in ReplaySource; state changes may affect later calls. | name |
| 35 | root: Path | Assignment / annotation | Updates root from (annotation only). | Evaluated in ReplaySource; state changes may affect later calls. | root |
| 36 | pattern: str | Assignment / annotation | Updates pattern from (annotation only). | Evaluated in ReplaySource; state changes may affect later calls. | pattern |
| 37 | source_type: SourceType | Assignment / annotation | Updates source_type from (annotation only). | Evaluated in ReplaySource; state changes may affect later calls. | source_type |
| 38 | # The robot every session in this root belongs to; None = each file names its robot (dashboard format). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | robot_id: Optional[str] | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in ReplaySource; state changes may affect later calls. | robot_id |
| 40 | # Header-less formats: how one line becomes a frame. None = the dashboard format (header + frames). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | normalize: Optional[LineNormalizer] = None | Assignment / annotation | Updates normalize from None. | Evaluated in ReplaySource; state changes may affect later calls. | normalize |
| 42 | session_prefix: str = "" | Assignment / annotation | Updates session_prefix from ''. | Evaluated in ReplaySource; state changes may affect later calls. | session_prefix |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def unsigned(obj: dict[str, Any], key: str, *, positive: bool = False) -&gt; int: | Function definition | Binds unsigned with arguments obj: dict[str, Any], key: str, *, positive: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | unsigned |
| 46 | """An integer field (never a bool, float or string), as the C++ loader's unsigned extraction.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 47 | value = obj.get(key) | Assignment / annotation | Updates value from obj.get(key). | Evaluated in unsigned; state changes may affect later calls. | value |
| 48 | if isinstance(value, bool) or not isinstance(value, int): | Conditional | Checks isinstance(value, bool) or not isinstance(value, int). | Only the matching branch executes in unsigned. | Branch body |
| 49 | raise FrameError(f"{key} must be an integer") | Exception | Raises FrameError(f'{key} must be an integer'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 50 | if value &lt; 0 or (positive and value == 0): | Conditional | Checks value &lt; 0 or (positive and value == 0). | Only the matching branch executes in unsigned. | Branch body |
| 51 | raise FrameError(f"{key} must be {'positive' if positive else 'non-negative'}") | Exception | Raises FrameError(f'{key} must be {('positive' if positive else 'non-negative')}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 52 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |

<a id="f-e1e81923dc3a64"></a>

#### 10.285 Booster_T2/dashboard/backend/app/robots/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role Robot-specific dashboard adapters..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """Robot-specific dashboard adapters."""
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-specific dashboard adapters.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |

<a id="f-c29793b46133b7"></a>

#### 10.286 Booster_T2/dashboard/backend/app/robots/base.py

- Package and format — · python · dashboard Python service. 356 lines.
- Role Robot adapter contract (normalized in Stage 07)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/logs.py](part_036.md#f-3f25d6a8f44163), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/safety.py](#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/models/status.py](#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/replay/source.py](#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](part_040.md#f-1894eefb235391).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/registry.py](part_040.md#f-209b497c922e9d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2).
- Definitions RobotAdapter L80, descriptor L92, robot_id L96, selectable L100, capability_support L105, capabilities L111, paths L117, bind L120, attach L128, availability L136, data_source L173, execution_mode L179, runtime_status L185, simulated_runtime L199, load_runtime L205, release_runtime L214, runtime_evidence L224, sensor_snapshot L230, safety_facts L245, perception_snapshot L256, navigation_snapshot L271, manipulation_snapshot L288, replay_sources L305, native_audit L311, camera_streams L318, camera_frame L323, audio_status L329, audio_source L337, mapping_source L343, mapping_detail L348, config_fields L354, blocked L144.

**Original source with line numbers**

```python
    1  """Robot adapter contract (normalized in Stage 07).
    2  
    3  The dashboard frontend and common services depend on this layer, not on a
    4  robot's runtime, transport or vendor SDK. The adapter is the one authority
    5  for its robot's:
    6  
    7  * identity        ``descriptor``, ``robot_id``, ``selectable``
    8  * capabilities    ``capability_support()``, ``capabilities()``
    9  * paths           ``attach()``, ``paths``, ``availability()``
   10  * status          ``runtime_status()``, ``data_source``, ``execution_mode``
   11  * lifecycle       ``load_runtime()``, ``release_runtime()``, ``runtime_evidence()``
   12                    (Stage 10; driven only by ``RobotRuntimeManager``)
   13  * sensors         ``sensor_snapshot()`` (Stage 23): the robot's sensors in the
   14                    common model
   15  * safety          ``safety_facts()`` (Stage 24): safety-related state the robot
   16                    or its application reports (observation only)
   17  * perception      ``perception_snapshot()`` (Stage 25): outputs of the robot's own
   18                    perception system in the common model
   19  * navigation      ``navigation_snapshot()`` (Stage 26): navigation state; commands
   20                    go through ``paths.navigation`` and the common NavigationService
   21  * manipulation    ``manipulation_snapshot()`` (Stage 27): the robot's manipulation
   22                    catalog and state; requests go through its motion path
   23  * replay          ``replay_sources()`` (Stage 29): where the robot's own recordings
   24                    are (read-only roots); never a runtime
   25  * audit           ``native_audit()`` (Stage 30): the robot project's own command audit,
   26                    normalized read-only; never a runtime
   27  * configuration   ``config_fields()`` (Stage 31): the robot's own settings (never common);
   28                    reading them never builds a runtime
   29  
   30  Identity, capability, availability, status, evidence, sensor, safety, perception, navigation and manipulation
   31  queries never create
   32  a robot runtime, connect, or open a transport. Only ``attach()`` /
   33  ``load_runtime()`` may do that, and only the runtime manager calls them, for
   34  the one robot whose runtime this process owns.
   35  
   36  There is no generic command dispatcher here: commands go through the typed
   37  paths (``app.robots.paths``) into the robot's existing command authority.
   38  
   39  The locked architecture, command paths and safety rules for adapters are in
   40  docs/stage01_dashboard_architecture.md (sections 5-7); the contract is
   41  documented in docs/stage07_robot_adapter_framework.md.
   42  """
   43  
   44  from __future__ import annotations
   45  
   46  from abc import ABC, abstractmethod
   47  from collections.abc import Mapping
   48  from typing import Any, ClassVar, Optional
   49  
   50  from app.models.audio import AudioStatus, AudioStreamState
   51  from app.models.cameras import CameraList
   52  from app.models.common import ErrorCode, ExecutionMode, execution_mode_for
   53  from app.models.robot_api import RobotCapabilityEntry, RobotPathStatus, RobotRuntimeStatus
   54  from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotDescriptor, RobotId
   55  from app.models.runtime import ConnectionState, RuntimeEvidence
   56  from app.config.schema import FieldSpec
   57  from app.models.logs import NativeAudit
   58  from app.models.manipulation import ManipulationSnapshot
   59  from app.models.navigation import NavigationSnapshot
   60  from app.models.perception import PerceptionSnapshot
   61  from app.models.safety import SafetyFact, unknown_fact
   62  from app.models.sensors import SensorSnapshot
   63  from app.models.status import DataSource
   64  from app.robots.capabilities import capability_support, check_key, integration_block
   65  from app.replay.source import ReplaySource
   66  from app.robots.manipulation import no_manipulation_snapshot
   67  from app.robots.navigation import no_navigation_snapshot
   68  from app.robots.perception import placeholder_perception
   69  from app.robots.sensors import placeholder_snapshot
   70  from app.robots.paths import (
   71      NO_PATHS,
   72      AdapterAttachError,
   73      AdapterContext,
   74      PathKey,
   75      RobotPaths,
   76      RuntimeNotReleasable,
   77  )
   78  
   79  
   80  class RobotAdapter(ABC):
   81      # Support state per capability area, declared by the concrete adapter.
   82      # None: derived from the descriptor (bools + integration state).
   83      capability_map: ClassVar[Optional[Mapping[str, CapabilitySupport]]] = None
   84  
   85      # Paths bound by attach(); none until then.
   86      _paths: RobotPaths = NO_PATHS
   87  
   88      # ---- identity ----------------------------------------------------------
   89  
   90      @property
   91      @abstractmethod
   92      def descriptor(self) -> RobotDescriptor:
   93          raise NotImplementedError
   94  
   95      @property
   96      def robot_id(self) -> RobotId:
   97          return self.descriptor.id
   98  
   99      @property
  100      def selectable(self) -> bool:
  101          return self.descriptor.selectable
  102  
  103      # ---- capabilities ------------------------------------------------------
  104  
  105      def capability_support(self, key: str) -> CapabilitySupport:
  106          if self.capability_map is None:
  107              return capability_support(self.descriptor, key)
  108          check_key(key)
  109          return self.capability_map[key]
  110  
  111      def capabilities(self) -> list[RobotCapabilityEntry]:
  112          return [RobotCapabilityEntry(key=key, support=self.capability_support(key)) for key in CAPABILITY_KEYS]
  113  
  114      # ---- paths -------------------------------------------------------------
  115  
  116      @property
  117      def paths(self) -> RobotPaths:
  118          return self._paths
  119  
  120      def bind(self, context: AdapterContext) -> None:
  121          """Receive the command guard and services before any runtime exists (Stage 19).
  122  
  123          Called once per adapter by the runtime manager. A robot whose paths need
  124          no runtime of their own (e.g. a motions path that can be read and
  125          simulated without one) builds them here. Default: nothing.
  126          """
  127  
  128      def attach(self, context: AdapterContext) -> RobotPaths:
  129          """Bind this robot's runtime and paths in this backend process.
  130  
  131          The default refuses: an adapter without a dashboard runtime has no
  132          paths, and every path request for it is answered as unavailable.
  133          """
  134          raise AdapterAttachError(f"{self.descriptor.name} has no dashboard runtime to attach")
  135  
  136      def availability(self, key: PathKey) -> RobotPathStatus:
  137          """Whether this robot can serve ``key`` now, and the error if not.
  138  
  139          Order: capability support, integration state, path present, path
  140          identity. A path of another robot is never reported as available.
  141          """
  142          descriptor = self.descriptor
  143  
  144          def blocked(code: ErrorCode, detail: str) -> RobotPathStatus:
  145              return RobotPathStatus(key=key, available=False, detail=detail, error_code=code)
  146  
  147          support = self.capability_support(key)
  148          if support == "unsupported":
  149              return blocked(ErrorCode.CAPABILITY_UNSUPPORTED, f"{descriptor.name} does not support {key}")
  150          block = integration_block(descriptor)
  151          if block is not None:
  152              return blocked(*block)
  153          if support == "integration_pending":
  154              return blocked(
  155                  ErrorCode.ROBOT_INTEGRATION_PENDING,
  156                  f"{descriptor.name}: {key} integration is pending",
  157              )
  158          path = self._paths.get(key)
  159          if path is None:
  160              return blocked(ErrorCode.CAPABILITY_UNAVAILABLE, f"This backend has no {key} path for {descriptor.name}")
  161          served = getattr(path, "robot_id", None)
  162          if served != self.robot_id:
  163              return blocked(
  164                  ErrorCode.CAPABILITY_UNAVAILABLE,
  165                  f"The {key} path bound to {descriptor.name} serves {served!r}; refused",
  166              )
  167          source = self.data_source
  168          return RobotPathStatus(key=key, available=True, detail=f"{source.value} {key} path" if source else f"{key} path")
  169  
  170      # ---- status ------------------------------------------------------------
  171  
  172      @property
  173      def data_source(self) -> Optional[DataSource]:
  174          """Source of this robot's data in this backend, None without one."""
  175          telemetry = self._paths.telemetry
  176          return telemetry.source if telemetry is not None else None
  177  
  178      @property
  179      def execution_mode(self) -> Optional[ExecutionMode]:
  180          """Mode of this robot's command paths, None without one."""
  181          if self.data_source is None or (self._paths.teleop is None and self._paths.motions is None):
  182              return None
  183          return execution_mode_for(self.data_source)
  184  
  185      def runtime_status(self) -> RobotRuntimeStatus:
  186          attached = self._paths is not NO_PATHS
  187          return RobotRuntimeStatus(
  188              loaded=attached,
  189              attached=attached,
  190              physical_commands_enabled=False,
  191              detail="Dashboard paths attached" if attached else "No dashboard runtime in this backend",
  192              releasable=not attached,
  193              release_detail="Attached paths are wired into this backend; restart it to change the runtime owner"
  194              if attached else None,
  195          )
  196  
  197      # ---- lifecycle (Stage 10) ----------------------------------------------
  198  
  199      def simulated_runtime(self, settings: Any) -> bool:
  200          """Whether ``load_runtime`` builds a simulation holding no process resources (no
  201          transport, no vendor stack). Only such a runtime may share a process whose owner is
  202          a mock feed (dual-robot mock mode); a real runtime always owns the process alone."""
  203          return False
  204  
  205      def load_runtime(self, context: AdapterContext) -> RobotPaths:
  206          """Build this robot's runtime in this process; returns its paths.
  207  
  208          Default: ``attach()``. An adapter whose runtime exists without
  209          dashboard paths overrides it. The returned ``paths.runtime`` (if any)
  210          is what the manager starts and stops.
  211          """
  212          return self.attach(context)
  213  
  214      def release_runtime(self) -> None:
  215          """Give the runtime up inside this process (after it was stopped).
  216  
  217          Raises ``RuntimeNotReleasable`` when that is impossible; the default
  218          refuses once paths are attached, because the backend's services are
  219          bound to them.
  220          """
  221          if self._paths is not NO_PATHS:
  222              raise RuntimeNotReleasable(self.runtime_status().release_detail or "runtime cannot be released")
  223  
  224      def runtime_evidence(self) -> RuntimeEvidence:
  225          """What this robot's runtime shows now; never creates or connects one."""
  226          return RuntimeEvidence(connection=ConnectionState.OFFLINE, detail="No runtime in this backend process")
  227  
  228      # ---- sensors (Stage 23) --------------------------------------------------
  229  
  230      def sensor_snapshot(self) -> SensorSnapshot:
  231          """This robot's sensors in the common model; never creates, connects or starts a runtime.
  232  
  233          Default: no sensor source; every group says why (unsupported, integration
  234          pending or not reported). Adapters with sensor data override it.
  235          """
  236          support = self.capability_support("sensors")
  237          detail = {
  238              "unsupported": f"{self.descriptor.name} has no sensors capability in the dashboard",
  239              "integration_pending": f"{self.descriptor.name}: sensor integration is pending",
  240          }.get(support, f"{self.descriptor.name} reports no sensor data to the dashboard")
  241          return placeholder_snapshot(self.robot_id, support, detail)
  242  
  243      # ---- safety (Stage 24) ---------------------------------------------------
  244  
  245      def safety_facts(self) -> list[SafetyFact]:
  246          """Safety-related state the robot or its application reports; observation only.
  247  
  248          Never creates, connects or starts a runtime. Default: nothing is reported,
  249          which is UNKNOWN (never "OK").
  250          """
  251          return [unknown_fact("robot_safety_state", "Robot-reported safety state",
  252                               f"{self.descriptor.name} reports no safety state to the dashboard")]
  253  
  254      # ---- perception (Stage 25) --------------------------------------------------
  255  
  256      def perception_snapshot(self) -> PerceptionSnapshot:
  257          """Outputs of the robot's own perception system; never creates, connects or starts anything.
  258  
  259          Default: no perception source; every section says why. A robot claims
  260          perception data only when a source actually exists.
  261          """
  262          support = self.capability_support("perception")
  263          detail = {
  264              "unsupported": f"{self.descriptor.name} has no perception capability in the dashboard",
  265              "integration_pending": f"{self.descriptor.name}: perception integration is pending",
  266          }.get(support, f"{self.descriptor.name} publishes no perception outputs to the dashboard")
  267          return placeholder_perception(self.robot_id, support, {}, detail=detail)
  268  
  269      # ---- navigation (Stage 26) -------------------------------------------------
  270  
  271      def navigation_snapshot(self) -> NavigationSnapshot:
  272          """Navigation state; never creates, connects or starts anything.
  273  
  274          With an available navigation path: that path's snapshot. Otherwise the
  275          robot has no navigation interface here: no goal, no navigation stop.
  276          """
  277          if self.availability("navigation").available and self._paths.navigation is not None:
  278              return self._paths.navigation.snapshot()
  279          support = self.capability_support("navigation")
  280          detail = {
  281              "unsupported": f"{self.descriptor.name} has no navigation interface in the dashboard",
  282              "integration_pending": f"{self.descriptor.name}: navigation integration is pending",
  283          }.get(support, f"{self.descriptor.name}: no navigation interface reachable in this backend")
  284          return no_navigation_snapshot(self.robot_id, support, detail)
  285  
  286      # ---- manipulation (Stage 27) ----------------------------------------------
  287  
  288      def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
  289          """Manipulation catalog and state; never creates, connects or starts anything.
  290  
  291          ``perception`` is this robot's common perception snapshot (object
  292          targets); None = read it from ``perception_snapshot()``. Default: the
  293          dashboard does not use this robot's manipulation; no actions, no requests.
  294          """
  295          support = self.capability_support("manipulation")
  296          detail = {
  297              "unsupported": f"{self.descriptor.name} has no manipulation interface in the dashboard",
  298              "integration_pending": f"{self.descriptor.name}: manipulation integration is pending",
  299          }.get(support, f"{self.descriptor.name}: no manipulation path in this backend")
  300          return no_manipulation_snapshot(self.robot_id, support, detail,
  301                                          perception if perception is not None else self.perception_snapshot())
  302  
  303      # ---- replay (Stage 29) -------------------------------------------------------
  304  
  305      def replay_sources(self) -> list[ReplaySource]:
  306          """Directories of this robot's own recordings (read-only); default: none. Never a runtime."""
  307          return []
  308  
  309      # ---- native audit (Stage 30) ---------------------------------------------------
  310  
  311      def native_audit(self, limit: int = 200) -> NativeAudit:
  312          """The robot project's own audit records, read-only; default: none (commands are in the dashboard log)."""
  313          return NativeAudit(robot_id=self.robot_id, available=False,
  314                             detail=f"{self.descriptor.name} has no native audit outside the dashboard log")
  315  
  316      # ---- cameras (Teleop camera panels) -------------------------------------------------
  317  
  318      def camera_streams(self) -> CameraList:
  319          """This robot's camera streams and their state; default: none reach the dashboard. Never starts anything."""
  320          return CameraList(robot_id=self.robot_id, available=False,
  321                            detail=f"{self.descriptor.name}: no camera images reach the dashboard")
  322  
  323      def camera_frame(self, key: str) -> Any:
  324          """The latest frame of one stream as the robot sent it (``CameraFrame``), or None; default: none."""
  325          return None
  326  
  327      # ---- microphone (Sensors page) ----------------------------------------------------------
  328  
  329      def audio_status(self, monitor: bool = False) -> AudioStatus:
  330          """This robot's microphone stream and level; ``monitor`` holds a capture session open while it is read.
  331  
  332          Default: no microphone reaches the dashboard.
  333          """
  334          return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE,
  335                             detail=f"{self.descriptor.name}: no microphone stream reaches the dashboard")
  336  
  337      def audio_source(self) -> Any:
  338          """The live microphone store (``AudioStore``: lease, chunks, format) for listeners, or None; default: none."""
  339          return None
  340  
  341      # ---- RTAB-Map mapping (Navigation page) -------------------------------------------------
  342  
  343      def mapping_source(self) -> Any:
  344          """The live mapping store (``MappingStore``: the graph's camera / IMU topics, RTAB-Map's status
  345          and grid), or None when this robot cannot be mapped here; default: none."""
  346          return None
  347  
  348      def mapping_detail(self) -> str:
  349          """Why ``mapping_source`` is None."""
  350          return f"{self.descriptor.name}: mapping (RTAB-Map) is set up for the Booster T2's head camera and IMU only"
  351  
  352      # ---- configuration (Stage 31) ------------------------------------------------------
  353  
  354      def config_fields(self) -> list[FieldSpec]:
  355          """This robot's own configuration fields; default: none. Reading never builds a runtime."""
  356          return []
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot adapter contract (normalized in Stage 07). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The dashboard frontend and common services depend on this layer, not on a | Statement / continuation | Contributes The dashboard frontend and common services depend on this layer, not on a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | robot's runtime, transport or vendor SDK. The adapter is the one authority | Statement / continuation | Contributes robot's runtime, transport or vendor SDK. The adapter is the one authority to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | for its robot's: | Statement / continuation | Contributes for its robot's: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | * identity        ``descriptor``, ``robot_id``, ``selectable`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * capabilities    ``capability_support()``, ``capabilities()`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | * paths           ``attach()``, ``paths``, ``availability()`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * status          ``runtime_status()``, ``data_source``, ``execution_mode`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * lifecycle       ``load_runtime()``, ``release_runtime()``, ``runtime_evidence()`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | (Stage 10; driven only by ``RobotRuntimeManager``) | Statement / continuation | Contributes (Stage 10; driven only by ``RobotRuntimeManager``) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | * sensors         ``sensor_snapshot()`` (Stage 23): the robot's sensors in the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | common model | Statement / continuation | Contributes common model to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * safety          ``safety_facts()`` (Stage 24): safety-related state the robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | or its application reports (observation only) | Statement / continuation | Contributes or its application reports (observation only) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | * perception      ``perception_snapshot()`` (Stage 25): outputs of the robot's own | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | perception system in the common model | Statement / continuation | Contributes perception system in the common model to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * navigation      ``navigation_snapshot()`` (Stage 26): navigation state; commands | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | go through ``paths.navigation`` and the common NavigationService | Statement / continuation | Contributes go through ``paths.navigation`` and the common NavigationService to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | * manipulation    ``manipulation_snapshot()`` (Stage 27): the robot's manipulation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | catalog and state; requests go through its motion path | Statement / continuation | Contributes catalog and state; requests go through its motion path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | * replay          ``replay_sources()`` (Stage 29): where the robot's own recordings | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | are (read-only roots); never a runtime | Statement / continuation | Contributes are (read-only roots); never a runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | * audit           ``native_audit()`` (Stage 30): the robot project's own command audit, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | normalized read-only; never a runtime | Statement / continuation | Contributes normalized read-only; never a runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | * configuration   ``config_fields()`` (Stage 31): the robot's own settings (never common); | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | reading them never builds a runtime | Statement / continuation | Contributes reading them never builds a runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | Identity, capability, availability, status, evidence, sensor, safety, perception, navigation and manipulation | Statement / continuation | Contributes Identity, capability, availability, status, evidence, sensor, safety, perception, navigation and manipulation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | queries never create | Statement / continuation | Contributes queries never create to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | a robot runtime, connect, or open a transport. Only ``attach()`` / | Statement / continuation | Contributes a robot runtime, connect, or open a transport. Only ``attach()`` / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ``load_runtime()`` may do that, and only the runtime manager calls them, for | Statement / continuation | Contributes ``load_runtime()`` may do that, and only the runtime manager calls them, for to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | the one robot whose runtime this process owns. | Statement / continuation | Contributes the one robot whose runtime this process owns. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | There is no generic command dispatcher here: commands go through the typed | Statement / continuation | Contributes There is no generic command dispatcher here: commands go through the typed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | paths (``app.robots.paths``) into the robot's existing command authority. | Statement / continuation | Contributes paths (``app.robots.paths``) into the robot's existing command authority. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | The locked architecture, command paths and safety rules for adapters are in | Statement / continuation | Contributes The locked architecture, command paths and safety rules for adapters are in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | docs/stage01_dashboard_architecture.md (sections 5-7); the contract is | Statement / continuation | Contributes docs/stage01_dashboard_architecture.md (sections 5-7); the contract is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | documented in docs/stage07_robot_adapter_framework.md. | Statement / continuation | Contributes documented in docs/stage07_robot_adapter_framework.md. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | from abc import ABC, abstractmethod | Python import | from abc import ABC, abstractmethod | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 47 | from collections.abc import Mapping | Python import | from collections.abc import Mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 | from typing import Any, ClassVar, Optional | Python import | from typing import Any, ClassVar, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | from app.models.audio import AudioStatus, AudioStreamState | Python import | from app.models.audio import AudioStatus, AudioStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | from app.models.cameras import CameraList | Python import | from app.models.cameras import CameraList | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from app.models.common import ErrorCode, ExecutionMode, execution_mode_for | Python import | from app.models.common import ErrorCode, ExecutionMode, execution_mode_for | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 | from app.models.robot_api import RobotCapabilityEntry, RobotPathStatus, RobotRuntimeStatus | Python import | from app.models.robot_api import RobotCapabilityEntry, RobotPathStatus, RobotRuntimeStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 54 | from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotDescriptor, RobotId | Python import | from app.models.robots import CAPABILITY_KEYS, CapabilitySupport, RobotDescriptor, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 55 | from app.models.runtime import ConnectionState, RuntimeEvidence | Python import | from app.models.runtime import ConnectionState, RuntimeEvidence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 57 | from app.models.logs import NativeAudit | Python import | from app.models.logs import NativeAudit | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 58 | from app.models.manipulation import ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 59 | from app.models.navigation import NavigationSnapshot | Python import | from app.models.navigation import NavigationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 60 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 61 | from app.models.safety import SafetyFact, unknown_fact | Python import | from app.models.safety import SafetyFact, unknown_fact | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 62 | from app.models.sensors import SensorSnapshot | Python import | from app.models.sensors import SensorSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 63 | from app.models.status import DataSource | Python import | from app.models.status import DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 64 | from app.robots.capabilities import capability_support, check_key, integration_block | Python import | from app.robots.capabilities import capability_support, check_key, integration_block | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 65 | from app.replay.source import ReplaySource | Python import | from app.replay.source import ReplaySource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 66 | from app.robots.manipulation import no_manipulation_snapshot | Python import | from app.robots.manipulation import no_manipulation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 67 | from app.robots.navigation import no_navigation_snapshot | Python import | from app.robots.navigation import no_navigation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 68 | from app.robots.perception import placeholder_perception | Python import | from app.robots.perception import placeholder_perception | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 69 | from app.robots.sensors import placeholder_snapshot | Python import | from app.robots.sensors import placeholder_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 70 | from app.robots.paths import ( | Python import | from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, PathKey, RobotPaths, RuntimeNotReleasable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 71 | NO_PATHS, | Statement / continuation | Contributes NO_PATHS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | AdapterAttachError, | Statement / continuation | Contributes AdapterAttachError, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | AdapterContext, | Statement / continuation | Contributes AdapterContext, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | PathKey, | Statement / continuation | Contributes PathKey, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | RobotPaths, | Statement / continuation | Contributes RobotPaths, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | RuntimeNotReleasable, | Statement / continuation | Contributes RuntimeNotReleasable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | class RobotAdapter(ABC): | Class definition | Binds RobotAdapter with bases ABC. | Class body is evaluated when the definition is reached. | RobotAdapter |
| 81 | # Support state per capability area, declared by the concrete adapter. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | # None: derived from the descriptor (bools + integration state). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | capability_map: ClassVar[Optional[Mapping[str, CapabilitySupport]]] = None | Assignment / annotation | Updates capability_map from None. | Evaluated in RobotAdapter; state changes may affect later calls. | capability_map |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | # Paths bound by attach(); none until then. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | _paths: RobotPaths = NO_PATHS | Assignment / annotation | Updates _paths from NO_PATHS. | Evaluated in RobotAdapter; state changes may affect later calls. | _paths |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | # ---- identity ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 91 | @abstractmethod | Statement / continuation | Contributes @abstractmethod to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 92 | def descriptor(self) -&gt; RobotDescriptor: | Function definition | Binds descriptor with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | descriptor |
| 93 | raise NotImplementedError | Exception | Raises NotImplementedError. | Unwinds until a compatible handler catches it. | Exception handlers |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 96 | def robot_id(self) -&gt; RobotId: | Function definition | Binds robot_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | robot_id |
| 97 | return self.descriptor.id | Return | Exits with self.descriptor.id. | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 100 | def selectable(self) -&gt; bool: | Function definition | Binds selectable with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | selectable |
| 101 | return self.descriptor.selectable | Return | Exits with self.descriptor.selectable. | Control and any result return to the caller. | Caller |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | # ---- capabilities ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def capability_support(self, key: str) -&gt; CapabilitySupport: | Function definition | Binds capability_support with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | capability_support |
| 106 | if self.capability_map is None: | Conditional | Checks self.capability_map is None. | Only the matching branch executes in RobotAdapter.capability_support. | Branch body |
| 107 | return capability_support(self.descriptor, key) | Return | Exits with capability_support(self.descriptor, key). | Control and any result return to the caller. | Caller |
| 108 | check_key(key) | Function or method call | Applies check_key to key. | Runs when RobotAdapter.capability_support reaches the expression. | check_key |
| 109 | return self.capability_map[key] | Return | Exits with self.capability_map[key]. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def capabilities(self) -&gt; list[RobotCapabilityEntry]: | Function definition | Binds capabilities with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | capabilities |
| 112 | return [RobotCapabilityEntry(key=key, support=self.capability_support(key)) for key in CAPABILITY_KEYS] | Return | Exits with [RobotCapabilityEntry(key=key, support=self.capability_support(key)) for key in CAPABILITY_KEYS]. | Control and any result return to the caller. | Caller |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | # ---- paths ------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 117 | def paths(self) -&gt; RobotPaths: | Function definition | Binds paths with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | paths |
| 118 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def bind(self, context: AdapterContext) -&gt; None: | Function definition | Binds bind with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | bind |
| 121 | """Receive the command guard and services before any runtime exists (Stage 19). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | Called once per adapter by the runtime manager. A robot whose paths need | Statement / continuation | Contributes Called once per adapter by the runtime manager. A robot whose paths need to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 124 | no runtime of their own (e.g. a motions path that can be read and | Statement / continuation | Contributes no runtime of their own (e.g. a motions path that can be read and to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 125 | simulated without one) builds them here. Default: nothing. | Statement / continuation | Contributes simulated without one) builds them here. Default: nothing. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 126 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def attach(self, context: AdapterContext) -&gt; RobotPaths: | Function definition | Binds attach with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | attach |
| 129 | """Bind this robot's runtime and paths in this backend process. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | The default refuses: an adapter without a dashboard runtime has no | Statement / continuation | Contributes The default refuses: an adapter without a dashboard runtime has no to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 132 | paths, and every path request for it is answered as unavailable. | Statement / continuation | Contributes paths, and every path request for it is answered as unavailable. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 133 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 134 | raise AdapterAttachError(f"{self.descriptor.name} has no dashboard runtime to attach") | Exception | Raises AdapterAttachError(f'{self.descriptor.name} has no dashboard runtime to attach'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | def availability(self, key: PathKey) -&gt; RobotPathStatus: | Function definition | Binds availability with arguments self, key: PathKey . | Defines the callable during module or class initialization; body runs on invocation. | availability |
| 137 | """Whether this robot can serve ``key`` now, and the error if not. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | Order: capability support, integration state, path present, path | Statement / continuation | Contributes Order: capability support, integration state, path present, path to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 140 | identity. A path of another robot is never reported as available. | Statement / continuation | Contributes identity. A path of another robot is never reported as available. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 141 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 142 | descriptor = self.descriptor | Assignment / annotation | Updates descriptor from self.descriptor. | Evaluated in RobotAdapter.availability; state changes may affect later calls. | descriptor |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def blocked(code: ErrorCode, detail: str) -&gt; RobotPathStatus: | Function definition | Binds blocked with arguments code: ErrorCode, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | blocked |
| 145 | return RobotPathStatus(key=key, available=False, detail=detail, error_code=code) | Return | Exits with RobotPathStatus(key=key, available=False, detail=detail, error_code=code). | Control and any result return to the caller. | Caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | support = self.capability_support(key) | Assignment / annotation | Updates support from self.capability_support(key). | Evaluated in RobotAdapter.availability; state changes may affect later calls. | support |
| 148 | if support == "unsupported": | Conditional | Checks support == 'unsupported'. | Only the matching branch executes in RobotAdapter.availability. | Branch body |
| 149 | return blocked(ErrorCode.CAPABILITY_UNSUPPORTED, f"{descriptor.name} does not support {key}") | Return | Exits with blocked(ErrorCode.CAPABILITY_UNSUPPORTED, f'{descriptor.name} does not support {key}'). | Control and any result return to the caller. | Caller |
| 150 | block = integration_block(descriptor) | Assignment / annotation | Updates block from integration_block(descriptor). | Evaluated in RobotAdapter.availability; state changes may affect later calls. | block |
| 151 | if block is not None: | Conditional | Checks block is not None. | Only the matching branch executes in RobotAdapter.availability. | Branch body |
| 152 | return blocked(*block) | Return | Exits with blocked(*block). | Control and any result return to the caller. | Caller |
| 153 | if support == "integration_pending": | Conditional | Checks support == 'integration_pending'. | Only the matching branch executes in RobotAdapter.availability. | Branch body |
| 154 | return blocked( | Return | Exits with blocked(ErrorCode.ROBOT_INTEGRATION_PENDING, f'{descriptor.name}: {key} integration is pending'). | Control and any result return to the caller. | Caller |
| 155 | ErrorCode.ROBOT_INTEGRATION_PENDING, | Statement / continuation | Contributes ErrorCode.ROBOT_INTEGRATION_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 156 | f"{descriptor.name}: {key} integration is pending", | Statement / continuation | Contributes f"{descriptor.name}: {key} integration is pending", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 157 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | path = self._paths.get(key) | Assignment / annotation | Updates path from self._paths.get(key). | Evaluated in RobotAdapter.availability; state changes may affect later calls. | path |
| 159 | if path is None: | Conditional | Checks path is None. | Only the matching branch executes in RobotAdapter.availability. | Branch body |
| 160 | return blocked(ErrorCode.CAPABILITY_UNAVAILABLE, f"This backend has no {key} path for {descriptor.name}") | Return | Exits with blocked(ErrorCode.CAPABILITY_UNAVAILABLE, f'This backend has no {key} path for {descriptor.name}'). | Control and any result return to the caller. | Caller |
| 161 | served = getattr(path, "robot_id", None) | Assignment / annotation | Updates served from getattr(path, 'robot_id', None). | Evaluated in RobotAdapter.availability; state changes may affect later calls. | served |
| 162 | if served != self.robot_id: | Conditional | Checks served != self.robot_id. | Only the matching branch executes in RobotAdapter.availability. | Branch body |
| 163 | return blocked( | Return | Exits with blocked(ErrorCode.CAPABILITY_UNAVAILABLE, f'The {key} path bound to {descriptor.name} serves {served!r}; refused'). | Control and any result return to the caller. | Caller |
| 164 | ErrorCode.CAPABILITY_UNAVAILABLE, | Statement / continuation | Contributes ErrorCode.CAPABILITY_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 165 | f"The {key} path bound to {descriptor.name} serves {served!r}; refused", | Statement / continuation | Contributes f"The {key} path bound to {descriptor.name} serves {served!r}; refused", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.availability; effects depend on adjacent lines. | Enclosing construct |
| 166 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | source = self.data_source | Assignment / annotation | Updates source from self.data_source. | Evaluated in RobotAdapter.availability; state changes may affect later calls. | source |
| 168 | return RobotPathStatus(key=key, available=True, detail=f"{source.value} {key} path" if source else f"{key} path") | Return | Exits with RobotPathStatus(key=key, available=True, detail=f'{source.value} {key} path' if source else f'{key} path'). | Control and any result return to the caller. | Caller |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | # ---- status ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 173 | def data_source(self) -&gt; Optional[DataSource]: | Function definition | Binds data_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | data_source |
| 174 | """Source of this robot's data in this backend, None without one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 | telemetry = self._paths.telemetry | Assignment / annotation | Updates telemetry from self._paths.telemetry. | Evaluated in RobotAdapter.data_source; state changes may affect later calls. | telemetry |
| 176 | return telemetry.source if telemetry is not None else None | Return | Exits with telemetry.source if telemetry is not None else None. | Control and any result return to the caller. | Caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter; effects depend on adjacent lines. | Enclosing construct |
| 179 | def execution_mode(self) -&gt; Optional[ExecutionMode]: | Function definition | Binds execution_mode with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | execution_mode |
| 180 | """Mode of this robot's command paths, None without one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 181 | if self.data_source is None or (self._paths.teleop is None and self._paths.motions is None): | Conditional | Checks self.data_source is None or (self._paths.teleop is None and self._paths.motions is None). | Only the matching branch executes in RobotAdapter.execution_mode. | Branch body |
| 182 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 183 | return execution_mode_for(self.data_source) | Return | Exits with execution_mode_for(self.data_source). | Control and any result return to the caller. | Caller |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def runtime_status(self) -&gt; RobotRuntimeStatus: | Function definition | Binds runtime_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_status |
| 186 | attached = self._paths is not NO_PATHS | Assignment / annotation | Updates attached from self._paths is not NO_PATHS. | Evaluated in RobotAdapter.runtime_status; state changes may affect later calls. | attached |
| 187 | return RobotRuntimeStatus( | Return | Exits with RobotRuntimeStatus(loaded=attached, attached=attached, physical_commands_enabled=False, detail='Dashboard paths attached' if attached else 'No d…. | Control and any result return to the caller. | Caller |
| 188 | loaded=attached, | Statement / continuation | Contributes loaded=attached, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 189 | attached=attached, | Statement / continuation | Contributes attached=attached, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 190 | physical_commands_enabled=False, | Statement / continuation | Contributes physical_commands_enabled=False, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 191 | detail="Dashboard paths attached" if attached else "No dashboard runtime in this backend", | Statement / continuation | Contributes detail="Dashboard paths attached" if attached else "No dashboard runtime in this backend", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 192 | releasable=not attached, | Statement / continuation | Contributes releasable=not attached, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 193 | release_detail="Attached paths are wired into this backend; restart it to change the runtime owner" | Statement / continuation | Contributes release_detail="Attached paths are wired into this backend; restart it to change the runtime owner" to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 194 | if attached else None, | Statement / continuation | Contributes if attached else None, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 195 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | # ---- lifecycle (Stage 10) ---------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | def simulated_runtime(self, settings: Any) -&gt; bool: | Function definition | Binds simulated_runtime with arguments self, settings: Any . | Defines the callable during module or class initialization; body runs on invocation. | simulated_runtime |
| 200 | """Whether ``load_runtime`` builds a simulation holding no process resources (no | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 201 | transport, no vendor stack). Only such a runtime may share a process whose owner is | Statement / continuation | Contributes transport, no vendor stack). Only such a runtime may share a process whose owner is to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.simulated_runtime; effects depend on adjacent lines. | Enclosing construct |
| 202 | a mock feed (dual-robot mock mode); a real runtime always owns the process alone.""" | Statement / continuation | Contributes a mock feed (dual-robot mock mode); a real runtime always owns the process alone.""" to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.simulated_runtime; effects depend on adjacent lines. | Enclosing construct |
| 203 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def load_runtime(self, context: AdapterContext) -&gt; RobotPaths: | Function definition | Binds load_runtime with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | load_runtime |
| 206 | """Build this robot's runtime in this process; returns its paths. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | Default: ``attach()``. An adapter whose runtime exists without | Statement / continuation | Contributes Default: ``attach()``. An adapter whose runtime exists without to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 209 | dashboard paths overrides it. The returned ``paths.runtime`` (if any) | Statement / continuation | Contributes dashboard paths overrides it. The returned ``paths.runtime`` (if any) to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 210 | is what the manager starts and stops. | Statement / continuation | Contributes is what the manager starts and stops. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 211 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 212 | return self.attach(context) | Return | Exits with self.attach(context). | Control and any result return to the caller. | Caller |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | def release_runtime(self) -&gt; None: | Function definition | Binds release_runtime with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | release_runtime |
| 215 | """Give the runtime up inside this process (after it was stopped). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | Raises ``RuntimeNotReleasable`` when that is impossible; the default | Statement / continuation | Contributes Raises ``RuntimeNotReleasable`` when that is impossible; the default to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.release_runtime; effects depend on adjacent lines. | Enclosing construct |
| 218 | refuses once paths are attached, because the backend's services are | Statement / continuation | Contributes refuses once paths are attached, because the backend's services are to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.release_runtime; effects depend on adjacent lines. | Enclosing construct |
| 219 | bound to them. | Statement / continuation | Contributes bound to them. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.release_runtime; effects depend on adjacent lines. | Enclosing construct |
| 220 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.release_runtime; effects depend on adjacent lines. | Enclosing construct |
| 221 | if self._paths is not NO_PATHS: | Conditional | Checks self._paths is not NO_PATHS. | Only the matching branch executes in RobotAdapter.release_runtime. | Branch body |
| 222 | raise RuntimeNotReleasable(self.runtime_status().release_detail or "runtime cannot be released") | Exception | Raises RuntimeNotReleasable(self.runtime_status().release_detail or 'runtime cannot be released'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def runtime_evidence(self) -&gt; RuntimeEvidence: | Function definition | Binds runtime_evidence with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_evidence |
| 225 | """What this robot's runtime shows now; never creates or connects one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 226 | return RuntimeEvidence(connection=ConnectionState.OFFLINE, detail="No runtime in this backend process") | Return | Exits with RuntimeEvidence(connection=ConnectionState.OFFLINE, detail='No runtime in this backend process'). | Control and any result return to the caller. | Caller |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | # ---- sensors (Stage 23) -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | def sensor_snapshot(self) -&gt; SensorSnapshot: | Function definition | Binds sensor_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sensor_snapshot |
| 231 | """This robot's sensors in the common model; never creates, connects or starts a runtime. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | Default: no sensor source; every group says why (unsupported, integration | Statement / continuation | Contributes Default: no sensor source; every group says why (unsupported, integration to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 234 | pending or not reported). Adapters with sensor data override it. | Statement / continuation | Contributes pending or not reported). Adapters with sensor data override it. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 235 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 236 | support = self.capability_support("sensors") | Assignment / annotation | Updates support from self.capability_support('sensors'). | Evaluated in RobotAdapter.sensor_snapshot; state changes may affect later calls. | support |
| 237 | detail = { | Assignment / annotation | Updates detail from {'unsupported': f'{self.descriptor.name} has no sensors capability in the dashboard', 'integration_pending': f'{self.descriptor.name}: sensor integration is pe…. | Evaluated in RobotAdapter.sensor_snapshot; state changes may affect later calls. | detail |
| 238 | "unsupported": f"{self.descriptor.name} has no sensors capability in the dashboard", | Statement / continuation | Contributes "unsupported": f"{self.descriptor.name} has no sensors capability in the dashboard", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 239 | "integration_pending": f"{self.descriptor.name}: sensor integration is pending", | Statement / continuation | Contributes "integration_pending": f"{self.descriptor.name}: sensor integration is pending", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 240 | }.get(support, f"{self.descriptor.name} reports no sensor data to the dashboard") | Statement / continuation | Contributes }.get(support, f"{self.descriptor.name} reports no sensor data to the dashboard") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 241 | return placeholder_snapshot(self.robot_id, support, detail) | Return | Exits with placeholder_snapshot(self.robot_id, support, detail). | Control and any result return to the caller. | Caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | # ---- safety (Stage 24) --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | def safety_facts(self) -&gt; list[SafetyFact]: | Function definition | Binds safety_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | safety_facts |
| 246 | """Safety-related state the robot or its application reports; observation only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | Never creates, connects or starts a runtime. Default: nothing is reported, | Statement / continuation | Contributes Never creates, connects or starts a runtime. Default: nothing is reported, to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 249 | which is UNKNOWN (never "OK"). | Statement / continuation | Contributes which is UNKNOWN (never "OK"). to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 250 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 251 | return [unknown_fact("robot_safety_state", "Robot-reported safety state", | Return | Exits with [unknown_fact('robot_safety_state', 'Robot-reported safety state', f'{self.descriptor.name} reports no safety state to the dashboard')]. | Control and any result return to the caller. | Caller |
| 252 | f"{self.descriptor.name} reports no safety state to the dashboard")] | Statement / continuation | Contributes f"{self.descriptor.name} reports no safety state to the dashboard")] to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | # ---- perception (Stage 25) -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | def perception_snapshot(self) -&gt; PerceptionSnapshot: | Function definition | Binds perception_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | perception_snapshot |
| 257 | """Outputs of the robot's own perception system; never creates, connects or starts anything. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | Default: no perception source; every section says why. A robot claims | Statement / continuation | Contributes Default: no perception source; every section says why. A robot claims to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 260 | perception data only when a source actually exists. | Statement / continuation | Contributes perception data only when a source actually exists. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 261 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 262 | support = self.capability_support("perception") | Assignment / annotation | Updates support from self.capability_support('perception'). | Evaluated in RobotAdapter.perception_snapshot; state changes may affect later calls. | support |
| 263 | detail = { | Assignment / annotation | Updates detail from {'unsupported': f'{self.descriptor.name} has no perception capability in the dashboard', 'integration_pending': f'{self.descriptor.name}: perception integratio…. | Evaluated in RobotAdapter.perception_snapshot; state changes may affect later calls. | detail |
| 264 | "unsupported": f"{self.descriptor.name} has no perception capability in the dashboard", | Statement / continuation | Contributes "unsupported": f"{self.descriptor.name} has no perception capability in the dashboard", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 265 | "integration_pending": f"{self.descriptor.name}: perception integration is pending", | Statement / continuation | Contributes "integration_pending": f"{self.descriptor.name}: perception integration is pending", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 266 | }.get(support, f"{self.descriptor.name} publishes no perception outputs to the dashboard") | Statement / continuation | Contributes }.get(support, f"{self.descriptor.name} publishes no perception outputs to the dashboard") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 267 | return placeholder_perception(self.robot_id, support, {}, detail=detail) | Return | Exits with placeholder_perception(self.robot_id, support, {}, detail=detail). | Control and any result return to the caller. | Caller |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | # ---- navigation (Stage 26) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | def navigation_snapshot(self) -&gt; NavigationSnapshot: | Function definition | Binds navigation_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | navigation_snapshot |
| 272 | """Navigation state; never creates, connects or starts anything. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | With an available navigation path: that path's snapshot. Otherwise the | Statement / continuation | Contributes With an available navigation path: that path's snapshot. Otherwise the to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 275 | robot has no navigation interface here: no goal, no navigation stop. | Statement / continuation | Contributes robot has no navigation interface here: no goal, no navigation stop. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 276 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 277 | if self.availability("navigation").available and self._paths.navigation is not None: | Conditional | Checks self.availability('navigation').available and self._paths.navigation is not None. | Only the matching branch executes in RobotAdapter.navigation_snapshot. | Branch body |
| 278 | return self._paths.navigation.snapshot() | Return | Exits with self._paths.navigation.snapshot(). | Control and any result return to the caller. | Caller |
| 279 | support = self.capability_support("navigation") | Assignment / annotation | Updates support from self.capability_support('navigation'). | Evaluated in RobotAdapter.navigation_snapshot; state changes may affect later calls. | support |
| 280 | detail = { | Assignment / annotation | Updates detail from {'unsupported': f'{self.descriptor.name} has no navigation interface in the dashboard', 'integration_pending': f'{self.descriptor.name}: navigation integration…. | Evaluated in RobotAdapter.navigation_snapshot; state changes may affect later calls. | detail |
| 281 | "unsupported": f"{self.descriptor.name} has no navigation interface in the dashboard", | Statement / continuation | Contributes "unsupported": f"{self.descriptor.name} has no navigation interface in the dashboard", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 282 | "integration_pending": f"{self.descriptor.name}: navigation integration is pending", | Statement / continuation | Contributes "integration_pending": f"{self.descriptor.name}: navigation integration is pending", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 283 | }.get(support, f"{self.descriptor.name}: no navigation interface reachable in this backend") | Statement / continuation | Contributes }.get(support, f"{self.descriptor.name}: no navigation interface reachable in this backend") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 284 | return no_navigation_snapshot(self.robot_id, support, detail) | Return | Exits with no_navigation_snapshot(self.robot_id, support, detail). | Control and any result return to the caller. | Caller |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | # ---- manipulation (Stage 27) ---------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -&gt; ManipulationSnapshot: | Function definition | Binds manipulation_snapshot with arguments self, perception: Optional[PerceptionSnapshot]=None . | Defines the callable during module or class initialization; body runs on invocation. | manipulation_snapshot |
| 289 | """Manipulation catalog and state; never creates, connects or starts anything. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | ``perception`` is this robot's common perception snapshot (object | Statement / continuation | Contributes ``perception`` is this robot's common perception snapshot (object to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 292 | targets); None = read it from ``perception_snapshot()``. Default: the | Statement / continuation | Contributes targets); None = read it from ``perception_snapshot()``. Default: the to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 293 | dashboard does not use this robot's manipulation; no actions, no requests. | Statement / continuation | Contributes dashboard does not use this robot's manipulation; no actions, no requests. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 294 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 295 | support = self.capability_support("manipulation") | Assignment / annotation | Updates support from self.capability_support('manipulation'). | Evaluated in RobotAdapter.manipulation_snapshot; state changes may affect later calls. | support |
| 296 | detail = { | Assignment / annotation | Updates detail from {'unsupported': f'{self.descriptor.name} has no manipulation interface in the dashboard', 'integration_pending': f'{self.descriptor.name}: manipulation integra…. | Evaluated in RobotAdapter.manipulation_snapshot; state changes may affect later calls. | detail |
| 297 | "unsupported": f"{self.descriptor.name} has no manipulation interface in the dashboard", | Statement / continuation | Contributes "unsupported": f"{self.descriptor.name} has no manipulation interface in the dashboard", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 298 | "integration_pending": f"{self.descriptor.name}: manipulation integration is pending", | Statement / continuation | Contributes "integration_pending": f"{self.descriptor.name}: manipulation integration is pending", to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 299 | }.get(support, f"{self.descriptor.name}: no manipulation path in this backend") | Statement / continuation | Contributes }.get(support, f"{self.descriptor.name}: no manipulation path in this backend") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 300 | return no_manipulation_snapshot(self.robot_id, support, detail, | Return | Exits with no_manipulation_snapshot(self.robot_id, support, detail, perception if perception is not None else self.perception_snapshot()). | Control and any result return to the caller. | Caller |
| 301 | perception if perception is not None else self.perception_snapshot()) | Function or method call | Applies self.perception_snapshot to the configured arguments. | Runs when RobotAdapter.manipulation_snapshot reaches the expression. | self.perception_snapshot |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | # ---- replay (Stage 29) ------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | def replay_sources(self) -&gt; list[ReplaySource]: | Function definition | Binds replay_sources with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | replay_sources |
| 306 | """Directories of this robot's own recordings (read-only); default: none. Never a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 307 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | # ---- native audit (Stage 30) --------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | def native_audit(self, limit: int = 200) -&gt; NativeAudit: | Function definition | Binds native_audit with arguments self, limit: int=200 . | Defines the callable during module or class initialization; body runs on invocation. | native_audit |
| 312 | """The robot project's own audit records, read-only; default: none (commands are in the dashboard log).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 313 | return NativeAudit(robot_id=self.robot_id, available=False, | Return | Exits with NativeAudit(robot_id=self.robot_id, available=False, detail=f'{self.descriptor.name} has no native audit outside the dashboard log'). | Control and any result return to the caller. | Caller |
| 314 | detail=f"{self.descriptor.name} has no native audit outside the dashboard log") | Statement / continuation | Contributes detail=f"{self.descriptor.name} has no native audit outside the dashboard log") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.native_audit; effects depend on adjacent lines. | Enclosing construct |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | # ---- cameras (Teleop camera panels) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | def camera_streams(self) -&gt; CameraList: | Function definition | Binds camera_streams with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | camera_streams |
| 319 | """This robot's camera streams and their state; default: none reach the dashboard. Never starts anything.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 320 | return CameraList(robot_id=self.robot_id, available=False, | Return | Exits with CameraList(robot_id=self.robot_id, available=False, detail=f'{self.descriptor.name}: no camera images reach the dashboard'). | Control and any result return to the caller. | Caller |
| 321 | detail=f"{self.descriptor.name}: no camera images reach the dashboard") | Statement / continuation | Contributes detail=f"{self.descriptor.name}: no camera images reach the dashboard") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.camera_streams; effects depend on adjacent lines. | Enclosing construct |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | def camera_frame(self, key: str) -&gt; Any: | Function definition | Binds camera_frame with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | camera_frame |
| 324 | """The latest frame of one stream as the robot sent it (``CameraFrame``), or None; default: none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 325 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | # ---- microphone (Sensors page) ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | def audio_status(self, monitor: bool = False) -&gt; AudioStatus: | Function definition | Binds audio_status with arguments self, monitor: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | audio_status |
| 330 | """This robot's microphone stream and level; ``monitor`` holds a capture session open while it is read. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | Default: no microphone reaches the dashboard. | Statement / continuation | Contributes Default: no microphone reaches the dashboard. to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.audio_status; effects depend on adjacent lines. | Enclosing construct |
| 333 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.audio_status; effects depend on adjacent lines. | Enclosing construct |
| 334 | return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, | Return | Exits with AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=f'{self.descriptor.name}: no microphone stream r…. | Control and any result return to the caller. | Caller |
| 335 | detail=f"{self.descriptor.name}: no microphone stream reaches the dashboard") | Statement / continuation | Contributes detail=f"{self.descriptor.name}: no microphone stream reaches the dashboard") to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.audio_status; effects depend on adjacent lines. | Enclosing construct |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | def audio_source(self) -&gt; Any: | Function definition | Binds audio_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | audio_source |
| 338 | """The live microphone store (``AudioStore``: lease, chunks, format) for listeners, or None; default: none.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 339 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | # ---- RTAB-Map mapping (Navigation page) ------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | def mapping_source(self) -&gt; Any: | Function definition | Binds mapping_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_source |
| 344 | """The live mapping store (``MappingStore``: the graph's camera / IMU topics, RTAB-Map's status | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 345 | and grid), or None when this robot cannot be mapped here; default: none.""" | Statement / continuation | Contributes and grid), or None when this robot cannot be mapped here; default: none.""" to the surrounding expression, declaration or configuration. | Interpreted in RobotAdapter.mapping_source; effects depend on adjacent lines. | Enclosing construct |
| 346 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | def mapping_detail(self) -&gt; str: | Function definition | Binds mapping_detail with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_detail |
| 349 | """Why ``mapping_source`` is None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 350 | return f"{self.descriptor.name}: mapping (RTAB-Map) is set up for the Booster T2's head camera and IMU only" | Return | Exits with f"{self.descriptor.name}: mapping (RTAB-Map) is set up for the Booster T2's head camera and IMU only". | Control and any result return to the caller. | Caller |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | # ---- configuration (Stage 31) ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | def config_fields(self) -&gt; list[FieldSpec]: | Function definition | Binds config_fields with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | config_fields |
| 355 | """This robot's own configuration fields; default: none. Reading never builds a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 356 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |

<a id="f-147e8a1565d16d"></a>

#### 10.287 Booster_T2/dashboard/backend/app/robots/booster_t2/__init__.py

- Package and format — · python · dashboard Python service. 13 lines.
- Role Booster T2 robot package (Stage 08)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """Booster T2 robot package (Stage 08).
    2  
    3  Everything Booster-specific in the dashboard backend lives here, behind
    4  ``BoosterT2Adapter``: the feed (mock or ROS 2), the status, teleop and motion
    5  services, the ROS JSON translators, the T2 motion catalog and the ROS bridges.
    6  Common code reaches it only through the adapter contract
    7  (``app.robots.base`` / ``app.robots.paths``). Importing this package loads the
    8  adapter only; services and ROS modules load when the adapter attaches.
    9  """
   10  
   11  from app.robots.booster_t2.adapter import BOOSTER_T2_ID, BOOSTER_T2_SUPPORT, BoosterT2Adapter
   12  
   13  __all__ = ["BOOSTER_T2_ID", "BOOSTER_T2_SUPPORT", "BoosterT2Adapter"]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 robot package (Stage 08). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Everything Booster-specific in the dashboard backend lives here, behind | Statement / continuation | Contributes Everything Booster-specific in the dashboard backend lives here, behind to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``BoosterT2Adapter``: the feed (mock or ROS 2), the status, teleop and motion | Statement / continuation | Contributes ``BoosterT2Adapter``: the feed (mock or ROS 2), the status, teleop and motion to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | services, the ROS JSON translators, the T2 motion catalog and the ROS bridges. | Statement / continuation | Contributes services, the ROS JSON translators, the T2 motion catalog and the ROS bridges. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Common code reaches it only through the adapter contract | Statement / continuation | Contributes Common code reaches it only through the adapter contract to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | (``app.robots.base`` / ``app.robots.paths``). Importing this package loads the | Statement / continuation | Contributes (``app.robots.base`` / ``app.robots.paths``). Importing this package loads the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | adapter only; services and ROS modules load when the adapter attaches. | Statement / continuation | Contributes adapter only; services and ROS modules load when the adapter attaches. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from app.robots.booster_t2.adapter import BOOSTER_T2_ID, BOOSTER_T2_SUPPORT, BoosterT2Adapter | Python import | from app.robots.booster_t2.adapter import BOOSTER_T2_ID, BOOSTER_T2_SUPPORT, BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | __all__ = ["BOOSTER_T2_ID", "BOOSTER_T2_SUPPORT", "BoosterT2Adapter"] | Assignment / annotation | Updates __all__ from ['BOOSTER_T2_ID', 'BOOSTER_T2_SUPPORT', 'BoosterT2Adapter']. | Evaluated in module / file scope; state changes may affect later calls. | __all__ |

<a id="f-c0bcadef58d2cf"></a>

#### 10.288 Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py

- Package and format — · python · dashboard Python service. 44 lines.
- Role Booster action interface loader (Stage 17)..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [/opt/ros/kilted/share/rtabmap_launch/launch/rtabmap.launch.py](part_090.md#f-e9333854d2039e), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/mapping/t2_rtabmap.launch.py](part_043.md#f-fa2923243465b1), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_booster_action_interface.py](part_045.md#f-e2e7fd69426624), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py](part_001.md#f-b1c30a4853f325), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](part_004.md#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_detector.launch.py](part_004.md#f-dae915a4421b2f), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_recognition.launch.py](part_004.md#f-793c948038745c), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_video_demo.launch.py](part_004.md#f-c68e358d6c7478), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera.launch.py](part_004.md#f-9c0b10886cd9fb), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_debug.launch.py](part_004.md#f-13e52aa2aab0b6), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_object_detection.launch.py](part_004.md#f-98566ddf439ed0), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/fastener_perception.launch.py](part_004.md#f-0db85cb953607d), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/human_pose.launch.py](part_004.md#f-871a9ae0997856), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/image_debug.launch.py](part_004.md#f-3d9d6403048e53), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/object_detection.launch.py](part_004.md#f-aa5f20674cc1cc), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](part_004.md#f-e0fccce118753b), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](part_004.md#f-f834af64f6229a), [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/bvh_retarget.launch.py](part_013.md#f-20bab7b66c6aae), [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py](part_013.md#f-aafb3d30a808d7), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py](part_014.md#f-ab7dcaba3e372d), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py](part_014.md#f-f46f1032d68a24), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](part_015.md#f-59f27621275924), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](part_016.md#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](part_016.md#f-e98706b933c47e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](part_016.md#f-63e03bf2b6dbae), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py](part_016.md#f-1771fecb1e0bf9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](part_016.md#f-10e859555ab1c9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](part_016.md#f-8942c0cf4469fc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](part_016.md#f-7a98e7cead08cc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py](part_016.md#f-97ac66d7bac17e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](part_016.md#f-5953dae5c4a8a2), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](part_016.md#f-30a8576839ff4e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](part_016.md#f-d3f4ca0512075d), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py](part_016.md#f-5eeda27ce3aef4), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py](part_016.md#f-1c549e9217f03d), [Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py](part_016.md#f-5343c625c91f11).
- Definitions action_package_dir L28, load_action_package L33, create_action_port L41.

**Original source with line numbers**

```python
    1  """Booster action interface loader (Stage 17).
    2  
    3  The dashboard reaches Booster actions only through the Booster application's
    4  own action authority, ``BoosterActionPort`` (``<booster_t2>/python/
    5  booster_t2_actions``), the way it reaches Unitree commands only through
    6  ``R1Robot.command``. This module imports nothing from that package until a
    7  port is built; the package itself imports no ROS 2 or SDK module, and its
    8  hardware backend talks only to the robot's own RPC service.
    9  
   10  The workspace follows ``BOOSTER_T2_ROOT`` (default: this repository). The
   11  port is built with physical execution disabled; nothing here can enable it.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  import os
   17  import sys
   18  from importlib import import_module
   19  from pathlib import Path
   20  from typing import Any, Callable, Optional
   21  
   22  WORKSPACE_ENV = "BOOSTER_T2_ROOT"
   23  # .../booster_t2/dashboard/backend/app/robots/booster_t2/actions.py -> .../booster_t2
   24  DEFAULT_WORKSPACE = Path(__file__).resolve().parents[5]
   25  PACKAGE = "booster_t2_actions"
   26  
   27  
   28  def action_package_dir() -> Path:
   29      root = os.environ.get(WORKSPACE_ENV, "").strip()
   30      return (Path(root).expanduser() if root else DEFAULT_WORKSPACE) / "python"
   31  
   32  
   33  def load_action_package() -> Any:
   34      """Import ``booster_t2_actions`` from the Booster workspace (once)."""
   35      source = str(action_package_dir())
   36      if source not in sys.path:
   37          sys.path.insert(0, source)
   38      return import_module(PACKAGE)
   39  
   40  
   41  def create_action_port(clock: Optional[Callable[[], float]] = None, loader: Callable[[], Any] = load_action_package) -> Any:
   42      """The Booster action port: simulation available, hardware adapter
   43      installed but unconfigured, physical execution disabled."""
   44      return loader().create_port(clock=clock)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster action interface loader (Stage 17). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The dashboard reaches Booster actions only through the Booster application's | Statement / continuation | Contributes The dashboard reaches Booster actions only through the Booster application's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | own action authority, ``BoosterActionPort`` (``&lt;booster_t2&gt;/python/ | Statement / continuation | Contributes own action authority, ``BoosterActionPort`` (``&lt;booster_t2&gt;/python/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | booster_t2_actions``), the way it reaches Unitree commands only through | Statement / continuation | Contributes booster_t2_actions``), the way it reaches Unitree commands only through to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``R1Robot.command``. This module imports nothing from that package until a | Statement / continuation | Contributes ``R1Robot.command``. This module imports nothing from that package until a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | port is built; the package itself imports no ROS 2 or SDK module, and its | Statement / continuation | Contributes port is built; the package itself imports no ROS 2 or SDK module, and its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | hardware backend talks only to the robot's own RPC service. | Statement / continuation | Contributes hardware backend talks only to the robot's own RPC service. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | The workspace follows ``BOOSTER_T2_ROOT`` (default: this repository). The | Statement / continuation | Contributes The workspace follows ``BOOSTER_T2_ROOT`` (default: this repository). The to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | port is built with physical execution disabled; nothing here can enable it. | Statement / continuation | Contributes port is built with physical execution disabled; nothing here can enable it. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from importlib import import_module | Python import | from importlib import import_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | WORKSPACE_ENV = "BOOSTER_T2_ROOT" | Assignment / annotation | Updates WORKSPACE_ENV from 'BOOSTER_T2_ROOT'. | Evaluated in module / file scope; state changes may affect later calls. | WORKSPACE_ENV |
| 23 | # .../booster_t2/dashboard/backend/app/robots/booster_t2/actions.py -&gt; .../booster_t2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | DEFAULT_WORKSPACE = Path(__file__).resolve().parents[5] | Assignment / annotation | Updates DEFAULT_WORKSPACE from Path(__file__).resolve().parents[5]. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_WORKSPACE |
| 25 | PACKAGE = "booster_t2_actions" | Assignment / annotation | Updates PACKAGE from 'booster_t2_actions'. | Evaluated in module / file scope; state changes may affect later calls. | PACKAGE |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def action_package_dir() -&gt; Path: | Function definition | Binds action_package_dir with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | action_package_dir |
| 29 | root = os.environ.get(WORKSPACE_ENV, "").strip() | Assignment / annotation | Updates root from os.environ.get(WORKSPACE_ENV, '').strip(). | Evaluated in action_package_dir; state changes may affect later calls. | root |
| 30 | return (Path(root).expanduser() if root else DEFAULT_WORKSPACE) / "python" | Return | Exits with (Path(root).expanduser() if root else DEFAULT_WORKSPACE) / 'python'. | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def load_action_package() -&gt; Any: | Function definition | Binds load_action_package with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | load_action_package |
| 34 | """Import ``booster_t2_actions`` from the Booster workspace (once).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 35 | source = str(action_package_dir()) | Assignment / annotation | Updates source from str(action_package_dir()). | Evaluated in load_action_package; state changes may affect later calls. | source |
| 36 | if source not in sys.path: | Conditional | Checks source not in sys.path. | Only the matching branch executes in load_action_package. | Branch body |
| 37 | sys.path.insert(0, source) | Function or method call | Applies sys.path.insert to 0, source. | Runs when load_action_package reaches the expression. | sys.path.insert |
| 38 | return import_module(PACKAGE) | Return | Exits with import_module(PACKAGE). | Control and any result return to the caller. | Caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def create_action_port(clock: Optional[Callable[[], float]] = None, loader: Callable[[], Any] = load_action_package) -&gt; Any: | Function definition | Binds create_action_port with arguments clock: Optional[Callable[[], float]]=None, loader: Callable[[], Any]=load_action_package . | Defines the callable during module or class initialization; body runs on invocation. | create_action_port |
| 42 | """The Booster action port: simulation available, hardware adapter | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 | installed but unconfigured, physical execution disabled.""" | Statement / continuation | Contributes installed but unconfigured, physical execution disabled.""" to the surrounding expression, declaration or configuration. | Interpreted in create_action_port; effects depend on adjacent lines. | Enclosing construct |
| 44 | return loader().create_port(clock=clock) | Return | Exits with loader().create_port(clock=clock). | Control and any result return to the caller. | Caller |

<a id="f-77db621e027ce3"></a>

#### 10.289 Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py

- Package and format — · python · dashboard Python service. 284 lines.
- Role Booster T2 dashboard adapter (Stage 07 contract, Stage 08 integration)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/runtime.py](#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/replay/source.py](#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/config.py](part_038.md#f-84ec4e0967b45c), [Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py](part_038.md#f-e2d5c755ffb7b5), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py](part_038.md#f-e93decfa4ce562), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py](part_038.md#f-c7cf3583f2e129), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/__init__.py](#f-147e8a1565d16d), [Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py](part_038.md#f-80c9480cc9dcd6), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7).
- Definitions create_booster_feed L66, default_action_port L84, BoosterT2Adapter L95, __init__ L99, descriptor L110, attach L122, execution_mode L149, runtime_status L156, runtime_evidence L174, _camera_store L183, camera_streams L187, camera_frame L197, audio_source L201, audio_status L205, mapping_source L216, mapping_detail L220, sensor_snapshot L225, safety_facts L236, perception_snapshot L243, navigation_snapshot L249, manipulation_snapshot L258, replay_sources L270, config_fields L279.

**Original source with line numbers**

```python
    1  """Booster T2 dashboard adapter (Stage 07 contract, Stage 08 integration).
    2  
    3  The adapter is the single owner of Booster in the dashboard backend: its
    4  capabilities, its feed, and its paths. ``attach()`` is the one place that
    5  assembles them, once per app, from the existing Booster services of this
    6  package; it adds no command logic:
    7  
    8      telemetry  StatusService  ─┐
    9      teleop     TeleopService  ─┼─ TelemetryFeed: RosManager (ROS 2 → teleop core,
   10      motions    MotionService  ─┘                  dry run) or MockFeed
   11                   └─ BoosterActionPort (Stage 17/18: <booster_t2>/python, simulation)
   12      runtime    the feed (started / stopped by RobotRuntimeManager, Stage 10)
   13  
   14  In ROS mode the action port uses the local SDK bridge. Mock mode retains
   15  validation and simulation without a hardware transport.
   16  """
   17  
   18  from __future__ import annotations
   19  
   20  import logging
   21  from types import MappingProxyType
   22  from pathlib import Path
   23  from typing import Any, Callable, Optional
   24  
   25  from app.models.audio import AudioStatus, AudioStreamState
   26  from app.models.cameras import CameraList
   27  from app.models.robot_api import RobotRuntimeStatus
   28  from app.models.runtime import RuntimeEvidence
   29  from app.models.manipulation import ManipulationSnapshot
   30  from app.models.navigation import NavigationSnapshot
   31  from app.models.perception import PerceptionSnapshot
   32  from app.models.safety import SafetyFact
   33  from app.models.sensors import SensorSnapshot
   34  from app.models.robots import (
   35      RobotDescriptor,
   36  )
   37  from app.robots.base import RobotAdapter
   38  from app.robots.capabilities import summary_from_support
   39  from app.config.schema import FieldSpec
   40  from app.replay.source import ReplaySource
   41  from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths
   42  
   43  # Robot id of every Booster data source and command path in this backend.
   44  BOOSTER_T2_ID = "booster_t2"
   45  
   46  # Stage 10: the feed can be stopped, but the backend's services are bound to
   47  # the attached paths, so ownership cannot move to another robot in-process.
   48  RELEASE_DETAIL = (
   49      "The Booster feed can be stopped, but this backend's services are bound to its paths; "
   50      "restart the backend to host another robot's runtime"
   51  )
   52  
   53  BOOSTER_T2_SUPPORT = MappingProxyType({
   54      "telemetry": "supported",
   55      "teleop": "supported",
   56      "motions": "supported",
   57      "sensors": "supported",
   58      "perception": "unsupported",
   59      "navigation": "unsupported",
   60      "manipulation": "supported",
   61      "audio": "unsupported",
   62      "ai": "unsupported",
   63  })
   64  
   65  
   66  def create_booster_feed(settings):  # type: ignore[no-untyped-def]
   67      """Booster's data source, chosen by the existing ``mock_mode`` setting.
   68  
   69      Imported lazily: the ROS modules load only in ROS mode, and rclpy only
   70      when the RosManager starts.
   71      """
   72      if settings.mock_mode:
   73          from app.robots.booster_t2.mock_feed import MockFeed
   74  
   75          return MockFeed(settings)
   76      from app.robots.booster_t2.ros.ros_manager import RosManager
   77  
   78      return RosManager(settings)
   79  
   80  
   81  _log = logging.getLogger(__name__)
   82  
   83  
   84  def default_action_port() -> Any:
   85      """The Booster action port, or None when its package cannot be loaded (validation only)."""
   86      from app.robots.booster_t2.actions import create_action_port
   87  
   88      try:
   89          return create_action_port()
   90      except (ImportError, OSError) as exc:
   91          _log.warning("Booster action interface not loaded: %s", exc)
   92          return None
   93  
   94  
   95  class BoosterT2Adapter(RobotAdapter):
   96  
   97      capability_map = BOOSTER_T2_SUPPORT
   98  
   99      def __init__(self, *, action_port_factory: Optional[Callable[[], Any]] = None, perception_source: Any = None,
  100                   replay_root: Optional[Path] = None) -> None:
  101          # Builds the Booster action port at attach (tests inject one with a fake clock).
  102          self._action_port_factory = action_port_factory if action_port_factory is not None else default_action_port
  103          # Perception outputs (Stage 25). None in production: no Booster perception source exists yet;
  104          # tests inject deterministic fixtures.
  105          self._perception_source = perception_source
  106          # Section 30 telemetry recordings (Stage 29); tests point it at fixtures.
  107          self._replay_root = replay_root
  108  
  109      @property
  110      def descriptor(self) -> RobotDescriptor:
  111          return RobotDescriptor(
  112              id=BOOSTER_T2_ID,
  113              name="Booster T2",
  114              manufacturer="Booster Robotics",
  115              model="T2",
  116              workspace="/home/member1/robot_project/booster_t2",
  117              adapter="BoosterT2Adapter",
  118              integration_state="active",
  119              capabilities=summary_from_support(self.capability_map),
  120          )
  121  
  122      def attach(self, context: AdapterContext) -> RobotPaths:
  123          """Create the Booster feed (unless injected) and bind the existing services."""
  124          from app.robots.identity import RobotIdentityError, source_robot_id
  125          from app.robots.booster_t2.motion_service import MotionService
  126          from app.robots.booster_t2.status_service import StatusService
  127          from app.robots.booster_t2.teleop_service import TeleopService
  128  
  129          if self._paths.telemetry is not None:
  130              raise AdapterAttachError("Booster T2 is already attached")
  131          feed = context.feed if context.feed is not None else create_booster_feed(context.settings)
  132          served = source_robot_id(feed, "Booster feed")
  133          if served != self.robot_id:
  134              raise RobotIdentityError(f"BoosterT2Adapter cannot attach a feed of {served}")
  135          status = StatusService(context.settings, feed)
  136          actions = self._action_port_factory()
  137          if self._action_port_factory is default_action_port and hasattr(feed, "motion_rpc"):
  138              from app.robots.booster_t2.actions import load_action_package
  139              actions = load_action_package().create_port(rpc_call=feed.motion_rpc, physical_enabled=True)
  140          self._paths = RobotPaths(
  141              telemetry=status,
  142              teleop=TeleopService(context.settings, feed, context.logs, context.active),
  143              motions=MotionService(status, context.logs, context.active, actions=actions, physical=context.physical),
  144              runtime=feed,
  145          )
  146          return self._paths
  147  
  148      @property
  149      def execution_mode(self):
  150          from app.models.common import ExecutionMode
  151          actions = getattr(self._paths.motions, "_actions", None)
  152          if actions is not None and actions.facts().physical_enabled:
  153              return ExecutionMode.PHYSICAL
  154          return super().execution_mode
  155  
  156      def runtime_status(self) -> RobotRuntimeStatus:
  157          source = self.data_source
  158          if source is None:
  159              return RobotRuntimeStatus(
  160                  loaded=False,
  161                  attached=False,
  162                  physical_commands_enabled=False,
  163                  detail="Booster T2 feed not attached in this backend",
  164              )
  165          return RobotRuntimeStatus(
  166              loaded=True,
  167              attached=True,
  168              physical_commands_enabled=bool(self._paths.motions and self._paths.motions.execution().physical_execution),
  169              detail=f"Booster T2 {source.value} feed attached; motion execution availability is reported by the action port",
  170              releasable=False,
  171              release_detail=RELEASE_DETAIL,
  172          )
  173  
  174      def runtime_evidence(self) -> RuntimeEvidence:
  175          """Connection, freshness and issues from the attached feed's snapshot."""
  176          telemetry = self._paths.telemetry
  177          if telemetry is None:
  178              return super().runtime_evidence()
  179          from app.robots.booster_t2.evidence import booster_evidence
  180  
  181          return booster_evidence(telemetry.snapshot())
  182  
  183      def _camera_store(self) -> Any:
  184          # Only the ROS feed has cameras; the mock feed never fakes images.
  185          return getattr(self._paths.runtime, "cameras", None)
  186  
  187      def camera_streams(self) -> CameraList:
  188          """Every camera stream discovered on the ROS 2 graph (head, waist; colour, depth), as received by the ROS feed; reads only."""
  189          store = self._camera_store()
  190          if store is None:
  191              source = self.data_source
  192              detail = ("Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)"
  193                        if source is not None else "Booster T2 feed not attached in this backend")
  194              return CameraList(robot_id=self.robot_id, available=False, detail=detail)
  195          return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/cameras")
  196  
  197      def camera_frame(self, key: str) -> Any:
  198          store = self._camera_store()
  199          return store.frame(key) if store is not None else None
  200  
  201      def audio_source(self) -> Any:
  202          # Only the ROS feed reaches the robot's audio service; the mock feed never fakes sound.
  203          return getattr(self._paths.runtime, "audio", None)
  204  
  205      def audio_status(self, monitor: bool = False) -> AudioStatus:
  206          """The robot's microphone through its audio service (SDK capture protocol, on demand); reads only."""
  207          store = self.audio_source()
  208          if store is None:
  209              detail = ("Mock mode: no microphone (start the dashboard with --ros to hear the robot)"
  210                        if self.data_source is not None else "Booster T2 feed not attached in this backend")
  211              return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=detail)
  212          if monitor:
  213              store.touch()
  214          return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/audio")
  215  
  216      def mapping_source(self) -> Any:
  217          # Only the ROS feed sees the robot's head camera and IMU; the mock feed never fakes a map.
  218          return getattr(self._paths.runtime, "mapping", None)
  219  
  220      def mapping_detail(self) -> str:
  221          if self.data_source is None:
  222              return "Booster T2 feed not attached in this backend"
  223          return "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)"
  224  
  225      def sensor_snapshot(self) -> SensorSnapshot:
  226          """The attached feed's sensor data in the common model (Stage 23); reads only."""
  227          from app.robots.booster_t2.sensors import booster_sensor_snapshot
  228  
  229          telemetry = self._paths.telemetry
  230          snap = telemetry.snapshot() if telemetry is not None else None
  231          if snap is None:
  232              return booster_sensor_snapshot(None, self.capability_support("sensors"))
  233          # The streams this adapter relays itself (Teleop cameras, Perception, microphone); reads only, no capture session.
  234          return booster_sensor_snapshot(snap, self.capability_support("sensors"), cameras=self.camera_streams(), audio=self.audio_status())
  235  
  236      def safety_facts(self) -> list[SafetyFact]:
  237          """What the robot and its application report about safety (Stage 24); reads only."""
  238          from app.robots.booster_t2.safety import booster_safety_facts
  239  
  240          telemetry = self._paths.telemetry
  241          return booster_safety_facts(telemetry.snapshot() if telemetry is not None else None)
  242  
  243      def perception_snapshot(self) -> PerceptionSnapshot:
  244          """Perception outputs in the common model (Stage 25); not reported without a source."""
  245          from app.robots.booster_t2.perception import booster_perception_snapshot
  246  
  247          return booster_perception_snapshot(self._perception_source, self.capability_support("perception"))
  248  
  249      def navigation_snapshot(self) -> NavigationSnapshot:
  250          """No Booster navigation interface (Stage 26): commands refused; the odometry pose is shown."""
  251          if self.availability("navigation").available:
  252              return super().navigation_snapshot()
  253          from app.robots.booster_t2.navigation import booster_navigation_snapshot
  254  
  255          telemetry = self._paths.telemetry
  256          return booster_navigation_snapshot(telemetry.snapshot() if telemetry is not None else None, self.capability_support("navigation"))
  257  
  258      def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
  259          """Booster SDK end-effector actions and arm joint state in the common model (Stage 27); reads only."""
  260          from app.robots.booster_t2.manipulation import booster_manipulation_snapshot
  261  
  262          motions = self._paths.motions if self.availability("motions").available else None
  263          return booster_manipulation_snapshot(
  264              self.sensor_snapshot(),
  265              motions.catalog() if motions is not None else None,
  266              self.capability_support("manipulation"),
  267              perception if perception is not None else self.perception_snapshot(),
  268          )
  269  
  270      def replay_sources(self) -> list[ReplaySource]:
  271          """The Booster core's Section 30 telemetry JSONL directory (read-only; Stage 29)."""
  272          from app.robots.booster_t2.replay import section30_frame
  273  
  274          root = self._replay_root or Path(self.descriptor.workspace) / "logs" / "telemetry"
  275          return [ReplaySource(name="Booster T2 telemetry (Section 30 JSONL)", root=root, pattern="*.jsonl",
  276                               source_type="booster_section30", robot_id=BOOSTER_T2_ID, normalize=section30_frame,
  277                               session_prefix=f"{BOOSTER_T2_ID}-")]
  278  
  279      def config_fields(self) -> list[FieldSpec]:
  280          """Booster-only configuration (Stage 31): its topics, thresholds, teleop defaults and limits."""
  281          from app.robots.booster_t2.config import booster_config_fields
  282  
  283          source = self.replay_sources()[0]
  284          return booster_config_fields(self.descriptor.workspace, str(source.root))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 dashboard adapter (Stage 07 contract, Stage 08 integration). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The adapter is the single owner of Booster in the dashboard backend: its | Statement / continuation | Contributes The adapter is the single owner of Booster in the dashboard backend: its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | capabilities, its feed, and its paths. ``attach()`` is the one place that | Statement / continuation | Contributes capabilities, its feed, and its paths. ``attach()`` is the one place that to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | assembles them, once per app, from the existing Booster services of this | Statement / continuation | Contributes assembles them, once per app, from the existing Booster services of this to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | package; it adds no command logic: | Statement / continuation | Contributes package; it adds no command logic: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | telemetry  StatusService  ─┐ | Statement / continuation | Contributes telemetry StatusService ─┐ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | teleop     TeleopService  ─┼─ TelemetryFeed: RosManager (ROS 2 → teleop core, | Statement / continuation | Contributes teleop TeleopService ─┼─ TelemetryFeed: RosManager (ROS 2 → teleop core, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | motions    MotionService  ─┘                  dry run) or MockFeed | Statement / continuation | Contributes motions MotionService ─┘ dry run) or MockFeed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | └─ BoosterActionPort (Stage 17/18: &lt;booster_t2&gt;/python, simulation) | Statement / continuation | Contributes └─ BoosterActionPort (Stage 17/18: &lt;booster_t2&gt;/python, simulation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | runtime    the feed (started / stopped by RobotRuntimeManager, Stage 10) | Statement / continuation | Contributes runtime the feed (started / stopped by RobotRuntimeManager, Stage 10) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | In ROS mode the action port uses the local SDK bridge. Mock mode retains | Statement / continuation | Contributes In ROS mode the action port uses the local SDK bridge. Mock mode retains to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | validation and simulation without a hardware transport. | Statement / continuation | Contributes validation and simulation without a hardware transport. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from types import MappingProxyType | Python import | from types import MappingProxyType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.audio import AudioStatus, AudioStreamState | Python import | from app.models.audio import AudioStatus, AudioStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.cameras import CameraList | Python import | from app.models.cameras import CameraList | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.robot_api import RobotRuntimeStatus | Python import | from app.models.robot_api import RobotRuntimeStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.runtime import RuntimeEvidence | Python import | from app.models.runtime import RuntimeEvidence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.models.manipulation import ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from app.models.navigation import NavigationSnapshot | Python import | from app.models.navigation import NavigationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.safety import SafetyFact | Python import | from app.models.safety import SafetyFact | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.sensors import SensorSnapshot | Python import | from app.models.sensors import SensorSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.models.robots import ( | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | RobotDescriptor, | Statement / continuation | Contributes RobotDescriptor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.robots.capabilities import summary_from_support | Python import | from app.robots.capabilities import summary_from_support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.replay.source import ReplaySource | Python import | from app.replay.source import ReplaySource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths | Python import | from app.robots.paths import AdapterAttachError, AdapterContext, RobotPaths | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # Robot id of every Booster data source and command path in this backend. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # Stage 10: the feed can be stopped, but the backend's services are bound to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | # the attached paths, so ownership cannot move to another robot in-process. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | RELEASE_DETAIL = ( | Assignment / annotation | Updates RELEASE_DETAIL from "The Booster feed can be stopped, but this backend's services are bound to its paths; restart the backend to host another robot's runtime". | Evaluated in module / file scope; state changes may affect later calls. | RELEASE_DETAIL |
| 49 | "The Booster feed can be stopped, but this backend's services are bound to its paths; " | Statement / continuation | Contributes "The Booster feed can be stopped, but this backend's services are bound to its paths; " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "restart the backend to host another robot's runtime" | Statement / continuation | Contributes "restart the backend to host another robot's runtime" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | BOOSTER_T2_SUPPORT = MappingProxyType({ | Assignment / annotation | Updates BOOSTER_T2_SUPPORT from MappingProxyType({'telemetry': 'supported', 'teleop': 'supported', 'motions': 'supported', 'sensors': 'supported', 'perception': 'unsupported', 'navigation': '…. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_SUPPORT |
| 54 | "telemetry": "supported", | Statement / continuation | Contributes "telemetry": "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "teleop": "supported", | Statement / continuation | Contributes "teleop": "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "motions": "supported", | Statement / continuation | Contributes "motions": "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "sensors": "supported", | Statement / continuation | Contributes "sensors": "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "perception": "unsupported", | Statement / continuation | Contributes "perception": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "navigation": "unsupported", | Statement / continuation | Contributes "navigation": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | "manipulation": "supported", | Statement / continuation | Contributes "manipulation": "supported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "audio": "unsupported", | Statement / continuation | Contributes "audio": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "ai": "unsupported", | Statement / continuation | Contributes "ai": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def create_booster_feed(settings):  # type: ignore[no-untyped-def] | Function definition | Binds create_booster_feed with arguments settings . | Defines the callable during module or class initialization; body runs on invocation. | create_booster_feed |
| 67 | """Booster's data source, chosen by the existing ``mock_mode`` setting. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | Imported lazily: the ROS modules load only in ROS mode, and rclpy only | Statement / continuation | Contributes Imported lazily: the ROS modules load only in ROS mode, and rclpy only to the surrounding expression, declaration or configuration. | Interpreted in create_booster_feed; effects depend on adjacent lines. | Enclosing construct |
| 70 | when the RosManager starts. | Statement / continuation | Contributes when the RosManager starts. to the surrounding expression, declaration or configuration. | Interpreted in create_booster_feed; effects depend on adjacent lines. | Enclosing construct |
| 71 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in create_booster_feed; effects depend on adjacent lines. | Enclosing construct |
| 72 | if settings.mock_mode: | Conditional | Checks settings.mock_mode. | Only the matching branch executes in create_booster_feed. | Branch body |
| 73 | from app.robots.booster_t2.mock_feed import MockFeed | Python import | from app.robots.booster_t2.mock_feed import MockFeed | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | return MockFeed(settings) | Return | Exits with MockFeed(settings). | Control and any result return to the caller. | Caller |
| 76 | from app.robots.booster_t2.ros.ros_manager import RosManager | Python import | from app.robots.booster_t2.ros.ros_manager import RosManager | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | return RosManager(settings) | Return | Exits with RosManager(settings). | Control and any result return to the caller. | Caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | _log = logging.getLogger(__name__) | Assignment / annotation | Updates _log from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | _log |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def default_action_port() -&gt; Any: | Function definition | Binds default_action_port with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | default_action_port |
| 85 | """The Booster action port, or None when its package cannot be loaded (validation only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 86 | from app.robots.booster_t2.actions import create_action_port | Python import | from app.robots.booster_t2.actions import create_action_port | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in default_action_port; effects depend on adjacent lines. | Enclosing construct |
| 89 | return create_action_port() | Return | Exits with create_action_port(). | Control and any result return to the caller. | Caller |
| 90 | except (ImportError, OSError) as exc: | Statement / continuation | Contributes except (ImportError, OSError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in default_action_port; effects depend on adjacent lines. | Enclosing construct |
| 91 | _log.warning("Booster action interface not loaded: %s", exc) | Function or method call | Applies _log.warning to 'Booster action interface not loaded: %s', exc. | Runs when default_action_port reaches the expression. | _log.warning |
| 92 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | class BoosterT2Adapter(RobotAdapter): | Class definition | Binds BoosterT2Adapter with bases RobotAdapter. | Class body is evaluated when the definition is reached. | BoosterT2Adapter |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | capability_map = BOOSTER_T2_SUPPORT | Assignment / annotation | Updates capability_map from BOOSTER_T2_SUPPORT. | Evaluated in BoosterT2Adapter; state changes may affect later calls. | capability_map |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def __init__(self, *, action_port_factory: Optional[Callable[[], Any]] = None, perception_source: Any = None, | Function definition | Binds __init__ with arguments self, *, action_port_factory: Optional[Callable[[], Any]]=None, perception_source: Any=None, replay_root: Optional[Path]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 100 | replay_root: Optional[Path] = None) -&gt; None: | Statement / continuation | Contributes replay_root: Optional[Path] = None) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 101 | # Builds the Booster action port at attach (tests inject one with a fake clock). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | self._action_port_factory = action_port_factory if action_port_factory is not None else default_action_port | Assignment / annotation | Updates self._action_port_factory from action_port_factory if action_port_factory is not None else default_action_port. | Evaluated in BoosterT2Adapter.__init__; state changes may affect later calls. | self._action_port_factory |
| 103 | # Perception outputs (Stage 25). None in production: no Booster perception source exists yet; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | # tests inject deterministic fixtures. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | self._perception_source = perception_source | Assignment / annotation | Updates self._perception_source from perception_source. | Evaluated in BoosterT2Adapter.__init__; state changes may affect later calls. | self._perception_source |
| 106 | # Section 30 telemetry recordings (Stage 29); tests point it at fixtures. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | self._replay_root = replay_root | Assignment / annotation | Updates self._replay_root from replay_root. | Evaluated in BoosterT2Adapter.__init__; state changes may affect later calls. | self._replay_root |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter; effects depend on adjacent lines. | Enclosing construct |
| 110 | def descriptor(self) -&gt; RobotDescriptor: | Function definition | Binds descriptor with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | descriptor |
| 111 | return RobotDescriptor( | Return | Exits with RobotDescriptor(id=BOOSTER_T2_ID, name='Booster T2', manufacturer='Booster Robotics', model='T2', workspace='/home/member1/robot_project/booster…. | Control and any result return to the caller. | Caller |
| 112 | id=BOOSTER_T2_ID, | Statement / continuation | Contributes id=BOOSTER_T2_ID, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 113 | name="Booster T2", | Statement / continuation | Contributes name="Booster T2", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 114 | manufacturer="Booster Robotics", | Statement / continuation | Contributes manufacturer="Booster Robotics", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 115 | model="T2", | Statement / continuation | Contributes model="T2", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 116 | workspace="/home/member1/robot_project/booster_t2", | Statement / continuation | Contributes workspace="/home/member1/robot_project/booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 117 | adapter="BoosterT2Adapter", | Statement / continuation | Contributes adapter="BoosterT2Adapter", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 118 | integration_state="active", | Statement / continuation | Contributes integration_state="active", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 119 | capabilities=summary_from_support(self.capability_map), | Function or method call | Applies summary_from_support to self.capability_map. | Runs when BoosterT2Adapter.descriptor reaches the expression. | summary_from_support |
| 120 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def attach(self, context: AdapterContext) -&gt; RobotPaths: | Function definition | Binds attach with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | attach |
| 123 | """Create the Booster feed (unless injected) and bind the existing services.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 124 | from app.robots.identity import RobotIdentityError, source_robot_id | Python import | from app.robots.identity import RobotIdentityError, source_robot_id | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 125 | from app.robots.booster_t2.motion_service import MotionService | Python import | from app.robots.booster_t2.motion_service import MotionService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 126 | from app.robots.booster_t2.status_service import StatusService | Python import | from app.robots.booster_t2.status_service import StatusService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 127 | from app.robots.booster_t2.teleop_service import TeleopService | Python import | from app.robots.booster_t2.teleop_service import TeleopService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | if self._paths.telemetry is not None: | Conditional | Checks self._paths.telemetry is not None. | Only the matching branch executes in BoosterT2Adapter.attach. | Branch body |
| 130 | raise AdapterAttachError("Booster T2 is already attached") | Exception | Raises AdapterAttachError('Booster T2 is already attached'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 131 | feed = context.feed if context.feed is not None else create_booster_feed(context.settings) | Assignment / annotation | Updates feed from context.feed if context.feed is not None else create_booster_feed(context.settings). | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | feed |
| 132 | served = source_robot_id(feed, "Booster feed") | Assignment / annotation | Updates served from source_robot_id(feed, 'Booster feed'). | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | served |
| 133 | if served != self.robot_id: | Conditional | Checks served != self.robot_id. | Only the matching branch executes in BoosterT2Adapter.attach. | Branch body |
| 134 | raise RobotIdentityError(f"BoosterT2Adapter cannot attach a feed of {served}") | Exception | Raises RobotIdentityError(f'BoosterT2Adapter cannot attach a feed of {served}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 | status = StatusService(context.settings, feed) | Assignment / annotation | Updates status from StatusService(context.settings, feed). | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | status |
| 136 | actions = self._action_port_factory() | Assignment / annotation | Updates actions from self._action_port_factory(). | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | actions |
| 137 | if self._action_port_factory is default_action_port and hasattr(feed, "motion_rpc"): | Conditional | Checks self._action_port_factory is default_action_port and hasattr(feed, 'motion_rpc'). | Only the matching branch executes in BoosterT2Adapter.attach. | Branch body |
| 138 | from app.robots.booster_t2.actions import load_action_package | Python import | from app.robots.booster_t2.actions import load_action_package | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 139 | actions = load_action_package().create_port(rpc_call=feed.motion_rpc, physical_enabled=True) | Assignment / annotation | Updates actions from load_action_package().create_port(rpc_call=feed.motion_rpc, physical_enabled=True). | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | actions |
| 140 | self._paths = RobotPaths( | Assignment / annotation | Updates self._paths from RobotPaths(telemetry=status, teleop=TeleopService(context.settings, feed, context.logs, context.active), motions=MotionService(status, context.logs, context.ac…. | Evaluated in BoosterT2Adapter.attach; state changes may affect later calls. | self._paths |
| 141 | telemetry=status, | Statement / continuation | Contributes telemetry=status, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 142 | teleop=TeleopService(context.settings, feed, context.logs, context.active), | Function or method call | Applies TeleopService to context.settings, feed, context.logs, context.active. | Runs when BoosterT2Adapter.attach reaches the expression. | TeleopService |
| 143 | motions=MotionService(status, context.logs, context.active, actions=actions, physical=context.physical), | Function or method call | Applies MotionService to status, context.logs, context.active. | Runs when BoosterT2Adapter.attach reaches the expression. | MotionService |
| 144 | runtime=feed, | Statement / continuation | Contributes runtime=feed, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 145 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter; effects depend on adjacent lines. | Enclosing construct |
| 149 | def execution_mode(self): | Function definition | Binds execution_mode with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | execution_mode |
| 150 | from app.models.common import ExecutionMode | Python import | from app.models.common import ExecutionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 151 | actions = getattr(self._paths.motions, "_actions", None) | Assignment / annotation | Updates actions from getattr(self._paths.motions, '_actions', None). | Evaluated in BoosterT2Adapter.execution_mode; state changes may affect later calls. | actions |
| 152 | if actions is not None and actions.facts().physical_enabled: | Conditional | Checks actions is not None and actions.facts().physical_enabled. | Only the matching branch executes in BoosterT2Adapter.execution_mode. | Branch body |
| 153 | return ExecutionMode.PHYSICAL | Return | Exits with ExecutionMode.PHYSICAL. | Control and any result return to the caller. | Caller |
| 154 | return super().execution_mode | Return | Exits with super().execution_mode. | Control and any result return to the caller. | Caller |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | def runtime_status(self) -&gt; RobotRuntimeStatus: | Function definition | Binds runtime_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_status |
| 157 | source = self.data_source | Assignment / annotation | Updates source from self.data_source. | Evaluated in BoosterT2Adapter.runtime_status; state changes may affect later calls. | source |
| 158 | if source is None: | Conditional | Checks source is None. | Only the matching branch executes in BoosterT2Adapter.runtime_status. | Branch body |
| 159 | return RobotRuntimeStatus( | Return | Exits with RobotRuntimeStatus(loaded=False, attached=False, physical_commands_enabled=False, detail='Booster T2 feed not attached in this backend'). | Control and any result return to the caller. | Caller |
| 160 | loaded=False, | Statement / continuation | Contributes loaded=False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 161 | attached=False, | Statement / continuation | Contributes attached=False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 162 | physical_commands_enabled=False, | Statement / continuation | Contributes physical_commands_enabled=False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 163 | detail="Booster T2 feed not attached in this backend", | Statement / continuation | Contributes detail="Booster T2 feed not attached in this backend", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 164 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | return RobotRuntimeStatus( | Return | Exits with RobotRuntimeStatus(loaded=True, attached=True, physical_commands_enabled=bool(self._paths.motions and self._paths.motions.execution().physical_e…. | Control and any result return to the caller. | Caller |
| 166 | loaded=True, | Statement / continuation | Contributes loaded=True, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 167 | attached=True, | Statement / continuation | Contributes attached=True, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 168 | physical_commands_enabled=bool(self._paths.motions and self._paths.motions.execution().physical_execution), | Function or method call | Applies bool to self._paths.motions and self._paths.motions.execution().physical_execution. | Runs when BoosterT2Adapter.runtime_status reaches the expression. | bool |
| 169 | detail=f"Booster T2 {source.value} feed attached; motion execution availability is reported by the action port", | Statement / continuation | Contributes detail=f"Booster T2 {source.value} feed attached; motion execution availability is reported by the action port", to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 170 | releasable=False, | Statement / continuation | Contributes releasable=False, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 171 | release_detail=RELEASE_DETAIL, | Statement / continuation | Contributes release_detail=RELEASE_DETAIL, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | def runtime_evidence(self) -&gt; RuntimeEvidence: | Function definition | Binds runtime_evidence with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_evidence |
| 175 | """Connection, freshness and issues from the attached feed's snapshot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 176 | telemetry = self._paths.telemetry | Assignment / annotation | Updates telemetry from self._paths.telemetry. | Evaluated in BoosterT2Adapter.runtime_evidence; state changes may affect later calls. | telemetry |
| 177 | if telemetry is None: | Conditional | Checks telemetry is None. | Only the matching branch executes in BoosterT2Adapter.runtime_evidence. | Branch body |
| 178 | return super().runtime_evidence() | Return | Exits with super().runtime_evidence(). | Control and any result return to the caller. | Caller |
| 179 | from app.robots.booster_t2.evidence import booster_evidence | Python import | from app.robots.booster_t2.evidence import booster_evidence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | return booster_evidence(telemetry.snapshot()) | Return | Exits with booster_evidence(telemetry.snapshot()). | Control and any result return to the caller. | Caller |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | def _camera_store(self) -&gt; Any: | Function definition | Binds _camera_store with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _camera_store |
| 184 | # Only the ROS feed has cameras; the mock feed never fakes images. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | return getattr(self._paths.runtime, "cameras", None) | Return | Exits with getattr(self._paths.runtime, 'cameras', None). | Control and any result return to the caller. | Caller |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | def camera_streams(self) -&gt; CameraList: | Function definition | Binds camera_streams with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | camera_streams |
| 188 | """Every camera stream discovered on the ROS 2 graph (head, waist; colour, depth), as received by the ROS feed; reads only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 189 | store = self._camera_store() | Assignment / annotation | Updates store from self._camera_store(). | Evaluated in BoosterT2Adapter.camera_streams; state changes may affect later calls. | store |
| 190 | if store is None: | Conditional | Checks store is None. | Only the matching branch executes in BoosterT2Adapter.camera_streams. | Branch body |
| 191 | source = self.data_source | Assignment / annotation | Updates source from self.data_source. | Evaluated in BoosterT2Adapter.camera_streams; state changes may affect later calls. | source |
| 192 | detail = ("Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)" | Assignment / annotation | Updates detail from "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)" if source is not None else 'Booster T2 feed not attached in this bac…. | Evaluated in BoosterT2Adapter.camera_streams; state changes may affect later calls. | detail |
| 193 | if source is not None else "Booster T2 feed not attached in this backend") | Statement / continuation | Contributes if source is not None else "Booster T2 feed not attached in this backend") to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.camera_streams; effects depend on adjacent lines. | Enclosing construct |
| 194 | return CameraList(robot_id=self.robot_id, available=False, detail=detail) | Return | Exits with CameraList(robot_id=self.robot_id, available=False, detail=detail). | Control and any result return to the caller. | Caller |
| 195 | return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/cameras") | Return | Exits with store.snapshot(self.robot_id, f'/api/robots/{self.robot_id}/cameras'). | Control and any result return to the caller. | Caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def camera_frame(self, key: str) -&gt; Any: | Function definition | Binds camera_frame with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | camera_frame |
| 198 | store = self._camera_store() | Assignment / annotation | Updates store from self._camera_store(). | Evaluated in BoosterT2Adapter.camera_frame; state changes may affect later calls. | store |
| 199 | return store.frame(key) if store is not None else None | Return | Exits with store.frame(key) if store is not None else None. | Control and any result return to the caller. | Caller |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | def audio_source(self) -&gt; Any: | Function definition | Binds audio_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | audio_source |
| 202 | # Only the ROS feed reaches the robot's audio service; the mock feed never fakes sound. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 203 | return getattr(self._paths.runtime, "audio", None) | Return | Exits with getattr(self._paths.runtime, 'audio', None). | Control and any result return to the caller. | Caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def audio_status(self, monitor: bool = False) -&gt; AudioStatus: | Function definition | Binds audio_status with arguments self, monitor: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | audio_status |
| 206 | """The robot's microphone through its audio service (SDK capture protocol, on demand); reads only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 207 | store = self.audio_source() | Assignment / annotation | Updates store from self.audio_source(). | Evaluated in BoosterT2Adapter.audio_status; state changes may affect later calls. | store |
| 208 | if store is None: | Conditional | Checks store is None. | Only the matching branch executes in BoosterT2Adapter.audio_status. | Branch body |
| 209 | detail = ("Mock mode: no microphone (start the dashboard with --ros to hear the robot)" | Assignment / annotation | Updates detail from 'Mock mode: no microphone (start the dashboard with --ros to hear the robot)' if self.data_source is not None else 'Booster T2 feed not attached in this backen…. | Evaluated in BoosterT2Adapter.audio_status; state changes may affect later calls. | detail |
| 210 | if self.data_source is not None else "Booster T2 feed not attached in this backend") | Statement / continuation | Contributes if self.data_source is not None else "Booster T2 feed not attached in this backend") to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.audio_status; effects depend on adjacent lines. | Enclosing construct |
| 211 | return AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=detail) | Return | Exits with AudioStatus(robot_id=self.robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=detail). | Control and any result return to the caller. | Caller |
| 212 | if monitor: | Conditional | Checks monitor. | Only the matching branch executes in BoosterT2Adapter.audio_status. | Branch body |
| 213 | store.touch() | Function or method call | Applies store.touch to the configured arguments. | Runs when BoosterT2Adapter.audio_status reaches the expression. | store.touch |
| 214 | return store.snapshot(self.robot_id, f"/api/robots/{self.robot_id}/audio") | Return | Exits with store.snapshot(self.robot_id, f'/api/robots/{self.robot_id}/audio'). | Control and any result return to the caller. | Caller |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def mapping_source(self) -&gt; Any: | Function definition | Binds mapping_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_source |
| 217 | # Only the ROS feed sees the robot's head camera and IMU; the mock feed never fakes a map. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 218 | return getattr(self._paths.runtime, "mapping", None) | Return | Exits with getattr(self._paths.runtime, 'mapping', None). | Control and any result return to the caller. | Caller |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | def mapping_detail(self) -&gt; str: | Function definition | Binds mapping_detail with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mapping_detail |
| 221 | if self.data_source is None: | Conditional | Checks self.data_source is None. | Only the matching branch executes in BoosterT2Adapter.mapping_detail. | Branch body |
| 222 | return "Booster T2 feed not attached in this backend" | Return | Exits with 'Booster T2 feed not attached in this backend'. | Control and any result return to the caller. | Caller |
| 223 | return "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)" | Return | Exits with "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)". | Control and any result return to the caller. | Caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | def sensor_snapshot(self) -&gt; SensorSnapshot: | Function definition | Binds sensor_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sensor_snapshot |
| 226 | """The attached feed's sensor data in the common model (Stage 23); reads only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 227 | from app.robots.booster_t2.sensors import booster_sensor_snapshot | Python import | from app.robots.booster_t2.sensors import booster_sensor_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | telemetry = self._paths.telemetry | Assignment / annotation | Updates telemetry from self._paths.telemetry. | Evaluated in BoosterT2Adapter.sensor_snapshot; state changes may affect later calls. | telemetry |
| 230 | snap = telemetry.snapshot() if telemetry is not None else None | Assignment / annotation | Updates snap from telemetry.snapshot() if telemetry is not None else None. | Evaluated in BoosterT2Adapter.sensor_snapshot; state changes may affect later calls. | snap |
| 231 | if snap is None: | Conditional | Checks snap is None. | Only the matching branch executes in BoosterT2Adapter.sensor_snapshot. | Branch body |
| 232 | return booster_sensor_snapshot(None, self.capability_support("sensors")) | Return | Exits with booster_sensor_snapshot(None, self.capability_support('sensors')). | Control and any result return to the caller. | Caller |
| 233 | # The streams this adapter relays itself (Teleop cameras, Perception, microphone); reads only, no capture session. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 234 | return booster_sensor_snapshot(snap, self.capability_support("sensors"), cameras=self.camera_streams(), audio=self.audio_status()) | Return | Exits with booster_sensor_snapshot(snap, self.capability_support('sensors'), cameras=self.camera_streams(), audio=self.audio_status()). | Control and any result return to the caller. | Caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | def safety_facts(self) -&gt; list[SafetyFact]: | Function definition | Binds safety_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | safety_facts |
| 237 | """What the robot and its application report about safety (Stage 24); reads only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 238 | from app.robots.booster_t2.safety import booster_safety_facts | Python import | from app.robots.booster_t2.safety import booster_safety_facts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | telemetry = self._paths.telemetry | Assignment / annotation | Updates telemetry from self._paths.telemetry. | Evaluated in BoosterT2Adapter.safety_facts; state changes may affect later calls. | telemetry |
| 241 | return booster_safety_facts(telemetry.snapshot() if telemetry is not None else None) | Return | Exits with booster_safety_facts(telemetry.snapshot() if telemetry is not None else None). | Control and any result return to the caller. | Caller |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def perception_snapshot(self) -&gt; PerceptionSnapshot: | Function definition | Binds perception_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | perception_snapshot |
| 244 | """Perception outputs in the common model (Stage 25); not reported without a source.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 245 | from app.robots.booster_t2.perception import booster_perception_snapshot | Python import | from app.robots.booster_t2.perception import booster_perception_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | return booster_perception_snapshot(self._perception_source, self.capability_support("perception")) | Return | Exits with booster_perception_snapshot(self._perception_source, self.capability_support('perception')). | Control and any result return to the caller. | Caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | def navigation_snapshot(self) -&gt; NavigationSnapshot: | Function definition | Binds navigation_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | navigation_snapshot |
| 250 | """No Booster navigation interface (Stage 26): commands refused; the odometry pose is shown.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 251 | if self.availability("navigation").available: | Conditional | Checks self.availability('navigation').available. | Only the matching branch executes in BoosterT2Adapter.navigation_snapshot. | Branch body |
| 252 | return super().navigation_snapshot() | Return | Exits with super().navigation_snapshot(). | Control and any result return to the caller. | Caller |
| 253 | from app.robots.booster_t2.navigation import booster_navigation_snapshot | Python import | from app.robots.booster_t2.navigation import booster_navigation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | telemetry = self._paths.telemetry | Assignment / annotation | Updates telemetry from self._paths.telemetry. | Evaluated in BoosterT2Adapter.navigation_snapshot; state changes may affect later calls. | telemetry |
| 256 | return booster_navigation_snapshot(telemetry.snapshot() if telemetry is not None else None, self.capability_support("navigation")) | Return | Exits with booster_navigation_snapshot(telemetry.snapshot() if telemetry is not None else None, self.capability_support('navigation')). | Control and any result return to the caller. | Caller |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -&gt; ManipulationSnapshot: | Function definition | Binds manipulation_snapshot with arguments self, perception: Optional[PerceptionSnapshot]=None . | Defines the callable during module or class initialization; body runs on invocation. | manipulation_snapshot |
| 259 | """Booster SDK end-effector actions and arm joint state in the common model (Stage 27); reads only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 260 | from app.robots.booster_t2.manipulation import booster_manipulation_snapshot | Python import | from app.robots.booster_t2.manipulation import booster_manipulation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | motions = self._paths.motions if self.availability("motions").available else None | Assignment / annotation | Updates motions from self._paths.motions if self.availability('motions').available else None. | Evaluated in BoosterT2Adapter.manipulation_snapshot; state changes may affect later calls. | motions |
| 263 | return booster_manipulation_snapshot( | Return | Exits with booster_manipulation_snapshot(self.sensor_snapshot(), motions.catalog() if motions is not None else None, self.capability_support('manipulation'…. | Control and any result return to the caller. | Caller |
| 264 | self.sensor_snapshot(), | Function or method call | Applies self.sensor_snapshot to the configured arguments. | Runs when BoosterT2Adapter.manipulation_snapshot reaches the expression. | self.sensor_snapshot |
| 265 | motions.catalog() if motions is not None else None, | Function or method call | Applies motions.catalog to the configured arguments. | Runs when BoosterT2Adapter.manipulation_snapshot reaches the expression. | motions.catalog |
| 266 | self.capability_support("manipulation"), | Function or method call | Applies self.capability_support to 'manipulation'. | Runs when BoosterT2Adapter.manipulation_snapshot reaches the expression. | self.capability_support |
| 267 | perception if perception is not None else self.perception_snapshot(), | Function or method call | Applies self.perception_snapshot to the configured arguments. | Runs when BoosterT2Adapter.manipulation_snapshot reaches the expression. | self.perception_snapshot |
| 268 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | def replay_sources(self) -&gt; list[ReplaySource]: | Function definition | Binds replay_sources with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | replay_sources |
| 271 | """The Booster core's Section 30 telemetry JSONL directory (read-only; Stage 29).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 272 | from app.robots.booster_t2.replay import section30_frame | Python import | from app.robots.booster_t2.replay import section30_frame | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | root = self._replay_root or Path(self.descriptor.workspace) / "logs" / "telemetry" | Assignment / annotation | Updates root from self._replay_root or Path(self.descriptor.workspace) / 'logs' / 'telemetry'. | Evaluated in BoosterT2Adapter.replay_sources; state changes may affect later calls. | root |
| 275 | return [ReplaySource(name="Booster T2 telemetry (Section 30 JSONL)", root=root, pattern="*.jsonl", | Return | Exits with [ReplaySource(name='Booster T2 telemetry (Section 30 JSONL)', root=root, pattern='*.jsonl', source_type='booster_section30', robot_id=BOOSTER_T2…. | Control and any result return to the caller. | Caller |
| 276 | source_type="booster_section30", robot_id=BOOSTER_T2_ID, normalize=section30_frame, | Statement / continuation | Contributes source_type="booster_section30", robot_id=BOOSTER_T2_ID, normalize=section30_frame, to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.replay_sources; effects depend on adjacent lines. | Enclosing construct |
| 277 | session_prefix=f"{BOOSTER_T2_ID}-")] | Statement / continuation | Contributes session_prefix=f"{BOOSTER_T2_ID}-")] to the surrounding expression, declaration or configuration. | Interpreted in BoosterT2Adapter.replay_sources; effects depend on adjacent lines. | Enclosing construct |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | def config_fields(self) -&gt; list[FieldSpec]: | Function definition | Binds config_fields with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | config_fields |
| 280 | """Booster-only configuration (Stage 31): its topics, thresholds, teleop defaults and limits.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 281 | from app.robots.booster_t2.config import booster_config_fields | Python import | from app.robots.booster_t2.config import booster_config_fields | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | source = self.replay_sources()[0] | Assignment / annotation | Updates source from self.replay_sources()[0]. | Evaluated in BoosterT2Adapter.config_fields; state changes may affect later calls. | source |
| 284 | return booster_config_fields(self.descriptor.workspace, str(source.root)) | Return | Exits with booster_config_fields(self.descriptor.workspace, str(source.root)). | Control and any result return to the caller. | Caller |

<a id="f-2c0b4738934fe0"></a>

#### 10.290 Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py

- Package and format — · python · dashboard Python service. 406 lines.
- Role Booster T2 microphone for the dashboard (Sensors page, Microphone panel)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py](part_038.md#f-7888c5e1dfb4e6), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions AudioCallError L70, _is_type L78, request_header L86, parse_reply L90, ros_topic L112, frame_matches L119, _dbfs L124, level_dbfs L128, AudioChunk L136, AudioStore L143, AudioSessionController L287, __init__ L71, __init__ L146, touch L167, open_listener L171, close_listener L175, wanted L180, set_setup_error L186, set_state L190, begin_session L195, end_session L205, frame_age_s L213, put_frame L217, chunks_after L237, latest_seq L241, format L245, snapshot L249, __init__ L296, _request L310, step L316, _open L347, _failed L366, _forget L377, close L382, on_frame L397.

**Original source with line numbers**

```python
    1  """Booster T2 microphone for the dashboard (Sensors page, Microphone panel).
    2  
    3  The robot's audio service is reached the way the Booster SDK's
    4  ``AudioManager`` / ``AudioCaptureStream`` reach it (Fake_booster_t2
    5  docs/AUDIO_PROTOCOL.md), over ROS 2 with the wire-identical types of the
    6  ``booster_msgs`` package (ros2_ws/src/booster_sdk_msgs). No SDK is linked:
    7  
    8  * one Booster RPC channel per method: ``/booster/audio/<method>Req`` /
    9    ``...Resp`` (DDS ``rt/booster/audio/...``), ``RpcReqMsg`` / ``RpcRespMsg``
   10    with JSON header and body, correlated by ``uuid``;
   11  * ``register_client`` -> ``init_capture_stream`` -> ``start_capture_stream``,
   12    then ``AudioCaptureFrameTopic`` samples on the topic the service names;
   13    ``stop_capture_stream`` + ``destroy_capture_stream`` when done.
   14  
   15  Sessions are on demand: the API "touches" the lease on every monitored read
   16  and while a listener is connected; ``AudioSessionController`` opens a session
   17  while the lease is held and closes it ``LEASE_S`` after the last read. This
   18  module has no rclpy (``ros/audio_bridge.py`` provides the transport), and no
   19  audio processing beyond the level meter: PCM is relayed as received.
   20  """
   21  
   22  from __future__ import annotations
   23  
   24  import itertools
   25  import json
   26  import logging
   27  import math
   28  import threading
   29  import time
   30  from collections import deque
   31  from dataclasses import dataclass
   32  from typing import Any, Callable, Optional, Sequence
   33  
   34  from app.models.audio import AudioStatus, AudioStreamState
   35  
   36  logger = logging.getLogger(__name__)
   37  
   38  CHANNEL_PREFIX = "rt/booster/audio/"
   39  SERVICE_LABEL = "Booster audio service (rt/booster/audio)"
   40  CAPTURE_STREAM_SESSION = 3  # booster_msgs::audio::SessionType::CAPTURE_STREAM_SESSION
   41  # What the dashboard asks for (the Booster SDK's PcmFormat default); the service may answer otherwise.
   42  REQUESTED_FORMAT = {"sample_rate_hz": 16000, "channels": 1, "bits_per_sample": 16}
   43  METHODS = ("register_client", "init_capture_stream", "start_capture_stream", "stop_capture_stream",
   44             "destroy_capture_stream")
   45  
   46  LEASE_S = 5.0  # a session is kept this long after the last monitored read
   47  STALE_MS = 2000  # LIVE -> STALE without frames for this long
   48  REOPEN_S = 10.0  # no frames for this long: close the session and open a new one
   49  RETRY_S = 2.0  # pause after a failed call before trying again
   50  BUFFER_S = 2.0  # PCM kept for listeners
   51  LEVEL_FRAMES = 10  # level meter window (10 x 20 ms)
   52  SILENCE_DBFS = -120.0
   53  
   54  # Reply timeouts (s). The service must answer stop within 500 ms and destroy within 1 s for the SDK.
   55  CALL_TIMEOUT_S = {"stop_capture_stream": 0.5, "destroy_capture_stream": 1.0}
   56  DEFAULT_TIMEOUT_S = 3.0
   57  
   58  # Return codes as the SDK reports them (docs/AUDIO_PROTOCOL.md section 1.4).
   59  RC_TIMEOUT = 100
   60  RC_BAD_REPLY = 500
   61  
   62  # Keys (and JSON types) a reply must carry, as the SDK checks them.
   63  REQUIRED_KEYS: dict[str, dict[str, type]] = {
   64      "register_client": {"client_id": str},
   65      "init_capture_stream": {"session_id": int, "data_topic_name": str, "raw_enabled": bool, "naec_enabled": bool,
   66                              "actual_raw_format": dict, "actual_naec_format": dict},
   67  }
   68  
   69  
   70  class AudioCallError(Exception):
   71      def __init__(self, method: str, rc: int, message: str = "") -> None:
   72          super().__init__(f"{method}: rc={rc}{' ' + message if message else ''}")
   73          self.method = method
   74          self.rc = rc
   75          self.message = message
   76  
   77  
   78  def _is_type(value: Any, kind: type) -> bool:
   79      if kind is int:
   80          return isinstance(value, int) and not isinstance(value, bool)
   81      if kind is str:
   82          return isinstance(value, str) and value != ""
   83      return isinstance(value, kind)
   84  
   85  
   86  def request_header() -> str:
   87      return json.dumps({"api_id": 0, "expect_response": True})
   88  
   89  
   90  def parse_reply(method: str, header: str, body: str) -> dict[str, Any]:
   91      """A reply's body, or AudioCallError with the code the SDK would return."""
   92      try:
   93          status = json.loads(header or "{}").get("status", 0)
   94      except (ValueError, AttributeError):
   95          raise AudioCallError(method, RC_BAD_REPLY, "reply header is not JSON") from None
   96      if status != 0:
   97          raise AudioCallError(method, int(status) if isinstance(status, int) else RC_BAD_REPLY, "RPC status")
   98      try:
   99          data = json.loads(body or "")
  100      except ValueError:
  101          raise AudioCallError(method, RC_BAD_REPLY, "reply body is not JSON") from None
  102      if not isinstance(data, dict) or not _is_type(data.get("ret_code"), int):
  103          raise AudioCallError(method, RC_BAD_REPLY, "reply has no integer ret_code")
  104      if data["ret_code"] != 0:
  105          raise AudioCallError(method, data["ret_code"], str(data.get("ret_msg", "")))
  106      for key, kind in REQUIRED_KEYS.get(method, {}).items():
  107          if not _is_type(data.get(key), kind):
  108              raise AudioCallError(method, RC_BAD_REPLY, f"reply lacks {key}")
  109      return data
  110  
  111  
  112  def ros_topic(dds_topic: str) -> tuple[str, bool]:
  113      """ROS 2 name of a DDS topic, and whether it must be used verbatim (no ``rt/`` prefix on the wire)."""
  114      if dds_topic.startswith("rt/"):
  115          return "/" + dds_topic[3:], False
  116      return dds_topic, True
  117  
  118  
  119  def frame_matches(session_type: int, session_id: int, client_id: str, want_session: int, want_client: str) -> bool:
  120      """The SDK's filter: only frames of this capture session reach the application."""
  121      return session_type == CAPTURE_STREAM_SESSION and session_id == want_session and client_id == want_client
  122  
  123  
  124  def _dbfs(amplitude: float) -> float:
  125      return max(SILENCE_DBFS, 20 * math.log10(amplitude / 32768.0)) if amplitude > 0 else SILENCE_DBFS
  126  
  127  
  128  def level_dbfs(samples: Sequence[int]) -> tuple[float, float]:
  129      """(RMS, peak) of 16-bit samples in dBFS; -120 for digital silence."""
  130      if not samples:
  131          return SILENCE_DBFS, SILENCE_DBFS
  132      return _dbfs(math.sqrt(sum(s * s for s in samples) / len(samples))), _dbfs(max(abs(s) for s in samples))
  133  
  134  
  135  @dataclass(frozen=True)
  136  class AudioChunk:
  137      seq: int
  138      pcm: bytes  # s16le, interleaved
  139      rate: int
  140      channels: int
  141  
  142  
  143  class AudioStore:
  144      """Session state, recent PCM and the level meter; written by the ROS side, read by the API."""
  145  
  146      def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
  147          self._clock = clock
  148          self._lock = threading.Lock()
  149          self._lease_until = 0.0
  150          self._listeners = 0
  151          self._state = AudioStreamState.IDLE
  152          self._detail = "No capture session (opened while the Microphone panel is shown)"
  153          self._setup_error: Optional[str] = None
  154          self._session_id: Optional[int] = None
  155          self._topic: Optional[str] = None
  156          self._rate: Optional[int] = None
  157          self._channels: Optional[int] = None
  158          self._frames = 0
  159          self._seq = 0
  160          self._last_frame: Optional[float] = None
  161          self._arrivals: deque[float] = deque(maxlen=100)
  162          self._levels: deque[tuple[float, int, int]] = deque(maxlen=LEVEL_FRAMES)  # (sum of squares, count, peak)
  163          self._chunks: deque[AudioChunk] = deque()
  164  
  165      # ---- lease (API side) -----------------------------------------------------------------
  166  
  167      def touch(self) -> None:
  168          with self._lock:
  169              self._lease_until = self._clock() + LEASE_S
  170  
  171      def open_listener(self) -> None:
  172          with self._lock:
  173              self._listeners += 1
  174  
  175      def close_listener(self) -> None:
  176          with self._lock:
  177              self._listeners = max(0, self._listeners - 1)
  178              self._lease_until = max(self._lease_until, self._clock() + LEASE_S)
  179  
  180      def wanted(self) -> bool:
  181          with self._lock:
  182              return self._listeners > 0 or self._clock() < self._lease_until
  183  
  184      # ---- session state (controller side) --------------------------------------------------
  185  
  186      def set_setup_error(self, message: str) -> None:
  187          with self._lock:
  188              self._setup_error = message
  189  
  190      def set_state(self, state: AudioStreamState, detail: str) -> None:
  191          with self._lock:
  192              self._state = state
  193              self._detail = detail
  194  
  195      def begin_session(self, session_id: int, topic: str, rate: int, channels: int) -> None:
  196          with self._lock:
  197              self._state = AudioStreamState.CONNECTING
  198              self._detail = "Capture session open; waiting for the first frame"
  199              self._session_id, self._topic, self._rate, self._channels = session_id, topic, rate, channels
  200              self._last_frame = None
  201              self._arrivals.clear()
  202              self._levels.clear()
  203              self._chunks.clear()
  204  
  205      def end_session(self, state: AudioStreamState, detail: str) -> None:
  206          with self._lock:
  207              self._state, self._detail = state, detail
  208              self._session_id = None
  209              self._last_frame = None
  210              self._levels.clear()
  211              self._chunks.clear()
  212  
  213      def frame_age_s(self) -> Optional[float]:
  214          with self._lock:
  215              return None if self._last_frame is None else self._clock() - self._last_frame
  216  
  217      def put_frame(self, samples: Sequence[int], pcm: bytes, rate: int, channels: int) -> None:
  218          """One frame of the open session (already matched to it)."""
  219          sumsq = sum(s * s for s in samples)
  220          peak = max((abs(s) for s in samples), default=0)
  221          now = self._clock()
  222          with self._lock:
  223              if self._session_id is None:
  224                  return
  225              self._seq += 1
  226              self._frames += 1
  227              self._last_frame = now
  228              self._arrivals.append(now)
  229              self._rate, self._channels = rate, channels
  230              self._levels.append((float(sumsq), len(samples), peak))
  231              self._chunks.append(AudioChunk(self._seq, pcm, rate, channels))
  232              while self._chunks and len(self._chunks) * max(1, len(samples) // max(1, channels)) > BUFFER_S * rate:
  233                  self._chunks.popleft()
  234  
  235      # ---- reads (API side) -----------------------------------------------------------------
  236  
  237      def chunks_after(self, seq: int) -> list[AudioChunk]:
  238          with self._lock:
  239              return [c for c in self._chunks if c.seq > seq]
  240  
  241      def latest_seq(self) -> int:
  242          with self._lock:
  243              return self._seq
  244  
  245      def format(self) -> tuple[Optional[int], Optional[int]]:
  246          with self._lock:
  247              return self._rate, self._channels
  248  
  249      def snapshot(self, robot_id: str, base_url: str) -> AudioStatus:
  250          now = self._clock()
  251          with self._lock:
  252              if self._setup_error is not None:
  253                  return AudioStatus(robot_id=robot_id, available=False, state=AudioStreamState.UNAVAILABLE,
  254                                     detail=self._setup_error, service=SERVICE_LABEL)
  255              state, detail = self._state, self._detail
  256              age = None if self._last_frame is None else now - self._last_frame
  257              if self._session_id is not None and age is not None:
  258                  if age * 1000 < STALE_MS:
  259                      state, detail = AudioStreamState.LIVE, "Receiving the robot's microphone"
  260                  else:
  261                      state, detail = AudioStreamState.STALE, f"No frame for {age:.1f} s"
  262              recent = [t for t in self._arrivals if now - t <= 1.0]
  263              level = peak = None
  264              if self._levels and state in (AudioStreamState.LIVE, AudioStreamState.STALE):
  265                  count = sum(v[1] for v in self._levels)
  266                  level = _dbfs(math.sqrt(sum(v[0] for v in self._levels) / count) if count else 0.0)
  267                  peak = _dbfs(max(v[2] for v in self._levels))
  268              return AudioStatus(
  269                  robot_id=robot_id,
  270                  available=True,
  271                  state=state,
  272                  detail=detail,
  273                  service=SERVICE_LABEL,
  274                  topic=self._topic,
  275                  session_id=self._session_id,
  276                  sample_rate=self._rate,
  277                  channels=self._channels,
  278                  frames=self._frames,
  279                  fps=float(len(recent)) if self._session_id is not None else None,
  280                  age_ms=None if age is None else int(age * 1000),
  281                  level_dbfs=None if level is None else round(level, 1),
  282                  peak_dbfs=None if peak is None else round(peak, 1),
  283                  stream_url=f"{base_url}/stream.wav",
  284              )
  285  
  286  
  287  class AudioSessionController:
  288      """Opens and closes the capture session as the lease asks; ``step`` runs on a worker thread.
  289  
  290      ``call(method, body, timeout)`` sends one RPC and returns the parsed reply
  291      (or raises AudioCallError); ``service_ready()`` says whether the service's
  292      endpoints are on the graph; ``subscribe(dds_topic)`` makes frames of that
  293      topic reach ``on_frame``.
  294      """
  295  
  296      def __init__(self, store: AudioStore, call: Callable[[str, dict, float], dict], service_ready: Callable[[], bool],
  297                   subscribe: Callable[[str], None], clock: Callable[[], float] = time.monotonic) -> None:
  298          self._store = store
  299          self._call = call
  300          self._ready = service_ready
  301          self._subscribe = subscribe
  302          self._clock = clock
  303          self._ids = itertools.count(1)
  304          self._lock = threading.Lock()  # client / session, read by on_frame
  305          self.client_id: Optional[str] = None
  306          self.session_id: Optional[int] = None
  307          self._opened_at = 0.0
  308          self._retry_at = 0.0
  309  
  310      def _request(self, method: str, **fields: Any) -> dict:
  311          body = {"request_id": f"dashboard_{int(time.time() * 1000)}_{next(self._ids)}", **fields}
  312          if self.client_id is not None and method != "register_client":
  313              body["client_id"] = self.client_id
  314          return self._call(method, body, CALL_TIMEOUT_S.get(method, DEFAULT_TIMEOUT_S))
  315  
  316      def step(self) -> None:
  317          now = self._clock()
  318          if not self._store.wanted():
  319              if self.session_id is not None:
  320                  self.close("No capture session (opened while the Microphone panel is shown)")
  321              return
  322          if now < self._retry_at:
  323              return
  324          if not self._ready():
  325              if self.session_id is not None:
  326                  self._forget("The audio service left the network")
  327              self._store.set_state(AudioStreamState.UNAVAILABLE,
  328                                    "No Booster audio service on the network (rt/booster/audio/register_client)")
  329              self._retry_at = now + RETRY_S
  330              return
  331          try:
  332              if self.client_id is None:
  333                  self._store.set_state(AudioStreamState.CONNECTING, "Registering with the audio service")
  334                  self.client_id = self._request("register_client")["client_id"]
  335              if self.session_id is None:
  336                  self._open(now)
  337                  return
  338              age = self._store.frame_age_s()
  339              silent_for = (now - self._opened_at) if age is None else age
  340              if silent_for > REOPEN_S:
  341                  logger.warning("audio: no frame for %.1f s in session %s; reopening", silent_for, self.session_id)
  342                  self.close("Reopening the capture session (no frames)")
  343                  self._retry_at = now + RETRY_S
  344          except AudioCallError as exc:
  345              self._failed(exc, now)
  346  
  347      def _open(self, now: float) -> None:
  348          self._store.set_state(AudioStreamState.CONNECTING, "Opening a capture session")
  349          reply = self._request("init_capture_stream", enable_raw_pcm=True, enable_naec_pcm=False,
  350                                requested_raw_format=dict(REQUESTED_FORMAT))
  351          fmt = reply["actual_raw_format"]
  352          session = reply["session_id"]
  353          topic = reply["data_topic_name"]
  354          self._subscribe(topic)
  355          with self._lock:
  356              self.session_id = session
  357          self._store.begin_session(session, topic, int(fmt.get("sample_rate_hz") or 16000), int(fmt.get("channels") or 1))
  358          self._opened_at = now
  359          try:
  360              self._request("start_capture_stream", session_id=session)
  361          except AudioCallError:
  362              self.close("Start failed")
  363              raise
  364          logger.info("audio: capture session %s open (client %s, frames on %s)", session, self.client_id, topic)
  365  
  366      def _failed(self, exc: AudioCallError, now: float) -> None:
  367          if exc.rc == RC_TIMEOUT:
  368              state, detail = AudioStreamState.UNAVAILABLE, f"The audio service did not answer {exc.method}"
  369          else:
  370              state, detail = AudioStreamState.ERROR, f"The audio service refused {exc.method}: rc={exc.rc} {exc.message}".rstrip()
  371          logger.warning("audio: %s", detail)
  372          # The service may have restarted and forgotten us: register and open again next time.
  373          self._forget(detail, state)
  374          self.client_id = None
  375          self._retry_at = now + RETRY_S
  376  
  377      def _forget(self, detail: str, state: AudioStreamState = AudioStreamState.UNAVAILABLE) -> None:
  378          with self._lock:
  379              self.session_id = None
  380          self._store.end_session(state, detail)
  381  
  382      def close(self, detail: str = "Capture session closed") -> None:
  383          """Stop and destroy the session (best effort: the service may be gone)."""
  384          session = self.session_id
  385          if session is None:
  386              return
  387          with self._lock:
  388              self.session_id = None
  389          for method in ("stop_capture_stream", "destroy_capture_stream"):
  390              try:
  391                  self._request(method, session_id=session)
  392              except AudioCallError as exc:
  393                  logger.info("audio: %s while closing session %s", exc, session)
  394          self._store.end_session(AudioStreamState.IDLE, detail)
  395          logger.info("audio: capture session %s closed", session)
  396  
  397      def on_frame(self, session_type: int, session_id: int, client_id: str, valid: bool, rate: int, channels: int,
  398                   samples: Sequence[int], pcm: bytes) -> None:
  399          """A frame from the subscribed topic; frames of other sessions/clients are ignored (as the SDK does)."""
  400          with self._lock:
  401              want_session, want_client = self.session_id, self.client_id
  402          if want_session is None or want_client is None or not valid:
  403              return
  404          if not frame_matches(session_type, session_id, client_id, want_session, want_client):
  405              return
  406          self._store.put_frame(samples, pcm, rate, channels)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 microphone for the dashboard (Sensors page, Microphone panel). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The robot's audio service is reached the way the Booster SDK's | Statement / continuation | Contributes The robot's audio service is reached the way the Booster SDK's to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``AudioManager`` / ``AudioCaptureStream`` reach it (Fake_booster_t2 | Statement / continuation | Contributes ``AudioManager`` / ``AudioCaptureStream`` reach it (Fake_booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | docs/AUDIO_PROTOCOL.md), over ROS 2 with the wire-identical types of the | Statement / continuation | Contributes docs/AUDIO_PROTOCOL.md), over ROS 2 with the wire-identical types of the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``booster_msgs`` package (ros2_ws/src/booster_sdk_msgs). No SDK is linked: | Statement / continuation | Contributes ``booster_msgs`` package (ros2_ws/src/booster_sdk_msgs). No SDK is linked: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | * one Booster RPC channel per method: ``/booster/audio/&lt;method&gt;Req`` / | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | ``...Resp`` (DDS ``rt/booster/audio/...``), ``RpcReqMsg`` / ``RpcRespMsg`` | Statement / continuation | Contributes ``...Resp`` (DDS ``rt/booster/audio/...``), ``RpcReqMsg`` / ``RpcRespMsg`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | with JSON header and body, correlated by ``uuid``; | Statement / continuation | Contributes with JSON header and body, correlated by ``uuid``; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | * ``register_client`` -&gt; ``init_capture_stream`` -&gt; ``start_capture_stream``, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | then ``AudioCaptureFrameTopic`` samples on the topic the service names; | Statement / continuation | Contributes then ``AudioCaptureFrameTopic`` samples on the topic the service names; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ``stop_capture_stream`` + ``destroy_capture_stream`` when done. | Statement / continuation | Contributes ``stop_capture_stream`` + ``destroy_capture_stream`` when done. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Sessions are on demand: the API "touches" the lease on every monitored read | Statement / continuation | Contributes Sessions are on demand: the API "touches" the lease on every monitored read to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | and while a listener is connected; ``AudioSessionController`` opens a session | Statement / continuation | Contributes and while a listener is connected; ``AudioSessionController`` opens a session to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | while the lease is held and closes it ``LEASE_S`` after the last read. This | Statement / continuation | Contributes while the lease is held and closes it ``LEASE_S`` after the last read. This to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | module has no rclpy (``ros/audio_bridge.py`` provides the transport), and no | Statement / continuation | Contributes module has no rclpy (``ros/audio_bridge.py`` provides the transport), and no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | audio processing beyond the level meter: PCM is relayed as received. | Statement / continuation | Contributes audio processing beyond the level meter: PCM is relayed as received. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | import itertools | Python import | import itertools | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from typing import Any, Callable, Optional, Sequence | Python import | from typing import Any, Callable, Optional, Sequence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | from app.models.audio import AudioStatus, AudioStreamState | Python import | from app.models.audio import AudioStatus, AudioStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | CHANNEL_PREFIX = "rt/booster/audio/" | Assignment / annotation | Updates CHANNEL_PREFIX from 'rt/booster/audio/'. | Evaluated in module / file scope; state changes may affect later calls. | CHANNEL_PREFIX |
| 39 | SERVICE_LABEL = "Booster audio service (rt/booster/audio)" | Assignment / annotation | Updates SERVICE_LABEL from 'Booster audio service (rt/booster/audio)'. | Evaluated in module / file scope; state changes may affect later calls. | SERVICE_LABEL |
| 40 | CAPTURE_STREAM_SESSION = 3  # booster_msgs::audio::SessionType::CAPTURE_STREAM_SESSION | Assignment / annotation | Updates CAPTURE_STREAM_SESSION from 3. | Evaluated in module / file scope; state changes may affect later calls. | CAPTURE_STREAM_SESSION |
| 41 | # What the dashboard asks for (the Booster SDK's PcmFormat default); the service may answer otherwise. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | REQUESTED_FORMAT = {"sample_rate_hz": 16000, "channels": 1, "bits_per_sample": 16} | Assignment / annotation | Updates REQUESTED_FORMAT from {'sample_rate_hz': 16000, 'channels': 1, 'bits_per_sample': 16}. | Evaluated in module / file scope; state changes may affect later calls. | REQUESTED_FORMAT |
| 43 | METHODS = ("register_client", "init_capture_stream", "start_capture_stream", "stop_capture_stream", | Assignment / annotation | Updates METHODS from ('register_client', 'init_capture_stream', 'start_capture_stream', 'stop_capture_stream', 'destroy_capture_stream'). | Evaluated in module / file scope; state changes may affect later calls. | METHODS |
| 44 | "destroy_capture_stream") | Statement / continuation | Contributes "destroy_capture_stream") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | LEASE_S = 5.0  # a session is kept this long after the last monitored read | Assignment / annotation | Updates LEASE_S from 5.0. | Evaluated in module / file scope; state changes may affect later calls. | LEASE_S |
| 47 | STALE_MS = 2000  # LIVE -&gt; STALE without frames for this long | Assignment / annotation | Updates STALE_MS from 2000. | Evaluated in module / file scope; state changes may affect later calls. | STALE_MS |
| 48 | REOPEN_S = 10.0  # no frames for this long: close the session and open a new one | Assignment / annotation | Updates REOPEN_S from 10.0. | Evaluated in module / file scope; state changes may affect later calls. | REOPEN_S |
| 49 | RETRY_S = 2.0  # pause after a failed call before trying again | Assignment / annotation | Updates RETRY_S from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | RETRY_S |
| 50 | BUFFER_S = 2.0  # PCM kept for listeners | Assignment / annotation | Updates BUFFER_S from 2.0. | Evaluated in module / file scope; state changes may affect later calls. | BUFFER_S |
| 51 | LEVEL_FRAMES = 10  # level meter window (10 x 20 ms) | Assignment / annotation | Updates LEVEL_FRAMES from 10. | Evaluated in module / file scope; state changes may affect later calls. | LEVEL_FRAMES |
| 52 | SILENCE_DBFS = -120.0 | Assignment / annotation | Updates SILENCE_DBFS from -120.0. | Evaluated in module / file scope; state changes may affect later calls. | SILENCE_DBFS |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | # Reply timeouts (s). The service must answer stop within 500 ms and destroy within 1 s for the SDK. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | CALL_TIMEOUT_S = {"stop_capture_stream": 0.5, "destroy_capture_stream": 1.0} | Assignment / annotation | Updates CALL_TIMEOUT_S from {'stop_capture_stream': 0.5, 'destroy_capture_stream': 1.0}. | Evaluated in module / file scope; state changes may affect later calls. | CALL_TIMEOUT_S |
| 56 | DEFAULT_TIMEOUT_S = 3.0 | Assignment / annotation | Updates DEFAULT_TIMEOUT_S from 3.0. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_TIMEOUT_S |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | # Return codes as the SDK reports them (docs/AUDIO_PROTOCOL.md section 1.4). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | RC_TIMEOUT = 100 | Assignment / annotation | Updates RC_TIMEOUT from 100. | Evaluated in module / file scope; state changes may affect later calls. | RC_TIMEOUT |
| 60 | RC_BAD_REPLY = 500 | Assignment / annotation | Updates RC_BAD_REPLY from 500. | Evaluated in module / file scope; state changes may affect later calls. | RC_BAD_REPLY |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # Keys (and JSON types) a reply must carry, as the SDK checks them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | REQUIRED_KEYS: dict[str, dict[str, type]] = { | Assignment / annotation | Updates REQUIRED_KEYS from {'register_client': {'client_id': str}, 'init_capture_stream': {'session_id': int, 'data_topic_name': str, 'raw_enabled': bool, 'naec_enabled': bool, 'actual_r…. | Evaluated in module / file scope; state changes may affect later calls. | REQUIRED_KEYS |
| 64 | "register_client": {"client_id": str}, | Statement / continuation | Contributes "register_client": {"client_id": str}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "init_capture_stream": {"session_id": int, "data_topic_name": str, "raw_enabled": bool, "naec_enabled": bool, | Statement / continuation | Contributes "init_capture_stream": {"session_id": int, "data_topic_name": str, "raw_enabled": bool, "naec_enabled": bool, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "actual_raw_format": dict, "actual_naec_format": dict}, | Statement / continuation | Contributes "actual_raw_format": dict, "actual_naec_format": dict}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | class AudioCallError(Exception): | Class definition | Binds AudioCallError with bases Exception. | Class body is evaluated when the definition is reached. | AudioCallError |
| 71 | def __init__(self, method: str, rc: int, message: str = "") -&gt; None: | Function definition | Binds __init__ with arguments self, method: str, rc: int, message: str='' . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 72 | super().__init__(f"{method}: rc={rc}{' ' + message if message else ''}") | Function or method call | Applies super().__init__ to f'{method}: rc={rc}{(' ' + message if message else '')}'. | Runs when AudioCallError.__init__ reaches the expression. | super().__init__ |
| 73 | self.method = method | Assignment / annotation | Updates self.method from method. | Evaluated in AudioCallError.__init__; state changes may affect later calls. | self.method |
| 74 | self.rc = rc | Assignment / annotation | Updates self.rc from rc. | Evaluated in AudioCallError.__init__; state changes may affect later calls. | self.rc |
| 75 | self.message = message | Assignment / annotation | Updates self.message from message. | Evaluated in AudioCallError.__init__; state changes may affect later calls. | self.message |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def _is_type(value: Any, kind: type) -&gt; bool: | Function definition | Binds _is_type with arguments value: Any, kind: type . | Defines the callable during module or class initialization; body runs on invocation. | _is_type |
| 79 | if kind is int: | Conditional | Checks kind is int. | Only the matching branch executes in _is_type. | Branch body |
| 80 | return isinstance(value, int) and not isinstance(value, bool) | Return | Exits with isinstance(value, int) and (not isinstance(value, bool)). | Control and any result return to the caller. | Caller |
| 81 | if kind is str: | Conditional | Checks kind is str. | Only the matching branch executes in _is_type. | Branch body |
| 82 | return isinstance(value, str) and value != "" | Return | Exits with isinstance(value, str) and value != ''. | Control and any result return to the caller. | Caller |
| 83 | return isinstance(value, kind) | Return | Exits with isinstance(value, kind). | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def request_header() -&gt; str: | Function definition | Binds request_header with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | request_header |
| 87 | return json.dumps({"api_id": 0, "expect_response": True}) | Return | Exits with json.dumps({'api_id': 0, 'expect_response': True}). | Control and any result return to the caller. | Caller |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | def parse_reply(method: str, header: str, body: str) -&gt; dict[str, Any]: | Function definition | Binds parse_reply with arguments method: str, header: str, body: str . | Defines the callable during module or class initialization; body runs on invocation. | parse_reply |
| 91 | """A reply's body, or AudioCallError with the code the SDK would return.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 92 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in parse_reply; effects depend on adjacent lines. | Enclosing construct |
| 93 | status = json.loads(header or "{}").get("status", 0) | Assignment / annotation | Updates status from json.loads(header or '{}').get('status', 0). | Evaluated in parse_reply; state changes may affect later calls. | status |
| 94 | except (ValueError, AttributeError): | Statement / continuation | Contributes except (ValueError, AttributeError): to the surrounding expression, declaration or configuration. | Interpreted in parse_reply; effects depend on adjacent lines. | Enclosing construct |
| 95 | raise AudioCallError(method, RC_BAD_REPLY, "reply header is not JSON") from None | Exception | Raises AudioCallError(method, RC_BAD_REPLY, 'reply header is not JSON'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 96 | if status != 0: | Conditional | Checks status != 0. | Only the matching branch executes in parse_reply. | Branch body |
| 97 | raise AudioCallError(method, int(status) if isinstance(status, int) else RC_BAD_REPLY, "RPC status") | Exception | Raises AudioCallError(method, int(status) if isinstance(status, int) else RC_BAD_REPLY, 'RPC status'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 98 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in parse_reply; effects depend on adjacent lines. | Enclosing construct |
| 99 | data = json.loads(body or "") | Assignment / annotation | Updates data from json.loads(body or ''). | Evaluated in parse_reply; state changes may affect later calls. | data |
| 100 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in parse_reply; effects depend on adjacent lines. | Enclosing construct |
| 101 | raise AudioCallError(method, RC_BAD_REPLY, "reply body is not JSON") from None | Exception | Raises AudioCallError(method, RC_BAD_REPLY, 'reply body is not JSON'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 102 | if not isinstance(data, dict) or not _is_type(data.get("ret_code"), int): | Conditional | Checks not isinstance(data, dict) or not _is_type(data.get('ret_code'), int). | Only the matching branch executes in parse_reply. | Branch body |
| 103 | raise AudioCallError(method, RC_BAD_REPLY, "reply has no integer ret_code") | Exception | Raises AudioCallError(method, RC_BAD_REPLY, 'reply has no integer ret_code'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 104 | if data["ret_code"] != 0: | Conditional | Checks data['ret_code'] != 0. | Only the matching branch executes in parse_reply. | Branch body |
| 105 | raise AudioCallError(method, data["ret_code"], str(data.get("ret_msg", ""))) | Exception | Raises AudioCallError(method, data['ret_code'], str(data.get('ret_msg', ''))). | Unwinds until a compatible handler catches it. | Exception handlers |
| 106 | for key, kind in REQUIRED_KEYS.get(method, {}).items(): | Iteration | Binds (key, kind) for members of REQUIRED_KEYS.get(method, {}).items(). | Repeats the enclosed operations in parse_reply. | Loop body |
| 107 | if not _is_type(data.get(key), kind): | Conditional | Checks not _is_type(data.get(key), kind). | Only the matching branch executes in parse_reply. | Branch body |
| 108 | raise AudioCallError(method, RC_BAD_REPLY, f"reply lacks {key}") | Exception | Raises AudioCallError(method, RC_BAD_REPLY, f'reply lacks {key}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 109 | return data | Return | Exits with data. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def ros_topic(dds_topic: str) -&gt; tuple[str, bool]: | Function definition | Binds ros_topic with arguments dds_topic: str . | Defines the callable during module or class initialization; body runs on invocation. | ros_topic |
| 113 | """ROS 2 name of a DDS topic, and whether it must be used verbatim (no ``rt/`` prefix on the wire).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 114 | if dds_topic.startswith("rt/"): | Conditional | Checks dds_topic.startswith('rt/'). | Only the matching branch executes in ros_topic. | Branch body |
| 115 | return "/" + dds_topic[3:], False | Return | Exits with ('/' + dds_topic[3:], False). | Control and any result return to the caller. | Caller |
| 116 | return dds_topic, True | Return | Exits with (dds_topic, True). | Control and any result return to the caller. | Caller |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def frame_matches(session_type: int, session_id: int, client_id: str, want_session: int, want_client: str) -&gt; bool: | Function definition | Binds frame_matches with arguments session_type: int, session_id: int, client_id: str, want_session: int, want_client: str . | Defines the callable during module or class initialization; body runs on invocation. | frame_matches |
| 120 | """The SDK's filter: only frames of this capture session reach the application.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 121 | return session_type == CAPTURE_STREAM_SESSION and session_id == want_session and client_id == want_client | Return | Exits with session_type == CAPTURE_STREAM_SESSION and session_id == want_session and (client_id == want_client). | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def _dbfs(amplitude: float) -&gt; float: | Function definition | Binds _dbfs with arguments amplitude: float . | Defines the callable during module or class initialization; body runs on invocation. | _dbfs |
| 125 | return max(SILENCE_DBFS, 20 * math.log10(amplitude / 32768.0)) if amplitude &gt; 0 else SILENCE_DBFS | Return | Exits with max(SILENCE_DBFS, 20 * math.log10(amplitude / 32768.0)) if amplitude &gt; 0 else SILENCE_DBFS. | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def level_dbfs(samples: Sequence[int]) -&gt; tuple[float, float]: | Function definition | Binds level_dbfs with arguments samples: Sequence[int] . | Defines the callable during module or class initialization; body runs on invocation. | level_dbfs |
| 129 | """(RMS, peak) of 16-bit samples in dBFS; -120 for digital silence.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 130 | if not samples: | Conditional | Checks not samples. | Only the matching branch executes in level_dbfs. | Branch body |
| 131 | return SILENCE_DBFS, SILENCE_DBFS | Return | Exits with (SILENCE_DBFS, SILENCE_DBFS). | Control and any result return to the caller. | Caller |
| 132 | return _dbfs(math.sqrt(sum(s * s for s in samples) / len(samples))), _dbfs(max(abs(s) for s in samples)) | Return | Exits with (_dbfs(math.sqrt(sum((s * s for s in samples)) / len(samples))), _dbfs(max((abs(s) for s in samples)))). | Control and any result return to the caller. | Caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 136 | class AudioChunk: | Class definition | Binds AudioChunk with bases object. | Class body is evaluated when the definition is reached. | AudioChunk |
| 137 | seq: int | Assignment / annotation | Updates seq from (annotation only). | Evaluated in AudioChunk; state changes may affect later calls. | seq |
| 138 | pcm: bytes  # s16le, interleaved | Assignment / annotation | Updates pcm from (annotation only). | Evaluated in AudioChunk; state changes may affect later calls. | pcm |
| 139 | rate: int | Assignment / annotation | Updates rate from (annotation only). | Evaluated in AudioChunk; state changes may affect later calls. | rate |
| 140 | channels: int | Assignment / annotation | Updates channels from (annotation only). | Evaluated in AudioChunk; state changes may affect later calls. | channels |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | class AudioStore: | Class definition | Binds AudioStore with bases object. | Class body is evaluated when the definition is reached. | AudioStore |
| 144 | """Session state, recent PCM and the level meter; written by the ROS side, read by the API.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | def __init__(self, clock: Callable[[], float] = time.monotonic) -&gt; None: | Function definition | Binds __init__ with arguments self, clock: Callable[[], float]=time.monotonic . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 147 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._clock |
| 148 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._lock |
| 149 | self._lease_until = 0.0 | Assignment / annotation | Updates self._lease_until from 0.0. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._lease_until |
| 150 | self._listeners = 0 | Assignment / annotation | Updates self._listeners from 0. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._listeners |
| 151 | self._state = AudioStreamState.IDLE | Assignment / annotation | Updates self._state from AudioStreamState.IDLE. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._state |
| 152 | self._detail = "No capture session (opened while the Microphone panel is shown)" | Assignment / annotation | Updates self._detail from 'No capture session (opened while the Microphone panel is shown)'. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._detail |
| 153 | self._setup_error: Optional[str] = None | Assignment / annotation | Updates self._setup_error from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._setup_error |
| 154 | self._session_id: Optional[int] = None | Assignment / annotation | Updates self._session_id from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._session_id |
| 155 | self._topic: Optional[str] = None | Assignment / annotation | Updates self._topic from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._topic |
| 156 | self._rate: Optional[int] = None | Assignment / annotation | Updates self._rate from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._rate |
| 157 | self._channels: Optional[int] = None | Assignment / annotation | Updates self._channels from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._channels |
| 158 | self._frames = 0 | Assignment / annotation | Updates self._frames from 0. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._frames |
| 159 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._seq |
| 160 | self._last_frame: Optional[float] = None | Assignment / annotation | Updates self._last_frame from None. | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._last_frame |
| 161 | self._arrivals: deque[float] = deque(maxlen=100) | Assignment / annotation | Updates self._arrivals from deque(maxlen=100). | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._arrivals |
| 162 | self._levels: deque[tuple[float, int, int]] = deque(maxlen=LEVEL_FRAMES)  # (sum of squares, count, peak) | Assignment / annotation | Updates self._levels from deque(maxlen=LEVEL_FRAMES). | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._levels |
| 163 | self._chunks: deque[AudioChunk] = deque() | Assignment / annotation | Updates self._chunks from deque(). | Evaluated in AudioStore.__init__; state changes may affect later calls. | self._chunks |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | # ---- lease (API side) ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def touch(self) -&gt; None: | Function definition | Binds touch with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | touch |
| 168 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 169 | self._lease_until = self._clock() + LEASE_S | Assignment / annotation | Updates self._lease_until from self._clock() + LEASE_S. | Evaluated in AudioStore.touch; state changes may affect later calls. | self._lease_until |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | def open_listener(self) -&gt; None: | Function definition | Binds open_listener with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | open_listener |
| 172 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 173 | self._listeners += 1 | Assignment / annotation | Updates self._listeners from 1. | Evaluated in AudioStore.open_listener; state changes may affect later calls. | self._listeners |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | def close_listener(self) -&gt; None: | Function definition | Binds close_listener with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | close_listener |
| 176 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 177 | self._listeners = max(0, self._listeners - 1) | Assignment / annotation | Updates self._listeners from max(0, self._listeners - 1). | Evaluated in AudioStore.close_listener; state changes may affect later calls. | self._listeners |
| 178 | self._lease_until = max(self._lease_until, self._clock() + LEASE_S) | Assignment / annotation | Updates self._lease_until from max(self._lease_until, self._clock() + LEASE_S). | Evaluated in AudioStore.close_listener; state changes may affect later calls. | self._lease_until |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def wanted(self) -&gt; bool: | Function definition | Binds wanted with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | wanted |
| 181 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 182 | return self._listeners &gt; 0 or self._clock() &lt; self._lease_until | Return | Exits with self._listeners &gt; 0 or self._clock() &lt; self._lease_until. | Control and any result return to the caller. | Caller |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | # ---- session state (controller side) -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | def set_setup_error(self, message: str) -&gt; None: | Function definition | Binds set_setup_error with arguments self, message: str . | Defines the callable during module or class initialization; body runs on invocation. | set_setup_error |
| 187 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 188 | self._setup_error = message | Assignment / annotation | Updates self._setup_error from message. | Evaluated in AudioStore.set_setup_error; state changes may affect later calls. | self._setup_error |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | def set_state(self, state: AudioStreamState, detail: str) -&gt; None: | Function definition | Binds set_state with arguments self, state: AudioStreamState, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | set_state |
| 191 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 192 | self._state = state | Assignment / annotation | Updates self._state from state. | Evaluated in AudioStore.set_state; state changes may affect later calls. | self._state |
| 193 | self._detail = detail | Assignment / annotation | Updates self._detail from detail. | Evaluated in AudioStore.set_state; state changes may affect later calls. | self._detail |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | def begin_session(self, session_id: int, topic: str, rate: int, channels: int) -&gt; None: | Function definition | Binds begin_session with arguments self, session_id: int, topic: str, rate: int, channels: int . | Defines the callable during module or class initialization; body runs on invocation. | begin_session |
| 196 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 197 | self._state = AudioStreamState.CONNECTING | Assignment / annotation | Updates self._state from AudioStreamState.CONNECTING. | Evaluated in AudioStore.begin_session; state changes may affect later calls. | self._state |
| 198 | self._detail = "Capture session open; waiting for the first frame" | Assignment / annotation | Updates self._detail from 'Capture session open; waiting for the first frame'. | Evaluated in AudioStore.begin_session; state changes may affect later calls. | self._detail |
| 199 | self._session_id, self._topic, self._rate, self._channels = session_id, topic, rate, channels | Assignment / annotation | Updates (self._session_id, self._topic, self._rate, self._channels) from (session_id, topic, rate, channels). | Evaluated in AudioStore.begin_session; state changes may affect later calls. | (self._session_id, self._topic, self._rate, self._channels) |
| 200 | self._last_frame = None | Assignment / annotation | Updates self._last_frame from None. | Evaluated in AudioStore.begin_session; state changes may affect later calls. | self._last_frame |
| 201 | self._arrivals.clear() | Function or method call | Applies self._arrivals.clear to the configured arguments. | Runs when AudioStore.begin_session reaches the expression. | self._arrivals.clear |
| 202 | self._levels.clear() | Function or method call | Applies self._levels.clear to the configured arguments. | Runs when AudioStore.begin_session reaches the expression. | self._levels.clear |
| 203 | self._chunks.clear() | Function or method call | Applies self._chunks.clear to the configured arguments. | Runs when AudioStore.begin_session reaches the expression. | self._chunks.clear |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def end_session(self, state: AudioStreamState, detail: str) -&gt; None: | Function definition | Binds end_session with arguments self, state: AudioStreamState, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | end_session |
| 206 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 207 | self._state, self._detail = state, detail | Assignment / annotation | Updates (self._state, self._detail) from (state, detail). | Evaluated in AudioStore.end_session; state changes may affect later calls. | (self._state, self._detail) |
| 208 | self._session_id = None | Assignment / annotation | Updates self._session_id from None. | Evaluated in AudioStore.end_session; state changes may affect later calls. | self._session_id |
| 209 | self._last_frame = None | Assignment / annotation | Updates self._last_frame from None. | Evaluated in AudioStore.end_session; state changes may affect later calls. | self._last_frame |
| 210 | self._levels.clear() | Function or method call | Applies self._levels.clear to the configured arguments. | Runs when AudioStore.end_session reaches the expression. | self._levels.clear |
| 211 | self._chunks.clear() | Function or method call | Applies self._chunks.clear to the configured arguments. | Runs when AudioStore.end_session reaches the expression. | self._chunks.clear |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | def frame_age_s(self) -&gt; Optional[float]: | Function definition | Binds frame_age_s with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | frame_age_s |
| 214 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 215 | return None if self._last_frame is None else self._clock() - self._last_frame | Return | Exits with None if self._last_frame is None else self._clock() - self._last_frame. | Control and any result return to the caller. | Caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | def put_frame(self, samples: Sequence[int], pcm: bytes, rate: int, channels: int) -&gt; None: | Function definition | Binds put_frame with arguments self, samples: Sequence[int], pcm: bytes, rate: int, channels: int . | Defines the callable during module or class initialization; body runs on invocation. | put_frame |
| 218 | """One frame of the open session (already matched to it).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 219 | sumsq = sum(s * s for s in samples) | Assignment / annotation | Updates sumsq from sum((s * s for s in samples)). | Evaluated in AudioStore.put_frame; state changes may affect later calls. | sumsq |
| 220 | peak = max((abs(s) for s in samples), default=0) | Assignment / annotation | Updates peak from max((abs(s) for s in samples), default=0). | Evaluated in AudioStore.put_frame; state changes may affect later calls. | peak |
| 221 | now = self._clock() | Assignment / annotation | Updates now from self._clock(). | Evaluated in AudioStore.put_frame; state changes may affect later calls. | now |
| 222 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 223 | if self._session_id is None: | Conditional | Checks self._session_id is None. | Only the matching branch executes in AudioStore.put_frame. | Branch body |
| 224 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 225 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in AudioStore.put_frame; state changes may affect later calls. | self._seq |
| 226 | self._frames += 1 | Assignment / annotation | Updates self._frames from 1. | Evaluated in AudioStore.put_frame; state changes may affect later calls. | self._frames |
| 227 | self._last_frame = now | Assignment / annotation | Updates self._last_frame from now. | Evaluated in AudioStore.put_frame; state changes may affect later calls. | self._last_frame |
| 228 | self._arrivals.append(now) | Function or method call | Applies self._arrivals.append to now. | Runs when AudioStore.put_frame reaches the expression. | self._arrivals.append |
| 229 | self._rate, self._channels = rate, channels | Assignment / annotation | Updates (self._rate, self._channels) from (rate, channels). | Evaluated in AudioStore.put_frame; state changes may affect later calls. | (self._rate, self._channels) |
| 230 | self._levels.append((float(sumsq), len(samples), peak)) | Function or method call | Applies self._levels.append to (float(sumsq), len(samples), peak). | Runs when AudioStore.put_frame reaches the expression. | self._levels.append |
| 231 | self._chunks.append(AudioChunk(self._seq, pcm, rate, channels)) | Function or method call | Applies self._chunks.append to AudioChunk(self._seq, pcm, rate, channels). | Runs when AudioStore.put_frame reaches the expression. | self._chunks.append |
| 232 | while self._chunks and len(self._chunks) * max(1, len(samples) // max(1, channels)) &gt; BUFFER_S * rate: | Conditional loop | Repeats while self._chunks and len(self._chunks) * max(1, len(samples) // max(1, channels)) &gt; BUFFER_S * rate is true. | Runs until the guard changes or control exits. | Loop body |
| 233 | self._chunks.popleft() | Function or method call | Applies self._chunks.popleft to the configured arguments. | Runs when AudioStore.put_frame reaches the expression. | self._chunks.popleft |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | # ---- reads (API side) ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | def chunks_after(self, seq: int) -&gt; list[AudioChunk]: | Function definition | Binds chunks_after with arguments self, seq: int . | Defines the callable during module or class initialization; body runs on invocation. | chunks_after |
| 238 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 239 | return [c for c in self._chunks if c.seq &gt; seq] | Return | Exits with [c for c in self._chunks if c.seq &gt; seq]. | Control and any result return to the caller. | Caller |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | def latest_seq(self) -&gt; int: | Function definition | Binds latest_seq with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | latest_seq |
| 242 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 243 | return self._seq | Return | Exits with self._seq. | Control and any result return to the caller. | Caller |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | def format(self) -&gt; tuple[Optional[int], Optional[int]]: | Function definition | Binds format with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | format |
| 246 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 247 | return self._rate, self._channels | Return | Exits with (self._rate, self._channels). | Control and any result return to the caller. | Caller |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | def snapshot(self, robot_id: str, base_url: str) -&gt; AudioStatus: | Function definition | Binds snapshot with arguments self, robot_id: str, base_url: str . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 250 | now = self._clock() | Assignment / annotation | Updates now from self._clock(). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | now |
| 251 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 252 | if self._setup_error is not None: | Conditional | Checks self._setup_error is not None. | Only the matching branch executes in AudioStore.snapshot. | Branch body |
| 253 | return AudioStatus(robot_id=robot_id, available=False, state=AudioStreamState.UNAVAILABLE, | Return | Exits with AudioStatus(robot_id=robot_id, available=False, state=AudioStreamState.UNAVAILABLE, detail=self._setup_error, service=SERVICE_LABEL). | Control and any result return to the caller. | Caller |
| 254 | detail=self._setup_error, service=SERVICE_LABEL) | Statement / continuation | Contributes detail=self._setup_error, service=SERVICE_LABEL) to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 255 | state, detail = self._state, self._detail | Assignment / annotation | Updates (state, detail) from (self._state, self._detail). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | (state, detail) |
| 256 | age = None if self._last_frame is None else now - self._last_frame | Assignment / annotation | Updates age from None if self._last_frame is None else now - self._last_frame. | Evaluated in AudioStore.snapshot; state changes may affect later calls. | age |
| 257 | if self._session_id is not None and age is not None: | Conditional | Checks self._session_id is not None and age is not None. | Only the matching branch executes in AudioStore.snapshot. | Branch body |
| 258 | if age * 1000 &lt; STALE_MS: | Conditional | Checks age * 1000 &lt; STALE_MS. | Only the matching branch executes in AudioStore.snapshot. | Branch body |
| 259 | state, detail = AudioStreamState.LIVE, "Receiving the robot's microphone" | Assignment / annotation | Updates (state, detail) from (AudioStreamState.LIVE, "Receiving the robot's microphone"). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | (state, detail) |
| 260 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 261 | state, detail = AudioStreamState.STALE, f"No frame for {age:.1f} s" | Assignment / annotation | Updates (state, detail) from (AudioStreamState.STALE, f'No frame for {age:.1f} s'). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | (state, detail) |
| 262 | recent = [t for t in self._arrivals if now - t &lt;= 1.0] | Assignment / annotation | Updates recent from [t for t in self._arrivals if now - t &lt;= 1.0]. | Evaluated in AudioStore.snapshot; state changes may affect later calls. | recent |
| 263 | level = peak = None | Assignment / annotation | Updates level, peak from None. | Evaluated in AudioStore.snapshot; state changes may affect later calls. | level, peak |
| 264 | if self._levels and state in (AudioStreamState.LIVE, AudioStreamState.STALE): | Conditional | Checks self._levels and state in (AudioStreamState.LIVE, AudioStreamState.STALE). | Only the matching branch executes in AudioStore.snapshot. | Branch body |
| 265 | count = sum(v[1] for v in self._levels) | Assignment / annotation | Updates count from sum((v[1] for v in self._levels)). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | count |
| 266 | level = _dbfs(math.sqrt(sum(v[0] for v in self._levels) / count) if count else 0.0) | Assignment / annotation | Updates level from _dbfs(math.sqrt(sum((v[0] for v in self._levels)) / count) if count else 0.0). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | level |
| 267 | peak = _dbfs(max(v[2] for v in self._levels)) | Assignment / annotation | Updates peak from _dbfs(max((v[2] for v in self._levels))). | Evaluated in AudioStore.snapshot; state changes may affect later calls. | peak |
| 268 | return AudioStatus( | Return | Exits with AudioStatus(robot_id=robot_id, available=True, state=state, detail=detail, service=SERVICE_LABEL, topic=self._topic, session_id=self._session_id…. | Control and any result return to the caller. | Caller |
| 269 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 270 | available=True, | Statement / continuation | Contributes available=True, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 271 | state=state, | Statement / continuation | Contributes state=state, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 272 | detail=detail, | Statement / continuation | Contributes detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 273 | service=SERVICE_LABEL, | Statement / continuation | Contributes service=SERVICE_LABEL, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 274 | topic=self._topic, | Statement / continuation | Contributes topic=self._topic, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 275 | session_id=self._session_id, | Statement / continuation | Contributes session_id=self._session_id, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 276 | sample_rate=self._rate, | Statement / continuation | Contributes sample_rate=self._rate, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 277 | channels=self._channels, | Statement / continuation | Contributes channels=self._channels, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 278 | frames=self._frames, | Statement / continuation | Contributes frames=self._frames, to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 279 | fps=float(len(recent)) if self._session_id is not None else None, | Function or method call | Applies float to len(recent). | Runs when AudioStore.snapshot reaches the expression. | float |
| 280 | age_ms=None if age is None else int(age * 1000), | Function or method call | Applies int to age * 1000. | Runs when AudioStore.snapshot reaches the expression. | int |
| 281 | level_dbfs=None if level is None else round(level, 1), | Function or method call | Applies round to level, 1. | Runs when AudioStore.snapshot reaches the expression. | round |
| 282 | peak_dbfs=None if peak is None else round(peak, 1), | Function or method call | Applies round to peak, 1. | Runs when AudioStore.snapshot reaches the expression. | round |
| 283 | stream_url=f"{base_url}/stream.wav", | Statement / continuation | Contributes stream_url=f"{base_url}/stream.wav", to the surrounding expression, declaration or configuration. | Interpreted in AudioStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 284 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | class AudioSessionController: | Class definition | Binds AudioSessionController with bases object. | Class body is evaluated when the definition is reached. | AudioSessionController |
| 288 | """Opens and closes the capture session as the lease asks; ``step`` runs on a worker thread. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | ``call(method, body, timeout)`` sends one RPC and returns the parsed reply | Statement / continuation | Contributes ``call(method, body, timeout)`` sends one RPC and returns the parsed reply to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController; effects depend on adjacent lines. | Enclosing construct |
| 291 | (or raises AudioCallError); ``service_ready()`` says whether the service's | Statement / continuation | Contributes (or raises AudioCallError); ``service_ready()`` says whether the service's to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController; effects depend on adjacent lines. | Enclosing construct |
| 292 | endpoints are on the graph; ``subscribe(dds_topic)`` makes frames of that | Statement / continuation | Contributes endpoints are on the graph; ``subscribe(dds_topic)`` makes frames of that to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController; effects depend on adjacent lines. | Enclosing construct |
| 293 | topic reach ``on_frame``. | Statement / continuation | Contributes topic reach ``on_frame``. to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController; effects depend on adjacent lines. | Enclosing construct |
| 294 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController; effects depend on adjacent lines. | Enclosing construct |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | def __init__(self, store: AudioStore, call: Callable[[str, dict, float], dict], service_ready: Callable[[], bool], | Function definition | Binds __init__ with arguments self, store: AudioStore, call: Callable[[str, dict, float], dict], service_ready: Callable[[], bool], subscribe: Callable[[str], … . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 297 | subscribe: Callable[[str], None], clock: Callable[[], float] = time.monotonic) -&gt; None: | Statement / continuation | Contributes subscribe: Callable[[str], None], clock: Callable[[], float] = time.monotonic) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.__init__; effects depend on adjacent lines. | Enclosing construct |
| 298 | self._store = store | Assignment / annotation | Updates self._store from store. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._store |
| 299 | self._call = call | Assignment / annotation | Updates self._call from call. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._call |
| 300 | self._ready = service_ready | Assignment / annotation | Updates self._ready from service_ready. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._ready |
| 301 | self._subscribe = subscribe | Assignment / annotation | Updates self._subscribe from subscribe. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._subscribe |
| 302 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._clock |
| 303 | self._ids = itertools.count(1) | Assignment / annotation | Updates self._ids from itertools.count(1). | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._ids |
| 304 | self._lock = threading.Lock()  # client / session, read by on_frame | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._lock |
| 305 | self.client_id: Optional[str] = None | Assignment / annotation | Updates self.client_id from None. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self.client_id |
| 306 | self.session_id: Optional[int] = None | Assignment / annotation | Updates self.session_id from None. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self.session_id |
| 307 | self._opened_at = 0.0 | Assignment / annotation | Updates self._opened_at from 0.0. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._opened_at |
| 308 | self._retry_at = 0.0 | Assignment / annotation | Updates self._retry_at from 0.0. | Evaluated in AudioSessionController.__init__; state changes may affect later calls. | self._retry_at |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | def _request(self, method: str, **fields: Any) -&gt; dict: | Function definition | Binds _request with arguments self, method: str, **fields: Any . | Defines the callable during module or class initialization; body runs on invocation. | _request |
| 311 | body = {"request_id": f"dashboard_{int(time.time() * 1000)}_{next(self._ids)}", **fields} | Assignment / annotation | Updates body from {'request_id': f'dashboard_{int(time.time() * 1000)}_{next(self._ids)}', **fields}. | Evaluated in AudioSessionController._request; state changes may affect later calls. | body |
| 312 | if self.client_id is not None and method != "register_client": | Conditional | Checks self.client_id is not None and method != 'register_client'. | Only the matching branch executes in AudioSessionController._request. | Branch body |
| 313 | body["client_id"] = self.client_id | Assignment / annotation | Updates body['client_id'] from self.client_id. | Evaluated in AudioSessionController._request; state changes may affect later calls. | body['client_id'] |
| 314 | return self._call(method, body, CALL_TIMEOUT_S.get(method, DEFAULT_TIMEOUT_S)) | Return | Exits with self._call(method, body, CALL_TIMEOUT_S.get(method, DEFAULT_TIMEOUT_S)). | Control and any result return to the caller. | Caller |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | def step(self) -&gt; None: | Function definition | Binds step with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 317 | now = self._clock() | Assignment / annotation | Updates now from self._clock(). | Evaluated in AudioSessionController.step; state changes may affect later calls. | now |
| 318 | if not self._store.wanted(): | Conditional | Checks not self._store.wanted(). | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 319 | if self.session_id is not None: | Conditional | Checks self.session_id is not None. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 320 | self.close("No capture session (opened while the Microphone panel is shown)") | Function or method call | Applies self.close to 'No capture session (opened while the Microphone panel is shown)'. | Runs when AudioSessionController.step reaches the expression. | self.close |
| 321 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 322 | if now &lt; self._retry_at: | Conditional | Checks now &lt; self._retry_at. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 323 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 324 | if not self._ready(): | Conditional | Checks not self._ready(). | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 325 | if self.session_id is not None: | Conditional | Checks self.session_id is not None. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 326 | self._forget("The audio service left the network") | Function or method call | Applies self._forget to 'The audio service left the network'. | Runs when AudioSessionController.step reaches the expression. | self._forget |
| 327 | self._store.set_state(AudioStreamState.UNAVAILABLE, | Function or method call | Applies self._store.set_state to AudioStreamState.UNAVAILABLE, 'No Booster audio service on the network (rt/booster/audio/register_client)'. | Runs when AudioSessionController.step reaches the expression. | self._store.set_state |
| 328 | "No Booster audio service on the network (rt/booster/audio/register_client)") | Statement / continuation | Contributes "No Booster audio service on the network (rt/booster/audio/register_client)") to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.step; effects depend on adjacent lines. | Enclosing construct |
| 329 | self._retry_at = now + RETRY_S | Assignment / annotation | Updates self._retry_at from now + RETRY_S. | Evaluated in AudioSessionController.step; state changes may affect later calls. | self._retry_at |
| 330 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 331 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.step; effects depend on adjacent lines. | Enclosing construct |
| 332 | if self.client_id is None: | Conditional | Checks self.client_id is None. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 333 | self._store.set_state(AudioStreamState.CONNECTING, "Registering with the audio service") | Function or method call | Applies self._store.set_state to AudioStreamState.CONNECTING, 'Registering with the audio service'. | Runs when AudioSessionController.step reaches the expression. | self._store.set_state |
| 334 | self.client_id = self._request("register_client")["client_id"] | Assignment / annotation | Updates self.client_id from self._request('register_client')['client_id']. | Evaluated in AudioSessionController.step; state changes may affect later calls. | self.client_id |
| 335 | if self.session_id is None: | Conditional | Checks self.session_id is None. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 336 | self._open(now) | Function or method call | Applies self._open to now. | Runs when AudioSessionController.step reaches the expression. | self._open |
| 337 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 338 | age = self._store.frame_age_s() | Assignment / annotation | Updates age from self._store.frame_age_s(). | Evaluated in AudioSessionController.step; state changes may affect later calls. | age |
| 339 | silent_for = (now - self._opened_at) if age is None else age | Assignment / annotation | Updates silent_for from now - self._opened_at if age is None else age. | Evaluated in AudioSessionController.step; state changes may affect later calls. | silent_for |
| 340 | if silent_for &gt; REOPEN_S: | Conditional | Checks silent_for &gt; REOPEN_S. | Only the matching branch executes in AudioSessionController.step. | Branch body |
| 341 | logger.warning("audio: no frame for %.1f s in session %s; reopening", silent_for, self.session_id) | Function or method call | Applies logger.warning to 'audio: no frame for %.1f s in session %s; reopening', silent_for, self.session_id. | Runs when AudioSessionController.step reaches the expression. | logger.warning |
| 342 | self.close("Reopening the capture session (no frames)") | Function or method call | Applies self.close to 'Reopening the capture session (no frames)'. | Runs when AudioSessionController.step reaches the expression. | self.close |
| 343 | self._retry_at = now + RETRY_S | Assignment / annotation | Updates self._retry_at from now + RETRY_S. | Evaluated in AudioSessionController.step; state changes may affect later calls. | self._retry_at |
| 344 | except AudioCallError as exc: | Statement / continuation | Contributes except AudioCallError as exc: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.step; effects depend on adjacent lines. | Enclosing construct |
| 345 | self._failed(exc, now) | Function or method call | Applies self._failed to exc, now. | Runs when AudioSessionController.step reaches the expression. | self._failed |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | def _open(self, now: float) -&gt; None: | Function definition | Binds _open with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _open |
| 348 | self._store.set_state(AudioStreamState.CONNECTING, "Opening a capture session") | Function or method call | Applies self._store.set_state to AudioStreamState.CONNECTING, 'Opening a capture session'. | Runs when AudioSessionController._open reaches the expression. | self._store.set_state |
| 349 | reply = self._request("init_capture_stream", enable_raw_pcm=True, enable_naec_pcm=False, | Assignment / annotation | Updates reply from self._request('init_capture_stream', enable_raw_pcm=True, enable_naec_pcm=False, requested_raw_format=dict(REQUESTED_FORMAT)). | Evaluated in AudioSessionController._open; state changes may affect later calls. | reply |
| 350 | requested_raw_format=dict(REQUESTED_FORMAT)) | Function or method call | Applies dict to REQUESTED_FORMAT. | Runs when AudioSessionController._open reaches the expression. | dict |
| 351 | fmt = reply["actual_raw_format"] | Assignment / annotation | Updates fmt from reply['actual_raw_format']. | Evaluated in AudioSessionController._open; state changes may affect later calls. | fmt |
| 352 | session = reply["session_id"] | Assignment / annotation | Updates session from reply['session_id']. | Evaluated in AudioSessionController._open; state changes may affect later calls. | session |
| 353 | topic = reply["data_topic_name"] | Assignment / annotation | Updates topic from reply['data_topic_name']. | Evaluated in AudioSessionController._open; state changes may affect later calls. | topic |
| 354 | self._subscribe(topic) | Function or method call | Applies self._subscribe to topic. | Runs when AudioSessionController._open reaches the expression. | self._subscribe |
| 355 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 356 | self.session_id = session | Assignment / annotation | Updates self.session_id from session. | Evaluated in AudioSessionController._open; state changes may affect later calls. | self.session_id |
| 357 | self._store.begin_session(session, topic, int(fmt.get("sample_rate_hz") or 16000), int(fmt.get("channels") or 1)) | Function or method call | Applies self._store.begin_session to session, topic, int(fmt.get('sample_rate_hz') or 16000), int(fmt.get('channels') or 1). | Runs when AudioSessionController._open reaches the expression. | self._store.begin_session |
| 358 | self._opened_at = now | Assignment / annotation | Updates self._opened_at from now. | Evaluated in AudioSessionController._open; state changes may affect later calls. | self._opened_at |
| 359 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController._open; effects depend on adjacent lines. | Enclosing construct |
| 360 | self._request("start_capture_stream", session_id=session) | Function or method call | Applies self._request to 'start_capture_stream'. | Runs when AudioSessionController._open reaches the expression. | self._request |
| 361 | except AudioCallError: | Statement / continuation | Contributes except AudioCallError: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController._open; effects depend on adjacent lines. | Enclosing construct |
| 362 | self.close("Start failed") | Function or method call | Applies self.close to 'Start failed'. | Runs when AudioSessionController._open reaches the expression. | self.close |
| 363 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 364 | logger.info("audio: capture session %s open (client %s, frames on %s)", session, self.client_id, topic) | Function or method call | Applies logger.info to 'audio: capture session %s open (client %s, frames on %s)', session, self.client_id, topic. | Runs when AudioSessionController._open reaches the expression. | logger.info |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | def _failed(self, exc: AudioCallError, now: float) -&gt; None: | Function definition | Binds _failed with arguments self, exc: AudioCallError, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _failed |
| 367 | if exc.rc == RC_TIMEOUT: | Conditional | Checks exc.rc == RC_TIMEOUT. | Only the matching branch executes in AudioSessionController._failed. | Branch body |
| 368 | state, detail = AudioStreamState.UNAVAILABLE, f"The audio service did not answer {exc.method}" | Assignment / annotation | Updates (state, detail) from (AudioStreamState.UNAVAILABLE, f'The audio service did not answer {exc.method}'). | Evaluated in AudioSessionController._failed; state changes may affect later calls. | (state, detail) |
| 369 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController._failed; effects depend on adjacent lines. | Enclosing construct |
| 370 | state, detail = AudioStreamState.ERROR, f"The audio service refused {exc.method}: rc={exc.rc} {exc.message}".rstrip() | Assignment / annotation | Updates (state, detail) from (AudioStreamState.ERROR, f'The audio service refused {exc.method}: rc={exc.rc} {exc.message}'.rstrip()). | Evaluated in AudioSessionController._failed; state changes may affect later calls. | (state, detail) |
| 371 | logger.warning("audio: %s", detail) | Function or method call | Applies logger.warning to 'audio: %s', detail. | Runs when AudioSessionController._failed reaches the expression. | logger.warning |
| 372 | # The service may have restarted and forgotten us: register and open again next time. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 373 | self._forget(detail, state) | Function or method call | Applies self._forget to detail, state. | Runs when AudioSessionController._failed reaches the expression. | self._forget |
| 374 | self.client_id = None | Assignment / annotation | Updates self.client_id from None. | Evaluated in AudioSessionController._failed; state changes may affect later calls. | self.client_id |
| 375 | self._retry_at = now + RETRY_S | Assignment / annotation | Updates self._retry_at from now + RETRY_S. | Evaluated in AudioSessionController._failed; state changes may affect later calls. | self._retry_at |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | def _forget(self, detail: str, state: AudioStreamState = AudioStreamState.UNAVAILABLE) -&gt; None: | Function definition | Binds _forget with arguments self, detail: str, state: AudioStreamState=AudioStreamState.UNAVAILABLE . | Defines the callable during module or class initialization; body runs on invocation. | _forget |
| 378 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 379 | self.session_id = None | Assignment / annotation | Updates self.session_id from None. | Evaluated in AudioSessionController._forget; state changes may affect later calls. | self.session_id |
| 380 | self._store.end_session(state, detail) | Function or method call | Applies self._store.end_session to state, detail. | Runs when AudioSessionController._forget reaches the expression. | self._store.end_session |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | def close(self, detail: str = "Capture session closed") -&gt; None: | Function definition | Binds close with arguments self, detail: str='Capture session closed' . | Defines the callable during module or class initialization; body runs on invocation. | close |
| 383 | """Stop and destroy the session (best effort: the service may be gone).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 384 | session = self.session_id | Assignment / annotation | Updates session from self.session_id. | Evaluated in AudioSessionController.close; state changes may affect later calls. | session |
| 385 | if session is None: | Conditional | Checks session is None. | Only the matching branch executes in AudioSessionController.close. | Branch body |
| 386 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 387 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 388 | self.session_id = None | Assignment / annotation | Updates self.session_id from None. | Evaluated in AudioSessionController.close; state changes may affect later calls. | self.session_id |
| 389 | for method in ("stop_capture_stream", "destroy_capture_stream"): | Iteration | Binds method for members of ('stop_capture_stream', 'destroy_capture_stream'). | Repeats the enclosed operations in AudioSessionController.close. | Loop body |
| 390 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.close; effects depend on adjacent lines. | Enclosing construct |
| 391 | self._request(method, session_id=session) | Function or method call | Applies self._request to method. | Runs when AudioSessionController.close reaches the expression. | self._request |
| 392 | except AudioCallError as exc: | Statement / continuation | Contributes except AudioCallError as exc: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.close; effects depend on adjacent lines. | Enclosing construct |
| 393 | logger.info("audio: %s while closing session %s", exc, session) | Function or method call | Applies logger.info to 'audio: %s while closing session %s', exc, session. | Runs when AudioSessionController.close reaches the expression. | logger.info |
| 394 | self._store.end_session(AudioStreamState.IDLE, detail) | Function or method call | Applies self._store.end_session to AudioStreamState.IDLE, detail. | Runs when AudioSessionController.close reaches the expression. | self._store.end_session |
| 395 | logger.info("audio: capture session %s closed", session) | Function or method call | Applies logger.info to 'audio: capture session %s closed', session. | Runs when AudioSessionController.close reaches the expression. | logger.info |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | def on_frame(self, session_type: int, session_id: int, client_id: str, valid: bool, rate: int, channels: int, | Function definition | Binds on_frame with arguments self, session_type: int, session_id: int, client_id: str, valid: bool, rate: int, channels: int, samples: Sequence[int], pcm: byt… . | Defines the callable during module or class initialization; body runs on invocation. | on_frame |
| 398 | samples: Sequence[int], pcm: bytes) -&gt; None: | Statement / continuation | Contributes samples: Sequence[int], pcm: bytes) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in AudioSessionController.on_frame; effects depend on adjacent lines. | Enclosing construct |
| 399 | """A frame from the subscribed topic; frames of other sessions/clients are ignored (as the SDK does).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 400 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 401 | want_session, want_client = self.session_id, self.client_id | Assignment / annotation | Updates (want_session, want_client) from (self.session_id, self.client_id). | Evaluated in AudioSessionController.on_frame; state changes may affect later calls. | (want_session, want_client) |
| 402 | if want_session is None or want_client is None or not valid: | Conditional | Checks want_session is None or want_client is None or (not valid). | Only the matching branch executes in AudioSessionController.on_frame. | Branch body |
| 403 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 404 | if not frame_matches(session_type, session_id, client_id, want_session, want_client): | Conditional | Checks not frame_matches(session_type, session_id, client_id, want_session, want_client). | Only the matching branch executes in AudioSessionController.on_frame. | Branch body |
| 405 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 406 | self._store.put_frame(samples, pcm, rate, channels) | Function or method call | Applies self._store.put_frame to samples, pcm, rate, channels. | Runs when AudioSessionController.on_frame reaches the expression. | self._store.put_frame |

